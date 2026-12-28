# asf0/Agent-Venus-125BA6B-GSQ-W4A16

## Resumen

Agent-Venus-125BA6B-GSQ-W4A16 es una cuantización mixta de precisión del modelo inclusionAI/Agent-Venus-125BA6B, publicada por el usuario asf0. Se trata de un modelo multimodal de tipo imagen-texto a texto con arquitectura MoE (Mezcla de Expertos) de 48 capas, 512 expertos enrutados más un experto compartido, y una tabla PLE (n-gram) de 47,7 GiB en FP8 que se conserva intacta. El objetivo de esta versión es ofrecer un artefacto compatible con vLLM estándar (formato `compressed-tensors` `pack-quantized`) sin operadores ni kernels personalizados, reduciendo el peso en disco a 123,2 GiB.

La cuantización emplea el método GSQ-RCO v4.5 en tres etapas: GPTQ con calibración de 512 secuencias y 1024 tokens, normalización de varianza RCO que promueve los tres niveles MoE con más valores atípicos (L32, L35 y L36, 1.536 expertos) a W8A16-g128, y una etapa final de ajuste KL-QAD de 160 pasos. El resultado declarado por el autor es un `val_kl65` de 0,03420 con un 93,91 % de top-1, y un 96,8 % en GSM8K offline (242/250).

Es relevante ahora porque demuestra que un modelo MoE multimodal de gran tamaño puede ejecutarse en vLLM upstream (NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada) con decodificación especulativa MTP-1 nativa preservada, lo que facilita su despliegue en infraestructura existente sin parches propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (48 capas, 512 expertos enrutados + experto compartido, arquitectura Qwen4Exp) con tabla PLE n-gram en FP8 y MTP-1 nativo |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de despliegue con `--max-model-len 262144`) |
| Tipos de cuantización | W4A16-g64 en expertos enrutados; W8A16-g128 en el backbone denso y en los niveles L32, L35 y L36; FP8 (`float8_e4m3fn`) en la tabla PLE; pesos MTP intactos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, `compressed-tensors` `pack-quantized` (compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 48 capas con 512 expertos enrutados y un experto compartido, más una tabla PLE (n-gram) de 47,7 GiB en FP8 y un módulo MTP-1 (Multi-Token Prediction) nativo con 31 tensores `mtp.*` preservados. La cuantización GSQ-RCO v4.5 se aplica en tres fases: primero GPTQ con calibración de 512 secuencias de 1024 tokens, `--intra-actorder`, tres pasadas de `--cd-passes` y `--swiglu-w-balance`; después una normalización de varianza RCO que promueve los tres niveles MoE con mayor número de valores atípicos (L32, L35 y L36, 1.536 expertos) a W8A16-g128; y por último un ajuste KL-QAD de 160 pasos sobre escalas y RMSNorm, con resultado `val_kl65 = 0,03420` y `93,91 %` de top-1.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación destacable de esta versión es la preservación de la decodificación especulativa MTP-1 nativa (con una tasa de aceptación en posición 0 del 86,5–87,7 %) y la compatibilidad directa con vLLM upstream sin kernels personalizados, incluyendo soporte para NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (`image-text-to-text`).
- Razonamiento y modo pensamiento, con parser `qwen3` para el razonamiento.
- Generación de código y soporte de tool calling / function calling, con parser `qwen3_coder`.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa nativa MTP-1 (31 tensores `mtp.*` preservados).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidad de contexto largo: hasta 262.144 tokens según la configuración de despliegue.

## Casos de uso

- Atención al cliente multimodal: el modelo acepta imágenes y texto y mantiene conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite adjuntar capturas, documentos o historiales extensos sin truncar.
- Agentes autónomos con uso de herramientas: el soporte de tool calling con parser `qwen3_coder` y el razonamiento multi-paso lo hacen adecuado para orquestar llamadas a APIs en flujos de agente.
- Generación de código en producción: puede integrarse en pipelines de CI/CD como generador de parches o revisión de código, aprovechando el modo de razonamiento y el soporte de function calling.
- Análisis de documentos con imágenes: tareas de extracción de información de capturas, diagramas o formularios combinando visión y texto en un único modelo.
- Despliegue en infraestructura AMD ROCm o GPUs de memoria unificada: al ser compatible con vLLM upstream sin kernels personalizados, permite servir el modelo en hardware AMD o en plataformas de memoria unificada como Strix Halo.
- Inferencia de baja latencia con decodificación especulativa: el MTP-1 nativo acelera la generación (según el autor, de 23,2 a 32,1 tok/s con n=1 en Strix Halo), útil en aplicaciones interactivas.
- Razonamiento matemático y resolución de problemas: el 96,8 % en GSM8K offline (242/250) lo hace apto para tareas de cálculo y razonamiento estructurado.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación etapa 3 (512 secuencias) | `val_kl65 = 0,03420`, `val_top1 = 93,91 %` |
| Paridad stock vs `libstrix` a 2k | `0,02385` (`p95 = 0,1017`, `95,85 %` top-1, `top20_mass Δ = -0,0004`) |
| GSM8K offline (n=250) | `242/250` (96,8 %) |
| Especulación MTP-1 nativa | 31 tensores `mtp.*` preservados; aceptación en posición 0 del 86,5–87,7 % |
| Rendimiento en Strix Halo (n=1/4/8, sin especulación) | 23,2 / 41,7 / 48,1 tok/s |
| Rendimiento en Strix Halo (n=1/4/8, con MTP-1) | 32,1 / 50,7 / 61,6 tok/s (1,865 tok/step) |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 123,2 GiB según el autor (el repositorio ocupa 132,2 GB).
- VRAM estimada: no disponible de forma explícita; el autor indica 77,59 GiB de GPU activa con la tabla PLE descargada a disco (`--engram-config '{"disk_offload": true}'`) y 8,60 GiB de KV cache para 545k tokens.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona compatibilidad con NVIDIA Marlin, AMD ROCm y GPUs de memoria unificada.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del modelo y el requisito de memoria indicado sugieren que no cabe en GPUs de consumo convencionales.
- Opciones de despliegue: vLLM upstream (comando de ejemplo con `--trust-remote-code`, `--speculative-config`, `--kv-cache-dtype fp8`), con soporte para NVIDIA Marlin, AMD ROCm y memoria unificada; también se menciona una receta `docker/recipes/agent-venus-125b-gsq.yaml` para AMD Strix Halo con NPU XDNA2.
- Latencia y throughput: en Strix Halo, 23,2 / 41,7 / 48,1 tok/s (n=1/4/8) sin especulación y 32,1 / 50,7 / 61,6 tok/s con MTP-1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asf0/Agent-Venus-125BA6B-GSQ-W4A16 | No disponible | 262.144 tokens | GSM8K 96,8 % (n=250); `val_kl65 = 0,03420` | Apache 2.0 | Hugging Face |
| inclusionAI/Agent-Venus-125BA6B (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, existe riesgo, especialmente en modo de razonamiento.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- La cuantización W4A16 en expertos enrutados introduce una degradación numérica respecto al modelo base (paridad a 2k de 0,02385 y top-1 del 95,85 % en la comparación stock frente a `libstrix`); conviene validar el comportamiento en la tarea concreta antes de producción.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; es una publicación reciente y poco validada por la comunidad.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Licencia Apache 2.0: permite uso comercial, pero deben cumplirse las condiciones de atribución y aviso de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Agent-Venus-125BA6B-GSQ-W4A16
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
