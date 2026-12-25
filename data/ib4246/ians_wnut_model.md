# IB4246/ians_wnut_model

## Resumen
`IB4246/ians_wnut_model` es un modelo de clasificación de tokens (token classification) obtenido mediante ajuste fino de `distilbert/distilbert-base-uncased`, publicado por el usuario IB4246 en Hugging Face. Por el nombre del repositorio, el ajuste parece orientado a la tarea WNUT (reconocimiento de entidades con nombres ruidosas o poco convencionales), aunque la model card no lo confirma en ningún apartado.

El modelo no es una nueva arquitectura ni un lanzamiento de frontera: es un checkpoint derivado de DistilBERT, un transformer encoder de 66,4 millones de parámetros y contexto limitado a 512 tokens, generado con el `Trainer` de Transformers y etiquetado como `generated_from_trainer`. Su utilidad práctica es servir como base de partida para tareas de etiquetado a nivel de token (NER o extracción de entidades) en inglés.

Su relevancia ahora es limitada: cuenta con 0 descargas y 0 likes, no declara idiomas ni conjunto de datos de entrenamiento, y los resultados publicados (F1 de 0,3819 y recall de 0,2929 en validación) indican un rendimiento bajo sobre entidades, pese a una accuracy global de 0,9413. Sirve como ejemplo de pipeline reproducible de ajuste fino, no como herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT), familia `distilbert` |
| Parametros totales | 66.372.877 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT; no declarado explícitamente en la model card) |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponible (el modelo base es `distilbert-base-uncased`, orientado a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un encoder DistilBERT de 6 capas y 66,4 millones de parámetros, con cabecera de clasificación de tokens añadida para `token-classification`. Se inicializa desde `distilbert/distilbert-base-uncased` y se ajusta con el `Trainer` de la librería Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3.

Los hiperparámetros declarados son: learning rate 2e-05, `train_batch_size` y `eval_batch_size` de 16, semilla 42, optimizador AdamW con `betas=(0.9, 0.999)` y `epsilon=1e-08` (variante `ADAMW_TORCH_FUSED`), scheduler lineal y 2 épocas completas (426 pasos en total, 213 por época). El conjunto de datos de entrenamiento y evaluación no está indicado ("unknown dataset" en la model card). No se documenta uso de RLHF, DPO ni de técnicas de decodificación especulativa o atención lineal.

## Capacidades
- Clasificación de tokens a nivel de palabra/subpalabra (`token-classification`), típicamente usada para NER y reconocimiento de entidades.
- Etiquetado sobre secuencias de hasta 512 tokens (límite implícito del backbone DistilBERT).
- Inferencia rápida en CPU y GPU de gama baja gracias a sus 66 millones de parámetros.
- Compatibilidad con la librería `transformers` y con el formato `endpoints_compatible` del Hub.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni modo de razonamiento.
- Capacidad multilingüe no documentada; el backbone `uncased` está orientado a inglés.
- Capacidades de agente: no disponibles.

## Casos de uso
- Prototipado de extracción de entidades de nombres de usuario o menciones poco convencionales: el nombre del repositorio sugiere una tarea WNUT, donde etiquetas como handles, URLs o marcas de usuario son poco frecuentes. Es un punto de partida rápido para experimentar con pipelines de NER ruidoso.
- Clasificación de tokens sobre textos cortos en un entorno de desarrollo local: con 66 millones de parámetros y licencia Apache 2.0 se puede ejecutar en una CPU sin infraestructura dedicada.
- Baseline en proyectos de investigación: proporciona una referencia medible (F1 0,3819 en validación) contra la cual comparar modelos ajustados con más datos o arquitecturas de mayor capacidad.
- Evaluación de pipelines de `Trainer` en Transformers 5.x: el checkpoint sirve para reproducir un flujo de ajuste con `AdamW` fusionado y scheduler lineal, útil para calibrar configuraciones en un proyecto propio.
- Formación interna o práctica: ejemplo didáctico de ajuste fino de `distilbert-base-uncased` para una tarea de etiquetado secuencial.
- Etiquetado auxiliar de baja responsabilidad en entornos no críticos: p. ej., preetiquetado de pequeñas muestras para revisión humana, siempre con validación manual posterior.
- Nota: no se recomienda su uso como clasificador en producción de NER dado su recall bajo (0,2929) y F1 inferior a 0,4.

## Benchmarks y rendimiento
La model card declara resultados en el conjunto de evaluación, obtenidos durante el entrenamiento (no proceden de un benchmark estándar tipo MMLU, HumanEval o GSM8K).

| Metrica | Epoch 1 (step 213) | Epoch 2 (step 426) |
|---|---|---|
| Loss | 0.2814 | 0.2764 |
| Precision | 0.4708 | 0.5486 |
| Recall | 0.2243 | 0.2929 |
| F1 | 0.3038 | 0.3819 |
| Accuracy | 0.9378 | 0.9413 |

No se han publicado resultados de benchmarks estándar en la información disponible. El `model-index` del Hub declara la entrada `ians_wnut_model` con lista de resultados vacía.

## Requisitos de hardware
- VRAM estimada para inferencia: del orden de 0,26 GB en FP32 (66,4 M parámetros) sin caché de activaciones; cabe con holgura en cualquier GPU.
- GPU recomendadas: ninguna específica; cualquier GPU con ≥1 GB de VRAM es suficiente. En CPU, la inferencia a través de PyTorch es viable.
- Descarga del repositorio: 0,8 GB (incluye pesos y artifacts de datos de entrenamiento en `safetensors`).
- Opciones de despliegue: `transformers` (`pipeline("token-classification")`), ONNX Runtime y cualquier runtime compatible con `safetensors`. `vLLM`, `llama.cpp`, `Ollama` y `TGI` no aplican habitualmente a un encoder de clasificación de tokens de este tipo.
- Latencia y throughput estimados: no disponibles (no hay cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `IB4246/ians_wnut_model` (este) | 66,4 M | 512 tokens | F1 0,3819 en validación (epoch 2) | Apache 2.0 | Hugging Face Hub, 0 descargas |
| `distilbert/distilbert-base-uncased` (modelo base) | 66,4 M | 512 tokens | No comparable: base sin ajustar a NER | Apache 2.0 | Hugging Face Hub |
| `dslim/bert-base-NER` | 110 M (BERT-base) | 512 tokens | No disponible en la información proporcionada | MIT | Ampliamente utilizado en la comunidad |
| `Jean-Baptiste/roberta-large-ner-english` | ~355 M (RoBERTa-large) | 512 tokens | No disponible en la información proporcionada | MIT | Hugging Face Hub |

## Limitaciones y advertencias
- Rendimiento bajo en entidades: recall 0,2929 y F1 0,3819, con precision 0,5486. La accuracy (0,9413) está inflada por el predominio de la clase mayoritaria (token `O` en esquemas IOB), por lo que no debe interpretarse como calidad del etiquetado.
- Conjunto de datos no documentado: la model card indica "unknown dataset" y no aclara si se entrenó con WNUT-17, WNUT-2020 ni con qué esquema de etiquetado, lo que impide reproducir o validar el resultado.
- Etiquetas no documentadas: no se detalla la lista de etiquetas (`id2label`), algo indispensable para integrar el modelo en cualquier pipeline.
- Sesgos: no disponibles en la documentación; el modelo hereda los sesgos estadísticos de `distilbert-base-uncased` y de un conjunto de entrenamiento desconocido.
- Idiomas: el backbone está orientado a inglés (`uncased`); cualquier uso en castellano sería fuera de dominio y no está recomendado.
- Limitación de contexto: 512 tokens, con la limitación de secuencias más largas mediante truncado o segmentación manual.
- Riesgo de alucinación: al tratarse de un clasificador de tokens, no genera texto libre ni alucina contenido; el riesgo equivalente es de etiquetas erróneas (falsos positivos y falsos negativos), altos según las métricas.
- Licencia Apache 2.0: permite uso comercial sin royalties, pero conviene citar al autor y conservar el aviso de licencia.
- Estado del repositorio: publicado el 24 de diciembre de 2026, 0 descargas y 0 likes. Es un experimento personal, sin mantenimiento declarado ni soporte.
- Artefactos incluidos: el repo pesa 0,8 GB, muy por encima de los ~260 MB típicos de los pesos en FP32, probablemente por `trainer_state` y datasets intermedios en `checkpoint-*`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IB4246/ians_wnut_model
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
