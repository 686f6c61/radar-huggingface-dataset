# ExclusiveMoviesOfficial/xlm-roberta-base

## Resumen

XLM-RoBERTa base es un modelo de lenguaje multilingue basado en la arquitectura transformer de tipo encoder, desarrollado originalmente por Facebook AI (hoy Meta AI) y presentado en el paper "Unsupervised Cross-lingual Representation Learning at Scale" (Conneau et al., 2019). Este repositorio concreto es una copia de los pesos de `FacebookAI/xlm-roberta-base` republicada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), sin entrenamiento, ajuste ni evaluacion adicional por parte de esa organizacion; los archivos de pesos son identicos byte a byte a los del repositorio original.

El modelo resuelve el problema de obtener representaciones contextuales multilingues de alta calidad para 100 idiomas mediante preentrenamiento con enmascaramiento de lenguaje (MLM) sobre 2,5 TB de datos de CommonCrawl filtrados. Con 278,9 millones de parametros y una ventana de contexto de 512 tokens, esta pensado para ser ajustado (fine-tuning) en tareas downstream como clasificacion de secuencias, etiquetado de tokens y respuesta a preguntas, no para generacion de texto autoregresiva.

Su relevancia actual radica en que sigue siendo una linea base solida y ampliamente utilizada para tareas de comprension multilingue, con soporte nativo en las principales librerias (Transformers, ONNX, TensorFlow, JAX) y una licencia permisiva que facilita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa multilingue) |
| Parametros totales | 278.885.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 100 idiomas (multilingue: af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT (segun metadatos del repositorio original; este repositorio registra `other` y documenta la discrepancia) |
| Formato de pesos | PyTorch, TensorFlow, JAX, ONNX, safetensors |
| Tamano del repositorio | 6,3 GB |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

XLM-RoBERTa es un transformer encoder bidireccional basado en RoBERTa, preentrenado con el objetivo de modelado de lenguaje enmascarado (MLM): se enmascara aleatoriamente el 15 % de los tokens de entrada y el modelo debe predecirlos usando el contexto completo de la frase, tanto a izquierda como a derecha. A diferencia de los modelos autoregresivos tipo GPT, esta arquitectura no genera texto token a token, sino que produce representaciones contextuales de cada token y de la secuencia completa.

El preentrenamiento se realizo sobre 2,5 TB de datos de CommonCrawl filtrados que cubren 100 idiomas. El paper asociado (arXiv:1911.02116) documenta el entrenamiento a escala con tecnicas de aprendizaje de representaciones multilingues no supervisadas. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que el modelo es un encoder preentrenado sin etapa de alineacion. Tampoco se han documentado innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de representaciones contextuales multilingues para 100 idiomas.
- Modelado de lenguaje enmascarado (fill-mask) directo.
- Clasificacion de secuencias (sentimiento, toxicidad, topicos, etc.) tras fine-tuning.
- Etiquetado de tokens (NER, POS tagging) tras fine-tuning.
- Respuesta a preguntas extractiva tras fine-tuning.
- Similitud semantica y recuperacion de informacion mediante embeddings.
- No soporta generacion de texto autoregresiva.
- No dispone de tool calling ni function calling nativo.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Clasificacion de texto multilingue en produccion: ajustando una cabeza de clasificacion sobre las representaciones del encoder, se puede construir un clasificador de sentimiento o de toxicidad que funcione de forma consistente en decenas de idiomas sin entrenar un modelo por idioma.
- Extraccion de entidades nombradas (NER) multilingue: el modelo sirve como base para etiquetado de tokens en pipelines de extraccion de informacion sobre documentos en varios idiomas, aprovechando su tokenizador compartido y su representacion alineada entre lenguas.
- Busqueda semantica y recuperacion de documentos: los embeddings generados por el encoder pueden indexarse en un motor vectorial para busqueda cross-lingue, donde una consulta en espanol recupera documentos en ingles o frances con representaciones cercanas.
- Moderacion de contenido en plataformas globales: ajustando el modelo para detectar discurso de odio o spam, se obtiene un filtro que cubre los 100 idiomas del modelo con un unico checkpoint, reduciendo el coste de mantenimiento frente a soluciones por idioma.
- Respuesta a preguntas extractiva sobre documentacion tecnica: tras fine-tuning en SQuAD o datasets multilingues equivalentes, el modelo localiza la respuesta dentro de un parrafo de hasta 512 tokens, adecuado para FAQ y bases de conocimiento.
- Analisis de resenas y encuestas internacionales: clasificacion de polaridad y extraccion de aspectos en resenas de producto en multiples idiomas, usando el encoder como extractor de caracteristicas con una capa densa ligera.
- Deduplicacion y agrupamiento de textos: calculo de similitud coseno entre embeddings para agrupar noticias o tickets de soporte escritos en idiomas distintos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias y la model card reproducida remite al paper original (arXiv:1911.02116) para las metricas de los autores, sin tablas de resultados en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB solo para pesos (278,9 M de parametros x 4 bytes), mas activaciones; en la practica, entre 1,5 y 2,5 GB segun el tamano de batch y la longitud de secuencia.
- VRAM estimada en FP16/BF16: aproximadamente 0,56 GB para pesos, con un total tipico de 1 a 1,5 GB en inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, T4, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPU de consumo.
- Despliegue: compatible con PyTorch (Transformers), TensorFlow, JAX/Flax y ONNX Runtime. Para servidores de inferencia se puede usar TorchServe, Triton o FastAPI con Transformers; no es un modelo pensado para vLLM o llama.cpp, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLM-RoBERTa base (este repo) | 278,9 M | 512 | 100 | MIT (segun original) | Hugging Face |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 | 104 | Apache 2.0 | Hugging Face |
| DistilBERT multilingue | ~135 M | 512 | 104 | Apache 2.0 | Hugging Face |
| XLM-RoBERTa large | ~560 M | 512 | 100 | MIT (segun original) | Hugging Face |

Frente a mBERT, XLM-RoBERTa base es mas grande y fue entrenado con un corpus mayor (2,5 TB frente a los datos de Wikipedia de mBERT), lo que en el paper original se traduce en mejor rendimiento cross-lingue. DistilBERT multilingue es mas ligero y rapido, pero con menor capacidad. XLM-RoBERTa large duplica aproximadamente los parametros y ofrece mayor calidad a cambio de mas VRAM. No se dispone de datos de benchmarks en la informacion proporcionada para cuantificar las diferencias.

## Limitaciones y advertencias

- El modelo no genera texto: es un encoder y no debe usarse para tareas generativas.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos sin truncado o segmentacion.
- Sesgos conocidos: al entrenarse sobre CommonCrawl, puede heredar sesgos de genero, raza y religion presentes en la web; no se han documentado evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las predicciones de fill-mask y clasificacion pueden ser incorrectas con entradas fuera de dominio.
- Licencia: el repositorio original declara MIT en metadatos pero no incluye texto de licencia ni titular de copyright; este repositorio registra `other` y advierte de la discrepancia. Antes de uso comercial conviene verificar la licencia en el repositorio original.
- Este repositorio es una copia no oficial: no ha sido entrenado, ajustado ni evaluado por ExclusiveMoviesOfficial; para produccion se recomienda referenciar `FacebookAI/xlm-roberta-base`.
- El tamano del repositorio (6,3 GB) incluye multiples formatos de pesos (PyTorch, TF, JAX, ONNX, safetensors), por lo que la descarga completa es innecesariamente grande si solo se necesita un formato.
- No dispone de soporte nativo para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/xlm-roberta-base
- Repositorio original: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper: https://arxiv.org/abs/1911.02116
- Repositorio de codigo original: https://github.com/pytorch/fairseq/tree/master/examples/xlmr
