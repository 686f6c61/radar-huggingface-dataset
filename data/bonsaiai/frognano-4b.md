# bonsaiai/FrogNano-4B

## Resumen

FrogNano-4B es un modelo de generacion de texto de 4.326.350.848 parametros (~4,3B) desarrollado por Microsoft, derivado de Qwen3.5-4B y entrenado como agente de programacion con enfasis inicial en ingles y Python. El modelo base es `microsoft/FrogNano-4B-2609` y se distribuye bajo licencia Apache 2.0. Esta ficha se centra en la conversion publicada por el usuario `bonsaiai`, que adapta el modelo para ejecutarse en unidades de procesamiento neuronal (NPU) de distintos fabricantes.

La relevancia de esta publicacion radica en que no es un checkpoint convencional para transformers o llama.cpp, sino un paquete de artefactos precompilados y cuantizados para aceleradores especificos: NPU AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (via Core AI en macOS 27 y posteriores), Qualcomm Hexagon NPU (Snapdragon X y X2 en Windows on Arm) y Hexagon via ggml. El repositorio ocupa 42,8 GB en total y contiene exportaciones en 4 y 8 bits, tablas de embeddings compartidas y tokenizer.

El modelo esta pensado para inferencia local en portatiles y equipos de escritorio con NPU integrada, con una ventana de contexto declarada de 32768 tokens en la exportacion para AMD y capacidades de decodificacion especulativa mediante drafter DFlash2 y capa de prediccion multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (no se detallan capas ni dimensiones en la informacion disponible) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (declarado para la exportacion AMD XDNA2); no disponible para el resto |
| Tipos de cuantizacion | 4 bits y 8 bits (tablas LUT de 4 y 6 bits en Core AI; Q8 en exportaciones Core AI) |
| Idiomas soportados | ingles y Python como idiomas principales; no se especifica el resto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tablas), GGUF, IRON (AMD NPU), Core AI (Apple), QNN (Qualcomm), ggml-hexagon |
| Libreria de ejecucion | bonsaiai (no compatible con transformers, llama.cpp ni ONNX) |
| Modelo base | microsoft/FrogNano-4B-2609 (commit 1844d06083df631f634e417938b3b8feda5f9f48) |
| Tamano del repositorio | 42,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura transformer, y ha sido entrenado adicionalmente por Microsoft como agente de programacion, con prioridad inicial en ingles y Python. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica mas destacable de esta publicacion es el empaquetado para NPU. Para AMD se usa una exportacion IRON con overlays de AMD FastFlowLM derivados de Qwen3.5-4B en 4 bits y un drafter DFlash2 que genera borradores para decodificacion especulativa. Para Apple Neural Engine se emplean exportaciones Core AI con tablas de 8 bits (y de 6 y 4 bits en un M1) y borradores de la capa de prediccion multi-token. Para Qualcomm Hexagon se ofrecen paquetes QNN precompilados para las arquitecturas v73 (Snapdragon X) y v81 (Snapdragon X2), ademas de una variante GGUF ejecutada sobre grafos ggml con backend Hexagon. Las tablas de embeddings y el tokenizer se comparten en la carpeta `any` para evitar descargar el checkpoint completo.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en tareas de programacion en Python.
- Comportamiento de agente de codigo: el modelo base fue entrenado como coding agent, lo que sugiere soporte para razonamiento multi-paso y edicion de codigo, aunque la model card no detalla tool calling ni function calling.
- Decodificacion especulativa mediante drafter DFlash2 (AMD) y capa de prediccion multi-token (Apple), orientada a reducir latencia en NPU.
- Ejecucion local en NPU sin necesidad de convertir el modelo: los artefactos estan precompilados por arquitectura.
- Contexto de 32768 tokens en la exportacion AMD, adecuado para conversaciones multi-turno y ficheros de codigo extensos.
- Capacidades multilingues: no disponibles; la model card solo menciona ingles y Python.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion local en portatiles con NPU AMD Ryzen AI: el modelo se ejecuta en 4 bits con 4,9 GB de memoria y contexto de 32768 tokens, lo que permite mantener el contexto de un proyecto Python completo sin salir del equipo.
- Autocompletado y edicion de codigo en macOS: las exportaciones Core AI para Apple Neural Engine (6,1 GB en memoria) permiten ejecutar el modelo en Macs con M1 en adelante, integrandolo en editores o flujos de desarrollo sin GPU dedicada.
- Agente de codigo en Windows on Arm: los paquetes QNN v73 y v81 para Snapdragon X y X2 (2,62 GB de descarga en la variante ggml-hexagon) habilitan asistentes de programacion en equipos Copilot+ PC con NPU Hexagon.
- Revision de codigo en pipelines de integracion continua: al soportar contexto de 32768 tokens y ejecutarse en NPU de bajo consumo, el modelo puede analizar diffs y ficheros completos en un runner local sin coste de API.
- Generacion de scripts y utilidades Python en entornos sin conexion: la licencia Apache 2.0 y la ejecucion local permiten desplegar el modelo en entornos aislados o con requisitos de privacidad estrictos.
- Chat tecnico multi-turno en ingles: el modelo base esta entrenado como agente conversacional de codigo, adecuado para sesiones de depuracion con historial largo gracias a la ventana de 32768 tokens.
- Evaluacion comparativa de NPUs: el repositorio incluye exportaciones para cuatro backends distintos (XDNA2, Core AI, QNN, ggml-Hexagon), lo que permite medir rendimiento y latencia del mismo modelo en hardware heterogeneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base (`microsoft/FrogNano-4B-2609`) para conocer su rendimiento, pero no incluye cifras propias.

## Requisitos de hardware

- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 4,9 GB de memoria en ejecucion, 4,42 GB de descarga. Sistema operativo Linux comprobado; Windows via XRT no comprobado.
- Apple Neural Engine (cualquier Mac con Core AI): 6,1 GB de memoria en ejecucion, 5,64 GB de descarga. Requiere macOS 27 o posterior.
- Qualcomm Hexagon NPU (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2): 5,7 GB de memoria en ejecucion, 2,62 GB de descarga en la variante ggml-hexagon; los paquetes QNN completos ocupan entre 6,42 y 10,71 GB.
- No cabe en GPU consumer convencional en el sentido habitual: el modelo no se distribuye como checkpoint para CUDA, sino como artefactos para NPU. No se proporcionan requisitos de VRAM para GPU NVIDIA o AMD.
- Opciones de despliegue: exclusivamente `bonsaiai` (cliente `bonsaiai-chat -m FrogNano-4B`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles. La decodificacion especulativa con drafter DFlash2 y la prediccion multi-token estan orientadas a mejorar la velocidad, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/FrogNano-4B | 4,33B | 32768 (AMD) | Apache 2.0 | NPU via bonsaiai | Conversion para XDNA2, Core AI, QNN y ggml-Hexagon |
| microsoft/FrogNano-4B-2609 | 4,33B | no disponible | Apache 2.0 | transformers y otros | Modelo base original de Microsoft; no optimizado para NPU |
| Qwen3.5-4B | ~4B | no disponible | no disponible | amplio | Arquitectura de origen del modelo; no se detallan diferencias de entrenamiento |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo solo se ejecuta con la libreria `bonsaiai`; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su portabilidad fuera del ecosistema previsto.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; el modelo base es de Microsoft y se recomienda consultar su ficha para esos detalles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados en esta publicacion.
- Idiomas: solo se mencionan ingles y Python; el soporte multilingue no esta garantizado.
- La ventana de contexto de 32768 tokens solo esta declarada para la exportacion AMD XDNA2; para Apple, Qualcomm y ggml no se especifica.
- La licencia Apache 2.0 permite uso comercial, pero los artefactos derivados deben mantener la misma licencia y atribucion al modelo base.
- Las exportaciones para Windows via XRT en AMD no estan comprobadas; el soporte en macOS requiere macOS 27 o posterior.
- El tamano del repositorio (42,8 GB) puede ser un obstaculo para entornos con almacenamiento limitado, aunque la descarga por maquina es menor (2,62 a 5,64 GB segun NPU).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/FrogNano-4B
- Modelo base: https://huggingface.co/microsoft/FrogNano-4B-2609
- Libreria bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
