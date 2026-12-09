# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.25ep es un modelo de recompensa (reward model) de tipo discriminativo entrenado con el esquema Bradley-Terry, publicado por el usuario gyouk. Se construye mediante fine-tuning del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B, a su vez derivado de la arquitectura Llama 3.1 de 8B, sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. El modelo no genera texto: asigna una puntuación escalar a una secuencia de entrada, lo que lo hace util para rankear respuestas, filtrar datos o servir como critico en pipelines de RLHF y evaluacion automatica.

El checkpoint publicado corresponde a un entrenamiento parcial (step 186, aproximadamente 0,25 epocas de una sola pasada sobre el dataset), lo que sugiere un ajuste deliberadamente corto para especializarlo en la dimension de escritura sin sobreajustar. Su interes practico reside en que permite puntuar candidatos de respuesta con contexto de hasta 16.384 tokens, una ventana considerable para tareas de evaluacion de textos largos.

Con 7.504.928.768 parametros y pesos guardados en FP32 (repo de 30 GB), es un modelo de 8B que puede ejecutarse en una sola GPU de 24 GB si se convierte el backbone a BF16, tal como recomienda el autor. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (`num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (longitud maxima de entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el autor recomienda BF16 para el backbone en inferencia) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un reward model derivado de Llama 3.1 8B con una cabeza lineal de una sola salida que produce una puntuacion escalar. El entrenamiento sigue el paradigma Bradley-Terry: dados pares (respuesta preferida, respuesta rechazada), la perdida maximiza la diferencia de puntuaciones entre ambas. El fine-tuning se realizo sobre el subconjunto `writing` del dataset RubricHub-RM-Distill-v2-dedup, orientado a evaluar calidad de redaccion.

La configuracion de entrenamiento reportada es: PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca (checkpoint a step 186, epoch 0,2502). La innovacion tecnica destacable es la mezcla de precisiones: computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` mas perdida Bradley-Terry estrictamente en FP32 para preservar la estabilidad numerica de la puntuacion. Los pesos guardados estan en FP32 completo.

## Capacidades

- Puntuacion de calidad de texto: asigna un escalar a una secuencia, util para rankear candidatos de respuesta.
- Evaluacion especializada en escritura: el ajuste se centra en el subconjunto `writing`, por lo que discrimina calidad de redaccion y estilo.
- Manejo de contexto largo: hasta 16.384 tokens por secuencia, adecuado para evaluar documentos o respuestas extensas.
- Ranking por pares: al ser Bradley-Terry, permite comparar dos respuestas mediante la diferencia de puntuaciones.
- Uso como critico en RLHF/DPO: puede servir de recompensa o filtro en pipelines de alineamiento.
- Inferencia compatible con `text-embeddings-inference` y endpoints, segun los tags del repositorio.
- No genera texto, no soporta tool calling ni razonamiento multi-paso por si mismo; su funcion es puramente discriminativa.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Filtrado de datos de entrenamiento: puntuar pares de respuestas generadas por modelos y descartar las de menor calidad antes de un SFT o DPO, usando la ventana de 16.384 tokens para muestras largas.
- Evaluacion automatica de calidad de redaccion: comparar variantes de un mismo texto generado y seleccionar la mejor segun la puntuacion del modelo.
- Reward model en RLHF: integrarlo como funcion de recompensa en pipelines de optimizacion de politicas, aprovechando su naturaleza Bradley-Terry.
- Critico en best-of-N sampling: generar N respuestas y elegir la de mayor puntuacion, especialmente en tareas de escritura donde el ajuste esta especializado.
- Control de calidad en produccion editorial: puntuar borradores generados por LLM antes de publicacion, con umbrales calibrados sobre el score.
- Investigacion en evaluacion de modelos: usar el score como metrica proxy para estudiar sesgos o degradacion de calidad en generaciones.
- Destilacion de rubricas: al proceder de RubricHub, puede emplearse para aproximar evaluaciones basadas en rubricas de escritura sin coste de un LLM juez grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos publicados en FP32: el repo ocupa 30 GB, lo que requiere al menos 30 GB de VRAM o descarga a disco para cargar en FP32.
- Recomendacion del autor: backbone en BF16 y cabeza `score` en FP32, lo que reduce el uso a aproximadamente 16 GB para los pesos del backbone mas overhead.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en BF16 con `flash_attention_2`; en FP32 completo no cabe en consumer de 24 GB.
- GPU profesionales: A100 40/80 GB, H100, L40S para FP32 o lotes grandes.
- Despliegue: transformers (`AutoModelForSequenceClassification`), compatible con `text-embeddings-inference` y endpoints; vLLM y llama.cpp no estan indicados en la informacion (el modelo es de clasificacion, no generativo).
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RubricHub writing 0.25ep) | 7,5B | 16.384 | Reward model Bradley-Terry (escritura) | no disponible | Hugging Face |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 8B | no disponible | Reward model general | no disponible | Hugging Face |
| Modelos reward de 7-8B de la familia Llama (p. ej. ArmoRM, Starling) | 7-8B | variable | Reward model general | variable | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks de este checkpoint frente a sus alternativas.

## Limitaciones y advertencias

- Entrenamiento parcial (0,25 epocas): el checkpoint puede estar infraajustado respecto a un entrenamiento completo; su calidad no esta validada con benchmarks publicos.
- Especializacion estrecha: el ajuste se limita al subconjunto `writing`; su rendimiento en otras dimensiones (codigo, matematicas, factualidad) puede degradarse respecto al modelo base.
- Riesgo de sobreajuste a la distribucion RubricHub: puede puntuar mal respuestas fuera del estilo o dominio del dataset.
- No genera texto: no debe usarse como LLM; es exclusivamente un clasificador de puntuacion.
- Licencia no declarada: no hay garantia explicita de uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de sesgo heredado del modelo base y del dataset de preferencias, no auditado en la informacion disponible.
- Pesos en FP32: el repo de 30 GB complica el despliegue en entornos con VRAM limitada sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
