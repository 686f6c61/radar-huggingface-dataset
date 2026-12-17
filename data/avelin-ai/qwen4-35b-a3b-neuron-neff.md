# avelin-ai/qwen4-35b-a3b-neuron-neff

## Resumen

`avelin-ai/qwen4-35b-a3b-neuron-neff` es un artefacto de grafos de ejecución precompilados (NEFF, Neuron Executable File Format) para ejecutar el modelo `Qwen/Qwen4-35B-A3B` sobre aceleradores AWS Inferentia2 y Trainium. Lo publica AVELIN AI, que mantiene el port de código abierto `avelin-ai/qwen4-neuron` que adapta el modelo base a NeuronCores. No es un modelo de pesos: es una caché de compilación lista para usar.

El modelo base es un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token. El artefacto cubre chunks de prefill `T ∈ {1, 512, 1024, 2048}` y cachés KV de hasta 32.768 tokens, con ejecución en `bf16` y router MoE en `fp32`. Su relevancia práctica es reducir el tiempo de arranque en `inf2.24xlarge` de unos 24 minutos de compilación HLO a unos 7 minutos de trazado y carga de dispositivo.

El repositorio ocupa 0,1 GB y contiene 135 grafos `.neff` más 135 ficheros `.hint` (270 ficheros en total con sumas SHA-256), sin pesos embebidos: los pesos se pasan en tiempo de ejecución desde el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | Hasta 32.768 tokens en la caché KV compilada (`Lmax ∈ {4096, 32768}`) |
| Tipos de cuantizacion | No aplica al artefacto: ejecución en `bf16` con router MoE en `fp32` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | NEFF (grafos Neuron precompilados, sin pesos); los pesos se cargan desde `Qwen/Qwen4-35B-A3B` en safetensors |
| Tamano del repositorio | 0,1 GB (92.175.360 bytes de grafos) |
| Instancia objetivo | `inf2.24xlarge` (12x NeuronCore-v2) |
| SDK Neuron | 2.34.0 (2026-12-03), `torch-neuronx 2.14.3.1`, `neuronx-cc 2.29.16866.0` |
| Revision del modelo base | `c93e56b88723044caa5fb44d752795e41f7a0cc8` |
| Particionado | 12 cores con distribución `4,4,4,4,3,3,3,3,3,3,3,3`; `lm_head` en el core 11 |
| Revision del port | `avelin-ai/qwen4-neuron@cf81138` |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es la salida de compilación del modelo base `Qwen/Qwen4-35B-A3B` mediante `torch-neuronx` y `neuronx-cc`. El modelo base es un Mixture-of-Experts de 35B parámetros totales con 3B activos, con capas ejecutadas en `bf16` y logits del router en `fp32` para preservar la estabilidad de decisión del enrutado, según el estudio de AVELIN AI Lab sobre paridad de precisión reducida frente a FP32.

La compilación reparte las capas entre 12 NeuronCore-v2 con la distribución `4,4,4,4,3,3,3,3,3,3,3,3`, dejando el mixer final y el `lm_head` en el core 11. Los bloques MoE se compilan en grupos de 64 filas, 64 bloques por llamada. Los grafos cubren chunks de prefill de 1, 512, 1024 y 2048 tokens y dos capacidades de KV cache (4096 y 32768). El artefacto incluye 2,4 MB de constantes embebidas (matrices identidad y máscaras causales) y ningún peso.

La caché de Neuron es sensible a la clave: cualquier cambio en versión de SDK, topología de sharding, formas o ficheros fuente provoca un cache miss y recompilación local. El propio HLO exportado incrusta `source_file` y `source_line` por operador, de modo que incluso editar comentarios que desplacen números de línea en `src/qwen4_neuron.py`, `src/qwen4_device.py` o `src/qwen4_generate.py` invalida la caché.

## Capacidades

- Generación de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Ejecución en AWS Inferentia2 mediante grafos NEFF precompilados, con arranque sin compilación HLO en primera ejecución.
- Prefill por chunks de 1, 512, 1024 y 2048 tokens.
- Contexto de hasta 32.768 tokens con la caché KV compilada.
- Ejecución determinista repartida en 12 NeuronCore-v2.
- Router MoE en `fp32` para mantener paridad de decisión frente a FP32.
- Verificación de integridad mediante `SHA256SUMS` sobre los 270 ficheros de la caché.
- Capacidades específicas del modelo base (tool calling, agentes, multilingüismo, visión o modo de razonamiento): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en AWS Inferentia2 sin esperar la compilación inicial: copiando `neff_cache/` a `/tmp/neff_cache` se evita la compilación HLO de ~24 minutos y el warm-up completo baja a ~7 minutos en `inf2.24xlarge`, lo que acelera arranques de instancia y recuperación tras reinicios.
- Inferencia de larga duración en producción sobre `inf2.24xlarge`: los grafos cubren hasta 32.768 tokens de KV cache, adecuado para cargas con prompts largos y conversaciones multi-turno que no caben en ventanas de 4K.
- Evaluación de modelos MoE en hardware Neuron: el artefacto permite reproducir el port con paridad numérica verificada y sin recompilaciones en tiempo de ejecución, útil para validar pipelines de investigación antes de invertir en optimización de kernels.
- Servicio de generación de texto por lotes con chunks de prefill de 512 a 2048 tokens: los tamaños compilados permiten agrupar peticiones en bloques que aprovechan mejor los 12 cores frente a prefill token a token.
- Integración en pipelines de CI/CD que validan el port `avelin-ai/qwen4-neuron`: los checksums SHA-256 de los 270 ficheros permiten comprobar que la caché coincide con la revisión `cf81138` antes de desplegar.
- Base para trabajo de optimización de kernels y rutas MoE personalizadas: al ser una implementación de referencia v0.1 con paridad numérica establecida, sirve como línea base reproducible para medir mejoras de throughput.
- Experimentación con precisión mixta en MoE: el diseño `bf16` en capas con router `fp32` es un caso práctico para estudiar el impacto de la precisión reducida en las decisiones de enrutado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados son de arranque: el warm-up de forma completa en `inf2.24xlarge` (12 NeuronCore-v2) baja de ~24 minutos a ~7 minutos con la caché precompilada, y la validación se realizó con `--tasks gen,bench` y prompts de hasta 30.958 tokens sin recompilaciones en tiempo de ejecución. No se indican tokens por segundo ni latencias de prefill o decode.

## Requisitos de hardware

- Hardware objetivo: `inf2.24xlarge` con 12 NeuronCore-v2. `trn1.32xlarge` comparte arquitectura de core, pero la reutilización de caché entre instancias no está probada y el target del compilador puede formar parte de la clave.
- VRAM: no aplica; el artefacto no contiene pesos y se ejecuta sobre memoria de NeuronCore, no sobre GPU. El modelo base en `bf16` con 35B parámetros totales requiere del orden de 70 GB solo en pesos, más KV cache, por lo que no cabe en GPU de consumo.
- GPU recomendadas: no disponibles; este artefacto no está pensado para GPU.
- Despliegue: mediante `avelin-ai/qwen4-neuron` en el commit `cf81138`, con `hf download avelin-ai/qwen4-35b-a3b-neuron-neff`, verificación con `sha256sum -c SHA256SUMS` y copia a `/tmp/neff_cache`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Entorno exacto requerido para hit de caché: Deep Learning AMI Neuron con `torch-neuronx 2.14.3.1` (Ubuntu 24.04), Neuron SDK 2.34.0, `torch 2.14.0`, `neuronx-cc 2.29.16866.0`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `avelin-ai/qwen4-35b-a3b-neuron-neff` | 35B totales / 3B activos (modelo base) | 32.768 tokens | Apache-2.0 | AWS Inferentia2 / Trainium (Neuron) | Grafos precompilados, sin pesos |
| `Qwen/Qwen4-35B-A3B` | 35B totales / 3B activos | No disponible | No disponible | GPU (safetensors) | Modelo base; pesos en `bf16` |
| Otros ports Neuron de modelos MoE | No disponible | No disponible | No disponible | AWS Inferentia2 / Trainium | No se dispone de datos comparables |

No se dispone de información sobre alternativas equivalentes de ports Neuron para modelos MoE del mismo tamaño, ni de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Es una implementación de referencia v0.1: el trabajo de throughput a nivel de kernel, rutas MoE personalizadas y optimizaciones de batching está en desarrollo según la hoja de ruta del repositorio.
- La caché solo acierta con coincidencia exacta de SDK, topología, formas y ficheros fuente; cualquier actualización de Neuron SDK o edición de los tres ficheros fuente provoca recompilación local.
- La reutilización de caché en `trn1.32xlarge` no está probada.
- El artefacto no contiene pesos: requiere descargar `Qwen/Qwen4-35B-A3B` por separado en la revisión `c93e56b88723044caa5fb44d752795e41f7a0cc8`.
- No hay datos de benchmarks de calidad, latencia ni throughput; no se puede estimar coste por token a partir de la información disponible.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base; deben consultarse en la model card de `Qwen/Qwen4-35B-A3B`.
- Licencia Apache-2.0 en el artefacto; las condiciones del modelo base no se detallan en la información proporcionada, por lo que conviene verificar la licencia de `Qwen/Qwen4-35B-A3B` antes de uso comercial.
- Dependencia fuerte de un entorno concreto (AMI, versiones de `torch-neuronx` y `neuronx-cc`) que limita la portabilidad fuera de AWS.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción en producción.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/avelin-ai/qwen4-35b-a3b-neuron-neff
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del port: https://github.com/avelin-ai/qwen4-neuron
- Hoja de ruta y limitaciones: https://github.com/avelin-ai/qwen4-neuron#limitations-and-roadmap
- Commit del port: https://github.com/avelin-ai/qwen4-neuron/tree/cf81138c0a9f2bfc8345c641c252f8957f20543d
- AVELIN AI Lab: https://avelin.ai/lab
- AVELIN AI: https://avelin.ai
- Estudio de paridad en precisión reducida: https://avelin.ai/lab/reduced-precision-decision-stability-roberta-mnli
- Estudio de latencia en contexto largo: https://avelin.ai/lab/where-the-time-of-long-context-requests-goes
