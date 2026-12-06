# juliuskoschnick/SteamBERTh

## Resumen

SteamBERTh es un modelo de embeddings de frases (sentence-transformer) especializado en textos cientificos y tecnicos en ingles de los siglos XVII y XVIII. Lo desarrolla Julius Koschnick y parte de MacBERTh, un BERT preentrenado en ingles historico (1450-1950), que se afina sobre titulos de libros cientificos y tecnicos impresos en Gran Bretana entre 1600 y 1800 y sobre descripciones cortas de patentes inglesas. El objetivo es permitir comparaciones semanticas fiables en el dominio de la historia de la ciencia y la tecnologia de la epoca preindustrial y de la primera Revolucion Industrial.

El problema que resuelve es concreto: los modelos entrenados en texto moderno arrastran asociaciones anacronicas. No capturan que un "fire engine" era una maquina de vapor, que los "philosophical instruments" eran instrumentos cientificos o que el "phlogiston" pertenecia a la ciencia de su tiempo. MacBERTh mitiga esto mediante un corpus de preentrenamiento historico (alrededor del 70 por ciento anterior a 1800), pero los BERT base no estan entrenados para similitud de frases y sus espacios de embeddings son fuertemente anisotropicos. El ajuste contrastivo sobre los textos de interes aborda ambos problemas.

El modelo tiene 109.081.344 parametros (BERT base), una longitud maxima de secuencia de 512 tokens y se distribuye en formato safetensors bajo licencia MIT. Es relevante ahora porque sirve de base para medidas textuales de innovacion y de difusion de conocimiento entre campos, implementadas en el paquete Python innovfromtext, y porque demuestra que el ajuste contrastivo domain-specific supera a los indices construidos sobre BERT moderno en la prediccion de citas de patentes historicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base con mean pooling sobre tokens (sentence-transformer) |
| Parametros totales | 109.081.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer BERT base (encoder) con mean pooling sobre los tokens para producir el embedding de frase. Se inicializa desde emanjavacas/MacBERTh, un BERT preentrenado en ingles historico (1450-1950) cuyo corpus es aproximadamente un 70 por ciento anterior a 1800. Sobre esa base se aplica un afinado contrastivo no supervisado con el objetivo SimCSE (Gao, Yao y Chen 2021): cada texto se empareja consigo mismo, el dropout genera dos vistas distintas y los demas textos del lote actuan como negativos con multiple negatives ranking loss y escala 15.

Los datos de entrenamiento son 21.760 textos: todos los titulos del English Short Title Catalogue (ESTC) en fisica aplicada, astronomia, quimica, matematicas, enciclopedias y diccionarios, instrucciones tecnicas en oficios y agricultura, navegacion e instrumentos cientificos, mas las descripciones cortas de patentes inglesas de Woodcroft (1854), descartando las de menos de tres palabras. Los hiperparametros son 2 epocas, tamano de lote 32, tasa de aprendizaje 2e-5, weight decay 0.01, calentamiento lineal durante el 10 por ciento inicial de los pasos y longitud maxima de secuencia 512. La reproducibilidad esta garantizada con semillas fijas (42), kernels CUDA deterministas y versiones registradas (sentence-transformers 3.2.1, transformers 4.44.2, torch 2.2.1).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y comparacion de textos historicos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) a nivel de texto completo.
- Calculo de similitud coseno entre titulos, descripciones de patentes y otros textos cortos del dominio.
- Agrupamiento tematico de campos cientificos e industrias con clusters mas coherentes que el modelo base.
- Construccion de indices de innovacion y de difusion de conocimiento entre campos mediante el paquete innovfromtext.
- Capacidad multilingue: no disponible; solo ingles.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: espacio de embeddings mas isotropico que el BERT base, lo que mejora la separabilidad semantica en el dominio historico.

## Casos de uso

- Analisis de historia economica y de la innovacion: calcular indices de novedad y de difusion de conocimiento sobre titulos del ESTC y patentes Woodcroft para estudiar la relacion entre conocimiento proposicional y prescriptivo entre 1600 y 1800, usando innovfromtext.compute con el modelo como backend.
- Busqueda semantica en corpus historicos: indexar titulos de libros cientificos y descripciones de patentes y recuperar documentos por similitud conceptual, resolviendo casos como "fire engine" frente a "steam engine" que los modelos modernos confunden.
- Clasificacion y agrupamiento de campos tecnicos: agrupar patentes y titulos por area (navegacion, instrumentos, quimica) aprovechando la mayor coherencia de clusters del espacio afinado.
- Estudios de citas de patentes: predecir citas historicas mediante el indice de innovacion basado en los embeddings, con elasticidad intraanual de 0.18 para 1720-1799 segun el paper.
- Analisis de ediciones de libros: estimar el numero de ediciones de obras a partir del indice de innovacion, con elasticidad de 0.17 documentada.
- Enriquecimiento de bases de datos bibliograficas: generar embeddings de titulos para deduplicacion, vinculacion y analisis exploratorio en proyectos de humanidades digitales.
- Comparacion de terminologia cientifica entre periodos: medir el desplazamiento semantico de terminos como "phlogiston" o "philosophical instruments" respecto al vocabulario cientifico coetaneo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La evaluacion documentada en Koschnick (2025, apendice) es de tipo econometrico y cualitativo:

| Metrica | Resultado |
|---|---|
| Isotropia del espacio de embeddings | mucho mayor que la del modelo base |
| Coherencia de clusters de campos e industrias | mayor que la del modelo base |
| Elasticidad intraanual del indice de innovacion sobre citas de patentes (1720-1799) | 0.18 |
| Elasticidad del indice de innovacion sobre numero de ediciones de libros | 0.17 |
| Comparacion con indices basados en BERT moderno (1720-1800) | SteamBERTh supera a los indices modernos |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109 M de parametros), alrededor de 0,25 GB en fp16 y menos de 0,15 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo, pero validas para procesamiento por lotes a gran escala.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores; tambien funciona en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (el modelo es endpoints_compatible) y ONNX Runtime; no aplica llama.cpp ni Ollama en el sentido generativo, aunque puede exportarse a GGUF para embeddings.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; con lotes de 32 y secuencias de 512 tokens, un modelo BERT base suele procesar cientos de textos por segundo en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SteamBERTh | 109 M | 512 | Ingles cientifico y tecnico 1600-1800 | MIT | Hugging Face |
| MacBERTh (base) | 109 M | 512 | Ingles historico 1450-1950 | no disponible en la informacion | Hugging Face |
| BERT base moderno (p. ej. all-MiniLM o similares) | variable | variable | Ingles moderno general | variable | Hugging Face |

Segun el paper, SteamBERTh supera a los indices construidos sobre modelos BERT modernos en la prediccion de citas de patentes para 1720-1800, y su espacio de embeddings es mas isotropico y con clusters mas coherentes que el de MacBERTh base. No se dispone de comparaciones numericas adicionales con otros sentence-transformers historicos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta afinado para textos cientificos y tecnicos en ingles de aproximadamente 1600-1800, mayoritariamente titulos de libros y descripciones de patentes; no se ha evaluado en otros generos ni periodos.
- Koschnick (2025) encuentra que los modelos modernos rinden ligeramente mejor en patentes del siglo XIX, por lo que su uso fuera de la ventana 1600-1800 puede degradar la calidad.
- Solo soporta ingles; no hay capacidades multilingues.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las similitudes pueden ser poco fiables fuera del dominio entrenado.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre el ESTC y patentes britanicas, el corpus refleja la produccion editorial y tecnica britanica de la epoca.
- Licencia MIT: permite uso comercial, pero se recomienda citar Koschnick (2025) y los trabajos de MacBERTh (Manjavacas y Fonteyn 2022; Manjavacas Arevalo y Fonteyn 2021) segun pide el proyecto MacBERTh.
- Para produccion, conviene validar el modelo en el subdominio concreto antes de desplegarlo, dado que el rendimiento depende del genero y periodo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juliuskoschnick/SteamBERTh
- Paper: https://arxiv.org/abs/2512.16587
- Paquete innovfromtext: https://github.com/juliuskoschnick/innovfromtext
- Modelo base MacBERTh: https://huggingface.co/emanjavacas/MacBERTh
- Proyecto MacBERTh: https://macberth.netlify.app/
- Paper MacBERTh (2022): https://doi.org/10.46298/jdmdh.9152
- Paper MacBERTh (2021): https://aclanthology.org/2021.nlp4dh-1.4/
- Documentacion de sentence-transformers: https://www.sbert.net
