# alnarva/centuria-granite-embedding-107m-multilingual

## Resumen

`alnarva/centuria-granite-embedding-107m-multilingual` es un modelo de embeddings de texto multilingüe publicado por el usuario alnarva en Hugging Face, basado en la arquitectura XLM-RoBERTa y derivado de la familia Granite Embedding de IBM. Con 106.994.304 parámetros, está diseñado para tareas de similitud semántica y recuperación de información (feature-extraction / sentence-similarity), no para generación de texto.

El modelo cubre 12 idiomas (inglés, árabe, checo, alemán, español, francés, italiano, japonés, coreano, neerlandés, portugués y chino) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Su tamaño compacto (107M de parámetros, repositorio de 1,4 GB) lo hace adecuado para despliegues con recursos limitados y para pipelines de búsqueda semántica o clasificación de texto.

La relevancia de este modelo radica en su combinación de tamaño reducido, soporte multilingüe y compatibilidad con el ecosistema de transformers y text-embeddings-inference, lo que permite integrarlo en sistemas de recuperación aumentada (RAG) y motores de búsqueda vectorial sin requerir hardware de gran escala. El repositorio incluye pesos en safetensors y ONNX, así como metadatos de evaluación MTEB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parámetros totales | 106.994.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors y ONNX; cuantizaciones adicionales no especificadas) |
| Idiomas soportados | en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura XLM-RoBERTa, un transformer encoder multilingüe basado en RoBERTa con vocabulario compartido entre idiomas. Se trata de un modelo de extracción de características (feature-extraction) que produce representaciones vectoriales de texto, orientado a tareas de similitud semántica y recuperación.

No se dispone de información detallada sobre el proceso de entrenamiento en la documentación proporcionada: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como contrastive learning, RLHF o DPO. El modelo se presenta como derivado de `ibm-granite/granite-embedding-107m-multilingual`, según los metadatos del model-index, pero no se detallan las modificaciones o el proceso de adaptación realizados por el autor.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Soporte multilingüe en 12 idiomas (en, ar, cs, de, es, fr, it, ja, ko, nl, pt, zh).
- Clasificación de texto mediante representaciones vectoriales (evaluado en tareas MTEB como AmazonCounterfactualClassification, AmazonPolarityClassification y AmazonReviewsClassification).
- Recuperación de información (evaluado en AppsRetrieval con métricas ndcg, map, recall, precision y mrr).
- Compatibilidad con pipelines de sentence-similarity de transformers.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica multilingüe: el modelo genera embeddings para consultas y documentos en 12 idiomas, permitiendo recuperar resultados relevantes independientemente del idioma de la consulta y del corpus. Su tamaño de 107M parámetros facilita la indexación de grandes volúmenes documentales.
- Sistemas RAG (retrieval-augmented generation): se integra como componente de recuperación en pipelines de generación aumentada, vectorizando fragmentos de documentos y consultas para alimentar a un modelo generativo con contexto relevante.
- Clasificación de texto multilingüe: los embeddings pueden alimentar clasificadores lineales o redes neuronales ligeras para tareas como análisis de sentimiento o detección de contraargumentos, con resultados MTEB documentados en AmazonCounterfactualClassification (accuracy 72,71 en en-ext; 71,67 en en) y AmazonPolarityClassification (accuracy 66,58).
- Moderación de contenido y filtrado: la similitud semántica permite comparar mensajes de usuarios contra patrones conocidos de contenido no deseado en múltiples idiomas, con baja latencia gracias al tamaño reducido del modelo.
- Deduplicación y agrupamiento de documentos: la generación de embeddings permite detectar documentos duplicados o agrupar textos temáticamente similares en corpus multilingües, usando distancia coseno o clustering sobre los vectores.
- Recomendación de contenido: el modelo puede vectorizar ítems (artículos, productos, publicaciones) y perfiles de usuario para generar recomendaciones basadas en similitud semántica, con soporte para usuarios y catálogos en distintos idiomas.
- Recuperación de aplicaciones o código (AppsRetrieval): el modelo está evaluado en la tarea CoIR-Retrieval/apps, lo que lo hace utilizable para búsqueda semántica sobre descripciones de aplicaciones o documentación técnica.

## Benchmarks y rendimiento

Los siguientes resultados provienen del model-index declarado por el autor (no verificados, `verified: false`). Se presentan las métricas principales disponibles:

| Tarea MTEB | Configuración | Métrica principal | Valor |
|---|---|---|---|
| AmazonCounterfactualClassification | en-ext | accuracy (main_score) | 72,7136 |
| AmazonCounterfactualClassification | en | accuracy (main_score) | 71,6716 |
| AmazonPolarityClassification | default | accuracy (main_score) | 66,5804 |
| AmazonReviewsClassification | en | accuracy (main_score) | 36,412 |
| AppsRetrieval | default | ndcg_at_10 | 4,537 |
| AppsRetrieval | default | recall_at_10 | 7,198 |
| AppsRetrieval | default | mrr_at_10 | 3,722 |

Métricas adicionales de AmazonCounterfactualClassification (en-ext): f1 60,4454, f1_weighted 77,8541, ap 22,4958. Para AmazonCounterfactualClassification (en): f1 65,4221, f1_weighted 74,3533, ap 33,7567. Para AmazonPolarityClassification: f1 66,2191, ap 61,3408.

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de embeddings ni puntuaciones agregadas de MTEB.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión fp32 para los 107M de parámetros, y menos de 0,5 GB en fp16 o int8. El repositorio ocupa 1,4 GB por incluir múltiples formatos (safetensors, ONNX, PyTorch).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. Para despliegues de alto throughput se recomienda A100/H100 o GPUs con mayor ancho de banda de memoria.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (pipeline sentence-similarity), text-embeddings-inference (etiqueta `text-embeddings-inference` presente), ONNX Runtime (pesos ONNX incluidos), endpoints compatibles. No se menciona soporte explícito de llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alnarva/centuria-granite-embedding-107m-multilingual | 106.994.304 | no disponible | 12 | apache-2.0 | Hugging Face |
| ibm-granite/granite-embedding-107m-multilingual | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en model-index) |
| Alternativas de embeddings multilingües de ~100M | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa identificable en la información es con `ibm-granite/granite-embedding-107m-multilingual`, del que este modelo parece derivar según el model-index. No se dispone de datos de parámetros, contexto, rendimiento ni licencia de ese modelo base en la información proporcionada, ni de otras alternativas comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo multilingüe entrenado sobre corpus web, es previsible que herede sesgos de género, culturales y lingüísticos de los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución o con textos muy cortos.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el soporte se limita a los 12 idiomas listados y no se garantiza un rendimiento uniforme entre ellos (los benchmarks disponibles son mayoritariamente en inglés).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no impone restricciones de uso adicionales conocidas.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (`verified: false`) y provienen del propio autor; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria. No se especifican detalles de entrenamiento ni de evaluación independiente. El repositorio incluye una referencia `arxiv:0000.00000` que parece inválida o placeholder. Se recomienda validar el modelo en el dominio objetivo antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alnarva/centuria-granite-embedding-107m-multilingual
- Modelo base referenciado: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Paper referenciado en tags: https://arxiv.org/abs/2502.20204
- Referencia arxiv placeholder en tags: https://arxiv.org/abs/0000.00000 (no válida)
