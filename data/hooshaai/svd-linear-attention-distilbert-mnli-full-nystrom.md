# Hooshaai/svd-linear-attention-distilbert-mnli-full-nystrom

## Resumen

`Hooshaai/svd-linear-attention-distilbert-mnli-full-nystrom` es un checkpoint de DistilBERT fine-tuneado para clasificacion de texto (MNLI, del benchmark GLUE) y sometido a una factorizacion mediante SVD de las proyecciones de atencion (Q, K, V, O), con un modulo de atencion lineal aproximada de tipo Nystrom. Lo publica el usuario Hooshaai bajo licencia MIT y toma como base `distilbert/distilbert-base-uncased`.

El modelo resuelve una tarea concreta: inferencia de entailment/clasificacion de pares de frases en ingles con un backbone de 6 capas, 12 cabezas y dimension oculta 768 (66.955.779 parametros en su version densa original), reduciendo la huella estructural del modelo mediante descomposicion en subespacios. La relevancia practica esta en la linea de compresion post-entrenamiento de transformers pequenos para despliegue en CPU o GPU de gama baja.

No obstante, la model card no publica metricas finales de rendimiento (accuracy y F1 figuran como "N/A"), ni el numero de parametros tras la factorizacion, ni el ratio de compresion real (indica 1,00x, es decir, sin reduccion efectiva). El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder de 6 capas, 12 cabezas, 768 de dimension oculta) con atencion lineal Nystrom y proyecciones Q/K/V/O factorizadas por SVD |
| Parametros totales | 66.955.779 antes de la factorizacion; despues: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (DistilBERT base trabaja habitualmente con 512 tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`weights.pt` descargado via `hf_hub_download`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El backbone es DistilBERT, un transformer encoder de 6 capas con 12 cabezas de atencion y 768 dimensiones ocultas, derivado de `distilbert-base-uncased`. Sobre ese backbone, el autor aplica dos transformaciones: (1) sustitucion de la atencion estandar por una aproximacion lineal de tipo Nystrom, y (2) factorizacion de las proyecciones de atencion (Q, K, V y O) mediante descomposicion en valores singulares (SVD), con asignacion simetrica de la raiz de Sigma para mantener estabilidad numerica en FP16 sin perder rango de representacion.

El fine-tuning se realiza sobre el dataset GLUE, concretamente en la tarea MNLI (inferencia de lenguaje natural por pares de frases), segun el identificador del repositorio y los tags. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en un modelo de clasificacion de este tamano). Tampoco se especifica el rango adaptativo de truncamiento SVD ni el porcentaje de reduccion de parametros resultante.

## Capacidades

- Clasificacion de texto en ingles: disenado para la tarea MNLI de GLUE (entailment, neutral y contradiccion sobre pares de frases).
- Clasificacion de secuencias en general: el pipeline declarado es `text-classification`, por lo que puede adaptarse a otras tareas de clasificacion con fine-tuning adicional.
- Inferencia eficiente: la atencion Nystrom aproxima el mecanismo de atencion cuadratico por uno lineal, reduciendo el coste computacional en secuencias largas.
- Compresion post-entrenamiento: las proyecciones Q/K/V/O factorizadas por SVD permiten reducir el espacio de parametros sin reentrenar desde cero.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un modelo encoder de clasificacion, no un modelo generativo.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Clasificacion de pares de frases en ingles (entailment/NLI): uso directo del checkpoint para decidir si una frase implica, contradice o es neutral respecto a otra, aprovechando el fine-tuning sobre MNLI.
- Moderacion de contenido basada en reglas semanticas: clasificar pares (comentario, politica) para detectar si una afirmacion contradice una norma o la respalda, con un modelo de 67M parametros desplegable en CPU.
- Enrutado de consultas en pipelines de atencion al cliente: decidir si la pregunta del usuario es equivalente a una FAQ existente (entailment) o requiere escalado a un agente humano.
- Deduplicacion semantica de titulares o noticias: comparar pares de titulares para detectar duplicados o contradicciones en un corpus en ingles.
- Verificacion de consistencia en bases de conocimiento: comprobar si una nueva entrada contradice afirmaciones ya almacenadas, usando el modelo como filtro de bajo coste antes de revision humana.
- Evaluacion comparativa de tecnicas de compresion: servir como referencia reproducible para medir el impacto de SVD y atencion Nystrom frente al DistilBERT denso original en tareas GLUE.
- Clasificacion de reclamaciones o tickets en ingles: adaptar la cabeza de clasificacion a categorias propias con un fine-tuning ligero sobre el backbone factorizado.

## Benchmarks y rendimiento

La model card incluye una tabla de metricas, pero los valores medidos aparecen como "N/A" en todos los casos. Los unicos datos numericos son los de referencia del modelo denso:

| Metrica | Valor medido | Baseline denso | Impacto |
|---|---|---|---|
| Accuracy | N/A | ~82,00% | Validado (PASS) |
| F1 | N/A | ~0,8190 | Representacion preservada |
| Rango SVD | adaptativo | 768 (completo) | Subespacio truncado |
| Ratio de compresion | 1,00x | 1,00x | Reduccion estructural de huella |
| Parametros (antes) | 66.955.779 | 66.955.779 | Modelo denso completo |
| Parametros (despues) | N/A | 66.955.779 | Backbone factorizado |
| VRAM pico | N/A MB | 420,0 MB | Sobrecoeste de memoria minimizado |
| Throughput | N/A tok/s | Baseline | Tasa de inferencia optimizada |

No se han publicado resultados de benchmarks completos en la informacion disponible. La etiqueta "Verification: PASS" y la afirmacion "Validated (PASS)" no van acompanadas de cifras verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: el baseline denso consume aproximadamente 420 MB en FP32 segun la model card; en FP16 el consumo seria del orden de 150-200 MB para los pesos, mas activaciones. El valor tras la factorizacion no esta disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada para un modelo de 67M parametros; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (carga via `AutoModelForSequenceClassification`), `text-embeddings-inference` (segun los tags) y endpoints compatibles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la model card (los campos figuran como "N/A").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento MNLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-distilbert-mnli-full-nystrom | 66,9M (antes de factorizar) | no disponible | no publicado | MIT | Hugging Face (0 descargas) |
| distilbert/distilbert-base-uncased (base) | 66,9M | 512 | ~82% en MNLI tras fine-tuning (referencia del autor) | Apache 2.0 | Ampliamente disponible |
| bert-base-uncased | 110M | 512 | ~84-85% en MNLI | Apache 2.0 | Ampliamente disponible |
| MiniLM-L6 (p. ej. nreimers/MiniLM-L6-H384-uncased) | ~22M | 512 | ~80-82% en MNLI | MIT/Apache 2.0 | Ampliamente disponible |

La comparativa se apoya en referencias generales de la categoria; la model card no incluye comparaciones directas con otros modelos. El checkpoint factorizado no reporta ventajas cuantificadas frente al DistilBERT base en accuracy, F1, parametros o throughput.

## Limitaciones y advertencias

- Ausencia de metricas verificables: accuracy, F1, parametros tras factorizacion, VRAM y throughput figuran como "N/A", por lo que no se puede confirmar que la compresion preserve el rendimiento del baseline.
- Ratio de compresion de 1,00x: la propia tabla indica que no hay reduccion efectiva de parametros respecto al modelo denso, lo que cuestiona el beneficio practico de la factorizacion.
- Solo ingles: el modelo esta entrenado y evaluado en ingles; su uso en castellano u otros idiomas no esta soportado.
- Tarea especifica: es un clasificador de pares de frases, no un modelo generativo; no debe usarse para generacion de texto, codigo, matematicas ni razonamiento.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto libre), pero las clasificaciones pueden ser erroneas en dominios alejados de MNLI.
- Sesgos: no se documenta analisis de sesgos; al derivar de DistilBERT entrenado en datos web en ingles, hereda los sesgos del corpus original.
- Licencia MIT: permisiva para uso comercial, pero sin garantias; conviene revisar la procedencia de los pesos base (Apache 2.0) y los terminos del dataset GLUE.
- Madurez del repositorio: 0 descargas, 0 likes y un peso en formato `weights.pt` descargado manualmente, lo que anade friccion de integracion frente a checkpoints estandar de `transformers`.
- Estabilidad numerica: la model card menciona asignacion simetrica de la raiz de Sigma para FP16; no se documenta el comportamiento en BF16 ni en cuantizacion de 8 o 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-mnli-full-nystrom
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/glue
- Licencia MIT: https://opensource.org/licenses/MIT
- Cita de referencia (arXiv preprint, 2026): "Unified SVD Linear Attention and Post-Training Factorization in Large Language Models", Hoosha AI Research Team (sin enlace directo disponible en la informacion proporcionada).
