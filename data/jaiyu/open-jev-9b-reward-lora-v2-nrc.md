# jaiyu/Open-Jev-9B-reward-lora-v2-NRC

## Resumen

Open-Jev-9B-reward-lora-v2-NRC es un adaptador LoRA publicado por el usuario jaiyu sobre el modelo base ZefanCai/Open-Jev-9B (a su vez derivado de Qwen/Qwen3.5-9B, revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). No es un modelo generativo de propósito general, sino un checkpoint de inferencia especializado en una tarea concreta de puntuación: asignar una valoración numérica de 1 a 7 a palabras individuales dentro del corpus WorryWords / motivation rating. El paquete incluye el adaptador LoRA, una cabeza escalar (`head.pt`) y un fichero de temperatura de decisión (`temperature.json`).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir un pipeline de evaluación concreto (`jev_pipeline.metrics.compare_predictions`). Su interés técnico reside en la metodología de ajuste fino con LoRA de rango 8 sobre un modelo de 9B y en las métricas de regresión reportadas sobre un conjunto de test bloqueado de 1.000 palabras.

Arquitectura subyacente: transformer denso de 9B parámetros heredado de Qwen3.5-9B, con adaptador LoRA de rango 8 y una cabeza escalar añadida. La longitud máxima de secuencia empleada en entrenamiento es de 4.096 tokens. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B) + adaptador LoRA + cabeza escalar de regresión |
| Parametros totales | 9B (modelo base; el adaptador LoRA de rango 8 añade una fracción mínima, no cuantificada en la información disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (max_length usado en entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) + `head.pt` + `model.json` + `temperature.json` |

## Arquitectura y entrenamiento

El modelo parte de ZefanCai/Open-Jev-9B, checkpoint derivado de Qwen/Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. Sobre esa base se aplica un adaptador LoRA con rango 8, alpha 16 y dropout 0.0, junto con una cabeza escalar entrenada específicamente para predecir la valoración media de anotadores humanos en escala 1-7. La pérdida combina el objetivo de regresión con un término Brier de peso 0.1 (`brier_weight`), lo que sugiere una formulación que también penaliza la calibración probabilística de la predicción.

El entrenamiento se realizó sobre los splits filtrados por NRC (`data/splits_nrc`) de la tarea *reward*: 4.313 ejemplos de entrenamiento, 479 de validación y 1.000 de test bloqueado (nunca tocados durante entrenamiento ni selección de modelo). Se usó una tasa de aprendizaje constante de 1e-4 tanto para el adaptador como para la cabeza, acumulación de gradientes de 16 con batch efectivo 16, semilla 42 y tres etapas de 270 pasos cada una (810 pasos totales, equivalentes a 3 épocas). La selección de checkpoint se hizo por MAE de validación, eligiendo la etapa 3 (época 3). La temperatura de decisión se calibró sobre `calibration.jsonl` (200 filas), obteniéndose 0,8817, pero la evaluación final se reporta a T=1 sin aplicar escalado.

## Capacidades

- Puntuación de palabras individuales en escala 1-7 (tarea de *word rating*).
- Regresión escalar con cabeza dedicada y salida continua, no generación de texto libre.
- Evaluación calibrada mediante temperatura de decisión configurable.
- Integración con el pipeline `jev` (`DecisionModel.load`, `jev_pipeline.metrics.compare_predictions`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni multilingüismo.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación de modelos de valoración léxica: el checkpoint sirve como referencia reproducible para comparar predicciones de rating de palabras frente a medias de anotadores humanos en el conjunto de test bloqueado de 1.000 palabras.
- Investigación en psicoinformática y análisis de texto: permite puntuar automáticamente palabras de un corpus según la dimensión *reward* del dataset WorryWords, sustituyendo anotación manual en estudios exploratorios.
- Reproducción de experimentos de ajuste fino con LoRA: la configuración documentada (rango 8, alpha 16, lr 1e-4, 3 etapas de 270 pasos, semilla 42) permite replicar el procedimiento sobre otros dominios de puntuación.
- Calibración de cabezas de regresión sobre LLM: el par `temperature.json` / `calibration_fitted_temperature` ilustra cómo separar la temperatura de calibración de la temperatura de evaluación.
- Análisis de sesgo en anotación: al comparar predicciones del modelo con medias humanas por palabra se pueden detectar palabras con alta discrepancia sistemática.
- Componente de un pipeline de filtrado o ponderación de léxicos: las puntuaciones 1-7 pueden usarse como pesos en tareas posteriores de recuperación o clasificación, siempre que se valide el dominio de aplicación.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test bloqueado (1.000 palabras), comparando la predicción frente a la media de anotadores humanos en escala 1-7:

| Conjunto | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Test (bloqueado) | 1.000 | 0,390 | 0,482 | 0,897 | 0,890 |

Histórico de validación por etapa (n=287, T=1):

| Etapa | n | MAE | RMSE | Pearson | Spearman |
|---|---:|---:|---:|---:|---:|
| Stage 1 (época 1, 270 pasos) | 287 | 0,406 | 0,498 | 0,890 | 0,892 |
| Stage 2 (época 2, 270 pasos) | 287 | 0,396 | 0,477 | 0,898 | 0,898 |
| Stage 3 (época 3, 270 pasos) | 287 | 0,401 | 0,482 | 0,897 | 0,896 |

Nota: la model card declara en el texto de selección un MAE medio de validación de 0,389 para la época 3 frente a 0,394 para la época 2, cifras que no coinciden exactamente con el `validation_history` detallado (0,401 y 0,396 respectivamente). Se reproducen ambos datos tal como aparecen. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un transformer denso de 9B, en FP16 se sitúa en torno a 18-20 GB y en cuantización de 4 bits en torno a 6-7 GB, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 9B en FP16 no cabe en GPUs de 24 GB sin cuantización, y en 4 bits podría caber en RTX 3090/4090, pero no hay datos del autor.
- Opciones de despliegue: el autor documenta únicamente la carga vía `jev.model.DecisionModel.load` con los ficheros `model.json`, `head.pt`, `temperature.json` y `adapter/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. El artefacto es un adaptador LoRA de nicho para una tarea de regresión léxica concreta, por lo que las alternativas naturales serían otros adaptadores entrenados sobre el mismo dataset WorryWords o sobre el mismo modelo base ZefanCai/Open-Jev-9B, pero no se dispone de datos de esos posibles comparadores.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-Jev-9B-reward-lora-v2-NRC | 9B (base) + LoRA r8 | 4.096 | Rating de palabras 1-7 | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está ajustado exclusivamente para puntuar palabras individuales en la dimensión *reward* del dataset WorryWords; no debe esperarse comportamiento de chat, generación de texto ni razonamiento general.
- Riesgo de alucinación no evaluado en el sentido habitual: al ser un regresor escalar, el riesgo relevante es de predicciones mal calibradas fuera de la distribución de entrenamiento, no de texto inventado.
- La temperatura calibrada (0,8817) no se aplica en la evaluación reportada (T=1); en producción habría que decidir explícitamente si usarla, lo que alteraría las métricas.
- Idiomas soportados no documentados; el dataset WorryWords es presumiblemente en inglés, pero no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base ZefanCai/Open-Jev-9B y Qwen/Qwen3.5-9B tienen sus propias condiciones que deben verificarse por separado.
- Inconsistencia menor entre las cifras de validación citadas en el texto de selección y el `validation_history` detallado; conviene tratar las métricas de validación con cautela.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente por terceros.
- Tamaño del repo reportado como 0.0 GB, lo que sugiere que los pesos del adaptador pueden no estar completamente subidos o que el cálculo es aproximado; verificar antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/jaiyu/Open-Jev-9B-reward-lora-v2-NRC
- Modelo base: https://huggingface.co/ZefanCai/Open-Jev-9B
- Modelo original Qwen3.5-9B (revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`): https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
