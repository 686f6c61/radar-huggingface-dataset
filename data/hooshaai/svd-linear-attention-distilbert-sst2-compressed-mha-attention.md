# Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha-attention

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha-attention` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased` y ajustado sobre el corpus SST-2 (análisis de sentimiento binario). El autor, Hooshaai, aplica una técnica de compresión basada en descomposición en valores singulares (SVD) sobre los módulos de atención multi-cabeza, sustituyéndolos por una variante factorizada denominada `compressed_mha_attention`. El resultado es un modelo de 60,3 millones de parámetros frente a los 67,0 millones del original, con una reducción del 9,91 % en parámetros.

El modelo se distribuye con licencia MIT, en formato compatible con la librería `transformers` y con el pipeline `text-classification`. Su relevancia es metodológica más que de rendimiento: documenta de forma reproducible el impacto de comprimir capas de atención mediante SVD en una tarea concreta, incluyendo métricas de validación, perfil de eficiencia y la configuración completa del experimento. Con 1 descarga y 0 likes, se trata de un artefacto de investigación de nicho, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder) con módulos de atención comprimidos mediante SVD (`compressed_mha_attention`) |
| Parametros totales | 60.322.562 (original: 66.955.010) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de evaluación usa `seq_len` de 128 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se evaluó en fp16) |
| Idiomas soportados | no disponible (el modelo base es `distilbert-base-uncased`, de vocabulario inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors / formato `transformers` (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, un transformer encoder de 6 capas obtenido por destilación de BERT-base. Sobre esa base se ha aplicado una factorización SVD de los módulos de atención multi-cabeza: 6 capas han sido factorizadas y 0 han caído en *fallback* (es decir, todas las capas objetivo se comprimieron correctamente). El rango configurado para la descomposición es 256, con umbral de energía ASVD de 0,95 y umbral de error de 0,2. La reducción de parámetros es del 9,91 % (ratio de compresión 1,1099x) y la reducción de FLOPs reportada es del 0,0 %, lo que sugiere que la compresión afecta al almacenamiento de pesos pero no al coste computacional de la inferencia en la configuración medida.

El ajuste se realizó sobre SST-2 con 200 pasos de *finetuning* en modo `head`, LoRA con rango 16 y alpha 32, optimizador AdamW con learning rate 2e-4, batch size 16, precisión fp16 y semilla 42. No se aplicó destilación KL (`kl_distill: false`) ni *gradient checkpointing*. El estado de verificación del checkpoint es `PASS`, con fecha 2026-09-23.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre frases en inglés.
- Inferencia de embeddings de texto mediante la representación del token `[CLS]` de DistilBERT.
- Ejecución en CPU y GPU de gama baja gracias a su tamaño reducido (60,3 M de parámetros).
- Compatible con el pipeline `text-classification` de `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; el modelo base emplea un vocabulario *uncased* en inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés con una accuracy del 80,62 % en SST-2, adecuado para prototipos de moderación o agregación de opiniones donde no se requiera estado del arte.
- Filtrado previo en pipelines de datos: al ocupar apenas 0,1 GB y ejecutarse en CPU, puede usarse como primer filtro para descartar textos negativos antes de pasar a un modelo mayor.
- Investigación en compresión de modelos: sirve como punto de referencia reproducible para comparar técnicas de factorización SVD (ASVD, AASVD, ADASVD, ARMOR, etc.) sobre una arquitectura conocida.
- Docencia y experimentación: su tamaño y licencia MIT lo hacen útil para demostrar el flujo completo de compresión, validación y exportación en `transformers`.
- Clasificación por lotes de alto volumen: el throughput reportado de 149.325,4 tokens/s con 517,29 MB de VRAM pico permite procesar grandes volúmenes de texto en hardware modesto.
- Integración en servicios de inferencia ligeros: compatible con Text Embeddings Inference, puede desplegarse como endpoint de clasificación en contenedores pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 80,62 % |
| F1 | 0,7797 |
| Precision | 0,8308 |
| Recall | 0,8087 |
| Validation loss | 0,5303 |
| Throughput | 149.325,4 tokens/s |
| VRAM pico | 517,29 MB |
| Parametros originales | 66.955.010 |
| Parametros comprimidos | 60.322.562 |
| Tasa de compresion | 1,1099x (9,91 %) |
| Reduccion de FLOPs | 0,0 % |
| Capas factorizadas | 6 |
| Capas en fallback | 0 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 517,29 MB en fp16 segun la medicion del autor; en cuantizacion de 8 bits o 4 bits (no disponible en el repo) bajaría por debajo de 300 MB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (tag `text-embeddings-inference`), y potencialmente `llama.cpp` u Ollama si se convierte a GGUF (no se distribuye en ese formato).
- Latencia y throughput estimados: 149.325,4 tokens/s medidos por el autor; la latencia por peticion no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (distilbert-sst2 comprimido) | 60,3 M | no disponible (eval. a 128) | 80,62 % | MIT | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | ~91 % (referencia publica) | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 | no disponible | Apache 2.0 | Hugging Face |

La comparativa muestra que la compresion SVD reduce parametros un 9,91 % pero el accuracy de 80,62 % queda por debajo del checkpoint oficial de DistilBERT ajustado en SST-2, lo que sugiere una perdida de calidad no compensada por la ganancia en tamano.

## Limitaciones y advertencias

- El accuracy de 80,62 % es bajo para SST-2; el checkpoint oficial `distilbert-base-uncased-finetuned-sst-2-english` supera el 90 %, por lo que este modelo no es adecuado para produccion sin validacion adicional.
- La reduccion de FLOPs es del 0,0 %, por lo que la compresion no se traduce en aceleracion de inferencia en la configuracion medida.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- El autor no documenta sesgos especificos ni evaluaciones de robustez fuera de SST-2.
- Riesgo de alucinacion no aplica (es un clasificador), pero si de clasificaciones erroneas en dominios distintos al de entrenamiento.
- Licencia MIT: permite uso comercial, pero el modelo base DistilBERT tiene licencia Apache 2.0, cuyos terminos deben respetarse.
- El checkpoint tiene 1 descarga y 0 likes, sin evidencia de uso en produccion ni mantenimiento activo.
- La configuracion de evaluacion usa `seq_len` de 128, por lo que textos mas largos pueden truncarse o requerir ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-compressed-mha-attention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue (configuracion sst2)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
