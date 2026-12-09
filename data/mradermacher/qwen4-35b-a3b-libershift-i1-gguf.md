# mradermacher/Qwen4-35B-A3B-LiberShift-i1-GGUF

## Resumen

Qwen4-35B-A3B-LiberShift-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo akumaburn/Qwen4-35B-A3B-LiberShift, una variante "abliterated" (sin censura) de la familia Qwen4 con arquitectura Mixture of Experts. El nombre indica 35B de parametros totales y 3B activos por token, aunque los safetensors del repositorio declaran 56.376.690.560 parametros reales, una discrepancia habitual en modelos MoE con embeddings y capas compartidas. El modelo base incorpora la etiqueta "mtp" (multi-token prediction) y se distribuye bajo licencia Apache 2.0, aunque el propio autor lo marca como "research-only".

El repositorio es relevante para quienes necesitan ejecutar localmente un modelo conversacional de gran tamano con requisitos de VRAM moderados gracias a la activacion dispersa del MoE, y que ademas haya sido sometido a un proceso de abliteration para eliminar los rechazos por contenido. Las cuantizaciones i1 (imatrix) de mradermacher cubren desde IQ1_S (20,8 GB) hasta Q6_K (52,0 GB), lo que permite desplegarlo en estaciones de trabajo con una o dos GPU consumer de gama alta.

La model card original es minima: no incluye informacion sobre datos de entrenamiento, contexto nativo, idiomas soportados ni resultados de benchmarks. Todo lo que se detalla a continuacion procede de los metadatos del repositorio y de la propia model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con multi-token prediction (MTP) segun etiquetas |
| Parametros totales | 56.376.690.560 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (ademas de un fichero imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 (con etiqueta "research-only" del autor) |
| Formato de pesos | GGUF (cuantizaciones i1 generadas con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los aproximadamente 56.000 millones de parametros totales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia a cambio de mantener una capacidad de representacion propia de un modelo mucho mayor. Las etiquetas del repositorio incluyen "mtp", lo que sugiere que el modelo incorpora multi-token prediction, una tecnica que entrena al modelo para predecir varios tokens futuros simultaneamente y que suele emplearse tanto para acelerar la decodificacion como para mejorar la calidad del razonamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La variante "LiberShift" ha sido sometida a abliteration, un proceso que identifica y neutraliza la direccion del espacio de activaciones asociada a los rechazos de contenido, de modo que el modelo deja de negarse a responder a determinadas peticiones. Las cuantizaciones de este repositorio son de tipo i1 (imatrix), generadas por mradermacher con una matriz de importancia calculada sobre el modelo base para minimizar la perdida de calidad en bits bajos; el fichero imatrix se incluye en el repositorio para quien quiera generar sus propias cuantizaciones. La model card indica que se trata de un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico hermano.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational".
- Razonamiento y respuesta a instrucciones, heredados del modelo Qwen4 base.
- Capacidad de vision, segun la nota de la model card que lo describe como modelo de vision y remite a los mmproj del repositorio estatico.
- Multi-token prediction (MTP) como mecanismo interno de decodificacion.
- Modo sin censura (abliterated/uncensored): responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en).
- Endpoints compatibles (etiqueta "endpoints_compatible").

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un MoE de gran tamano sin capas de rechazo, comparando sus salidas con las del Qwen4 original en conjuntos de prompts sensibles.
- Despliegue local en estaciones de trabajo: con la cuantizacion i1-Q4_K_M (37,0 GB) puede ejecutarse en una GPU de 48 GB o en dos GPU consumer de 24 GB, ofreciendo calidad cercana al modelo completo con un coste de hardware contenido gracias a los 3B parametros activos.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original introduciria rechazos o advertencias, usando la variante i1-Q5_K_M (41,9 GB) para maximizar calidad.
- Prototipado de asistentes conversacionales en ingles: la etiqueta "conversational" y el formato GGUF permiten integrarlo en llama.cpp u Ollama para pruebas de dialogo multi-turno antes de invertir en infraestructura mayor.
- Analisis de imagenes en local: si se descargan los ficheros mmproj del repositorio estatico, el modelo puede emplearse para tareas de vision (descripcion de imagenes, extraccion de informacion) sin enviar datos a la nube.
- Experimentacion con tecnicas de cuantizacion: el repositorio incluye el fichero imatrix y 23 variantes de cuantizacion, lo que lo convierte en un banco de pruebas para medir el impacto de IQ1 a Q6_K en perplejidad y calidad de respuesta sobre un MoE grande.
- Evaluacion de decodificacion especulativa y MTP: al incorporar multi-token prediction, sirve para medir ganancias de throughput en llama.cpp con distintos tamanos de borrador y cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: i1-IQ1_S ~20,8 GB; i1-IQ2_M ~25,0 GB; i1-IQ3_M ~28,2 GB; i1-IQ4_XS ~32,0 GB; i1-Q4_K_M ~37,0 GB; i1-Q5_K_M ~41,9 GB; i1-Q6_K ~52,0 GB. Anadir margen para el contexto KV cache, que crece con la longitud de secuencia.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones altas con contexto largo; RTX 4090 (24 GB) solo para IQ1_S/IQ1_M en solitario o para cuantizaciones mayores repartidas entre dos unidades.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 o similares de 24 GB para las cuantizaciones IQ1 e IQ2; para Q4_K_M se necesitan dos GPU de 24 GB o una de 48 GB (A6000, RTX 6000 Ada).
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para GGUF; vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; al activar solo 3B parametros por token, el throughput deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift-i1-GGUF (este) | ~56,4B / 3B | no disponible | Apache 2.0 (research-only) | GGUF i1 | Variante abliterated, vision, MTP |
| akumaburn/Qwen4-35B-A3B-LiberShift | ~56,4B / 3B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen4-35B-A3B-LiberShift-GGUF | ~56,4B / 3B | no disponible | Apache 2.0 | GGUF estatico | Cuantizaciones estaticas y ficheros mmproj |
| Qwen4-35B-A3B (original, sin abliteration) | ~56,4B / 3B | no disponible | Apache 2.0 | safetensors/GGUF | Version con alineacion estandar; no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteration elimina los rechazos por contenido: el modelo puede generar material ofensivo, ilegal o peligroso sin filtro, lo que exige moderacion externa en cualquier despliegue orientado al publico.
- El autor etiqueta el modelo como "research-only"; aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones del modelo base antes de un uso comercial.
- Solo se declara soporte de ingles (en); el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No hay informacion sobre la longitud de contexto nativa, lo que impide planificar despliegues con ventanas largas sin pruebas previas.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran tamano, agravado en cuantizaciones de muy bajos bits.
- Los sesgos del modelo base (Qwen4) se heredan y la abliteration puede amplificar respuestas estereotipadas en temas sensibles.
- El repositorio ocupa 697,8 GB; descargar todas las cuantizaciones es impractical y conviene seleccionar solo la variante necesaria.
- Discrepancia entre el nombre comercial (35B) y los parametros reales en safetensors (56,4B): verificar el consumo real de VRAM antes de aprovisionar hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-i1-GGUF
- Modelo base: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Cuantizaciones estaticas (y mmproj): https://huggingface.co/mradermacher/Qwen4-35B-A3B-LiberShift-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-LiberShift-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
