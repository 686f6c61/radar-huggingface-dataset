# mradermacher/SceneLM-8B-GGUF

## Resumen

SceneLM-8B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo SceneLM-8B, un modelo multimodal de 8.190.735.360 parametros orientado a deteccion de objetos y robótica, construido sobre la arquitectura Qwen3-VL segun las etiquetas de la model card. El repositorio lo publica mradermacher, que genera cuantizaciones estaticas del modelo base scenelm/SceneLM-8B para su uso con llama.cpp y entornos compatibles con GGUF.

El modelo combina capacidades de vision y lenguaje (pipeline object-detection) con etiquetas que apuntan a robótica y scene-lm, lo que lo situa en el nicho de modelos de comprension de escenas para agentes fisicos. La relevancia de esta publicacion radica en que ofrece versiones cuantizadas desde Q2_K (3,4 GB) hasta f16 (16,5 GB), mas los suplementos multimodales mmproj en Q8_0 y f16, lo que permite ejecutar un modelo de 8B con vision en hardware de consumo.

La licencia es Apache 2.0 y el idioma declarado es unicamente ingles. No se dispone de informacion sobre datos de entrenamiento, longitud de contexto ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (segun etiquetas de la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura del modelo base. Las etiquetas del repositorio indican que deriva de Qwen3-VL, un modelo de lenguaje y vision de la familia Qwen3, y que la tarea principal declarada en el pipeline es object-detection, con etiquetas adicionales de scene-lm y robotics. El repositorio incluye archivos mmproj (multi-modal supplement) de 0,9 GB en Q8_0 y 1,3 GB en f16, lo que confirma que el modelo incorpora un proyector multimodal para procesar imagenes junto con texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni innovaciones tecnicas concretas del modelo base. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1) y, segun el autor, no habia cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Deteccion de objetos y comprension de escenas visuales, segun el pipeline object-detection y las etiquetas scene-lm y robotics.
- Procesamiento multimodal imagen-texto mediante el proyector mmproj incluido en el repositorio.
- Generacion de texto conversacional (etiqueta conversational y endpoints_compatible).
- Uso en aplicaciones de robótica y analisis de escenas, segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Deteccion de objetos en imagenes para pipelines de vision artificial: el modelo puede procesar imagenes junto con instrucciones de texto gracias al proyector mmproj, y las cuantizaciones Q4_K_M (5,1 GB) permiten desplegarlo en GPUs de consumo para tareas de etiquetado y localizacion de objetos.
- Robotica de manipulacion en entornos controlados: con las etiquetas robotics y scene-lm, el modelo puede describir escenas y localizar objetos para planificacion de agarre o navegacion, ejecutandose en el ordenador de a bordo con cuantizaciones Q4 o Q5.
- Asistencia a personas con discapacidad visual: el modelo puede generar descripciones de escenas a partir de imagenes capturadas por camara, con la ventaja de que la version Q4_K_S (4,9 GB) cabe en GPUs consumer y permite inferencia local sin conexion.
- Analisis de imagenes en entornos industriales: inspeccion visual de lineas de produccion donde se necesita identificar piezas o defectos, aprovechando el formato GGUF para despliegue en llama.cpp sobre hardware modesto.
- Prototipado rapido de agentes multimodales: la combinacion de etiqueta conversational y endpoints_compatible facilita integrar el modelo en servidores compatibles con la API de OpenAI para pruebas de concepto de agentes que interpretan imagenes.
- Educacion e investigacion en vision por computador: las multiples cuantizaciones (desde Q2_K de 3,4 GB hasta Q8_0 de 8,8 GB) permiten experimentar con distintos compromisos de calidad y memoria en laboratorios con recursos limitados.
- Clasificacion y anotacion de datasets de imagenes: el modelo puede asistir en la generacion de etiquetas de objetos para conjuntos de datos de entrenamiento, reduciendo el trabajo manual en proyectos de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB con Q2_K, 4,9-5,1 GB con Q4_K_S/Q4_K_M (recomendadas por el autor), 6,8 GB con Q6_K y 8,8 GB con Q8_0; a estos valores hay que sumar el proyector multimodal mmproj (0,9 GB en Q8_0 o 1,3 GB en f16) y el espacio para el contexto KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, las cuantizaciones Q4 caben en GPUs consumer de 8 GB o mas.
- Cabe en GPU consumer: si, con cuantizaciones Q4_K_S o Q4_K_M en GPUs de 8 GB o superiores, y con Q2_K/Q3 en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp y entornos compatibles con GGUF (Ollama, LM Studio, entre otros); el repositorio incluye archivos mmproj para el soporte multimodal. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base comparables en la informacion proporcionada. La unica referencia estructural es Qwen3-VL, del que deriva segun las etiquetas, pero no hay datos suficientes para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| SceneLM-8B-GGUF | 8.190.735.360 | no disponible | Apache 2.0 | GGUF | no disponible |
| Qwen3-VL (familia base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de deteccion de objetos de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo multimodal, puede producir descripciones o localizaciones incorrectas de objetos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base scenelm/SceneLM-8B y sus dependencias (Qwen3-VL) mantengan condiciones compatibles.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S y Q4_K_M como equilibrio rapido y de calidad, y Q8_0 como mejor calidad.
- No habia cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion, lo que puede afectar la calidad de las cuantizaciones de baja precision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- El tamano del repo (75,3 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario.
- No se dispone de informacion sobre la longitud de contexto, lo que impide garantizar el rendimiento en conversaciones o escenas con mucho contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/SceneLM-8B-GGUF
- Modelo base: https://huggingface.co/scenelm/SceneLM-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#SceneLM-8B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
