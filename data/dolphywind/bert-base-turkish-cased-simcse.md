# DolphyWind/bert-base-turkish-cased-simcse

## Resumen

bert-base-turkish-cased-simcse es un modelo de embeddings de frases para turco desarrollado por DolphyWind, construido sobre el checkpoint dbmdz/bert-base-turkish-cased. Su funcion es transformar oraciones en vectores densos de 768 dimensiones mediante mean pooling, de modo que la similitud coseno entre vectores refleje la similitud semantica entre las frases originales. Resuelve el problema de la busqueda semantica y el emparejamiento de textos en turco, un idioma con relativamente pocos modelos de embeddings especializados en comparacion con el ingles.

El modelo se entrena en dos fases: primero con aprendizaje contrastivo no supervisado al estilo SimCSE++ (sin el termino de aprendizaje contrastivo por dimensiones, DCL) sobre un subconjunto de 1 millon de frases de un corpus web turco, y despues con SimCSE supervisado sobre un dataset NLI en turco. Con 110,6 millones de parametros y una licencia MIT, es un modelo ligero que puede ejecutarse en CPU y en GPUs de consumo, lo que lo hace practico para sistemas de recuperacion de informacion y clustering de documentos en produccion.

Es relevante ahora porque la evaluacion publicada por el autor lo situa como el mejor modelo en la media agregada de correlacion de Spearman (71,39) y Pearson (72,93) frente a alternativas turcas como emrecan/bert-base-turkish-cased-mean-nli-stsb-tr, ytu-ce-cosmos/modernbert-tr-embed, trmteb/turkish-embedding-model-fine-tuned y ytu-ce-cosmos/turkish-e5-large, con un rendimiento especialmente fuerte en SICK-R y STR-2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), mean pooling sobre la ultima capa oculta |
| Parametros totales | 110.617.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de dbmdz/bert-base-turkish-cased) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base con 12 capas, dimension oculta de 768 y 12 cabezas de atencion, inicializado desde dbmdz/bert-base-turkish-cased (variante cased, sensible a mayusculas). La representacion de frase se obtiene aplicando mean pooling sobre los estados ocultos de la ultima capa, sin capa de proyeccion adicional. El tokenizador es el WordPiece del modelo base, adaptado al turco.

El entrenamiento consta de dos etapas. La primera es un aprendizaje contrastivo no supervisado de estilo SimCSE++ sobre un subconjunto de 1 millon de frases del dataset DolphyWind/vngrs-web-corpus-sentences, omitiendo el termino de aprendizaje contrastivo por dimensiones (DCL) que caracteriza a SimCSE++ completo. La segunda etapa aplica SimCSE supervisado sobre emrecan/nli_tr_for_simcse usando CachedMultipleNegativesRankingLoss con la columna hard_neg como negativo duro, lo que aprovecha pares de oraciones con relacion NLI (entailment, neutral, contradiction) para refinar la geometria del espacio de embeddings. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generacion de embeddings de frases de 768 dimensiones para similitud semantica y recuperacion densa.
- Similitud coseno entre pares de oraciones mediante el metodo model.similarity de sentence-transformers.
- Extraccion de caracteristicas (feature-extraction) a nivel de token y de secuencia.
- Agrupamiento (clustering) y deduplicacion semantica de textos turcos.
- Busqueda semantica y recuperacion de pasajes en turco.
- Deteccion de duplicados y near-duplicates en corpus turcos.
- No soporta tool calling ni function calling: es un modelo de embeddings, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision ni audio.
- Capacidad multilingue limitada: solo turco.

## Casos de uso

- Busqueda semantica en turco: indexar documentos turcos como vectores de 768 dimensiones y recuperar los mas similares a una consulta mediante similitud coseno, adecuado por su rendimiento en STR-2022 (Spearman 79,82).
- Deduplicacion de corpus: comparar embeddings de articulos o registros para detectar near-duplicates antes de entrenar otros modelos o poblar una base de datos, aprovechando su buen resultado en SICK-R (Spearman 76,07).
- Clustering de noticias o resenas: agrupar textos turcos por tematica sin etiquetas, gracias a la etapa de entrenamiento contrastivo no supervisado sobre 1M de frases web.
- Sistemas de recomendacion de contenido: calcular la similitud entre el historial de lectura del usuario y articulos candidatos en turco para ordenar recomendaciones.
- Moderacion y filtrado de contenido: comparar mensajes entrantes con una lista de patrones problematicos previamente vectorizados para priorizar revision humana.
- Atencion al cliente basada en FAQ: emparejar la consulta del usuario con la pregunta mas similar de una base de conocimiento turca, con inferencia rapida en CPU por el tamano reducido del modelo (110M de parametros).
- Evaluacion de traduccion automatica: medir la similitud semantica entre la traduccion generada y una referencia en turco como metrica auxiliar de calidad.

## Benchmarks y rendimiento

Resultados publicados por el autor. Las puntuaciones son correlaciones entre la similitud coseno y la puntuacion de referencia, multiplicadas por 100. El mejor resultado por columna aparece en negrita y el segundo mejor subrayado.

Spearman (cosine):

| Modelo | STS-B | NLI-TR | CxC | SICK-R | STR-2022 | Media |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 83,92 | 49,88 | 67,25 | 76,07 | 79,82 | 71,39 |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 86,05 | 47,43 | 66,95 | 75,55 | 77,06 | 70,61 |
| ytu-ce-cosmos/modernbert-tr-embed | 80,24 | 48,72 | 67,82 | 75,21 | 75,65 | 69,53 |
| trmteb/turkish-embedding-model-fine-tuned | 81,71 | 50,76 | 65,74 | 73,93 | 71,65 | 68,76 |
| ytu-ce-cosmos/turkish-e5-large | 83,19 | 39,02 | 66,85 | 75,44 | 76,00 | 68,10 |

Pearson (cosine):

| Modelo | STS-B | NLI-TR | CxC | SICK-R | STR-2022 | Media |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 84,31 | 50,23 | 69,10 | 80,77 | 80,23 | 72,93 |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | 86,05 | 47,66 | 68,83 | 80,70 | 77,83 | 72,21 |
| ytu-ce-cosmos/modernbert-tr-embed | 79,67 | 47,98 | 68,86 | 79,98 | 76,52 | 70,60 |
| trmteb/turkish-embedding-model-fine-tuned | 81,01 | 50,20 | 67,08 | 78,69 | 71,83 | 69,76 |
| ytu-ce-cosmos/turkish-e5-large | 82,98 | 39,61 | 68,35 | 79,48 | 77,47 | 69,58 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en FP32 (110,6M de parametros x 4 bytes) mas el overhead de activaciones; en FP16 alrededor de 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona bien en T4, L4, A10, A100, H100 y RTX 3060/4090.
- Cabe en GPU de consumo y en CPU: el modelo es lo bastante pequeno para ejecutarse en CPU con latencias de decenas de milisegundos por frase y en GPUs integradas.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI, etiqueta text-embeddings-inference en el repo), ONNX Runtime, y servidores compatibles con la API de endpoints de Hugging Face.
- Latencia y throughput: no se han publicado mediciones especificas en la informacion disponible; por tamano, se espera un throughput alto en GPU (miles de frases por segundo en lote) y suficiente para produccion en CPU con batching moderado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media Spearman | Media Pearson | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DolphyWind/bert-base-turkish-cased-simcse | 110,6M | 512 | 71,39 | 72,93 | MIT | Hugging Face |
| emrecan/bert-base-turkish-cased-mean-nli-stsb-tr | no disponible | 512 (BERT base) | 70,61 | 72,21 | no disponible | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-embed | no disponible | no disponible | 69,53 | 70,60 | no disponible | Hugging Face |
| trmteb/turkish-embedding-model-fine-tuned | no disponible | no disponible | 68,76 | 69,76 | no disponible | Hugging Face |
| ytu-ce-cosmos/turkish-e5-large | no disponible | no disponible | 68,10 | 69,58 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta turco; su uso con otros idiomas producira embeddings de baja calidad.
- La ventana de contexto esta limitada a 512 tokens; textos mas largos deben truncarse o dividirse en fragmentos.
- Riesgo de sesgos heredados del corpus web turco (vngrs-web-corpus-sentences) y del modelo base dbmdz/bert-base-turkish-cased, sin documentacion de mitigacion por parte del autor.
- Como todo modelo de embeddings, puede producir similitudes erroneas en dominios alejados del entrenamiento (texto tecnico muy especializado, jerga, redes sociales).
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni documenta auditorias de sesgo o robustez.
- No es un modelo generativo: no puede responder preguntas ni generar texto, solo producir representaciones vectoriales.
- El rendimiento en NLI-TR (Spearman 49,88) es inferior al de trmteb/turkish-embedding-model-fine-tuned (50,76), por lo que para tareas centradas en inferencia de lenguaje natural conviene evaluar alternativas.
- La model card no documenta el numero total de tokens de entrenamiento ni detalles completos del preprocesado del corpus, lo que dificulta reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DolphyWind/bert-base-turkish-cased-simcse
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Dataset de entrenamiento no supervisado: https://huggingface.co/datasets/DolphyWind/vngrs-web-corpus-sentences
- Dataset de entrenamiento supervisado: https://huggingface.co/datasets/emrecan/nli_tr_for_simcse
- Dataset de evaluacion STS-B turco: https://huggingface.co/datasets/emrecan/stsb-mt-turkish
- Dataset de evaluacion NLI-TR: https://huggingface.co/datasets/emrecan/all-nli-tr
- Dataset de evaluacion CxC: https://huggingface.co/datasets/DolphyWind/cxc-sts-mt-turkish
- Dataset de evaluacion SICK-R: https://huggingface.co/datasets/DolphyWind/sickr-sts-mt-turkish
- Paper SimCSE: https://arxiv.org/abs/2104.08821
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
