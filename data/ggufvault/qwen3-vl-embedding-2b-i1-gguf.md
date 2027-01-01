# ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF

## Resumen

Qwen3-VL-Embedding-2B-i1-GGUF es una cuantización en formato GGUF del modelo multimodal de embeddings Qwen/Qwen3-VL-Embedding-2B, publicada por el usuario ggufvault el 29 de diciembre de 2026. El modelo original, desarrollado por el equipo Qwen (Alibaba), convierte pares de imagen y texto (o solo texto) en vectores densos comparables mediante similitud coseno, y este repositorio lo empaqueta en cuantizaciones IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp y calibración iMatrix para su ejecución local.

La relevancia de esta publicación es práctica: pone a disposición de desarrolladores un modelo de embeddings visual y textual de 2B parámetros ejecutable con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, sin necesidad de GPUs de datacenter. El modelo base obtiene una media global de 73,2 en el benchmark multimodal de 78 conjuntos publicado por Qwen, compitiendo con modelos de 7B y 8B en tareas de clasificación, recuperación y comparación de documentos visuales.

El repositorio ocupa 3,2 GB y el checkpoint original tiene 1.720.574.976 parámetros según los metadatos del Hub, aunque la model card indica 2.13B de forma consistente con la familia Qwen3-VL. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), transformer multimodal con torre de visión y módulo mmproj |
| Parametros totales | 2,13B segun model card (1.720.574.976 en metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con archivo mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3-VL y se deriva, segun la model card, de Qwen/Qwen3-VL-2B-Instruct. La arquitectura declarada es Qwen3VLForConditionalGeneration, con pipeline image-text-to-text y capacidad de extracción de características (feature-extraction) para generar embeddings multimodales de imagen y texto. Incluye un módulo mmproj que proyecta las características visuales al espacio del modelo de lenguaje, lo que permite codificar imágenes y texto en el mismo espacio vectorial.

La cuantización de esta versión se realizó con llama.cpp aplicando ponderación iMatrix sobre el perfil tensor-protected `vlm_mmproj_sota` con el corpus de referencia `bartowski_v6`. El corpus de calibración es un mix híbrido de chat multi-turno, llamadas a herramientas, razonamiento matemático de tipo cadena de pensamiento y código, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat es ChatML copiada del modelo base y compatible con `--jinja`. Los valores por defecto de muestreo del `generation_config.json` original son temperature=0.7, top_p=0.8, top_k=20 y repetition_penalty=1.0. No se dispone de datos sobre el volumen de tokens ni sobre si el entrenamiento del modelo base incluyó RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales: representaciones vectoriales de imágenes, texto y pares imagen-texto en un espacio común, aptas para similitud coseno.
- Similitud semántica entre textos y entre imagen y texto (etiqueta sentence-similarity).
- Extracción de características (feature-extraction) para pipelines de búsqueda y clasificación.
- Recuperación de imágenes (image retrieval) y descripción/clasificación de imágenes (image CLS, image QA) según el benchmark publicado del modelo base.
- Comprensión de documentos visuales: Visual Document Retrieval (VDR), visual reasoning y detección de dominios fuera de distribución según los conjuntos VisDoc del benchmark.
- Capacidades sobre vídeo: clasificación, QA, recuperación y recuperación multimodisten (Video CLS, Video QA, Video RET, Video MRET) según el benchmark del modelo base.
- Compatibilidad con el ecosistema llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con endpoints compatibles (tag `endpoints_compatible`).
- Etiquetas de think: la model card no menciona modo de razonamiento ni etiquetas think para esta versión de embeddings.

## Casos de uso

- Búsqueda visual dentro de archivos corporativos: indexar capturas, fotos de producto y documentos escaneados en un vector store y recuperar por consulta en lenguaje natural gracias a que el modelo codifica imagen y texto en el mismo espacio.
- Recuperación aumentada de documentos visuales (visdoc): indexar PDF con tablas y gráficos para preguntas posteriores sobre su contenido, usando las métricas VDR del benchmark que sitúan al modelo en torno a 79,2 puntos de media VisDoc.
- Clasificación automática de imágenes: calcular el embedding de la imagen y compararlo por similitud coseno con prototipos de cada clase para etiquetar contenido en sistemas de moderación o catalogación.
- Sistemas de recomendación multimodal: representar productos (imagen y descripción) en un único espacio vectorial y generar recomendaciones por proximidad, con una huella razonable para ejecución local al ser un modelo de 2B cuantizado.
- Recuperación de vídeo: obtener embeddings de fotogramas clave y segmentos para búsqueda semántica sobre archivos audiovisuales; el benchmark Video Overall del modelo base es 61,9.
- Detección de duplicados y deduplicación de catálogos: comparar embeddings de imágenes casi idénticas o de textos con estilos distintos para detectar duplicados en pipelines de ingesta.
- Reranking ligero en buscadores híbridos: usar la similitud entre el embedding de la consulta y el del documento como señal de reordenación en un pipeline BM25 + embeddings.
- Despliegue en entornos sin GPU dedicada: al ofrecerse en GGUF IQ4/IQ3 con llama.cpp, se puede ejecutar el codificador de embeddings en portátiles o mini-PC para indexación incremental offline.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las cifras del modelo base Qwen3-VL-Embedding-2B copiadas en la model card (referencia pre-cuantización). No hay mediciones del rendimiento tras la cuantización iMatrix.

Benchmark multimodal (78 conjuntos, medias por tarea):

| Modelo | Tamano | Image CLS | Image QA | Image RET | Image GD | Image Overall | Video CLS | Video QA | Video RET | Video MRET | Video Overall | VisDoc VDRv1 | VisDoc VDRv2 | VisDoc VR | VisDoc OOD | VisDoc Overall | All |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| VLM2Vec | 2B | 58,7 | 49,3 | 65,0 | 72,9 | 59,7 | 33,4 | 30,5 | 20,6 | 30,7 | 28,6 | 49,8 | 13,5 | 51,8 | 48,2 | 44,0 | 47,7 |
| VLM2Vec-V2 | 2B | 62,9 | 56,3 | 69,5 | 77,3 | 64,9 | 39,3 | 34,3 | 28,8 | 36,8 | 34,6 | 75,5 | 44,9 | 79,4 | 62,2 | 69,2 | 59,2 |
| GME-2B | 2B | 54,4 | 29,9 | 66,9 | 55,5 | 51,9 | 34,9 | 42,0 | 25,6 | 31,1 | 33,6 | 86,1 | 54,0 | 82,5 | 67,5 | 76,8 | 55,3 |
| GME-7B | 7B | 57,7 | 34,7 | 71,2 | 59,3 | 56,0 | 37,4 | 50,4 | 28,4 | 37,0 | 38,4 | 89,4 | 55,6 | 85,0 | 68,3 | 79,3 | 59,1 |
| Ops-MM-embedding-v1 | 8B | 69,7 | 69,6 | 73,1 | 87,2 | 72,7 | 59,7 | 62,2 | 45,7 | 43,2 | 53,8 | 80,1 | 59,6 | 79,3 | 67,8 | 74,4 | 68,9 |
| IFM-TTE | 8B | 76,7 | 78,5 | 74,6 | 89,3 | 77,9 | 60,5 | 67,9 | 51,7 | 54,9 | 59,2 | 85,2 | 71,5 | 92,7 | 53,3 | 79,5 | 74,1 |
| RzenEmbed | 8B | 70,6 | 71,7 | 78,5 | 92,1 | 75,9 | 58,8 | 63,5 | 51,0 | 45,5 | 55,7 | 89,7 | 60,7 | 88,7 | 69,9 | 81,3 | 72,9 |
| Seed-1.6-embedding-1215 | desconocido | 75,0 | 74,9 | 79,3 | 89,0 | 78,0 | 85,2 | 66,7 | 59,1 | 54,8 | 67,7 | 90,0 | 60,3 | 90,0 | 70,7 | 82,2 | 76,9 |
| Qwen3-VL-Embedding-2B | 2B | 70,3 | 74,3 | 74,8 | 88,5 | 75,0 | 71,9 | 64,9 | 53,9 | 53,3 | 61,9 | 84,4 | 65,3 | 86,4 | 69,4 | 79,2 | 73,2 |
| Qwen3-VL-Embedding-8B | 8B | 74,2 | 81,1 | 80,2 | 92,3 | 80,1 | 78,4 | 71,0 | 58,7 | 56,1 | 67,1 | 87,2 | 69,9 | 88,7 | 73,3 | 82,4 | 77,8 |

La model card también incluye una tabla parcial de MTEB (tareas de texto) con NV-Embed-v2 (7B, media de tarea 56,29, media de tipo 49,58) y GritLM-7B (7B, media de tarea 60,92, media de tipo 53,74); la tabla está truncada en el README publicado, por lo que no se dispone de más filas.

## Requisitos de hardware

- VRAM estimada para inferencia: los metadatos del Hub indican un tamaño de repo de 3,2 GB, que incluye las tres cuantizaciones i1 (IQ4_NL, IQ4_XS e IQ3_M) y los mmproj. Una sola de estas cuantizaciones junto con su proyector de visión debería ocupar del orden de 1 a 1,5 GB en disco y en memoria, aunque no se publican cifras exactas por archivo.
- GPU recomendadas: modelos de 2B cuantizados cabe holgadamente en GPUs consumer como RTX 3060 de 6 GB, RTX 4060, RTX 4090, y también en GPUs de datacenter como A100 y H100, aunque estas últimas están sobredimensionadas para el modelo.
- GPU consumer: cabe en prácticamente cualquier tarjeta con 4 GB o más de VRAM; el archivo mmproj de visión añade una carga adicional de decenas o centenas de megabytes que no se detalla.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base también se puede cargar con transformers y sentence-transformers. La plantilla ChatML es compatible con `--jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (All multimodal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,2 | apache-2.0 | Qwen + cuantizaciones de terceros |
| Seed-1.6-embedding-1215 | desconocido | no disponible | 76,9 | no disponible | no disponible en el material |
| IFM-TTE | 8B | no disponible | 74,1 | no disponible | no disponible en el material |
| RzenEmbed | 8B | no disponible | 72,9 | no disponible | no disponible en el material |
| Ops-MM-embedding-v1 | 8B | no disponible | 68,9 | no disponible | no disponible en el material |
| GME-7B | 7B | no disponible | 59,1 | no disponible | no disponible en el material |
| VLM2Vec-V2 | 2B | no disponible | 59,2 | no disponible | no disponible en el material |

## Limitaciones y advertencias

- Riesgo de alucinación: como modelo de embeddings, no genera texto libre, pero los vectores pueden producir recuperaciones incorrectas si el dominio es muy distinto al de calibración; el benchmark VisDoc OOD (69,4 para el 2B) indica cierta degradación fuera de distribución.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el modelo hereda los sesgos de la familia Qwen3-VL.
- Idiomas: no se especifican idiomas soportados, aunque la familia Qwen suele estar entrenada de forma multilingüe; no se puede asumir un rendimiento multilingüe equilibrado sin evaluación propia.
- Cuantización: IQ3_M e IQ4_XS introducen pérdida de precisión respecto al modelo en bf16; no se publican métricas post-cuantización, por lo que en tareas sensibles (VDR de documentos legales o médicos) conviene validar la degradación.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y la copia de la licencia; el autor de la cuantización no añade garantías propias.
- Contexto: al no figurar la longitud de contexto, hay que consultar la model card del modelo base (Qwen3-VL-Embedding-2B) antes de diseñar pipelines con secuencias largas o muchas imágenes por documento.
- Producción: el repositorio tiene 1 like y 1.539 descargas en la fecha de consulta; la cuantización es reciente (29 de diciembre de 2026), por lo que falta validación comunitaria extensa antes de adoptarla en sistemas críticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Lineaje upstream: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Version K-quant estandar: https://huggingface.co/ggufvault/Qwen3-VL-Embedding-2B-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
