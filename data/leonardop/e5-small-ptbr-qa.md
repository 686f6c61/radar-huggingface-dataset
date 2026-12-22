# LeonardoP/e5-small-ptbr-qa

## Resumen

`LeonardoP/e5-small-ptbr-qa` es un modelo de embeddings de frases en portugués de Brasil, obtenido por destilación a partir de `intfloat/multilingual-e5-small` (117,65 millones de parámetros, 384 dimensiones, ventana de hasta 512 tokens). El autor lo entrenó para que ordene respuestas relevantes con la precisión de un reranker de mayor tamaño, manteniendo el coste computacional y el tamaño del modelo base: es un reemplazo directo en pipelines de recuperación, aunque obliga a recalcular los embeddings de los documentos.

La motivación es el hueco de modelos ligeros de recuperación específicos para portugués: el e5-small multilingüe funciona de forma aceptable, pero el autor muestra mejoras notables en preguntas formuladas con palabras propias (FAQ, atención al cliente, bases de conocimiento). El entrenamiento se hizo sobre 60.000 pares pregunta-respuesta del subconjunto portugués del dataset `clips/mqa`, con etiquetas de relevancia generadas por `bge-reranker-v2-m3`.

Es relevante porque demuestra que un ajuste fino barato (unos 75 minutos en una RTX 3060) puede mejorar sustancialmente la recuperación en un idioma concreto sin aumentar parámetros ni latencia, lo que lo hace útil para sistemas RAG en producción con presupuesto de GPU reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base de `intfloat/multilingual-e5-small` |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantización estándar de sentence-transformers/ONNX si se convierte) |
| Idiomas soportados | portugués (pt); solo entrenado y evaluado en portugués |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 0,5 GB) |
| Dimension de embedding | 384 |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction / retrieval |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 117,65 millones de parámetros heredado de `intfloat/multilingual-e5-small`, con vectores de 384 dimensiones y contexto máximo de 512 tokens. La inferencia sigue el esquema E5: se antepone `query: ` a las preguntas y `passage: ` a los documentos, se promedia la salida de tokens y se normaliza el vector. La librería `sentence-transformers` expone `encode_query` y `encode_document` para aplicar esos prefijos automáticamente.

El entrenamiento parte de 60.000 preguntas con respuesta del subconjunto portugués del dataset `clips/mqa` (páginas de FAQ y de preguntas y respuestas comunitarias). Para cada pregunta se añadieron siete respuestas adicionales recuperadas por e5-small como negativos duros, y `bge-reranker-v2-m3` puntuó las ocho candidatas. El modelo se entrenó para reproducir ese orden mediante divergencia KL y para distinguir las respuestas de un lote mediante entropía cruzada, durante dos épocas con lotes de 32 preguntas, aproximadamente 75 minutos en una RTX 3060. El autor indica que se desarrolló con Claude Code y que la licencia del modelo base es MIT y la del profesor (reranker) Apache 2.0.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación densa.
- Recuperación de respuestas en portugués para preguntas formuladas con vocabulario propio del usuario (FAQ, atención al cliente, bases de conocimiento).
- Integración con `sentence-transformers` mediante `encode_query` / `encode_document` y prefijos `query: ` / `passage: `.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles según los metadatos del Hub.
- Puntuación de pasajes largos: el autor recomienda trocear documentos en pasajes de unas 200 palabras y asignar al documento la puntuación de su mejor pasaje.
- Combinación opcional con búsqueda léxica BM25 en portugués (`brseek`) para mejorar la recuperación en dominios con términos exactos.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda en FAQ de atención al cliente: el modelo está entrenado con preguntas reales de FAQ y mejora el e5-small base en ese tipo de consultas (0,882 frente a 0,798 de nDCG@10 en WebFAQ portugués), por lo que es adecuado para enrutar preguntas de usuarios a respuestas canónicas.
- Sistemas RAG sobre documentación interna: al mantener 384 dimensiones y 117 millones de parámetros, se puede desplegar en el mismo pipeline que el e5-small y recalcular los embeddings de la base documental para ganar precisión sin cambiar la infraestructura.
- Búsqueda en bases de conocimiento médicas: en la colección de desarrollo de preguntas médicas el modelo sube de 0,492 a 0,687 de nDCG@10 frente al base, lo que lo hace útil para recuperar pasajes clínicos a partir de preguntas coloquiales.
- Recuperación en normativa y jurisprudencia: en decisiones del Tribunal de Cuentas de la Unión el modelo pasa de 0,491 a 0,624, y combinado con palabras clave alcanza 0,665; sirve para localizar resoluciones y artículos concretos.
- Asistentes de soporte de banca central y consultas tributarias: en las colecciones de desarrollo de FAQ del banco central y de preguntas fiscales el modelo mejora al base (0,660 frente a 0,587 y 0,377 frente a 0,330), aunque en fiscal conviene añadir búsqueda léxica.
- Primer nivel de un pipeline de recuperación con reranker: el modelo reduce el número de candidatos que pasa a un reranker más caro, ya que el autor señala que un reranker sobre los primeros resultados sigue siendo más preciso pero más lento.
- Búsqueda semántica en portugués dentro de aplicaciones con GPU modesta: el entrenamiento completo cupo en una RTX 3060, y la inferencia con 117 millones de parámetros y 384 dimensiones es viable en GPUs de consumo.

## Benchmarks y rendimiento

Métricas de nDCG@10 (más alto es mejor). La columna "+ keywords" añade la puntuación de `brseek`, un BM25 para portugués. Los documentos se trocearon en pasajes de unas 200 palabras y se puntuó cada documento con su mejor pasaje.

Conjunto de test final, ejecutado una vez con pesos congelados, 1.000 preguntas por colección:

| Coleccion | e5-small | Este modelo | e5-small + keywords | Este modelo + keywords |
|---|---|---|---|---|
| WebFAQ, portugues (30.000 respuestas) | 0,798 | 0,882 | 0,820 | 0,853 |
| mMARCO, portugues (51.023 pasajes) | 0,857 | 0,856 | 0,811 | 0,836 |

Colecciones de desarrollo, usadas para elegir el entrenamiento (cifras optimistas):

| Coleccion | e5-small | Este modelo | e5-small + keywords | Este modelo + keywords |
|---|---|---|---|---|
| Central Bank FAQ | 0,587 | 0,660 | 0,601 | 0,631 |
| Medical questions | 0,492 | 0,687 | 0,640 | 0,684 |
| Decisions of the Federal Court of Accounts | 0,491 | 0,624 | 0,618 | 0,665 |
| Tax questions | 0,330 | 0,377 | 0,450 | 0,444 |
| University FAQ (FaQuAD) | 0,827 | 0,818 | 0,927 | 0,925 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,5 GB en fp32 para los pesos (117,65 millones de parámetros) más el coste de activaciones y del lote; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: el autor entrenó en una RTX 3060; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4060 o superiores. En entornos de servidor, A100, H100 o L4 no son necesarias pero funcionan.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (los metadatos del Hub marcan compatibilidad con endpoints), exportación a ONNX y cuantización estándar en caso de necesitar menor huella.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo indica que el tamaño y la velocidad son los mismos que los de `multilingual-e5-small`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Rendimiento en portugues | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `LeonardoP/e5-small-ptbr-qa` | 117,65 M | 512 tokens | 384 | WebFAQ pt: 0,882 nDCG@10; mMARCO pt: 0,856 | MIT | Hugging Face, sentence-transformers |
| `intfloat/multilingual-e5-small` | 117,65 M | 512 tokens | 384 | WebFAQ pt: 0,798; mMARCO pt: 0,857 | MIT | Hugging Face, sentence-transformers |
| `BAAI/bge-reranker-v2-m3` (profesor, reranker) | no disponible | no disponible | no disponible | usado para etiquetar relevancia; el autor indica que es más preciso pero más lento | Apache 2.0 | Hugging Face |
| Modelos de embeddings más grandes | no disponible | no disponible | no disponible | el autor indica que no se comparó con modelos más grandes | no disponible | no disponible |

La comparación directa con el modelo base muestra una mejora de 0,084 puntos de nDCG@10 en WebFAQ portugués y de 0,073 en la colección médica de desarrollo, sin mejora en mMARCO portugués (0,856 frente a 0,857).

## Limitaciones y advertencias

- Solo se entrenó y evaluó en portugués; el autor advierte de que el rendimiento en otros idiomas puede haberse degradado respecto al modelo base multilingüe.
- No hay ganancia en mMARCO portugués, que procede de búsqueda web traducida del inglés; si los datos se parecen a mMARCO, no hay motivo para cambiar de modelo.
- WebFAQ favorece a este modelo porque su estilo se parece al de los datos de entrenamiento; el autor indica que se eliminaron del entrenamiento los pares que compartían ocho palabras seguidas con las colecciones de test, pero el estilo sigue siendo similar.
- Añadir palabras clave (BM25) no siempre mejora: ayudó en leyes, impuestos y términos exactos, y perjudicó en las dos colecciones del test final. Conviene probar ambas variantes con las preguntas propias.
- Al reemplazar el modelo hay que regenerar los embeddings de todos los documentos; los vectores del e5-small base no son compatibles.
- Un reranker sobre los primeros resultados sigue siendo más preciso, aunque más lento; este modelo no sustituye a un reranker en escenarios de alta exigencia.
- Riesgo de alucinación: no aplica directamente porque el modelo no genera texto; el riesgo se traslada al sistema RAG que use los pasajes recuperados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: licencia MIT, sin restricción conocida para uso comercial; el modelo base es MIT y el profesor (reranker) Apache 2.0.
- El modelo se creó con Claude Code según la model card; no se documentan otros detalles del proceso de anotación más allá del etiquetado automático con el reranker.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonardoP/e5-small-ptbr-qa
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/clips/mqa
- Reranker profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- BM25 para portugués (brseek): https://github.com/LeonardoPizzoquero/brseek
- Paper del modelo base: https://arxiv.org/abs/2402.05672
