# bonsaiai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según indica el autor de esta conversión. Esta ficha corresponde a la réplica `bonsaiai/Qwen4-35B-A3B`, una conversión cuantizada del modelo original (`Qwen/Qwen4-35B-A3B`) preparada por bonsaiai para ejecutarse en NPUs de AMD (XDNA2, Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (QNN y ggml).

El problema que resuelve esta réplica es la ejecución de un modelo MoE de 35B en hardware de consumo con NPU y memoria limitada (desde 16 GB), mediante cuantización agresiva de los expertos (2, 3 y 4 bits), tablas de n-gramas mapeadas desde disco y atención dispersa con cachés de clave-valor en 4 u 8 bits. El contexto declarado es de 131.072 tokens.

Es relevante porque demuestra que un modelo MoE de gran tamaño puede desplegarse en portátiles y equipos de sobremesa con NPU (Ryzen AI, Snapdragon X, Mac con Neural Engine) sin GPU dedicada, manteniendo el contexto largo y un modo de razonamiento configurable mediante `reasoning_effort` (low, high, xhigh).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con embedding de n-gramas y atención dispersa |
| Parámetros totales | 56.376.690.560 (metadatos del Hub; el nombre del modelo indica 35B) |
| Parámetros activos | Aproximadamente 3B (según el nombre y la model card) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Expertos en 2, 3 y 4 bits; cachés KV en 4 y 8 bits; n-gramas en 4 bits; exportaciones Q4 para AMD NPU (`q4`, `q4-p48`, `q4-p192`); MXFP4 en Core AI desde 48 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, exportaciones propietarias de bonsaiai (IRON para AMD, Core AI, QNN, ggml-hexagon) |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo de mezcla de expertos con 35B de parámetros totales y 3B activos, que incorpora un embedding de n-gramas. Cada capa dispone de 256 expertos, de los cuales 48 se mantienen en memoria en la NPU de AMD en el modo de 16 GB, mientras el resto se lee de disco cuando se selecciona. La atención es dispersa: el indexador y la atención se ejecutan en la CPU, y las claves y valores se almacenan en 4 bits (16 GB) u 8 bits (24 GB). En Core AI, los expertos se ejecutan en la CPU, ponderados por la importancia de sus entradas según la versión de publicación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un modo de razonamiento previo con niveles de esfuerzo (`reasoning_effort`: low, high, xhigh). Esta réplica no incluye el entrenamiento: es una conversión cuantizada del checkpoint original de Qwen (commit `849378c8db0d4537b7c6731738147378729d8920`).

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, xhigh).
- Razonamiento previo a la respuesta (modo de pensamiento) controlado por `reasoning_effort`.
- Contexto largo de 131.072 tokens, con atención dispersa y cachés KV cuantizadas.
- Ejecución en NPUs de AMD XDNA2 (Strix Point y posteriores), Apple Neural Engine (Core AI, macOS 27 o superior) y Qualcomm Hexagon (Snapdragon X y X2, vía QNN o ggml).
- Embedding de n-gramas integrado en la arquitectura, con tabla cuantizada a 4 bits mapeada desde disco.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de código, matemáticas, visión o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles con NPU: el modelo se ejecuta en un Ryzen AI o Snapdragon X con 16 GB de memoria, ocupando entre 8,6 y 9,1 GB en ejecución, lo que permite mantener un asistente privado sin GPU dedicada.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y atención dispersa, es adecuado para resumir o consultar contratos, informes o expedientes extensos en local.
- Razonamiento por pasos en equipos de sobremesa con Apple Silicon: en Mac con Core AI y 24 o 32 GB, los expertos se cuantizan a 3 bits y las cachés a 8 bits, permitiendo tareas de análisis multi-paso sin conexión.
- Desarrollo en Windows on Arm: mediante los paquetes QNN para Hexagon (v73 y v81) o ggml-hexagon, puede integrarse en aplicaciones nativas de Windows que aprovechen la NPU para inferencia de bajo consumo.
- Moderación y clasificación de texto en local: el modelo puede ejecutarse como servicio de generación de texto con endpoints compatibles, procesando flujos de contenido sin enviar datos a la nube.
- Experimentación con cuantización extrema de MoE: sirve como referencia para investigar el impacto de 2, 3 y 4 bits en expertos y cachés KV sobre la calidad de un modelo de 35B en memoria reducida.
- Despliegue en entornos con restricciones de memoria: la variante de 16 GB (9,1 GB en ejecución, 29,01 GB de descarga en AMD) permite ejecutar el modelo en máquinas que no pueden alojar el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria en ejecución: 9,1 GB en AMD Ryzen AI NPU (16 GB de máquina), 8,6 GB en Apple Neural Engine (16 GB), 9,1 GB en Qualcomm Hexagon (16 GB).
- Descarga: 29,01 GB en AMD y Qualcomm, 27,14 GB en Apple; el repositorio completo ocupa 276,4 GB.
- Memoria mínima de máquina: 16 GB según la model card; en AMD los expertos pasan a 3 bits con 24 GB y a 4 bits desde 48 GB; en Core AI a 3 bits con 24 y 32 GB y a 4 bits MXFP4 desde 48 GB.
- GPU recomendadas: no aplica; el modelo está diseñado para NPUs (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon). No se mencionan GPU dedicadas.
- Cabe en GPU de consumo: no disponible; la réplica no está pensada para CUDA.
- Opciones de despliegue: exclusivamente la librería bonsaiai (`bonsaiai-chat -m Qwen4-35B-A3B`), que descarga solo lo que la NPU de la máquina ejecuta. No es compatible con transformers, llama.cpp ni ONNX; el `config.json` es la lista de contenidos de bonsaiai, no una configuración de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (bonsaiai) | 56,4B totales (metadatos), 3B activos | 131.072 | Apache 2.0 | Hugging Face, solo con bonsaiai en NPU |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | No disponible | Apache 2.0 | Hugging Face, checkpoint original |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y no puede cargarse con las herramientas habituales.
- El `config.json` del repositorio no es una configuración de transformers, sino la lista de contenidos de bonsaiai.
- La cuantización de expertos a 2 bits (16 GB) y 3 bits (24 GB) puede degradar la calidad respecto al checkpoint original; no se han publicado evaluaciones que lo cuantifiquen.
- En AMD con 16 GB, solo 48 de los 256 expertos de cada capa residen en memoria; el resto se lee de disco, lo que puede introducir latencia variable.
- El soporte de Windows en AMD XDNA2 mediante XRT no estaba verificado en el momento de la model card.
- El repositorio ocupa 276,4 GB; la descarga selectiva por carpeta es necesaria para no almacenar variantes innecesarias.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de esta réplica.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva del checkpoint original de Qwen y hereda sus condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/bonsaiai/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio de bonsaiai: https://github.com/shibukawa/bonsaiai
