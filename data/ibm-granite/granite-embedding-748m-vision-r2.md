# ibm-granite/granite-embedding-748m-vision-r2

## Resumen

Granite-Embedding-748M-Vision-R2 es un modelo de embeddings multimodal de 748 millones de parámetros desarrollado por el Granite Embedding Team de IBM. Su función principal es la recuperación de páginas de documentos directamente desde sus imágenes: dada una consulta en texto, localiza las páginas relevantes de informes, presentaciones, formularios escaneados, estados financieros o manuales sin necesidad de construir un pipeline de OCR, análisis de maquetación o troceado (chunking). Además, sigue siendo un recuperador de texto competitivo.

El modelo se construye sobre el codificador de texto granite-embedding-311m-multilingual-r2, lo que permite formular consultas en más de 200 idiomas (con soporte reforzado en 52), aunque los datos de entrenamiento visual cubren 22 idiomas. Una sola pasada forward genera dos tipos de embedding: un vector único de 768 dimensiones para búsqueda aproximada de primera etapa y multi-vectores de 128 dimensiones por token para puntuación por interacción tardía (MaxSim, estilo ColBERT).

Es relevante ahora porque elimina la dependencia de pipelines OCR frágiles en la recuperación documental empresarial, ofrece un índice compacto (unos 147 KiB por página) y se publica bajo licencia Apache 2.0 con datos revisados por el proceso de gobernanza de IBM. La fecha de publicación indicada es el 30 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modernvbertr2_granite_naflex_qformer (tronco ModernBERT de 22 capas + torre de visión NaFlex + Q-Former) |
| Parametros totales | 748.183.920 (tronco ModernBERT: 110M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; almacenamiento int8 para multi-vectores en índice) |
| Idiomas soportados | 200+ en el codificador de texto (soporte reforzado en 52); datos visuales de entrenamiento en 22 idiomas: ar, bn, de, en, es, fr, gu, hi, it, ja, kn, ko, ml, mr, or, pa, pt, ru, sa, ta, te, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers, requiere custom_code) |

## Arquitectura y entrenamiento

El modelo combina un tronco de texto ModernBERT de 22 capas y 110M de parámetros con una torre de visión NaFlex que lee cada página cerca de su relación de aspecto nativa, y un componente Q-Former para alinear las modalidades. Una única pasada forward produce dos cabeceras de embedding: un vector denso de 768 dimensiones (truncable por Matryoshka a 512, 384, 256 o 128) y multi-vectores de 128 dimensiones por token puntuados con interacción tardía MaxSim.

Los datos de entrenamiento incluyen páginas de PDF con consultas en 22 idiomas, consultas sintéticas en alemán, inglés, español, francés, italiano y portugués, pasajes MIRACL renderizados en 16 idiomas y leyendas de imágenes en 10 idiomas. La alineación de modalidades usó páginas PDF en los mismos 22 idiomas. Todo el material pasó el proceso de autorización de datos de IBM con revisión técnica, de negocio y de gobernanza. La model card no detalla el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Recuperación visual de documentos: localiza páginas relevantes a partir de imágenes de página sin OCR ni análisis de maquetación.
- Doble representación en una sola pasada: vector único de 768 dimensiones para búsqueda ANN rápida y multi-vectores de 128 dimensiones para puntuación precisa con interacción tardía.
- Búsqueda híbrida: el vector único puede preseleccionar páginas que luego reordena la cabecera multi-vector.
- Recuperación de texto: pasajes de texto e imágenes de página pueden compartir un mismo índice.
- Multilingüismo en consultas: el codificador de texto soporta más de 200 idiomas, con soporte reforzado en 52.
- Indexación flexible sin reentrenamiento: truncado Matryoshka del vector único y agrupación (pooling) de tokens en los multi-vectores.
- Localización de términos: la model card menciona la capacidad de mostrar dónde aterriza cada palabra de la consulta en la página.
- Almacenamiento compacto: aproximadamente 600 vectores por página, unos 147 KiB por página de índice multi-vector.
- Tool calling / function calling: no disponible.
- Modo thinking, visión generativa, audio: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Recuperación en archivos de PDF escaneados: indexar las imágenes de página y consultar en lenguaje natural para localizar formularios, contratos o actas sin desplegar OCR ni segmentación previa.
- Búsqueda sobre informes financieros: las tablas y gráficos conservan su significado en la imagen de página, de modo que una consulta sobre una métrica concreta recupera la página correcta aunque el dato no aparezca como texto extraíble.
- Gestión documental de presentaciones y manuales técnicos: indexar diapositivas y páginas de manual con maquetación compleja y recuperar por relevancia semántica visual.
- Búsqueda empresarial multilingüe: un empleado puede consultar en español, árabe o hindi contra un corpus de páginas en otros idiomas, gracias al codificador de texto multilingüe.
- Reranking de precisión en dos etapas: usar el vector único de 768 dimensiones para preseleccionar candidatos y los multi-vectores con MaxSim para reordenar, reduciendo coste computacional frente a puntuar todo el corpus con interacción tardía.
- Índices mixtos de texto e imagen: mantener una única colección donde conviven pasajes de texto e imágenes de página, útil en bases de conocimiento heterogéneas.
- Cumplimiento y auditoría documental: recuperar páginas concretas de políticas o normativas escaneadas para revisión humana, con la ventaja de que el índice ocupa unos 147 KiB por página y es viable a gran escala.
- Despliegue en infraestructura con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de copyleft.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| nDCG medio en 8 benchmarks de recuperación visual de documentos | 0.721 |
| Velocidad de codificación (1x NVIDIA H200) | 35,3 imágenes de página por segundo |
| Pérdida de nDCG al truncar el vector único a 384 dimensiones | 0,004 en recuperación visual; 0,001 en recuperación de texto |
| Calidad retenida con 128 multi-vectores por página (índice un 78% menor) | 98,8% |
| Almacenamiento del índice multi-vector | ~147 KiB por página (~600 vectores de 128 dimensiones) |

No se han publicado en la información disponible resultados desglosados por benchmark individual (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo de embeddings) ni comparativas numéricas con retrievers alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 748M parámetros, en fp16 el modelo ronda los 1,5 GB de pesos, y en fp32 unos 3 GB, a lo que hay que sumar memoria para procesar imágenes de página.
- GPU recomendadas: la model card reporta 35,3 imágenes por segundo en una NVIDIA H200; no se especifican cifras para otras GPU.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible; por tamaño de pesos, cabría esperar que quepa en tarjetas con 8 GB o más en fp16, pero no hay dato oficial.
- Opciones de despliegue: sentence-transformers (librería indicada en la model card, con custom_code); el resto de frameworks (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: 35,3 imágenes de página por segundo en una H200; no hay datos de latencia por consulta ni de throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-embedding-748m-vision-r2 | 748M | no disponible | Embeddings multimodales (vector único + multi-vector) | Apache 2.0 | Hugging Face |
| granite-embedding-311m-multilingual-r2 | 311M | no disponible | Embeddings de texto | Apache 2.0 | Hugging Face |
| granite-embedding-97m-multilingual-r2 | 97M | no disponible | Embeddings de texto | Apache 2.0 | Hugging Face |

La model card indica que, para colecciones solo de texto, granite-embedding-311m-multilingual-r2 es aproximadamente igual de preciso con menos de la mitad del tamaño y un único vector por pasaje. No se dispone de comparativas numéricas con otros retrievers visuales en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas; solo representaciones vectoriales para recuperación.
- Los datos de entrenamiento visual cubren 22 idiomas, aunque las consultas puedan formularse en más de 200; la calidad de recuperación visual en idiomas fuera de esos 22 no está garantizada.
- El índice multi-vector es más costoso de almacenar y puntuar que un índice de vector único; la propia model card recomienda el modelo de texto de 311M para colecciones exclusivamente textuales.
- No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de alineación tipo RLHF/DPO.
- No hay datos publicados sobre sesgos, tasa de alucinación (concepto de limitada aplicación en un modelo de recuperación) ni robustez ante documentos de baja calidad de escaneo.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero conviene verificar las condiciones de los datos subyacentes de los corpus indexados por el usuario.
- Requiere la librería sentence-transformers con código personalizado (custom_code), lo que puede complicar integraciones en entornos con dependencias restringidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Modelo base (codificador de texto): https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Modelo de texto ligero: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Repositorio GitHub: https://github.com/ibm-granite/granite-embedding-models
- Página del proyecto IBM Granite: https://www.ibm.com/granite
- Informe técnico (arXiv): https://arxiv.org/abs/2611.35217
- Versión HTML del informe: https://arxiv.org/html/2611.35217v1
- Notebook de ejemplos en Colab: https://colab.research.google.com/github/ibm-granite/granite-embedding-models/blob/main/code/granite_embedding_748m_vision_r2_examples.ipynb
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
