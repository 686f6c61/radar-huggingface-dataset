# bonsaiai/gpt-oss-20b

## Resumen

`bonsaiai/gpt-oss-20b` es una conversión cuantizada del modelo `openai/gpt-oss-20b` de OpenAI, preparada por el autor `bonsaiai` para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD (XDNA2, Ryzen AI), Apple Neural Engine (Core AI) y Qualcomm Hexagon (vía ggml). No es un modelo nuevo: es un empaquetado de los pesos originales en formatos específicos para NPU, con el objetivo de permitir inferencia local sin necesidad de GPU dedicada ni de reconvertir el modelo.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 22.188.777.024 parámetros totales y 3,6B activos por token, lo que lo sitúa en la categoría de modelos de razonamiento de tamaño medio con coste de inferencia reducido. La conversión mantiene los expertos en el formato MXFP4 original del checkpoint (4 bits), la atención en tablas de 8 bits y la capa de salida en 6 bits, con una escala por fila.

Su relevancia radica en que habilita la ejecución de un modelo de razonamiento de OpenAI en hardware de consumo con NPU (portátiles Ryzen AI, Macs con Neural Engine, dispositivos Windows on Arm), algo que hasta ahora requería GPU. El repositorio ocupa 109,5 GB porque incluye múltiples exportaciones por plataforma y versión, pero cada máquina descarga solo la carpeta que su NPU necesita (entre 12 y 20 GB según plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 22.188.777.024 |
| Parametros activos | 3,6B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos, 4 bits), tablas de atención en 8 bits, capa de salida en 6 bits, escala por fila; GGUF q2k y q2 en la carpeta ggml-hexagon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (ggml-hexagon), exportaciones propietarias IRON (AMD NPU) y Core AI (Apple) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de mezcla de expertos con 22,2B parámetros totales y 3,6B activos. La conversión de `bonsaiai` no modifica la arquitectura: reorganiza los pesos para que las NPU puedan ejecutarlos. Los expertos se mantienen en el MXFP4 original del checkpoint (sin recuantizar), la atención se almacena en tablas de 8 bits y la capa de salida en tablas de 6 bits, con una escala por fila. En Mac con Core AI, los expertos se ejecutan en CPU (todos en memoria en máquinas de 24 GB o más; en 16 GB se cargan unos 4 GB, los que usa cada texto y los más frecuentes de la aplicación).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta conversión remite a la card original de OpenAI. La innovación técnica destacable de esta conversión es el empaquetado multi-plataforma: un mismo repositorio contiene exportaciones para AMD XDNA2 (IRON), Apple Neural Engine (Core AI, con compilación anticipada por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) y Qualcomm Hexagon (GGUF vía ggml), más una carpeta `any` con tablas de embeddings y tokenizer compartidos. El modelo siempre razona primero; el modo de bajo esfuerzo se activa con `no_think`.

## Capacidades

- Generación de texto conversacional con razonamiento previo obligatorio (modo de bajo esfuerzo disponible mediante `no_think`).
- Razonamiento multi-paso y cadenas de pensamiento (etiquetas think gestionadas por el runtime).
- Ejecución local en NPU sin GPU dedicada: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27+) y Qualcomm Hexagon (Windows on Arm).
- Compatible con endpoints (tag `endpoints_compatible` en metadatos del Hub).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión, audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátiles Ryzen AI: el modelo se ejecuta en la NPU XDNA2 con 7,7 GB de memoria en máquinas de 16 GB, permitiendo un chatbot de razonamiento sin GPU y sin conexión a la nube.
- Razonamiento en Mac con Neural Engine: en Macs con Core AI (macOS 27+) el modelo ocupa 6,7 GB y descarga 12,44 GB, adecuado para aplicaciones de escritorio que necesiten razonamiento multi-paso en local.
- Despliegue en dispositivos Windows on Arm: la carpeta `ggml-hexagon` (GGUF q2k de 8,67 GB o q2 de 12,13 GB) permite ejecutar el modelo en la NPU Hexagon de portátiles Snapdragon, con 10,7 GB de memoria.
- Automatización de flujos de razonamiento en entornos con restricciones de privacidad: al ejecutarse íntegramente en NPU local, los datos no salen del dispositivo, útil para sectores regulados.
- Prototipado de agentes de razonamiento en hardware de consumo: el modo `no_think` permite respuestas rápidas para tareas simples y el modo razonamiento para tareas complejas, con un único binario (`bonsaiai-chat -m gpt-oss-20b`).
- Evaluación comparativa de cuantizaciones MXFP4 en NPU: el repositorio incluye varias versiones (v5 a v8) de las exportaciones AMD, lo que permite medir el impacto de cada revisión de exportación en latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2: Strix Point y posteriores): memoria mínima de máquina 16 GB, 7,7 GB en ejecución, descarga de 19,64 GB (carpeta `amd-xdna2`). Linux verificado; Windows a través de XRT no verificado.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27+): memoria mínima 16 GB, 6,7 GB en ejecución, descarga de 12,44 GB (carpetas `coreai` y `coreai-<chip>`).
- Qualcomm Hexagon NPU vía ggml (Windows on Arm, todos los HTP): memoria mínima 16 GB, 10,7 GB en ejecución, descarga de 12,14 GB (carpeta `ggml-hexagon`).
- No requiere GPU dedicada; el modelo está pensado para NPU. No se indica compatibilidad con CUDA, ROCm ni Metal GPU.
- Despliegue: exclusivamente mediante el runtime `bonsaiai` (https://github.com/shibukawa/bonsaiai). No es compatible con transformers, llama.cpp ni ONNX; el `config.json` del repo es la lista de contenidos de bonsaiai, no una configuración de transformers. La carpeta `ggml-hexagon` usa formato GGUF pero se ejecuta a través de ggml dentro de bonsaiai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bonsaiai/gpt-oss-20b | 22,2B totales / 3,6B activos (MoE) | no disponible | Apache 2.0 | Hugging Face, solo runtime bonsaiai |
| openai/gpt-oss-20b | 22,2B totales / 3,6B activos (MoE) | no disponible | Apache 2.0 | Hugging Face, transformers y otros runtimes |
| Alternativas de tamaño similar en NPU | no disponible | no disponible | no disponible | no disponible |

La comparación directa es con el modelo base `openai/gpt-oss-20b`: misma arquitectura, mismos parámetros y misma licencia, pero el original se ejecuta en GPU o CPU con runtimes estándar (transformers, llama.cpp, vLLM), mientras que esta conversión solo funciona con `bonsaiai` en NPU. No se dispone de información sobre otros modelos comparables en el mismo nicho de NPU.

## Limitaciones y advertencias

- Dependencia total del runtime `bonsaiai`: los archivos no funcionan con transformers, llama.cpp ni ONNX; el `config.json` no es un config de transformers. Esto limita la portabilidad y la integración en pipelines estándar.
- El repositorio ocupa 109,5 GB en total; aunque cada máquina descarga solo su carpeta, el almacenamiento en el Hub y la gestión de versiones (v5 a v8) pueden confundir.
- La cuantización MXFP4 en expertos, tablas de atención de 8 bits y salida de 6 bits implica pérdida de precisión respecto al modelo original; no se han publicado benchmarks que cuantifiquen esa degradación.
- En Mac con 16 GB, solo se cargan unos 4 GB de expertos (los más frecuentes), lo que puede degradar la calidad en consultas que activen expertos no cargados.
- El modelo siempre razona primero, lo que incrementa la latencia en tareas simples salvo que se use `no_think`.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; se remite a la card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la conversión deriva de los pesos de OpenAI y queda sujeta a la misma licencia.
- Windows en AMD XDNA2 a través de XRT no está verificado; Linux sí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
