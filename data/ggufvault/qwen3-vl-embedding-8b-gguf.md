# ggufvault/Qwen3-VL-Embedding-8B-GGUF

## Resumen

Qwen3-VL-Embedding-8B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales Qwen3-VL-Embedding-8B de Alibaba Qwen, publicada por el usuario ggufvault. El modelo convierte pares de imagen y texto (y tambien texto puro) en representaciones vectoriales normalizadas, lo que permite tareas de recuperacion, similitud semantica, clasificacion y clustering sobre contenido multimodal. Esta pensado para desarrolladores que quieren ejecutar busquedas y ranking multimodal en local sin depender de APIs externas.

El repositorio ofrece cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con los ficheros mmproj necesarios para el codificador visual. El modelo base tiene 8.140 millones de parametros (7.568 millones reportados en metadatos de pesos del Hub) y arquitectura Qwen3VLForConditionalGeneration. La licencia Apache 2.0 facilita el uso comercial sin restricciones relevantes.

Su relevancia actual radica en que los embeddings multimodales de 8B estaban restringidos a despliegues en GPU con frameworks tipo transformers o sentence-transformers, y esta version GGUF permite ejecutarlos con Ollama, llama.cpp, LM Studio o Jan, reduciendo los requisitos de VRAM a partir de 5-6 GB en configuraciones Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal con codificador visual y mmproj |
| Parametros totales | 8,14 mil millones (metadatos del Hub: 7.568.405.504) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-quants); variantes IQ4_NL, IQ4_XS, IQ3_M en repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para la torre de vision |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3-VL-Embedding-8B, que a su vez desciende de Qwen/Qwen3-VL-8B-Instruct. La arquitectura es Qwen3VLForConditionalGeneration, un transformer multimodal que procesa imagenes, video y texto mediante un codificador visual que se proyecta al espacio del modelo de lenguaje para generar embeddings. La cuantizacion GGUF fue realizada por ggufvault con llama.cpp, incluyendo el fichero mmproj necesario para el modulo de proyeccion multimodal.

La calibracion de las cuantizaciones estaticas utiliza el corpus "bartowski_v6", descrito como GGUFVault v6 Hybrid (Chat + Tool + Code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla combina conversacion multi-turno, llamadas a funciones, razonamiento matematico y codigo. No se dispone de detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset original ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings multimodales: imagen-texto, texto-texto y video-texto, normalizados para similitud coseno.
- Tareas de recuperacion (retrieval) imagen-texto y texto-imagen, segun los benchmarks de la model card.
- Clasificacion zero-shot de imagenes y texto, clustering semantico y pair classification.
- Reranking de resultados de busqueda usando las puntuaciones de similitud.
- Procesamiento de documentos visuales (VisDoc): OCR visual combinado con representacion semantica.
- Compatibilidad con la libreria sentence-transformers y con el pipeline image-text-to-text de transformers en su forma original.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Plantilla de chat ChatML importada del modelo base, compatible con `--jinja`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda multimodal en tiendas online: indexar imagenes de producto junto con sus descripciones y permitir consultas en lenguaje natural ("zapatos azules de cuero") que devuelvan productos visualmente similares, gracias a las altas puntuaciones en Image RET (80,0) e Image CLS (74,4).
- Recuperacion aumentada sobre documentos escaneados: extraer informacion de facturas, contratos o formularios escaneados usando las capacidades VisDoc (83,3 en VisDoc Overall) y almacenar los embeddings para busqueda posterior.
- Duplicados y deduplicacion de imagenes: clustear el catalogo de imagenes de una empresa comparando embeddings y detectar copias o variaciones, aprovechando la tarea de clustering del benchmark MTEB.
- Gestion de archivos fotograficos y video: indexar una biblioteca de fotos y clips y permitir busqueda semantica sin etiquetado manual, con buenas puntuaciones en video (66,1 en Video Overall).
- Reranking en sistemas RAG multimodales: usar el modelo como reranker de segundo nivel sobre candidatos recuperados por un bi-encoder mas ligero, mejorando la precision del top-K en entornos con mezcla de texto e imagenes.
- Deteccion de contenido y moderacion visual: clasificar imagenes y texto en categorias definidas por ejemplos (zero-shot) para filtrar contenido en plataformas.
- Despliegue en escritorio o edge: al existir cuantizaciones Q4_K_M y Q5_K_M, se puede integrar en aplicaciones de escritorio con Ollama o LM Studio sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

Los datos de la model card corresponden al modelo base Qwen3-VL-Embedding-8B sin cuantizar; no son mediciones de esta version GGUF.

Comparativa multimodal (porcentajes; mayor es mejor):

| Modelo | Tamano | Image Overall | Video Overall | VisDoc Overall | All |
|---|---|---|---|---|---|
| VLM2Vec | 2B | 59,7 | 28,6 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 64,9 | 34,6 | 69,2 | 59,2 |
| GME-7B | 7B | 56,0 | 38,4 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 72,7 | 53,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 77,9 | 59,2 | 79,5 | 74,1 |
| RzenEmbed | 8B | 75,9 | 55,7 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | no disponible | 78,0 | 67,7 | 82,2 | 76,9 |
| Qwen3-VL-Embedding-2B | 2B | 75,0 | 61,1 | 80,2 | 73,4 |
| Qwen3-VL-Embedding-8B | 8B | 80,1 | 66,1 | 83,3 | 77,9 |

Comparativa de tareas de texto (MTEB; la model card muestra datos parciales):

| Modelo | Tamano | Mean (Task) | Mean (Type) |
|---|---|---|---|
| NV-Embed-v2 | 7B | 56,29 | 49,58 |
| GritLM-7B | 7B | 60,92 | 53,74 |
| BGE-M3 | 0,6B | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5-10 GB en Q8_0, 7,5-8 GB en Q6_K, 6,5-7 GB en Q5_K_M y 5,5-6 GB en Q4_K_M, sin contar el fichero mmproj ni el estado de activaciones (estimaciones basadas en el tamano del modelo y los tamanos tipicos de cuantizacion K-quant; no publicadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicios de alta concurrencia; RTX 4090 con 24 GB para inferencia local holgada incluso en Q8_0.
- Consumer GPU: cabe en tarjetas de 8-12 GB en cuantizaciones Q4_K_M o Q5_K_M; en tarjetas de 6 GB solo con reduccion adicional no incluida en este repo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con llama.cpp. La model card indica compatibilidad con endpoints y la plantilla ChatML funciona con `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento multimodal (All) | Licencia | Disponible en GGUF |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-8B (este, cuantizado) | 8,14B | no disponible | 77,9 | Apache 2.0 | Si (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,4 | Apache 2.0 | no disponible en la informacion |
| RzenEmbed | 8B | no disponible | 72,9 | no disponible | no disponible |
| Seed-1.6-embedding-1215 | no disponible | no disponible | 76,9* | no disponible | no disponible |

*Seed-1.6-embedding-1215 supera a Qwen3-VL-Embedding-8B en el promedio All (76,9 frente a 77,9 en sentido contrario: 76,9 es menor que 77,9), aunque se desconoce su tamano y su disponibilidad publica en GGUF. Los modelos de la misma familia Qwen3-VL-Embedding-2B tienen menor tamano y muy buen rendimiento, siendo alternativas para entornos con menos VRAM.

## Limitaciones y advertencias

- El modelo produce embeddings, no texto generativo: no debe esperarse una salida conversacional del pipeline image-text-to-text, que solo describe la interfaz.
- La longitud maxima de contexto no esta publicada; documentos o imagenes muy grandes pueden truncarse sin aviso.
- Los idiomas soportados no estan listados; el rendimiento fuera de ingles y chino no esta verificado.
- La cuantizacion introduce perdida de calidad no cuantificada: no hay benchmarks del GGUF frente al modelo original.
- Riesgo de alucinacion: aunque es un modelo de embeddings, las representaciones pueden capturar y amplificar sesgos presentes en los datos de entrenamiento de Qwen3-VL.
- Las cuantizaciones estaticas K-quant son inferiores en calidad a las variantes iQuants con iMatrix, disponibles en un repositorio separado, si el requisito de memoria lo permite.
- El fichero mmproj debe descargarse por separado para las tareas de vision; sin el, solo funciona texto.
- Aviso de la model card sobre dependencias de `generation_config.json` (temperature 0.7, top_p 0.8, top_k 20): estos parametros son irrelevantes para embeddings puros pero pueden afectar si se usa el modelo base para generacion.
- Licencia Apache 2.0: permite uso comercial; revisar igualmente las condiciones de la base Qwen3-VL-Embedding-8B por si hubiera avisos adicionales no incluidos en el extracto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Linea ascendente: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variantes iQuant (GGUFVault i1): https://huggingface.co/ggufvault/Qwen3-VL-Embedding-8B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
