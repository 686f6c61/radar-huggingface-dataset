# Hooshaai/svd-linear-attention-roberta-sst2-aegis-v2

## Resumen

`Hooshaai/svd-linear-attention-roberta-sst2-aegis-v2` es un checkpoint de clasificacion de texto derivado de `FacebookAI/roberta-base` (124,6 M de parametros) y ajustado sobre el dataset SST-2 (analisis de sentimiento binario). El autor, Hooshaai, lo presenta como una version "factorizada/comprimida" de un modelo `roberta-sst2` mediante un modulo propio denominado `aegis_v2`, orientado a reduccion de coste computacional y de memoria en inferencia.

El interes practico del modelo no es su calidad predictiva, sino su perfil de eficiencia: declara una reduccion del 50 % en FLOPs, un pico de VRAM de 579,75 MB y un throughput de 34.893 tokens/s, con una tasa de compresion de parametros del 3,19 % (de 124.647.170 a 120.668.450 parametros). La licencia es MIT y el pipeline es `text-classification`, por lo que se integra directamente en `transformers` y en Text Embeddings Inference.

Ahora bien, los resultados declarados son modestos: 63,99 % de accuracy y F1 de 0,6549 en SST-2, muy por debajo de lo esperable en un RoBERTa-base ajustado en esa tarea (habitualmente por encima del 90 %). El modelo debe tratarse como un experimento de compresion reproducible mas que como un clasificador listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con modulo de compresion SVD/linear-attention `aegis_v2` |
| Parametros totales | 120.668.450 (original: 124.647.170) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entrenamiento/evaluacion con `seq_len` = 128) |
| Tipos de cuantizacion | no disponible (precision de evaluacion: fp16) |
| Idiomas soportados | no disponible (el modelo base RoBERTa es predominantemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/roberta-base`, un encoder transformer de 12 capas y 768 dimensiones de representacion, y aplica un pipeline de compresion basado en descomposicion en valores singulares (SVD) sobre las matrices de atencion, con el modulo `aegis_v2` del autor. La configuracion registrada en la model card incluye parametros de SVD adaptativo (`asvd_dynamic_rank`, `asvd_energy_threshold` = 0,95, `asvd_error_threshold` = 0,2), LoRA (`lora_r` = 16, `lora_alpha` = 32,0, `lora_dropout` = 0,05) y una fase de recuperacion de 50 pasos. El checkpoint final declara 0 capas factorizadas y 0 capas de fallback, lo que sugiere que la factorizacion efectiva fue minima y que la mayor parte de la ganancia declarada proviene de la reduccion de FLOPs en atencion.

El ajuste se realizo sobre SST-2 con `finetune_steps` = 200 en modo `head`, optimizador AdamW con learning rate 5e-5, weight decay 0,01, batch size 64, precision fp16 y semilla 42. No se aplico destilacion KL (`kl_distill` = false) ni gradient checkpointing. La evaluacion se ejecuto con `max_steps` = 1 y un presupuesto de VRAM del 50 %. La model card no documenta el numero de tokens de entrenamiento ni la composicion del dataset mas alla de SST-2.

## Capacidades

- Clasificacion de texto binaria (sentimiento positivo/negativo) sobre resenas en ingles, heredada del ajuste en SST-2.
- Extraccion de representaciones de frase mediante el encoder RoBERTa subyacente.
- Inferencia en fp16 con bajo consumo de memoria (pico declarado de 579,75 MB).
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es un encoder de clasificacion.
- No se declaran capacidades multimodales, de vision ni de audio.
- Cobertura multilingue no disponible; el modelo base es fundamentalmente angloparlante.

## Casos de uso

- Clasificacion de sentimiento en resenas de producto a gran escala: el modelo procesa lotes con un throughput declarado de 34.893 tokens/s y 579,75 MB de VRAM, lo que permite desplegarlo en CPU o en GPU de gama baja para volcados masivos de opiniones en ingles.
- Filtrado previo en pipelines de moderacion: como etapa barata de primera pasada para separar comentarios positivos de negativos antes de enviar solo los casos dudosos a un modelo mayor.
- Enrutamiento de tickets de soporte: usar la polaridad del texto como senal auxiliar para priorizar quejas frente a felicitaciones en bandejas de entrada en ingles.
- Monitorizacion de reputacion de marca: analisis por lotes de menciones en redes sociales o prensa en ingles con coste computacional minimo.
- Baseline academico de compresion: referencia reproducible para comparar tecnicas de SVD y atencion lineal sobre RoBERTa-base en SST-2, dado que la model card documenta toda la configuracion de entrenamiento.
- Prototipado en entornos con recursos limitados: al caber en 579,75 MB de VRAM, es viable en portatiles, contenedores pequenos o funciones serverless con arranque en frio reducido.
- Etiquetado debil para construir datasets: generar etiquetas preliminares de sentimiento que luego se revisan manualmente, asumiendo la precision limitada del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy | 63,99 % |
| F1 | 0,6549 |
| Precision | 0,6399 |
| Recall | 0,6393 |
| Validation loss | 0,6798 |
| Estado de verificacion | PASS |
| Fecha de evaluacion | 2026-09-25 |

Perfil de eficiencia declarado:

| Metrica | Valor |
|---|---|
| Parametros originales | 124.647.170 |
| Parametros comprimidos | 120.668.450 |
| Tasa de compresion | 1,033x |
| Ratio de compresion | 3,19 % |
| Reduccion de FLOPs | 50,0 % |
| Capas factorizadas | 0 |
| Capas de fallback | 0 |
| Error de reconstruccion medio | no disponible (`None`) |
| Pico de VRAM | 579,75 MB |
| Throughput de inferencia | 34.893,02 tokens/s |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 579,75 MB en fp16 segun la medicion declarada por el autor; en fp32 rondaria los 0,5 GB de pesos mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4060, RTX 4090); tambien cabe en GPU de datacenter como A100 o H100, aunque estaria muy infrautilizada.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU con latencias aceptables para clasificacion por lotes.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints de Hugging Face (etiqueta `endpoints_compatible`), y exportacion a ONNX o cuantizacion dinamica para CPU.
- Latencia y throughput estimados: 34.893,02 tokens/s segun la model card; no se especifica el hardware empleado en esa medicion, por lo que la cifra debe tomarse con cautela.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/svd-linear-attention-roberta-sst2-aegis-v2 | 120,7 M | no disponible (seq_len 128 en evaluacion) | 63,99 % | MIT | Hugging Face |
| FacebookAI/roberta-base | 124,6 M | 512 tokens | no disponible (modelo base sin ajuste en SST-2) | MIT | Hugging Face |
| RoBERTa-base ajustado en SST-2 (referencia de la comunidad) | ~124,6 M | 512 tokens | habitualmente >90 % | MIT | Hugging Face |
| DistilBERT-base ajustado en SST-2 | ~66 M | 512 tokens | ~91 % en configuraciones estandar | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo comprimido sacrifica una cantidad muy elevada de accuracy (mas de 25 puntos frente a un RoBERTa-base ajustado tipico) a cambio de una reduccion de FLOPs del 50 % y una tasa de compresion de parametros de solo el 3,19 %. DistilBERT ofrece una reduccion de parametros mucho mayor (~47 %) con un rendimiento muy superior, por lo que, a efectos practicos, es una alternativa mas equilibrada.

## Limitaciones y advertencias

- Precision muy baja: 63,99 % de accuracy en una tarea binaria esta solo 14 puntos por encima del azar; no es apto para produccion sin un ajuste adicional.
- El checkpoint declara 0 capas factorizadas y 0 capas de fallback, lo que sugiere que la factorizacion SVD efectiva fue nula o minima; la reduccion de FLOPs del 50 % debe verificarse de forma independiente.
- El error de reconstruccion medio figura como `None`, por lo que no hay evidencia publicada de la fidelidad de la compresion.
- El throughput de 34.893 tokens/s no indica el hardware ni el tamano de lote empleados; no es directamente comparable con otras mediciones.
- Cobertura idiomatica no declarada; el modelo base RoBERTa esta orientado a ingles y su uso en castellano degradara el rendimiento.
- Longitud de contexto no especificada en la model card; la evaluacion se hizo con `seq_len` = 128, por lo que textos mas largos pueden comportarse de forma impredecible.
- Sesgos heredados de RoBERTa-base y de SST-2 (resenas de peliculas en ingles), con posible desviacion hacia dominios distintos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si el riesgo de etiquetas erroneas con alta confianza.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- El repositorio tiene 0,0 GB declarados y solo 4 descargas, lo que indica que los pesos pueden no estar completos o que el modelo es un experimento sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-roberta-sst2-aegis-v2
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/glue
- Documentacion de Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
