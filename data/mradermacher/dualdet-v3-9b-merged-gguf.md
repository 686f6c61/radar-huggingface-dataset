# mradermacher/DualDet-v3-9B-Merged-GGUF

## Resumen

DualDet-v3-9B-Merged-GGUF es la version cuantizada en formato GGUF del modelo freakyskittle/DualDet-v3-9B-Merged, publicada por mradermacher. Se trata de un modelo de clasificacion de texto orientado a la deteccion de contenido generado por IA (ai-detection), construido sobre una base etiquetada como qwen3_5 y con arquitectura ecogpt segun los metadatos del repositorio. El modelo cuenta con 7.936.684.544 parametros (aproximadamente 7,9 mil millones) y su proposito declarado es la clasificacion de texto en ingles.

La relevancia de esta publicacion reside en que ofrece 12 variantes de cuantizacion GGUF que van desde Q2_K (3,7 GB) hasta f16 (16,0 GB), lo que permite desplegar un modelo de casi 8.000 millones de parametros en hardware de consumo. El repositorio ocupa 73,2 GB en total y ha registrado 1.689 descargas en el momento de la consulta. La licencia declarada es ecogpt-attribution-v1.0, una licencia personalizada con requisito de atribucion.

Conviene senalar que la model card disponible es muy escueta: no incluye informacion sobre datos de entrenamiento, longitud de contexto, resultados de benchmarks ni capacidades detalladas. La mayor parte de los datos tecnicos de esta ficha proviene de los metadatos del Hub y de la tabla de cuantizaciones publicada por el cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ecogpt (segun tags); base qwen3_5 (segun tags) |
| Parametros totales | 7.936.684.544 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | ecogpt-attribution-v1.0 (licencia personalizada con atribucion) |
| Formato de pesos | GGUF (repo original en safetensors) |

## Arquitectura y entrenamiento

Los metadatos del Hub etiquetan el modelo con los terminos ecogpt, dualdet y qwen3_5, lo que sugiere que el modelo base deriva de una arquitectura de la familia Qwen 3.5 y que ha sido objeto de un proceso de fusion (merged) y posiblemente de adaptacion especifica para deteccion de texto generado por IA. El nombre DualDet-v3-9B-Merged apunta a una tercera version de un sistema detector con arquitectura dual, aunque la model card no describe en que consiste esa dualidad.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal. La model card del cuantizador se limita a listar las cuantizaciones generadas y a remitir al modelo original para el detalle tecnico. Tampoco se indica si las cuantizaciones son estaticas o ponderadas por imatrix: el autor senala explicitamente que las cuantizaciones ponderadas o con imatrix no estaban disponibles en el momento de la publicacion.

## Capacidades

- Clasificacion de texto: el pipeline declarado en el Hub es text-classification, orientado a la deteccion de contenido generado por IA.
- Generacion conversacional: los tags incluyen conversational y endpoints_compatible, lo que indica que el modelo puede servirse a traves de endpoints compatibles con la API de inferencia.
- Procesamiento en ingles: el unico idioma declarado en los metadatos es en.
- Compatibilidad con transformers: el repositorio declara la libreria transformers y el formato GGUF, por lo que puede cargarse con llama.cpp, Ollama y otros runners compatibles con GGUF.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede clasificar textos enviados por usuarios para detectar si han sido generados por IA, integrandose en un pipeline de moderacion previo a la publicacion.
- Deteccion de fraude academico: clasificacion de trabajos o respuestas para identificar texto generado automaticamente, con la cautela de que la deteccion de IA tiene falsos positivos y no debe usarse como prueba unica.
- Filtrado de resenas y opiniones falsas: analisis de resenas de productos o servicios para separar contenido sintetico de opiniones humanas antes de mostrarlas en una tienda o plataforma.
- Verificacion de autoria en medios: clasificacion de articulos o comunicados recibidos por una redaccion para marcar contenido sospechoso de generacion automatica antes de su publicacion.
- Analisis de corpus para investigacion: etiquetado masivo de conjuntos de datos textuales para estudios sobre la prevalencia de texto generado por IA en dominios concretos.
- Control de calidad en generacion de datos sinteticos: verificacion de que los datos etiquetados como humanos en un dataset no contienen texto generado por IA, usando el modelo como filtro de calidad.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_S (4,9 GB) y Q3_K_S (3,9 GB), el modelo puede ejecutarse en portatiles o estaciones de trabajo sin GPU de gran memoria para tareas de clasificacion por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3,7 GB de pesos; Q3_K_S 3,9 GB; Q3_K_M 4,4 GB; Q3_K_L 4,7 GB; IQ4_XS 4,9 GB; Q4_K_S 4,9 GB; Q4_K_M 5,2 GB; Q5_K_S 5,7 GB; Q5_K_M 5,9 GB; Q6_K 6,6 GB; Q8_0 8,6 GB; f16 16,0 GB. A estas cifras hay que sumar la memoria del contexto y el overhead del runtime.
- GPU recomendadas: para las cuantizaciones Q4 y superiores, una RTX 4090 (24 GB) permite cargar el modelo completo con margen para contexto amplio; una RTX 3080 o 4070 (10-12 GB) es suficiente para Q4_K_M o Q5_K_M; GPUs de 8 GB pueden ejecutar Q3_K_S o Q2_K. Para f16 se recomienda A100 40 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q2 a Q5, y en tarjetas de 12-16 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo TGI o vLLM si el formato se convierte, aunque no hay confirmacion en la model card.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor marca Q4_K_S y Q4_K_M como "fast, recommended" y Q8_0 como "fast, best quality", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualDet-v3-9B-Merged-GGUF | 7,9 B | no disponible | Clasificacion / deteccion de IA | ecogpt-attribution-v1.0 | GGUF en HF |
| Modelos de deteccion de IA tipo RoBERTa-base (p. ej. detectores binarios) | 0,1-0,4 B | 512 tokens tipicamente | Clasificacion binaria | variable | safetensors / ONNX |
| Modelos de la familia Qwen 3.5 de ~8 B | ~8 B | no disponible | Generacion y clasificacion | variable segun variante | safetensors / GGUF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a dimensiones estructurales. Frente a los detectores clasicos basados en RoBERTa, este modelo es aproximadamente 20 veces mayor en parametros, lo que implica mayor coste de inferencia pero potencialmente mayor capacidad de captar patrones estilisticos. Frente a los modelos generativos Qwen 3.5 de tamano similar, DualDet esta especializado en clasificacion en lugar de generacion abierta.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos en la model card. Los detectores de texto generado por IA tienden a presentar sesgos contra textos no nativos, registros formales y ciertos dominios tecnicos, pero no se ha documentado para este modelo concreto.
- Riesgo de alucinacion: al ser un modelo de clasificacion, el riesgo relevante no es la alucinacion de contenido sino la clasificacion erronea (falsos positivos y falsos negativos), especialmente en textos cortos o con estilos atipicos.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles; no hay informacion sobre la longitud de contexto soportada. El uso en castellano no esta respaldado por los metadatos.
- Restricciones de licencia: la licencia ecogpt-attribution-v1.0 es personalizada y exige atribucion. No se detallan en la informacion disponible las condiciones exactas para uso comercial, por lo que debe revisarse el archivo LICENSE del repositorio antes de un despliegue en produccion.
- Caveat importante: la model card del cuantizador no documenta el modelo original; la ausencia de datos de entrenamiento, contexto y benchmarks dificulta la evaluacion rigurosa. Las cuantizaciones Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad ("lower quality" en Q3_K_M), por lo que en produccion conviene usar Q4_K_M o superior.
- El repositorio tiene 73,2 GB y 0 likes, con 1.689 descargas: es una publicacion reciente (creada el 20 de diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/DualDet-v3-9B-Merged-GGUF
- Modelo base: https://huggingface.co/freakyskittle/DualDet-v3-9B-Merged
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DualDet-v3-9B-Merged-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
