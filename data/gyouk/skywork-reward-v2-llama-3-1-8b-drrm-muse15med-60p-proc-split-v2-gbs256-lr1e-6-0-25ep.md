# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.25ep es un modelo de recompensa (reward model) de dominio médico obtenido mediante ajuste fino supervisado del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B, a su vez derivado de Llama 3.1 8B. Lo publica el usuario gyouk en Hugging Face y está orientado a la clasificación de texto con salida escalar, típica de los modelos de recompensa empleados en pipelines de RLHF, DPO o evaluación automática de respuestas.

Con 7.504.928.768 parámetros en pesos completos y un repositorio de 30,0 GB, el modelo se presenta como un checkpoint intermedio de un entrenamiento de 0,25 épocas (checkpoint-525, global step 525) sobre un conjunto de datos de pares holísticos y pairwise de temática médica (`ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2`, configuración `medical`). La relevancia actual es limitada pero específica: sirve como pieza de investigación reproducible para experimentos de reward modeling en el ámbito sanitario con la formulación Bradley-Terry, y su pipeline declarado es `text-classification` con soporte de `text-embeddings-inference`.

La ficha se construye exclusivamente con los metadatos del Hub y la model card pública; no hay información sobre licencia, idiomas, cuantizaciones ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1), configurado como reward model con cabeza `score.weight` en FP32 |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó Max Length = 16384 |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en BF16/FP32; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Libreria | transformers |
| Pipeline | text-classification |
| Dataset de ajuste | ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2 (config `medical`) |
| Checkpoint | checkpoint-525 (0,25 época, global step 525) |
| Objetivo de entrenamiento | Bradley-Terry (reward modeling sobre pares) |
| Tamano del repo | 30,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.1 8B, un transformer decoder-only denso con 7.504.928.768 parámetros, y la adapta a tarea de reward modeling mediante una cabeza de puntuación (`score.weight`) mantenida en FP32 mientras el backbone se entrena en BF16. El pipeline declarado es `text-classification`, coherente con la salida escalar de un reward model que puntúa pares de respuestas.

El ajuste fino parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B y se realiza sobre la configuración `medical` del dataset DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2, con pares holísticos y pairwise. Los hiperparámetros documentados son: Global Batch Size = 256, learning rate = 1e-6 con schedule coseno y 5% de warmup, weight decay = 1e-3, Max Length = 16384, backbone en BF16 y cabeza `score.weight` en FP32. El entrenamiento se detiene en el checkpoint-525, equivalente a 0,25 épocas. El run de Weights & Biases asociado es `chugyouk/verl-DRRM-rm-ft/runs/slpowz5f`. No se documentan detalles sobre composición del dataset, número total de tokens, técnicas de RLHF/DPO posteriores ni innovaciones algorítmicas adicionales.

## Capacidades

- Evaluación y puntuación de respuestas mediante reward modeling con formulación Bradley-Terry, orientada a pares de respuestas en dominio médico.
- Clasificación de texto en pipeline `text-classification`, con salida escalar por secuencia.
- Soporte de inferencia mediante `text-embeddings-inference` y endpoints compatibles, según las etiquetas del Hub.
- Acepta secuencias de hasta 16.384 tokens durante el entrenamiento (Max Length documentado), lo que permite puntuar conversaciones o documentos clínicos extensos.
- Capacidades de generación libre de texto: no documentadas como tales; el uso previsto es de puntuación, no de generación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación automática de respuestas médicas en pipelines de RLHF: el modelo puntúa pares de respuestas generadas por un LLM y proporciona la señal escalar necesaria para optimizar la política, aprovechando la formulación Bradley-Terry y el entrenamiento específico en dominio `medical`.
- Filtrado de datos de entrenamiento para modelos clínicos: ordenar pares de respuestas candidatas generadas por otro modelo y descartar aquellas con puntuación baja antes de construir un dataset de ajuste supervisado o DPO.
- Ranking de respuestas en asistentes de salud: comparar dos respuestas a una consulta médica y seleccionar la de mayor puntuación como salida final en un sistema de ensamblado de modelos.
- Investigación reproducible en reward modeling sanitario: al publicarse checkpoint, hiperparámetros, dataset y run de W&B, sirve como referencia para replicar o extender experimentos de reward modeling médico.
- Evaluación de seguridad de respuestas clínicas: puntuar pares de respuestas donde una es potencialmente inadecuada para detectar desviaciones, siempre que se valide previamente la calibración del score en el dominio objetivo.
- Análisis de preferencias en corpus médicos anotados: entrenar o validar clasificadores de preferencia a partir de las puntuaciones del modelo sobre pares extraídos de informes clínicos o guías de práctica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16 (7,5 mil millones de parámetros), el peso del modelo ocupa aproximadamente 15 GB; se recomienda al menos 16-24 GB de VRAM considerando buffers de activación para longitudes de contexto largas (hasta 16.384 tokens). En FP32 completo serían necesarios unos 30 GB, coherente con el tamaño del repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y throughput alto; para laboratorio de investigación, una RTX 4090 (24 GB) puede acomodar inferencia en BF16 con contexto moderado.
- Cabe en consumer GPU: sí, en GPUs de 24 GB (RTX 3090, RTX 4090) con BF16 y secuencias moderadas; en GPUs de 16 GB solo con cuantización o contextos reducidos.
- Opciones de despliegue: `text-embeddings-inference` (soportado por las etiquetas del Hub), `transformers` con pipeline de `text-classification`, y despliegue compatible con endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.25ep (este) | 7.504.928.768 | No disponible (entrenado a 16.384) | Reward model médico, Bradley-Terry | No disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | 7.504.928.768 (modelo base) | No disponible en la información proporcionada | Reward model generalista | No disponible | Hugging Face (modelo base público) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar la legalidad de uso comercial ni la atribución requerida; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no documentados: el modelo base Llama 3.1 tiene cobertura multilingüe amplia, pero no hay evidencia de que el ajuste fino médico preserve ese comportamiento; validar empíricamente antes de usar en idiomas distintos del inglés.
- Riesgo de alucinación irrelevante en tareas de puntuación, pero sí riesgo de puntuaciones poco calibradas fuera de la distribución del dataset de entrenamiento (`medical`).
- Sesgos potenciales derivados del dataset DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2, que no está descrito en detalle en la model card; se desconoce la distribución demográfica, de especialidades médicas y de estilos de respuesta.
- Checkpoint intermedio (0,25 épocas, step 525): no representa necesariamente el modelo óptimo de la serie y puede contener comportamientos inestables propios de un entrenamiento truncado.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos de reward generalistas ni frente a otros reward models médicos.
- Descargas y likes en cero: modelo recién publicado y sin validación comunitaria; asumir riesgo de errores de configuración o de reproducibilidad en el ecosistema.
- No está documentado el formato de entrada esperado (prompt de chat, plantilla de pares, etc.), por lo que la integración requiere revisar los archivos del repositorio y el tokenizador del modelo base.
- Compatibilidad con cuantizaciones no verificada: al ser un reward model con cabeza FP32, cuantizar el backbone puede alterar la calibración de las puntuaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-Muse15Med-60p-Proc-split-v2-gbs256-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-HolisticPairwise-Muse15Med-60p-Proc-split-v2
- Run de Weights & Biases: `chugyouk/verl-DRRM-rm-ft/runs/slpowz5f` (referencia documentada en la model card)
