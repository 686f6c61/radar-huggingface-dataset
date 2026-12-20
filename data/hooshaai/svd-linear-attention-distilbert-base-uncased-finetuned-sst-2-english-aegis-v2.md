# Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-aegis-v2

## Resumen

Este repositorio aloja un checkpoint comprimido y factorizado de `distilbert-base-uncased-finetuned-sst-2-english`, un modelo de clasificacion de texto (analisis de sentimiento binario) derivado de DistilBERT. La compresion se ha realizado con un modulo denominado `aegis_v2`, que aplica tecnicas de descomposicion en valores singulares (SVD) y atencion lineal para reducir el coste computacional manteniendo la precision en la tarea SST-2.

El modelo pertenece a la familia DistilBERT, un transformer encoder de ~66,9 millones de parametros con una ventana de contexto de 512 tokens (limitada por la posicion de DistilBERT-base). El checkpoint resultante conserva 61,4 millones de parametros, lo que supone una reduccion del 8,26 % en parametros y una reduccion declarada del 50 % en FLOPs, con una precision de 89,79 % en SST-2.

Es relevante ahora porque ejemplifica una linea de trabajo emergente: aplicar compresion estructurada (SVD, rangos adaptativos, atencion lineal) a modelos encoder pequenos para despliegues de bajo coste en produccion, con verificacion automatica de la degradacion de metricas. El autor publica el perfil de eficiencia y la configuracion completa del benchmark, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base, con modificaciones de atencion lineal y factorizacion SVD segun el modulo aegis_v2) |
| Parametros totales | 61.422.098 (original: 66.955.010) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; DistilBERT-base soporta 512 tokens |
| Tipos de cuantizacion | no disponible (el checkpoint se publica en fp16 segun la configuracion de benchmark) |
| Idiomas soportados | no disponible (el modelo base es en ingles, `uncased`) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; se asume safetensors/PyTorch via transformers) |

## Arquitectura y entrenamiento

El modelo base es DistilBERT-base-uncased, un transformer encoder de 6 capas, 12 cabezas de atencion y dimension oculta 768, destilado de BERT-base y afinado posteriormente en SST-2 para clasificacion binaria de sentimiento. Sobre ese checkpoint se ha aplicado el modulo `aegis_v2`, que segun la configuracion del benchmark combina SVD con rangos adaptativos (`asvd_dynamic_rank`, umbral de energia 0,95, umbral de error 0,2), seleccion de rangos por error maximo y tecnicas de atencion lineal. La configuracion registrada incluye tambien parametros de LoRA (`lora_r: 16`, `lora_alpha: 32.0`, `lora_dropout: 0.05`) y un modo de afinado `head` con 200 pasos de recuperacion.

El proceso de compresion declara 0 capas factorizadas y 0 capas de fallback, con un error medio de reconstruccion no disponible (`None`). El benchmark se ejecuto con `seq_len: 128`, `batch_size: 32`, `learning_rate: 0.0002`, optimizador AdamW, precision fp16 y semilla 42. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla de SST-2 (GLUE). No se menciona RLHF ni DPO, algo esperable en un modelo encoder de clasificacion.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) sobre frases en ingles.
- Inferencia de muy bajo coste: 70096,29 tokens/s y 446,9 MB de VRAM pico segun la model card.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- Capacidad multilingue: no disponible; el modelo base es exclusivamente en ingles (`uncased`).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de sentimiento en resenas de producto: el modelo clasifica resenas cortas en ingles con una precision de 89,79 % en SST-2, adecuado para pipelines de moderacion o analitica de opinion a gran escala.
- Filtrado de comentarios en redes sociales: con 70096 tokens/s y 446,9 MB de VRAM, puede procesar millones de textos por hora en una sola GPU consumer, lo que lo hace viable para monitorizacion en tiempo real.
- Clasificacion de tickets de soporte: permite etiquetar automaticamente quejas frente a feedback positivo en ingles, integrandose como paso previo a sistemas de enrutamiento.
- Deteccion de polaridad en encuestas abiertas: util para resumir respuestas cualitativas en metricas agregadas de satisfaccion.
- Componente de un pipeline de moderacion de contenido: como clasificador auxiliar de toxicidad o sentimiento antes de modelos generativos mayores.
- Despliegue en dispositivos con recursos limitados: al ocupar menos de 500 MB de VRAM y reducir un 50 % los FLOPs, es apto para edge computing o entornos con GPU integrada.
- Baseline de investigacion en compresion de modelos: el checkpoint y su configuracion completa permiten reproducir experimentos de SVD y atencion lineal sobre encoders pequenos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 89,79 % |
| F1 | 0,9014 |
| Precision | 0,8986 |
| Recall | 0,8976 |
| Validation loss | 0,3425 |
| Estado de verificacion | PASS |
| Parametros originales | 66.955.010 |
| Parametros comprimidos | 61.422.098 |
| Tasa de compresion | 1,0901x (8,26 %) |
| Reduccion de FLOPs | 50,0 % |
| VRAM pico | 446,9 MB |
| Throughput de inferencia | 70096,29 tokens/s |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 446,9 MB en el benchmark declarado (fp16, batch 32, seq_len 128).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 4090, A100, H100 y tambien en GPUs consumer de gama baja (GTX 1650, RTX 3050).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers, text-embeddings-inference, endpoints de Hugging Face; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a un encoder de clasificacion).
- Latencia y throughput estimados: 70096,29 tokens/s segun la model card, en el entorno de benchmark declarado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (aegis_v2) | 61,4 M | no disponible (base: 512) | 89,79 % | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| BERT-base-uncased finetuned SST-2 | ~110 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| RoBERTa-base finetuned SST-2 | ~125 M | 512 | no disponible en la informacion | MIT | Hugging Face |

No se dispone de metricas comparativas de los modelos alternativos en la informacion proporcionada; los valores de parametros y contexto corresponden a los modelos base conocidos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el modelo base DistilBERT puede heredar sesgos de los corpus de entrenamiento en ingles.
- Riesgo de alucinacion: no aplica directamente al ser un clasificador, pero puede producir etiquetas erroneas en textos ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: el modelo base es solo en ingles y con contexto maximo de 512 tokens; el benchmark se ejecuto con `seq_len: 128`, por lo que el rendimiento en secuencias mas largas no esta verificado.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; el modelo base DistilBERT tiene licencia Apache 2.0, por lo que conviene revisar compatibilidad.
- Caveats para produccion: el checkpoint tiene 0 descargas y 0 likes, creado en 2026-09-23, sin validacion externa independiente; el error medio de reconstruccion es `None` y no se detalla que capas se modificaron exactamente. La reduccion de FLOPs del 50 % no se acompana de una descripcion tecnica del metodo de atencion lineal aplicado.
- El campo `factorized_layers: 0` y `fallback_layers: 0` sugiere que la factorizacion SVD no se aplico efectivamente a ninguna capa, lo que cuestiona el alcance real de la compresion mas alla de la reduccion de parametros reportada.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-base-uncased-finetuned-sst-2-english-aegis-v2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
