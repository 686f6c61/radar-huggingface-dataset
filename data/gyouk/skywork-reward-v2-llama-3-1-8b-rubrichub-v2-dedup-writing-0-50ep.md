# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.50ep es un modelo de recompensa (reward model) de tipo discriminativo con cabeza Bradley-Terry, obtenido mediante fine-tuning del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y está especializado en la evaluación de calidad de textos del dominio "writing", entrenado sobre el subconjunto homónimo del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup.

El modelo no genera texto: recibe una secuencia (prompt y respuesta concatenados) y devuelve una puntuación escalar que estima la preferencia humana sobre esa respuesta. Es, por tanto, una pieza habitual en pipelines de RLHF, DPO o filtrado de datos sintéticos, donde se necesita un juez automático alineado con criterios de calidad de escritura.

Con 7.504.928.768 parámetros (aproximadamente 7,5 mil millones) y una arquitectura transformer derivada de Llama 3.1, el checkpoint corresponde al paso 372 (época 0,5004) de un entrenamiento de una época con longitud máxima de 16.384 tokens. Su relevancia actual radica en que permite disponer de un evaluador de escritura de alta capacidad ejecutable en una sola GPU de 80 GB o, cuantizado, en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificación escalar (Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | Pesos guardados en FP32; el autor documenta uso en BF16 para el backbone y FP32 para la cabeza de score; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en torch.float32) |

## Arquitectura y entrenamiento

El modelo parte de Skywork-Reward-V2-Llama-3.1-8B, un transformer decoder-only de Llama 3.1 con 7,5 mil millones de parámetros al que se le añade una cabeza de clasificación de una sola salida (`score.weight`) que produce un escalar por secuencia. La formulación es Bradley-Terry discriminativa: el modelo puntúa cada respuesta de forma independiente y la preferencia entre dos respuestas se deriva de la diferencia de puntuaciones.

El fine-tuning se realizó sobre el subconjunto `writing` de ChuGyouk/RubricHub-RM-Distill-v2-dedup con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, tasa de aprendizaje 5e-7, weight decay 1e-3, scheduler coseno con warmup del 5 % y una sola época. La precisión de entrenamiento combina cómputo del backbone en BF16, pesos maestros en FP32 y cabeza de score y pérdida Bradley-Terry estrictamente en FP32. Los pesos guardados están en FP32 completo, incluida `score.weight`. El checkpoint publicado corresponde al paso 372 (época 0,5004).

## Capacidades

- Puntuación de calidad de texto: asigna un score escalar a una respuesta, orientado a tareas de escritura.
- Modelado de preferencias: la diferencia de scores entre dos respuestas aproxima la preferencia Bradley-Terry.
- Evaluación de respuestas en contexto largo: admite secuencias de hasta 16.384 tokens.
- Uso como recompensa en RLHF/DPO: puede integrarse en bucles de optimización de políticas.
- Filtrado de datos: útil para seleccionar o descartar muestras sintéticas según su puntuación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo generativo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Filtrado de datasets de escritura: puntuar grandes volúmenes de respuestas generadas y conservar las de mayor score para entrenar modelos generativos con datos de mayor calidad.
- RLHF con recompensa automática: usar el modelo como función de recompensa en un pipeline PPO o GRPO para optimizar la calidad de escritura de un modelo generativo.
- Construcción de pares de preferencia: comparar dos respuestas candidatas mediante la diferencia de scores y generar pares (elegida, rechazada) para entrenamiento DPO.
- Evaluación interna de asistentes de redacción: sustituir o complementar revisiones humanas en pruebas de regresión de calidad de texto.
- Destilación de rúbricas: al estar entrenado sobre RubricHub, sirve para aproximar evaluaciones basadas en rúbricas de escritura en entornos con restricciones de coste.
- Selección de respuestas en sistemas de generación múltiple (best-of-N): generar N candidatas y quedarse con la de mayor score antes de devolverla al usuario.
- Control de calidad en pipelines de contenido: detectar respuestas de baja calidad en un sistema de publicación asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, más memoria de activaciones; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16 (backbone) con cabeza FP32: aproximadamente 15-16 GB para pesos, más overhead de contexto; cabe en GPUs de 24 GB como RTX 4090 o L40S con secuencias moderadas.
- Secuencias de 16.384 tokens: el coste de atención crece de forma cuadrática; se recomienda FlashAttention 2 (documentado por el autor) y GPUs de 80 GB para lotes grandes.
- GPUs recomendadas: A100 80 GB o H100 para evaluación a gran escala; RTX 4090 / L40S para inferencia puntual en BF16.
- Despliegue: transformers con `AutoModelForSequenceClassification`; el tag `text-embeddings-inference` y `endpoints_compatible` sugiere compatibilidad con TEI y endpoints de Hugging Face. No se documentan recetas para vLLM, llama.cpp u Ollama, y al ser un modelo de clasificación no encaja directamente en servidores de generación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Este modelo (Skywork-Reward-V2-Llama-3.1-8B-RubricHub writing) | 7,5 B | 16.384 | Recompensa de escritura | no disponible |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5 B | no disponible | Recompensa general | no disponible |
| Modelos de recompensa tipo ArmoRM / Nemotron-Reward | variable | variable | Recompensa general multiatributo | no disponible |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; el modelo base Skywork-Reward-V2-Llama-3.1-8B es la referencia natural, y este checkpoint añade especialización en el dominio de escritura a costa de posible pérdida de generalidad.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto y no debe usarse como chatbot ni como asistente.
- Riesgo de sobreajuste al subconjunto `writing` de RubricHub: su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de puntuaciones poco calibradas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles; al heredar de Llama 3.1 y de datos de preferencia, puede reproducir sesgos de estilo, longitud o registro.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor y a la licencia del modelo base.
- Idiomas soportados no documentados: el comportamiento multilingüe no está garantizado.
- Pesos en FP32 (30 GB): el despliegue requiere conversión explícita a BF16 para reducir VRAM, tal como indica el autor.
- Checkpoint intermedio (paso 372, media época): no consta que sea el mejor según validación.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de comunidad ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-writing-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
