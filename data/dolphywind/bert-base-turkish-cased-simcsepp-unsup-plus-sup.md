# DolphyWind/bert-base-turkish-cased-simcsepp-unsup-plus-sup

## Resumen

bert-base-turkish-cased-simcsepp-unsup-plus-sup es un modelo de embeddings de frases para turco desarrollado por DolphyWind. Parte del checkpoint dbmdz/bert-base-turkish-cased y se entrena en dos fases: una primera fase de aprendizaje contrastivo no supervisado de estilo SimCSE++ (sin el termino de aprendizaje contrastivo por dimensiones, DCL) sobre un millon de frases del corpus web DolphyWind/vngrs-web-corpus-sentences, seguida de una fase supervisada SimCSE sobre el conjunto de pares NLI emrecan/nli_tr_for_simcse usando CachedMultipleNegativesRankingLoss con negativos duros.

El modelo resuelve el problema de la similitud semantica de frases en turco, un idioma con relativamente pocos recursos de embeddings de calidad. Proyecta cada frase a un vector de 768 dimensiones mediante mean pooling, lo que permite usarlo en busqueda semantica, deduplicacion de textos, clustering y sistemas de recuperacion aumentada por generacion (RAG) en turco.

Con 110,6 millones de parametros, es un modelo BERT base compacto, adecuado para despliegue en CPU y GPU de consumo. Su relevancia actual radica en que supera en media (Spearman 71,39 y Pearson 72,93) a alternativas turcas mas grandes como turkish-e5-large o modernbert-tr-embed en el conjunto de benchmarks que reporta el autor, manteniendo un coste de inferencia mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base), mean pooling para embeddings de frase |
| Parametros totales | 110.617.344 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (limitada por BERT base, tipicamente 512 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (formato safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 768 |
| Libreria | sentence-transformers |
| Tamano del repo | 0,9 GB |
| Descargas | 98 |
| Fecha de creacion | 2026-11-27 |

## Arquitectura y entrenamiento

El modelo se construye sobre dbmdz/bert-base-turkish-cased, un encoder transformer BERT base con vocabulario en turco con distincion de mayusculas. Sobre ese backbone se aplica mean pooling para obtener un vector de 768 dimensiones por frase. El entrenamiento sigue dos etapas. La primera es un aprendizaje contrastivo no supervisado de estilo SimCSE++ sobre un subconjunto de un millon de frases del corpus web DolphyWind/vngrs-web-corpus-sentences; el autor indica explicitamente que omite el termino de aprendizaje contrastivo por dimensiones (DCL) presente en SimCSE++ original. La segunda etapa es SimCSE supervisado sobre emrecan/nli_tr_for_simcse, empleando la funcion de perdida CachedMultipleNegativesRankingLoss y utilizando el campo hard_neg del dataset como negativo duro.

La innovacion principal es la combinacion de preentrenamiento contrastivo no supervisado a escala web con ajuste fino supervisado sobre pares NLI, una receta que en la practica mejora la calidad de los embeddings frente a entrenar solo con NLI o solo con datos no supervisados. No se documentan tecnicas de decodificacion especulativa ni atencion lineal; se trata de un BERT estandar con pooling.

## Capacidades

- Generacion de embeddings de frases en turco de 768 dimensiones para similitud semantica.
- Similitud y busqueda semantica entre frases y documentos cortos.
- Deduplicacion y clustering de textos en turco.
- Recuperacion densa para pipelines de RAG en turco.
- Extraccion de caracteristicas (feature-extraction) y uso como encoder en tareas posteriores.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso; es un modelo de embeddings, no generativo.
- Capacidades multilingues limitadas al turco; no se documentan otros idiomas.
- No dispone de vision, audio ni modo de razonamiento.

## Casos de uso

- Busqueda semantica en turco: indexar un corpus de documentos turcos con embeddings de 768 dimensiones y recuperar por similitud coseno; adecuado por su buena correlacion en los benchmarks turcos reportados.
- RAG sobre documentacion en turco: usar el modelo como retriever denso para recuperar fragmentos relevantes antes de pasarlos a un LLM generativo, aprovechando su bajo coste de inferencia.
- Deduplicacion de contenidos web: agrupar frases o parrafos casi identicos del corpus vngrs-web-corpus-sentences o de crawls propios mediante clustering sobre los embeddings.
- Moderacion y filtrado de texto: comparar mensajes entrantes con patrones conocidos para detectar duplicados o contenido similar en plataformas turcoparlantes.
- Clasificacion y agrupamiento de tickets de soporte: generar embeddings de las consultas de usuarios y agruparlas por tematica para enrutamiento automatico.
- Sistemas de recomendacion de contenido: calcular similitud entre descripciones de articulos, noticias o productos en turco para sugerir items relacionados.
- Evaluacion de parafrasis y similitud textual: uso como componente en pipelines de control de calidad de traducciones o resumenes en turco.

## Benchmarks y rendimiento

Resultados reportados por el autor (correlacion entre similitud coseno y la puntuacion de referencia, x100). Mejor puntuacion en negrita, segunda mejor subrayada por columna.

Spearman (coseno):

| Modelo | STS-B | NLI-TR | CxC | SICK-R | STR-2022 | Media |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 83,92 | 49,88 | 67,25 | 76,07 | 79,82 | 71,39 |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 86,05 | 47,43 | 66,95 | 75,55 | 77,06 | 70,61 |
| ytu-ce-cosmos/modernbert-tr-embed | 80,24 | 48,72 | 67,82 | 75,21 | 75,65 | 69,53 |
| trmteb/turkish-embedding-model-fine-tuned | 81,71 | 50,76 | 65,74 | 73,93 | 71,65 | 68,76 |
| ytu-ce-cosmos/turkish-e5-large | 83,19 | 39,02 | 66,85 | 75,44 | 76,00 | 68,10 |

Pearson (coseno):

| Modelo | STS-B | NLI-TR | CxC | SICK-R | STR-2022 | Media |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 84,31 | 50,23 | 69,10 | 80,77 | 80,23 | 72,93 |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 86,05 | 47,66 | 68,83 | 80,70 | 77,83 | 72,21 |
| ytu-ce-cosmos/modernbert-tr-embed | 79,67 | 47,98 | 68,86 | 79,98 | 76,52 | 70,60 |
| trmteb/turkish-embedding-model-fine-tuned | 81,01 | 50,20 | 67,08 | 78,69 | 71,83 | 69,76 |
| ytu-ce-cosmos/turkish-e5-large | 82,98 | 39,61 | 68,35 | 79,48 | 77,47 | 69,58 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M de parametros); con activaciones y overhead, alrededor de 1-2 GB.
- En fp16: aproximadamente 0,22 GB para pesos; en int8 alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, Hugging Face Inference Endpoints, ONNX Runtime y servidores de embeddings compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Spearman | Media Pearson | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 110,6 M | no disponible | 71,39 | 72,93 | MIT | Hugging Face |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | BERT base (no confirmado) | no disponible | 70,61 | 72,21 | no disponible | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-embed | no disponible | no disponible | 69,53 | 70,60 | no disponible | Hugging Face |
| ytu-ce-cosmos/turkish-e5-large | no disponible (large) | no disponible | 68,10 | 69,58 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Entrenado exclusivamente para turco; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser un modelo de embeddings, puede reflejar sesgos presentes en el corpus web vngrs-web-corpus-sentences y en el conjunto NLI de entrenamiento.
- No es un modelo generativo: no produce texto y no debe usarse para tareas de generacion o razonamiento.
- La longitud maxima de secuencia no se documenta en la informacion; conviene verificar el limite del tokenizer (tipicamente 512 para BERT base) antes de procesar documentos largos.
- Las puntuaciones de benchmarks son las reportadas por el autor; no se han verificado de forma independiente.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento si se requiere un analisis legal exhaustivo.
- El numero de descargas (98) y likes (1) es bajo, lo que sugiere poca validacion por parte de la comunidad.
- El modelo se creo en 2026-11-27 segun los metadatos; verificar la fecha real antes de asumir estabilidad o mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DolphyWind/bert-base-turkish-cased-simcsepp-unsup-plus-sup
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset no supervisado: https://huggingface.co/datasets/DolphyWind/vngrs-web-corpus-sentences
- Dataset supervisado: https://huggingface.co/datasets/emrecan/nli_tr_for_simcse
- Dataset de evaluacion STS-B turco: https://huggingface.co/datasets/emrecan/stsb-mt-turkish
- Dataset de evaluacion NLI-TR: https://huggingface.co/datasets/emrecan/all-nli-tr
- Dataset de evaluacion CxC: https://huggingface.co/datasets/DolphyWind/cxc-sts-mt-turkish
- Dataset de evaluacion SICK-R: https://huggingface.co/datasets/DolphyWind/sickr-sts-mt-turkish
