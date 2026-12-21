# AL-mozahem/NLP-07-Arabic-Semantic-Finetuned

## Resumen

NLP-07-Arabic-Semantic-Finetuned es un modelo de embeddings de frases en arabe obtenido mediante fine-tuning de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 sobre un subconjunto del dataset ziaddddd/arabic-embedding-dataset-nli. Lo publica el usuario AL-mozahem como parte de un proyecto educativo de procesamiento de lenguaje natural y no constituye un modelo fundacional entrenado desde cero, sino un ajuste especifico para similitud semantica en arabe.

El modelo se distribuye en formato safetensors y ONNX (incluida una version cuantizada a int8 de 112,6 MB, frente a 448,45 MB en float), lo que permite ejecucion tanto en Python con transformers o SentenceTransformers como en navegador mediante Transformers.js v3. Su pipeline declarado es feature-extraction y su unico idioma soportado es el arabe.

Su interes actual es limitado pero practico: ofrece una alternativa ligera y desplegable en cliente para tareas de recuperacion y agrupacion semantica en arabe, con metricas de evaluacion publicadas por el propio autor (recall@1 de 0,8397 y MRR@10 de 0,9111 sobre 237 ejemplos de test), aunque sin validacion independiente ni garantias de calidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L12, 12 capas) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float (ONNX, 448,45 MB) y q8/int8 (ONNX, 112,6 MB) |
| Idiomas soportados | arabe (ar) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer BERT de sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2, un encoder de 12 capas y aproximadamente 118 millones de parametros disenado para generar embeddings de frases. Sobre esa base se aplico un fine-tuning supervisado con pares semanticos en arabe (parafrasis, implicacion, sinonimos, consultas, resumenes y voz pasiva) procedentes del dataset ziaddddd/arabic-embedding-dataset-nli, con un subconjunto preparado en AL-mozahem/NLP-07-Arabic-Semantic-Pairs.

Los splits registrados en las metricas son 1418 ejemplos de entrenamiento, 236 de validacion y 237 de test. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas como RLHF o DPO, que no resultan habituales en este tipo de fine-tuning de embeddings. La evaluacion publicada mide ranking de pares semanticos agrupados por premisa en el conjunto de test retenido, y el propio autor advierte que no constituye una garantia universal de calidad en busqueda semantica.

## Capacidades

- Generacion de embeddings de frases en arabe para similitud semantica y recuperacion.
- Ranking de pares semanticos (parafrasis, implicacion, sinonimos, consultas, resumenes).
- Extraccion de caracteristicas mediante el pipeline feature-extraction de transformers.
- Ejecucion en navegador con Transformers.js v3 usando dtype q8 y onnx/model_quantized.onnx.
- Uso con SentenceTransformers para obtener embeddings de frases.
- Soporte multilingue: no, solo arabe.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Busqueda semantica en arabe: indexar documentos o FAQ en arabe y recuperar los mas relevantes mediante similitud coseno entre embeddings, aprovechando el modelo cuantizado a int8 para despliegues con recursos limitados.
- Deduplicacion de contenidos: agrupar noticias, comentarios o registros de soporte en arabe que expresan la misma idea con formulaciones distintas, usando el ranking de pares semanticos como criterio de agrupacion.
- Clasificacion y clustering de textos: generar embeddings de resenas o tickets en arabe y aplicar clustering (k-means, HDBSCAN) para descubrir temas recurrentes sin etiquetas.
- Sistemas de recomendacion de contenido: calcular similitud entre consultas de usuario y articulos o productos descritos en arabe para ordenar resultados.
- Deteccion de parafrasis en tareas educativas: comparar respuestas de estudiantes en arabe frente a una respuesta de referencia para detectar equivalencia semantica.
- Ejecucion en cliente web: integrar el modelo ONNX q8 en una aplicacion de navegador con Transformers.js para busqueda semantica local en arabe sin enviar datos a un servidor.
- Filtrado de pares de entrenamiento: usar el modelo para puntuar y depurar datasets de pares semanticos en arabe antes de entrenar otros modelos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall@1 | 0,839662 | test (237 ejemplos) |
| MRR@10 | 0,911146 | test (237 ejemplos) |
| Tamano ONNX float | 448,45 MB | - |
| Tamano ONNX q8 | 112,6 MB | - |

Los datos proceden del script de entrenamiento del autor sobre el subconjunto retenido descrito; no hay comparacion publicada con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,5 GB para los pesos (118 M de parametros), mas overhead de activaciones; en int8, alrededor de 0,12 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline feature-extraction), SentenceTransformers, ONNX Runtime, Transformers.js v3 en navegador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NLP-07-Arabic-Semantic-Finetuned | 117,6 M | no disponible | arabe | cc-by-4.0 | Hugging Face (safetensors, ONNX) |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 (base) | ~118 M | no disponible | multilingue | no disponible en la informacion | Hugging Face |
| Otros modelos de embeddings en arabe | no disponible | no disponible | arabe | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se han proporcionado datos de otros modelos de embeddings en arabe.

## Limitaciones y advertencias

- Uso educativo y de investigacion: el autor indica explicitamente que no esta validado para produccion.
- Las metricas publicadas miden solo el subconjunto retenido descrito y no garantizan calidad universal en busqueda semantica.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el autor advierte que las salidas pueden ser erroneas o sesgadas.
- Riesgo de alucinacion: no aplica como generador de texto, pero los embeddings pueden producir similitudes erroneas fuera del dominio del dataset.
- Cobertura limitada: solo arabe; dialectos y dominios textuales fuera del dataset no estan evaluados.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el dataset de origen impone obligaciones de credito que deben conservarse.
- No usar las predicciones de forma aislada para decisiones de alto impacto o punitivas.
- El modelo no es un modelo fundacional preentrenado nuevo, sino un fine-tuning del MiniLM multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/AL-mozahem/NLP-07-Arabic-Semantic-Finetuned
- Dataset de origen: https://huggingface.co/datasets/ziaddddd/arabic-embedding-dataset-nli
- Dataset preparado por el autor: https://huggingface.co/datasets/AL-mozahem/NLP-07-Arabic-Semantic-Pairs
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
