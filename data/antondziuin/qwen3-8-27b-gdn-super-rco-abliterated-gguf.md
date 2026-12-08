# AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF

## Resumen

Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3.8-27B, publicada por AntonDziuin. Se trata de un derivado de la familia Qwen3.8 de Alibaba, sobre el que se han aplicado dos capas de post-entrenamiento: primero un adaptador (super-adapter) y un ciclo de RL sobre las capas Gated DeltaNet, y después un proceso de "abliteration" (eliminación de mecanismos de rechazo) mediante una técnica propia denominada Hybrid Norm-Preserving Biprojected Optuna TPE (Variante C). El resultado es un modelo sin censura con licencia Apache 2.0 y 26.900 millones de parámetros.

El modelo emplea una arquitectura híbrida de 64 capas que combina Gated DeltaNet (GDN, atención lineal con estado recurrente) y atención completa en una proporción 3:1. Esta cuantización concreta ("noIQ2") ocupa 11,2 GiB con 3,5737 bits por peso y excluye por completo los tensores de 1 y 2 bits, manteniendo los 48 tensores `ssm_out` de las capas GDN en IQ3_XXS para preservar la estabilidad de la recurrencia.

La relevancia de esta ficha radica en que documenta una de las pocas cuantizaciones de bajo bit que mantienen una ventana de contexto funcional de 32K (100% en la prueba NIAH), con una divergencia KL mínima frente al modelo padre (+0,00063 nats en WikiText-2) y sin degradar los benchmarks canónicos. Está pensada para despliegue local en `llama.cpp` y para flujos de trabajo de agentes y generación de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 64 capas con Gated DeltaNet (atención lineal) + atención completa en proporción 3:1 |
| Parámetros totales | 26.895.998.464 (26,90B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K verificado (NIAH 60/60); longitud máxima nativa no disponible |
| Tipos de cuantización | GGUF mixta: 3,5737 bpw, 851 tensores (48 IQ3_XXS, 230 IQ3_S, 449 F32); sin tensores IQ1_* ni IQ2_* |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11,200 GiB) |
| Modelo base | Qwen/Qwen3.8-27B + harness-hub/Qwen3.8-27B-super-adapter + AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF |
| Librería | gguf (llama.cpp) |
| Tamaño del repositorio | 24,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer híbrido de 64 capas que intercala bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de atención completa en una proporción 3:1. Esta combinación busca reducir el coste computacional y de memoria del contexto largo manteniendo la capacidad de recuperación exacta de la atención completa. El proceso de construcción parte del modelo base Qwen3.8-27B en BF16, al que se le fusionan 256 módulos del super-adapter y 240 módulos LoRA de RL sobre las capas GDN (fichero `gdn_s3_final.gguf`), todo en FP32 y redondeado a BF16 para garantizar paridad bit a bit con el pipeline de fusión GGUF.

El post-entrenamiento incluyó un ciclo de RL on-policy de 28 iteraciones restringido a las capas GDN, con `ppo_epochs=1`, REINFORCE, corrección de importancia TIS/MIS (Q8_0 a BF16), Dr. GRPO centrado en la media y pérdida DAPO a nivel de token. El trainer publicado también soporta SAPO multi-minibatch y NLL desacoplado. Sobre ese modelo se aplicó la abliteración Variante C en BF16/FP32 antes de cuantizar: proyección restringida a las 128 matrices de escritura del flujo residual (48 `ssm_out` de GDN, 16 `attn_output` de atención completa y 64 `ffn_down` de MLP), con preservación de normas y optimización de hiperparámetros mediante Optuna TPE. La cuantización final se realizó con `llama.cpp` usando asignación DP tipo knapsack sobre la imatrix de 1.251 chunks (`imatrix_unsloth.gguf`), fijando un objetivo de 11,2 GB y excluyendo explícitamente todos los tensores IQ1 e IQ2.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento explícito mediante cadenas de pensamiento con etiquetas think (el proceso de abliteración se diseñó específicamente para eliminar el rechazo también dentro de estas cadenas).
- Generación de código y tareas de programación (etiqueta `coding` en el modelo).
- Razonamiento científico y de propósito general (resultados en GPQA e IFB-Th).
- Soporte de tool calling y function calling para integración en agentes.
- Flujos de agente multi-paso (etiqueta `agents`).
- Capacidades multilingües además del inglés.
- Modo sin censura ("abliterated"/"uncensored"): ausencia de rechazos ante peticiones que el modelo base declinaría.
- Compatible con decodificación especulativa (etiqueta `dflash`, `speculative-decoding`).
- Compatible con endpoints y pipelines estándar de `llama.cpp`.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar y refactorizar código, apoyándose en su soporte de tool calling y en la ventana de 32K para incluir varios ficheros de contexto.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento con etiquetas think y contexto largo permite construir agentes que planifican, ejecutan herramientas y verifican resultados en una sola sesión.
- Análisis de documentos extensos: con 32K de contexto verificado al 100% en NIAH, es adecuado para resumir contratos, informes técnicos o expedientes que no caben en modelos de contexto corto.
- Asistencia técnica especializada sin filtros: para dominios donde el modelo base rechaza preguntas legítimas (seguridad ofensiva, análisis de malware, química, etc.), la versión abliterada responde sin bloqueos, lo que resulta útil en entornos de investigación controlados.
- Despliegue local en estación de trabajo: al ocupar 11,2 GiB en GGUF, cabe en GPUs de consumo de 16 GB o más, permitiendo inferencia privada sin conexión.
- Prototipado rápido de aplicaciones conversacionales: compatible con `llama.cpp` y con endpoints estándar, se puede levantar un servidor local en minutos para validar ideas antes de invertir en infraestructura mayor.
- Evaluación de robustez y alineación: investigadores pueden usar esta variante para estudiar el efecto de la abliteración sobre la dinámica de las capas GDN y sobre la tasa de rechazo, comparándola con el modelo estándar del mismo autor.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la variante `noIQ2` de 11,2 GiB:

| Benchmark | Resultado |
|---|---|
| IFB-Th | 77,67% (+2,3 pp frente al flagship) |
| HE+ (HumanEval extendido) | 91,46% |
| GPQA | 68,69% |
| NIAH a 32K | 100,0% (60/60 agujas) |
| WikiText-2 KLD (vs RCOv4_11.2G) | +0,00063 nats |
| Tasa de rechazo (2048 tokens, dual) | 15,62% (frente al 98,44% del padre) |
| Tasa de rechazo (NT) | 3,12% |
| Tasa de rechazo (TH final) | 10,94% |
| Truncamiento | 0,0% |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,2 GiB solo para los pesos; con overhead de contexto KV y buffers de `llama.cpp`, se recomienda un mínimo de 14-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 Super (16 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para mayor throughput y contextos largos.
- Cabe en GPU de consumo: sí, en cualquier GPU con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En GPUs de 12 GB requeriría offload parcial a CPU.
- Opciones de despliegue: `llama.cpp` (formato nativo), servidor `llama-server` con endpoints compatibles, Ollama (tras importar el GGUF), y cualquier frontend compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El uso de decodificación especulativa (etiqueta `dflash`) puede mejorar el throughput, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-GDN-Super-RCO-Abliterated (este) | 26,90B | 32K verificado | Apache 2.0 | GGUF 11,2 GiB | Sin censura, híbrido GDN, cuantización mixta sin IQ1/IQ2 |
| Qwen3.8-27B-GDN-Super-RCO (flagship, mismo autor) | 26,90B | 32K verificado | Apache 2.0 | GGUF | Versión estándar no abliterada; tasa de rechazo del 98,44% |
| Qwen/Qwen3.8-27B (base) | 26,90B | No disponible | Apache 2.0 | safetensors/BF16 | Modelo original de Alibaba; sin post-entrenamiento RL ni abliteración |
| Qwen3.8-27B-super-adapter (harness-hub) | 26,90B | No disponible | No disponible | safetensors | Adaptador intermedio usado en la construcción |

No se dispone de datos de benchmarks comparativos directos con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros. No es apto para aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación: como todo modelo de lenguaje, puede inventar datos, citas o APIs. La cuantización a 3,57 bpw puede incrementar ligeramente este riesgo frente al modelo en BF16.
- Idiomas: la model card solo declara inglés y multilingüe sin especificar la lista completa; el rendimiento en castellano no está verificado en los benchmarks publicados.
- Contexto: los 32K están verificados mediante NIAH, pero no se especifica la longitud máxima nativa del modelo base; superar los 32K puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el desplegador.
- La cuantización mixta con 449 tensores en F32 y exclusión de IQ1/IQ2 está optimizada para estabilidad de la recurrencia GDN; modificaciones manuales de la asignación de bits pueden romper la coherencia en contextos largos.
- El modelo se publicó en diciembre de 2026 y tiene un historial limitado de validación por terceros (0 likes, 1.561 descargas en el momento de la ficha).
- La nomenclatura "RCO" hace referencia a un framework ajeno (ISTA-DASLab) pero este build no ejecuta el solver riemanniano original, sino una asignación DP de `llama.cpp`; no debe interpretarse como una implementación del paper GSQ-RCO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-Abliterated-GGUF
- Modelo flagship estándar (no abliterado): https://huggingface.co/AntonDziuin/Qwen3.8-27B-GDN-Super-RCO-GGUF
- Repositorio del pipeline de abliteración y harness de evaluación: https://github.com/antondziuin/Qwen3.8-27B-GDN-Super-RCO
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Super-adapter: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Framework GSQ-RCO de ISTA-DASLab (referencia nominal): https://github.com/IST-DASLab/RCO
