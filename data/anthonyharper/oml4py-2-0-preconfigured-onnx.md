# AnthonyHarper/oml4py-2.0-preconfigured-onnx

## Resumen

`AnthonyHarper/oml4py-2.0-preconfigured-onnx` es un repositorio de artefactos ONNX, no un modelo único: reúne 18 modelos de embeddings de texto (feature-extraction) exportados como pipelines ONNX autónomos mediante OML4Py 2.0 (Oracle Machine Learning for Python) por el autor AnthonyHarper. El objetivo es facilitar la generación de vectores dentro de la base de datos Oracle 23ai con Oracle AI Vector Search, evitando la dependencia de tokenizadores o ficheros de configuración externos en tiempo de ejecución cuando la plataforma lo permite.

Los modelos incluidos son encoder transformers de la familia BERT/MPNet/DistilBERT, con dimensiones de embedding entre 128 y 768, entre ellos MiniLM-L6/L12, MPNet-Base, BGE-Base/Small/Micro, E5-Base/Small, GTE-Base/Small/Tiny, ClinicalBERT, FinBERT, Stella-Base, DistilUSE multilingüe y multi-qa-MiniLM. El repositorio ocupa 2,0 GB y se publica con licencia compuesta (`multiple-upstream-licenses`), ya que cada peso conserva la licencia de su fuente original.

Su relevancia es práctica: sirve como catálogo reproducible de modelos preconfigurados para búsqueda vectorial dentro de Oracle Database, con scripts de consolidación para importar los ficheros ONNX o ZIP en la base de datos. No es un modelo generativo ni un LLM: no produce texto, solo representaciones vectoriales para tareas de similitud, recuperación y clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders transformer (BERT, MPNet, DistilBERT) exportados a grafos ONNX; 18 modelos independientes |
| Parametros totales | No disponible de forma agregada; varía por modelo (desde BERT-Tiny hasta MPNet-Base/BGE-Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende de cada modelo upstream) |
| Tipos de cuantizacion | No disponible; los artefactos son ONNX sin cuantización declarada |
| Idiomas soportados | No disponibles de forma agregada; la mayoría son en inglés, con DistilUSE y Multilingual E5-Small multilingües |
| Licencia | `other` / `multiple-upstream-licenses` (cada modelo mantiene la licencia de su fuente) |
| Formato de pesos | ONNX (pipelines autónomos) y ZIP para importación en base de datos |

## Arquitectura y entrenamiento

Cada artefacto es un pipeline ONNX exportado con OML4Py 2.0 a partir de un modelo de sentence-transformers o similar. La arquitectura subyacente es de tipo encoder bidireccional con pooling para producir un vector de dimensión fija por texto de entrada. Las dimensiones declaradas por el autor son 128 (BERT-Tiny), 384 (MiniLM-L6/L12, BGE-Micro/Small, E5-Small, GTE-Small/Tiny, multi-qa-MiniLM-L6, Multilingual E5-Small), 512 (DistilUSE Base Multilingual) y 768 (MPNet-Base, BGE-Base, ClinicalBERT, E5-Base, FinBERT, GTE-Base, Stella-Base).

No se proporcionan datos sobre corpus de entrenamiento, número de tokens, técnicas de ajuste (RLHF, DPO) ni innovaciones de inferencia específicas de esta exportación. El valor técnico del repositorio está en el empaquetado: los grafos ONNX evitan ficheros externos de tokenizador o configuración cuando el runtime lo soporta, y un catálogo `models/models.json` mapea carpetas estables a repositorios upstream y nombres de fichero ONNX.

## Capacidades

- Generación de embeddings de texto para similitud semántica, búsqueda y recuperación.
- Extracción de características (pipeline `feature-extraction`).
- Ejecución de inferencia mediante runtime ONNX, sin necesidad de cargar el modelo original de PyTorch.
- Compatibilidad con Oracle AI Vector Search y flujos de importación en Oracle Database 23ai vía OML4Py 2.0.
- Cobertura de dominios específicos mediante modelos incluidos: ClinicalBERT (biomédico), FinBERT (financiero), multi-qa-MiniLM (pregunta-respuesta).
- Soporte multilingüe limitado a los modelos DistilUSE Base Multilingual y Multilingual E5-Small.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda vectorial dentro de Oracle Database 23ai: importar los ONNX con OML4Py 2.0 y generar embeddings en la base de datos para consultas `VECTOR_DISTANCE` sobre documentos almacenados, sin salir del motor.
- Recuperación aumentada (RAG) en entornos Oracle: usar MiniLM-L6 o BGE-Small para indexar fragmentos de documentación corporativa y recuperar contexto para un LLM externo.
- Deduplicación y agrupación de registros: calcular embeddings de descripciones de productos o tickets y agrupar por similitud coseno con MPNet-Base o E5-Base para mayor precisión.
- Clasificación de sentimiento financiero: FinBERT ofrece embeddings orientados a texto financiero, útil para enrutar noticias o informes hacia modelos de análisis posteriores.
- Procesamiento de notas clínicas: ClinicalBERT permite vectorizar textos biomédicos para búsqueda de casos similares o recuperación de literatura interna.
- Búsqueda multilingüe: DistilUSE Base Multilingual o Multilingual E5-Small permiten consultas en un idioma contra un corpus en otro con un único índice vectorial de 384 o 512 dimensiones.
- Prototipado ligero en entornos con recursos limitados: BERT-Tiny (128 dimensiones) y GTE-Tiny permiten validar pipelines de embeddings con muy poca memoria antes de escalar a modelos de 768 dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio completo ocupa 2,0 GB en disco. Cada modelo individual es un encoder pequeño o base, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o CPU); para los modelos base de 768 dimensiones, una RTX 3060 o superior es suficiente. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, todos los modelos incluidos.
- Opciones de despliegue: ONNX Runtime (Python, C++, Java), importación en Oracle Database 23ai mediante OML4Py 2.0, y ejecución en CPU para lotes pequeños.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Este repositorio | sentence-transformers (originales) | BGE / E5 en ONNX oficial |
|---|---|---|---|
| Formato | ONNX autónomo empaquetado | PyTorch + tokenizador | ONNX por modelo |
| Número de modelos | 18 en un solo repo | Repositorios separados | Repositorios separados |
| Integración Oracle 23ai | Sí, vía OML4Py 2.0 | No documentada | No documentada |
| Licencia | Múltiple upstream | Variable por modelo | MIT / Apache-2.0 según modelo |
| Dimensiones cubiertas | 128, 384, 512, 768 | Variable | 384, 768, 1024 |
| Uso generativo | No | No | No |

Frente a los repositorios upstream, la ventaja es la uniformidad de empaquetado y el catálogo centralizado; la desventaja es que no añade mejoras de rendimiento ni cuantizaciones propias.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings.
- Licencia compuesta: cada peso mantiene la licencia de su fuente original; es obligatorio revisar `models/<carpeta>/LICENSE` y el repositorio upstream antes de uso comercial o en producción.
- La mayoría de los modelos están entrenados principalmente en inglés; solo dos cubren multilingüe.
- No se declaran longitudes de contexto por modelo; hay que consultar cada upstream para conocer el límite de tokens.
- Riesgo de sesgos heredado de los datasets de entrenamiento de cada modelo upstream.
- Los artefactos se generaron como ejemplos didácticos para un artículo de practicalplsql.org; no hay validación de rendimiento ni benchmarks publicados en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnthonyHarper/oml4py-2.0-preconfigured-onnx
- Licencias: https://huggingface.co/AnthonyHarper/oml4py-2.0-preconfigured-onnx/blob/main/LICENSES.md
- Catálogo de modelos: https://huggingface.co/AnthonyHarper/oml4py-2.0-preconfigured-onnx/blob/main/models/models.json
- Artículo de referencia: https://practicalplsql.org/virtualbox23ai-quickstart-for-oml4py/
- Upstreams destacados: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2, https://huggingface.co/BAAI/bge-base-en-v1.5, https://huggingface.co/intfloat/e5-base-v2, https://huggingface.co/ProsusAI/finbert, https://huggingface.co/medicalai/ClinicalBERT
