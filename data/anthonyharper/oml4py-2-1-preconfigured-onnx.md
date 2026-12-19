# AnthonyHarper/oml4py-2.1-preconfigured-onnx

## Resumen

`AnthonyHarper/oml4py-2.1-preconfigured-onnx` no es un modelo generativo único, sino un repositorio que agrupa 35 modelos de embeddings, reranking, clasificación y visión exportados a ONNX mediante OML4Py 2.1 (Oracle Machine Learning for Python). El objetivo es facilitar la generación de vectores dentro de la base de datos Oracle 26ai con Oracle AI Vector Search, evitando dependencias externas de tokenizador o configuración en tiempo de ejecución.

Los modelos incluidos proceden de repositorios upstream conocidos (MiniLM, MPNet, BGE, E5, GTE, CLIP, ResNet, Snowflake Arctic Embed, entre otros) y se distribuyen como pipelines ONNX autónomos. El repositorio ocupa 6,1 GB y está pensado como material de aprendizaje para desarrolladores, no como un producto listo para producción.

Su relevancia radica en que demuestra un flujo práctico para llevar modelos de embeddings de Hugging Face a Oracle Database sin salir del entorno de base de datos, algo útil en proyectos de búsqueda vectorial y RAG sobre infraestructura Oracle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de transformers de codificación (BERT/RoBERTa/MPNet), ViT/CLIP, ResNet y clasificadores; cada artefacto es un grafo ONNX independiente |
| Parametros totales | No disponible (varía por modelo; el repo completo pesa 6,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo upstream; los modelos de embeddings tipo MiniLM/BGE suelen limitarse a 512 tokens) |
| Tipos de cuantizacion | No disponible (se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponibles (algunos modelos son multilingües, como `distiluse-base-multilingual`, `multilingual-e5-*` y `paraphrase-multilingual-mpnet`) |
| Licencia | `other` / `multiple-upstream-licenses` (ver `LICENSES.md` y licencias por modelo) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: exporta a ONNX modelos preentrenados de terceros usando OML4Py 2.1. Cada artefacto es un pipeline ONNX autónomo que, según la model card, evita archivos externos de tokenizador o configuración cuando el runtime lo permite. La arquitectura subyacente depende de cada upstream: encoders tipo BERT/MiniLM/MPNet para embeddings de texto, CLIP ViT-Large para texto e imagen, ResNet-18/50 para visión y clasificadores específicos (género, NSFW).

No se proporcionan datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas propias. El catálogo `models/models.json` registra la versión de OML4Py y mapea cada carpeta a su repositorio upstream y al archivo ONNX correspondiente. Las dimensiones de embedding varían entre 1 (reranker), 384, 512, 768, 1024 y 2048 según el modelo.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud coseno (MiniLM, MPNet, BGE, E5, GTE, Snowflake Arctic Embed, mxbai).
- Reranking de resultados (`bge-reranker-base`, salida de dimensión 1).
- Embeddings multimodales texto-imagen con CLIP ViT-Large (`clip-vit-large-patch14_img` y `_txt`, 768 dimensiones).
- Clasificación de imágenes con ResNet-18 y ResNet-50.
- Clasificación específica: detección de contenido NSFW y clasificación de género (este último con procedencia upstream no verificada).
- Soporte multilingüe en los modelos `distiluse-base-multilingual-cased-v2`, `multilingual-e5-base`, `multilingual-e5-small` y `paraphrase-multilingual-mpnet-base-v2`.
- Integración con Oracle AI Vector Search mediante OML4Py 2.1 para generar embeddings dentro de la base de datos.
- No es un modelo generativo: no hay soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Búsqueda semántica dentro de Oracle Database: cargar los ONNX con OML4Py 2.1 y generar embeddings en la propia base de datos para consultas `VECTOR_DISTANCE` sin exportar datos a servicios externos.
- RAG sobre repositorios documentales corporativos: usar `bge-base-en-v1.5` o `mxbai-embed-large-v1` para indexar documentos y `bge-reranker-base` para reordenar los candidatos recuperados antes de pasarlos a un LLM.
- Búsqueda multimodal en catálogos de producto: emplear CLIP ViT-Large para indexar imágenes y consultas de texto en el mismo espacio vectorial de 768 dimensiones.
- Moderación de contenido en plataformas: desplegar `nsfw_image_detection.onnx` para clasificar imágenes subidas por usuarios antes de su publicación.
- Clasificación de imágenes en pipelines de visión: ResNet-18 y ResNet-50 como extractores de características o clasificadores base en procesos batch dentro de Oracle.
- Deduplicación y agrupación de textos: usar `all-MiniLM-L6-v2` (384 dimensiones) para clusterizar tickets, correos o incidencias por similitud semántica con bajo coste computacional.
- Búsqueda multilingüe: `multilingual-e5-base` o `paraphrase-multilingual-mpnet-base-v2` para consultas en varios idiomas sobre un mismo índice vectorial.
- Material de formación: el repositorio sirve como ejemplo reproducible del artículo de practicalplsql.org sobre generación de vectores en base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (nDCG, MRR), precisión de clasificación ni latencias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 6,1 GB en disco. Cada artefacto ONNX individual es mucho menor (los modelos MiniLM rondan decenas de MB; CLIP ViT-Large y ResNet-50 son los más pesados).
- GPU recomendadas: no se especifican. Al ser modelos de embeddings de tamaño pequeño-medio, caben en GPUs consumer (RTX 3060, RTX 4090) e incluso en CPU para cargas moderadas.
- Despliegue: el destino principal es Oracle Database 26ai con OML4Py 2.1 y Oracle AI Vector Search. Como ONNX estándar, también pueden ejecutarse con ONNX Runtime, aunque la model card no documenta otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Dimensiones de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (conjunto OML4Py ONNX) | Colección de 35 modelos ONNX | 1 a 2048 según modelo | multiple-upstream-licenses | Hugging Face, 0 descargas |
| `sentence-transformers/all-MiniLM-L6-v2` | Modelo único de embeddings | 384 | Apache-2.0 | Muy extendido |
| `BAAI/bge-base-en-v1.5` | Modelo único de embeddings | 768 | MIT | Muy extendido |
| `intfloat/multilingual-e5-base` | Modelo único multilingüe | 768 | MIT | Muy extendido |

La ventaja de este repositorio frente a los modelos individuales es la exportación ONNX autónoma y su compatibilidad documentada con Oracle AI Vector Search; la desventaja es la licencia agregada `other` y la ausencia de métricas propias.

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para chat, razonamiento, código ni agentes.
- La licencia `multiple-upstream-licenses` obliga a revisar `LICENSES.md` y la licencia de cada carpeta antes de cualquier uso comercial; algunas procedencias no están verificadas (por ejemplo, `gender-classification` indica "Unknown - verify source provenance").
- La model card declara que los artefactos se comparten únicamente con fines de aprendizaje para desarrolladores, lo que limita su uso en producción sin revisión legal.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por la comunidad.
- No se documentan longitudes de contexto, idiomas por modelo ni variantes cuantizadas.
- Riesgo de sesgos heredados de los modelos upstream (por ejemplo, clasificadores de género o NSFW con posibles sesgos demográficos).
- La lista de modelos incluidos en la model card aparece truncada en la información disponible (`snowflake-arc...`), por lo que el inventario completo de las 35 carpetas no es verificable aquí.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnthonyHarper/oml4py-2.1-preconfigured-onnx
- Licencias: https://huggingface.co/AnthonyHarper/oml4py-2.1-preconfigured-onnx/blob/main/LICENSES.md
- Catálogo de modelos: https://huggingface.co/AnthonyHarper/oml4py-2.1-preconfigured-onnx/blob/main/models/models.json
- Artículo de referencia: https://practicalplsql.org/oml4py-2-1-quickstart/
- Upstreams destacados:
  - https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
  - https://huggingface.co/BAAI/bge-base-en-v1.5
  - https://huggingface.co/intfloat/multilingual-e5-base
  - https://huggingface.co/openai/clip-vit-large-patch14
  - https://huggingface.co/microsoft/resnet-50
  - https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
  - https://huggingface.co/Snowflake/snowflake-arctic-embed-m
