# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.25ep es un modelo de recompensa discriminativo de tipo Bradley-Terry publicado por el usuario gyouk, obtenido por ajuste fino del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto médico del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento y 3.437 de validación). Su función es asignar una puntuación escalar a un texto o par de textos para ordenar respuestas, lo que lo convierte en una pieza útil en pipelines de RLHF, filtrado de datos sintéticos y evaluación automática de respuestas en dominio sanitario.

El modelo parte de la familia Llama 3.1 de 8B (7.504.928.768 parámetros según los metadatos del Hub) y se publica en formato safetensors con la tarea `text-classification` y `num_labels=1`. El checkpoint corresponde a la fracción 0,25 de época (step 250) de un entrenamiento de una época con FSDP2 sobre 4 GPU H100 de 80 GB, `max_length=16384`, batch global de 64 y tasa de aprendizaje 5e-7.

Es relevante ahora porque la evaluación de respuestas médicas generadas por LLM exige modelos de recompensa especializados y reproducibles; este checkpoint documenta de forma explícita el dataset, la receta de entrenamiento y la precisión numérica, lo que facilita su auditoría y su integración en la API de transformers sin necesidad de código propietario. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3.1 con cabeza de clasificación de un único logit (reward head) para Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible; durante el entrenamiento se usó max_length=16384 con truncado por la derecha |
| Tipos de cuantizacion | no disponible; los pesos publicados están en FP32 completo (torch.float32), incluida score.weight |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 30,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Llama 3.1 de 8B reutilizado como reward model: se instancia con `AutoModelForSequenceClassification` y `num_labels=1`, de modo que la salida es un único escalar que puntúa una respuesta según el esquema Bradley-Terry (preferencia por pares). El ajuste fino se realizó en PyTorch con FSDP2 sobre 4 GPU H100 de 80 GB, `max_length=16384` con truncado por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3` y planificador coseno con `warmup=0.05` durante una época. El dataset de entrenamiento es el subconjunto `medical` de `ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1`, con 63.989 muestras de entrenamiento y 3.437 de validación. El checkpoint publicado corresponde a la fracción 0,25 de época (step 250).

La innovación práctica del entrenamiento está en la separación de precisiones: el backbone se entrena con cómputo BF16 y pesos maestros FP32, mientras que la cabeza `score` y la pérdida Bradley-Terry se mantienen estrictamente en FP32. Los pesos guardados están en FP32 completo. En inferencia se recomienda ejecutar el backbone en BF16 y la cabeza en FP32, lo que reduce el uso de memoria sin degradar la precisión de la puntuación. No consta en la información disponible el uso de RLHF, DPO ni datos adicionales más allá del dataset citado.

## Capacidades

- Puntuación de recompensa escalar: ordena respuestas o textos según preferencia aprendida con objetivo Bradley-Terry.
- Clasificación de texto en sentido amplio: el modelo expone la tarea `text-classification` con `num_labels=1`.
- Evaluación en dominio médico: entrenado específicamente sobre el subconjunto `medical` del dataset RubricHub.
- Contexto largo en entrenamiento: ventana de hasta 16.384 tokens con truncado a la derecha.
- Integración con transformers mediante `AutoModelForSequenceClassification` y soporte declarado de `text-embeddings-inference` y endpoints compatibles.
- No consta soporte de tool calling, function calling, modo agente, capacidades multimodales, thinking mode, visión ni audio en la información disponible.
- Capacidad multilingüe: no disponible.

## Casos de uso

- Filtrado de datos sintéticos en salud: puntuar pares de respuestas generadas por LLM y conservar las de mayor recompensa antes de construir datasets de instrucciones médicas, aprovechando que el modelo está ajustado específicamente sobre el subconjunto médico.
- RLHF y optimización de preferencias: usar el logit del modelo como señal de recompensa en pipelines PPO o DPO para afinar asistentes conversacionales de dominio sanitario, con la cabeza en FP32 para mantener estabilidad numérica del reward.
- Evaluación automática de respuestas de asistentes médicos: puntuar, frente a una referencia o frente a otra respuesta, la calidad percibida de la salida en tareas de triaje, educación al paciente o resúmenes de informes.
- Detección de regresiones en despliegue: integrar el modelo como servicio de `text-embeddings-inference` en un pipeline de CI/CD que puntúe respuestas candidatas y bloquee versiones del asistente que empeoren la recompensa media.
- Enrutamiento y selección de candidatos: dada una consulta, generar varias respuestas con distintos modelos y usar el reward model para elegir la mejor con coste de cómputo reducido.
- Construcción de rankings para anotación humana: preordenar pares o listas de respuestas antes de la revisión de expertos, reduciendo el número de comparaciones manuales necesarias.
- Investigación sobre rubrics y evaluación en medicina: servir como baseline reproducible para estudiar la correlación entre recompensas automáticas y juicio clínico, dado que el dataset y la receta están documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en FP32 completo: unos 30 GB de pesos en disco y alrededor de 30 GB de VRAM solo para los pesos, sin contar activaciones; encaja en una H100 80GB o una A100 80GB, no en GPU de consumo de 24 GB.
- Inferencia recomendada (backbone BF16 + cabeza FP32): aproximadamente 15-16 GB para los pesos, lo que permite ejecutar en una RTX 4090 de 24 GB, en una A100 40GB o en una H100, siempre con margen para activaciones y la ventana de contexto.
- GPU recomendadas: H100 80GB o A100 80GB para FP32 nativo y contexto largo; RTX 4090, L40S o A100 40GB para el esquema BF16 + cabeza FP32.
- Entrenamiento: el autor empleó 4 GPU H100 de 80 GB con FSDP2.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, FlashAttention 2 (`attn_implementation="flash_attention_2"`), Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- La longitud manejada durante el entrenamiento fue de 16.384 tokens; la latencia y el throughput no están publicados, aunque a 8B en BF16 sobre RTX 4090 caben esperar decenas de puntuaciones por segundo para secuencias cortas, valor no confirmado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.25ep | 7.504.928.768 | 16.384 en entrenamiento (no confirmado en inferencia) | Reward model Bradley-Terry, dominio médico | no disponible | Hugging Face (0 descargas, safetensors) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 8B | no disponible | Reward model generalista | no disponible | Hugging Face |
| Otros reward models de la familia Llama 3.1 de 8B | 8B | no disponible | Reward model generalista | no disponible | Hugging Face |

No hay datos de rendimiento comparativo en la información disponible para establecer diferencias medidas entre este checkpoint ajustado y el modelo base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial libre; es necesario consultar con el autor antes de producción.
- Idiomas soportados no disponibles: el comportamiento fuera del inglés o del castellano no está verificado.
- Alucinación y sesgo: como reward model entrenado sobre datos generados y destilados, puede heredar sesgos del dataset `ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1` y de Llama 3.1; no hay análisis de sesgo publicado.
- Dominio restringido: el ajuste se realizó solo sobre el subconjunto médico; la calidad de las puntuaciones fuera de ese dominio no está validada.
- No es un generador: el modelo solo produce un logit de recompensa; no debe usarse para generar texto ni como asistente clínico.
- Riesgo en contextos sanitarios: las puntuaciones no sustituyen la evaluación de un profesional sanitario; cualquier uso en salud debe ir acompañado de supervisión humana.
- Checkpoint intermedio: se trata de la época 0,25 (step 250) de un entrenamiento de una época, no necesariamente el punto de mejor convergencia.
- Precisión: los pesos están en FP32 completo, lo que penaliza el consumo de memoria; convertir a BF16 sin la receta de la model card (cabeza en FP32) puede degradar la consistencia de las puntuaciones.
- Datos de benchmark ausentes: no hay evidencia publicada de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr5e-7-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
