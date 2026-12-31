# afnawid/nookling-local-ai

## Resumen

Nookling Local AI es un paquete de redistribucion del modelo Qwen3-VL-2B-Instruct en cuantizacion GGUF Q8_0, junto con su proyector de vision correspondiente, publicado por el usuario afnawid (proyecto Nookling AI) para facilitar la puesta en marcha local en un clic. No se trata de un modelo entrenado por el autor: los ficheros son identicos byte a byte a la release oficial del equipo Qwen, fijada a una revision concreta del repositorio upstream.

El modelo subyacente es un modelo multimodal de vision y lenguaje (image-text-to-text) de aproximadamente 1.720 millones de parametros, disenado para tareas conversacionales que combinan imagenes y texto. Su interes practico radica en que cabe en equipos de consumo y se ejecuta mediante llama.cpp sin necesidad de cuenta en Hugging Face ni claves de API, lo que reduce la friccion para prototipar aplicaciones de vision por computador con IA local.

La relevancia de este paquete es de distribucion y empaquetado, no de investigacion: incluye un manifiesto con checksums SHA-256 y un peso total de repositorio de 2,3 GB. La licencia Apache 2.0 permite uso comercial, aunque las condiciones concretas del modelo original deben consultarse en la model card de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje); detalles concretos no disponibles en la informacion proporcionada |
| Parametros totales | 1.720.574.976 (aproximadamente 1,72 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp), con proyector de vision asociado y manifiesto JSON |

## Arquitectura y entrenamiento

El paquete redistribuye sin modificaciones el modelo Qwen3-VL-2B-Instruct del equipo Qwen, en su version cuantizada a Q8_0 para llama.cpp. La arquitectura es la de un modelo multimodal image-text-to-text que procesa simultaneamente imagenes y texto; la informacion disponible no detalla el numero de capas, la atencion ni la composicion de los datos de entrenamiento del modelo original.

No se ha realizado entrenamiento adicional, ajuste fino ni cuantizacion nueva por parte del autor del paquete: los ficheros se declaran identicos byte a byte a los de la revision upstream `52d6c8ffea26cc873ac5ad116f8631268d7eb503` del repositorio `Qwen/Qwen3-VL-2B-Instruct-GGUF`. Cualquier innovacion tecnica (atencion, tokenizacion, entrenamiento con RLHF/DPO, etc.) corresponde al modelo base y debe consultarse en su model card original, no en este repositorio.

## Capacidades

- Generacion de texto conversacional y respuesta a consultas en lenguaje natural.
- Entrada multimodal imagen-texto: descripcion de imagenes, respuesta a preguntas sobre contenido visual y conversaciones que combinan imagen y texto.
- Pipeline declarado `image-text-to-text` en Hugging Face.
- Compatible con endpoints de inferencia (`endpoints_compatible` segun los tags del Hub) y con llama.cpp.
- Ejecucion completamente local mediante la aplicacion de escritorio Nookling, con descarga verificada por SHA-256.
- Descarga sin cuenta de Hugging Face ni clave de API.
- Capacidades de tool calling, agentes, modo thinking, audio o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo procesa una imagen y genera una descripcion textual sin enviar datos a la nube, lo que resulta adecuado para documentos o fotos sensibles.
- asistencia por voz o texto sobre capturas de pantalla: en una aplicacion de escritorio se puede pedir al modelo que explique el contenido de una captura o de un documento escaneado, aprovechando su entrada image-text-to-text.
- Clasificacion y etiquetado de imagenes en flujos internos: preguntas guiadas del tipo "que aparece en esta imagen" permiten generar etiquetas o resumenes para catalogos pequenos sin infraestructura GPU dedicada.
- Prototipado de asistentes conversacionales multimodales: su tamano de 1,72B y su formato GGUF Q8_0 permiten iterar rapidamente en un portatil con llama.cpp antes de migrar a un modelo mayor.
- Integracion en aplicaciones de escritorio con distribucion en un clic: el paquete de Nookling reduce el proceso de onboarding a una descarga de aproximadamente 2,28 GB y una verificacion de checksums, util para demos y herramientas para usuarios finales.
- Analisis de documentos con imagenes en entornos sin conectividad: al ejecutarse enteramente en local, sirve en escenarios con requisitos de privacidad o redes aisladas donde no se puede llamar a una API externa.
- Evaluacion de modelos multimodales pequenos para investigacion: el paquete permite reproducir inferencias sobre una revision fija del modelo Qwen3-VL-2B-Instruct con checksums verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,3 GB y la descarga de la aplicacion es de aproximadamente 2,28 GB (pesos Q8_0 mas proyector de vision), por lo que la huella de memoria ronda ese orden de magnitud.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: el tamano de aproximadamente 1,72B en Q8_0 y el peso del repositorio sugieren que si, pero la informacion no especifica modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: llama.cpp (via la aplicacion Nookling AI), y en general cualquier runtime compatible con GGUF; compatibilidad declarada con endpoints de inferencia segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nookling Local AI (Qwen3-VL-2B-Instruct GGUF Q8_0) | 1,72B | no disponible | GGUF Q8_0 + proyector | Apache 2.0 | Redistribucion en Hub con manifiesto y checksums |
| Qwen/Qwen3-VL-2B-Instruct-GGUF (upstream) | 1,72B | no disponible | GGUF | Apache 2.0 | Repositorio oficial del equipo Qwen, revision fija referenciada |
| Qwen/Qwen3-VL-2B-Instruct (original) | 1,72B | no disponible | safetensors (formato original) | Apache 2.0 | Repositorio oficial del equipo Qwen |

Otras alternativas comparables de modelos multimodales de ~2B no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio es una redistribucion no modificada: no aporta mejoras de entrenamiento ni cuantizaciones nuevas, y cualquier limite del modelo Qwen3-VL-2B-Instruct aplica integramente.
- Riesgo de alucinacion inherente a modelos de lenguaje de 1,72B: no hay evaluaciones publicadas en la informacion disponible para cuantificarlo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo original.
- Idiomas soportados no especificados en la informacion disponible.
- Longitud de contexto no especificada: no se puede garantizar el manejo de conversaciones o documentos largos sin consultar la documentacion de Qwen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la atribucion y las condiciones del modelo original deben respetarse segun la model card de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni evidencia de produccion publicada.
- La ejecucion depende de la aplicacion Nookling y de llama.cpp; la verificacion de integridad se basa en los checksums del manifiesto del autor, no en firmas independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/afnawid/nookling-local-ai
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Quantizacion upstream GGUF: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF
- Revision upstream fijada: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct-GGUF/tree/52d6c8ffea26cc873ac5ad116f8631268d7eb503
- Repositorio de la aplicacion: https://github.com/11nawid/nookling-ai
