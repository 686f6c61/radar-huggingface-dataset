# GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA

## Resumen

ProteinJEPA-ESMC600M-scratch-MLM-JEPA es un modelo de lenguaje de proteinas (protein language model) entrenado desde inicializacion aleatoria (semilla 42) por el usuario GrimSqueaker, que reproduce la arquitectura ESM-C 600M de ESM++ Large. El modelo tiene 36 capas, un tamano oculto de 1152 y aproximadamente 575 millones de parametros, y se ha entrenado con una combinacion de enmascaramiento de lenguaje (MLM) y prediccion latente al estilo JEPA sobre secuencias de UniRef50 recortadas a 1.024 tokens.

La relevancia del modelo reside en su enfoque de entrenamiento: en lugar de limitarse al MLM clasico, el estudiante predice el bloque 18 de un profesor EMA (exponential moving average) a partir de la secuencia sin enmascarar, combinando una perdida coseno con regularizacion VISReg. Segun la model card, este esquema supera a un MLM con el mismo numero de pasos en 16 de 19 tareas downstream, y a un MLM con el mismo computo en 18 de 19 tareas, con mejoras notables en SCOPe-40 recall@1 (0.439 frente a 0.339 y 0.351) y en precision de homologia remota (0.658 frente a 0.581 y 0.600).

El modelo se publica en Hugging Face con la libreria transformers, requiere `trust_remote_code=True` para cargar el codigo de arquitectura personalizado, y su licencia es "other", con terminos que incluyen la EvolutionaryScale Cambrian Non-Commercial License para la parte derivada de ESM-C 600M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM-C (ESM++ Large), 36 capas, hidden size 1152 |
| Parametros totales | 575.036.992 (aproximadamente 575M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (secuencias recortadas a ese maximo durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de secuencias de proteinas, no de lenguaje natural) |
| Licencia | other (incluye EvolutionaryScale Cambrian Non-Commercial License en el NOTICE.txt) |
| Formato de pesos | safetensors (repo de 2.3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-C 600M de ESM++ Large, un transformer de 36 capas con dimension oculta 1152 y unos 575M de parametros. Se entreno desde inicializacion aleatoria (semilla 42) durante una epoca sobre 68,3 millones de secuencias de UniRef50 recortadas a un maximo de 1.024 tokens, con 71.000 actualizaciones y aproximadamente 260.000 tokens por actualizacion.

El entrenamiento combina MLM con enmascaramiento del 20% (esquema 80/10/10) y una tarea de prediccion latente tipo JEPA: la ultima capa del estudiante predice el bloque 18 de un profesor EMA a partir de la secuencia sin enmascarar. La perdida coseno tiene peso 1.0, la regularizacion VISReg tiene peso 0.008 y el decaimiento EMA sube de 0.996 a 0.9995. El optimizador es AdamW con LR pico de 1e-3, 2.000 pasos de warmup y un schedule WSD con cooldown 1-sqrt en el ultimo 20% del entrenamiento.

## Capacidades

- Prediccion de tokens enmascarados en secuencias de proteinas (pipeline `fill-mask`).
- Generacion de representaciones contextualizadas de secuencias de proteinas mediante el encoder.
- Tareas downstream de proteinas: prediccion de estructura, homologia remota, clasificacion funcional y recuperacion (recall@1 en SCOPe-40).
- Soporte de secuencias de hasta 1.024 tokens.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento explicito.
- No es un modelo multimodal ni de lenguaje natural: no procesa texto ni imagenes.

## Casos de uso

- Prediccion de residuos enmascarados: usar el pipeline `fill-mask` para rellenar posiciones enmascaradas en una secuencia de proteinas y evaluar plausibilidad de mutaciones o variantes.
- Anotacion funcional de proteinas: extraer embeddings del encoder y entrenar clasificadores ligeros para predecir familia, localizacion o funcion a partir de las representaciones.
- Deteccion de homologia remota: aprovechar la mejora reportada en precision de homologia remota (0.658) para identificar relaciones evolutivas lejanas entre secuencias.
- Recuperacion de estructuras similares: emplear los embeddings para busqueda por similitud (recall@1 en SCOPe-40 de 0.439) en bases de datos de proteinas.
- Filtrado en pipelines de diseno de proteinas: puntuar secuencias candidatas generadas por otros modelos y priorizar las que el modelo considera mas plausibles.
- Investigacion en aprendizaje auto-supervisado: servir como referencia reproducible del esquema MLM + JEPA para experimentos academicos sobre protein language models.

## Benchmarks y rendimiento

La model card reporta comparaciones agregadas sin detallar cada tarea:

| Comparacion | Tareas donde gana | Tareas donde pierde | Empate | SCOPe-40 recall@1 | Homologia remota |
|---|---|---|---|---|---|
| Frente a MLM con mismo numero de pasos | 16 de 19 | 2 | 1 | 0.439 vs 0.339 | 0.658 vs 0.581 |
| Frente a MLM con mismo computo (83.070 updates) | 18 de 19 | 1 | 0 | 0.439 vs 0.351 | 0.658 vs 0.600 |
| Frente a ESM-C 600M publicado | 8 de 19 | 10 | 1 | no disponible | no disponible |

No se han publicado resultados individuales por benchmark (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB solo de pesos, mas activaciones; en bf16/fp16 alrededor de 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision reducida; A100, H100 o RTX 4090 para entrenamiento o fine-tuning.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o superiores con cuantizacion o bf16.
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ProteinJEPA-ESMC600M-scratch-MLM-JEPA | 575M | 1.024 tokens | other (Cambrian Non-Commercial) | Hugging Face |
| ESM-C 600M (referencia) | aproximadamente 600M | no disponible | Cambrian Non-Commercial | Hugging Face |
| ESM++ Large (Synthyra) | no disponible | no disponible | MIT + NOTICE con Cambrian Non-Commercial | Hugging Face |
| ProteinJEPA-ESMC600M-continued-MLM-JEPA | 575M | 1.024 tokens | other | Hugging Face |

Frente a ESM-C 600M publicado, el modelo gana en 8 tareas, pierde en 10 y empata en 1, segun la model card.

## Limitaciones y advertencias

- Licencia restrictiva: el NOTICE.txt incluye la EvolutionaryScale Cambrian Non-Commercial License, por lo que el uso comercial requiere revision legal previa.
- Entrenado solo durante una epoca sobre UniRef50; el rendimiento frente al ESM-C 600M publicado es inferior en 10 de 19 tareas.
- Ventana de contexto limitada a 1.024 tokens, lo que excluye proteinas largas sin truncado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- Modelo de secuencias de proteinas: no soporta texto, vision ni audio, y no tiene capacidades de agente ni tool calling.
- Riesgo de sesgo derivado de la composicion de UniRef50 y de la arquitectura ESM-C subyacente.
- No se han publicado datos de cuantizacion ni de despliegue en motores de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-scratch-MLM-JEPA
- Modelo continued-pretraining: https://huggingface.co/GrimSqueaker/ProteinJEPA-ESMC600M-continued-MLM-JEPA
- Arquitectura base ESM++ Large: https://huggingface.co/Synthyra/ESMplusplus_large
- Paper en OpenReview: https://openreview.net/forum?id=Y5mutDGK8R
- Preprint en arXiv: https://arxiv.org/abs/2605.07554
