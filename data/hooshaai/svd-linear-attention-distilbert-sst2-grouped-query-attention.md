# Hooshaai/svd-linear-attention-distilbert-sst2-grouped-query-attention

## Resumen

`Hooshaai/svd-linear-attention-distilbert-sst2-grouped-query-attention` es un checkpoint de clasificación de texto derivado de `distilbert/distilbert-base-uncased`, publicado por el usuario Hooshaai dentro de un proyecto de compresión de modelos mediante SVD y atención lineal. El modelo está ajustado y evaluado sobre el conjunto SST-2 (análisis de sentimiento binario de frases en inglés) y se distribuye con licencia MIT y formato de pesos de `transformers`.

El interés del repositorio no reside en una mejora de capacidad, sino en servir como artefacto experimental de una tubería de compresión: la model card documenta un módulo de "grouped query attention" aplicado sobre DistilBERT, junto con métricas de validación (accuracy 90,60 %, F1 0,9091) y un perfil de eficiencia. Cabe señalar que el propio informe indica una tasa de compresión de 1,0x (0,0 % de reducción de FLOPs) y un aumento de parámetros respecto al original (66.955.010 a 67.544.834), por lo que en esta configuración concreta no se materializa ahorro de cómputo ni de tamaño.

Se trata, por tanto, de un modelo pequeño y especializado (clasificador de sentimiento en inglés, con 6 capas factorizadas), útil como referencia reproducible de un pipeline de factorización SVD y no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con módulo de grouped query attention y 6 capas factorizadas por SVD |
| Parametros totales | 67.544.834 (original: 66.955.010) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de evaluación usa `seq_len` de 128 |
| Tipos de cuantizacion | no disponible (la evaluación se realizó en fp16) |
| Idiomas soportados | no disponible (el modelo base es `distilbert-base-uncased`, orientado a inglés) |
| Licencia | MIT |
| Formato de pesos | pesos de `transformers` (PyTorch); compatible con text-embeddings-inference y endpoints |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, un encoder transformer de 6 capas y 66,9 M de parámetros, y le aplica una transformación de factorización SVD con el módulo denominado `grouped_query_attention`. Según la model card, se factorizaron 6 capas y ninguna capa cayó en modo fallback (0 capas de respaldo), con un rank configurado de 256 y `group_size` de 3. El resultado incrementa ligeramente el número de parámetros (de 66.955.010 a 67.544.834), lo que explica que la tasa de compresión reportada sea de 1,0x y la reducción de FLOPs del 0,0 %.

El ajuste se realizó sobre SST-2 con configuración documentada: `finetune_steps` de 200 en modo `head`, LoRA con rango 16 y alpha 32,0 sobre los módulos `q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj`, optimizador AdamW con learning rate 2e-4, weight decay 0,01, batch size 16, precisión fp16 y semilla 42. No se aplicó destilación KL (`kl_distill: false`) ni gradient checkpointing. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset más allá de SST-2.

## Capacidades

- Clasificación de texto binaria (análisis de sentimiento) sobre frases en inglés, con salida de etiqueta y puntuación de confianza.
- Extracción de representaciones de texto mediante el encoder subyacente, aprovechable para tareas de embeddings.
- Inferencia rápida en CPU y GPU de gama baja gracias al tamaño reducido del modelo.
- Compatible con el pipeline `text-classification` de `transformers` y con `text-embeddings-inference`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- Capacidad multilingüe limitada al inglés, heredada de `distilbert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en inglés con una accuracy reportada del 90,60 % en SST-2, adecuado para filtrar opiniones negativas en pipelines de moderación o análisis de mercado.
- Clasificación de comentarios en redes sociales: con una ventana de evaluación de 128 tokens, encaja en publicaciones y respuestas breves, y su bajo coste permite procesar lotes grandes por segundo.
- Enrutamiento de tickets de soporte: la puntuación de sentimiento puede usarse como señal auxiliar para priorizar incidencias negativas antes de asignarlas a un agente humano.
- Monitorización de encuestas abiertas: clasificación por lotes de respuestas de texto libre para agregar métricas de satisfacción sin intervención manual.
- Componente de un pipeline de destilación o compresión: el checkpoint sirve como referencia reproducible para comparar métodos de factorización SVD frente al DistilBERT original en la misma tarea.
- Evaluación comparativa de eficiencia: al documentar parámetros, VRAM pico (443,1 MB) y throughput (177.748,36 tokens/s), es útil como línea base en estudios de compresión de modelos.
- Prototipado en entornos sin GPU: el tamaño reducido permite ejecutar inferencia en CPU para demos y pruebas de integración.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (SST-2) | 90,60 % |
| F1 | 0,9091 |
| Precision | 0,9065 |
| Recall | 0,9056 |
| Validation loss | 0,2821 |
| Estado de verificación | PASS |
| VRAM pico | 443,1 MB |
| Throughput de inferencia | 177.748,36 tokens/s |
| Reducción de FLOPs | 0,0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 443,1 MB en el pico medido durante la evaluación en fp16, según la model card.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas.
- Cabe en CPU: sí, con throughput reducido pero funcional para lotes pequeños.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), `text-embeddings-inference` y endpoints compatibles; no se documenta soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput: 177.748,36 tokens/s medidos en la configuración de evaluación documentada; la latencia por petición no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT + SVD GQA) | 67,5 M | no disponible (eval. a 128) | 90,60 % | MIT | Hugging Face |
| distilbert-base-uncased (base) | 66,9 M | 512 | no disponible en la ficha | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | no disponible en la ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 | no disponible en la ficha | MIT | Hugging Face |

La comparación con alternativas se limita a datos de arquitectura y licencia, ya que no se han publicado métricas de los modelos de referencia en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en clasificación de sentimiento binaria en inglés; no es apto para generación ni para tareas fuera de dominio sin reentrenamiento.
- La model card reporta una tasa de compresión de 1,0x y un aumento de parámetros frente al original, por lo que no ofrece ventajas de eficiencia respecto a DistilBERT pese a la denominación "svd-linear-attention".
- Riesgo de alucinación no aplicable en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en textos con sarcasmo, negaciones complejas o dominios distintos de SST-2.
- La longitud de contexto efectiva no está documentada; la evaluación se realizó con 128 tokens, por lo que textos más largos pueden requerir truncado.
- No se documentan sesgos específicos, pero al derivar de `distilbert-base-uncased` hereda los sesgos del corpus de entrenamiento original.
- Licencia MIT: permite uso comercial con atribución; conviene conservar el aviso de copyright.
- El repositorio tiene un tamaño de 0,0 GB y apenas 2 descargas, lo que sugiere un artefacto experimental sin validación externa ni mantenimiento garantizado.
- La fecha de creación (2026-09-23) y la configuración de evaluación con rutas locales de Windows indican un entorno de investigación, no un modelo listo para producción sin revisión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/svd-linear-attention-distilbert-sst2-grouped-query-attention
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/glue
