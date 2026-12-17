# itsalissonsilva/ForecastQwen-Live

## Resumen

ForecastQwen-Live es un repositorio de evaluación congelada (frozen evaluation) que publica el autor itsalissonsilva sobre el modelo Qwen3.5-9B aplicado a la predicción binaria de preguntas de ForecastBench. No es un modelo nuevo ni un ajuste fino: el repositorio guarda las predicciones, el evaluador y los resultados de una evaluación retrospectiva sobre 256 preguntas resueltas, con 55 preguntas de validación separadas para calibrar.

La relevancia del artefacto es metodológica: compara el rendimiento de Qwen3.5-9B (en crudo y calibrado) contra un Gemma adaptado y contra un prior de mercado congelado, midiendo Brier score y log score. El resultado principal es que la calibración empeoró ambas métricas de Qwen en el conjunto de test y que el prior de mercado congelado obtuvo las mejores puntuaciones.

El repositorio incluye `evaluation.json` con identificadores de pregunta, probabilidades y puntuaciones exactas, además de `evaluate_forecast_qwen.py` para reproducir la evaluación con CUDA, PyTorch, Transformers con soporte para Qwen3.5, Accelerate, NumPy, PyArrow y huggingface-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio evalúa el checkpoint base Qwen3.5-9B, cuya arquitectura no se detalla en la información proporcionada) |
| Parametros totales | no disponible (el nombre del checkpoint base indica 9B, sin confirmación en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene predicciones y evaluador, no pesos del modelo) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: es una evaluación congelada de Qwen3.5-9B sobre las mismas preguntas binarias de ForecastBench empleadas en el estudio ForecastGemma. La inferencia utiliza el checkpoint original de Qwen en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

El procedimiento estima la probabilidad de YES a partir de las puntuaciones del modelo para los dos tokens de respuesta, con el modo de razonamiento desactivado (etiquetas think deshabilitadas). Los prompts incluyen contexto de pregunta con fecha y un prior de mercado congelado. La calibración se ajustó con 55 preguntas de validación separadas y se evaluó sobre 256 preguntas de test resueltas. Las predicciones son retrospectivas.

## Capacidades

- Predicción binaria de probabilidad (YES/NO) sobre preguntas de ForecastBench mediante puntuaciones de tokens de respuesta.
- Evaluación reproducible con script propio (`evaluate_forecast_qwen.py`) que fija el checkpoint base y descarga los snapshots originales de validación y test desde el repositorio ForecastGemma.
- Calibración de probabilidades ajustada sobre un conjunto de validación separado.
- Comparación con líneas base: Gemma adaptado calibrado y prior de mercado congelado.
- No se documentan capacidades de generación de texto libre, código, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Evaluación de calibración de modelos de lenguaje en tareas de forecasting: el repositorio permite reproducir el pipeline completo (prompts, puntuaciones de tokens, ajuste de calibración y métricas) para comparar Qwen3.5-9B con otras líneas base.
- Investigación sobre prior de mercado frente a modelos: los resultados muestran que el prior de mercado congelado supera al modelo en Brier y log score, lo que sirve como referencia para diseñar experimentos de forecasting.
- Auditoría de metodología de evaluación: `evaluation.json` expone identificadores de pregunta, probabilidades, identificadores de ajuste de calibración y puntuaciones exactas, útil para verificar cálculos de forma independiente.
- Reproducción en entornos de investigación: el script fijado a una revisión concreta del checkpoint base permite replicar resultados en máquinas con CUDA y el stack PyTorch/Transformers.
- Estudio de calibración negativa: el caso documenta que la calibración empeoró el Brier score (de 0,15076 a 0,15770) y el log score (de 0,48045 a 0,50338), útil como ejemplo de sobreajuste de calibración con pocas muestras de validación.
- Benchmarking de modelos de forecasting binario: las métricas publicadas (Brier y log score) permiten situar a Qwen3.5-9B frente a Gemma adaptado y frente a un prior trivial en el mismo conjunto de preguntas.

## Benchmarks y rendimiento

Resultados publicados en el repositorio sobre 256 preguntas resueltas de test (predicciones retrospectivas):

| Condición | Brier score (menor es mejor) | Log score (menor es mejor) |
|---|---:|---:|
| Qwen3.5-9B, raw | 0,15076 | 0,48045 |
| Qwen3.5-9B, calibrated | 0,15770 | 0,50338 |
| Adapted Gemma, calibrated | 0,15833 | 0,49507 |
| Frozen market prior | 0,10156 | 0,32981 |

La calibración empeoró ambas métricas de Qwen en el holdout y el prior de mercado congelado obtuvo la mejor puntuación en ambas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el script requiere CUDA, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución del script `evaluate_forecast_qwen.py` con PyTorch, Transformers con soporte para Qwen3.5, Accelerate, NumPy, PyArrow y huggingface-hub. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / línea base | Tipo | Brier score | Log score | Licencia |
|---|---|---:|---:|---|
| Qwen3.5-9B, raw | Modelo evaluado | 0,15076 | 0,48045 | no disponible |
| Qwen3.5-9B, calibrated | Modelo evaluado + calibración | 0,15770 | 0,50338 | no disponible |
| Adapted Gemma, calibrated | Línea base del estudio ForecastGemma | 0,15833 | 0,49507 | no disponible |
| Frozen market prior | Línea base trivial | 0,10156 | 0,32981 | no disponible |

No se dispone de comparativas con otros modelos de forecasting fuera de las líneas base del propio estudio.

## Limitaciones y advertencias

- Las predicciones son retrospectivas, no prospectivas; los resultados no garantizan rendimiento en preguntas futuras.
- La calibración empeoró el rendimiento de Qwen3.5-9B en el holdout, lo que sugiere que el ajuste con 55 preguntas de validación no generaliza.
- El prior de mercado congelado supera al modelo en ambas métricas, por lo que el valor añadido del modelo en esta tarea no está demostrado.
- El repositorio no contiene pesos del modelo, solo predicciones y evaluador; no es desplegable como modelo en producción.
- La licencia del repositorio no está disponible, lo que impide confirmar condiciones de uso comercial.
- El idioma declarado es inglés; no hay información sobre otros idiomas.
- El conjunto de test es pequeño (256 preguntas), lo que limita la precisión estadística de las diferencias entre condiciones.
- Las preguntas provienen de ForecastBench bajo CC BY-SA 4.0, con obligaciones de atribución y compartición igual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsalissonsilva/ForecastQwen-Live
- Checkpoint base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Estudio ForecastGemma: https://huggingface.co/itsalissonsilva/forecastgemma-interp
- Snapshot de datos de ForecastBench en el repositorio ForecastGemma: https://huggingface.co/itsalissonsilva/forecastgemma-interp/tree/dd19d55cdc321a444e55956f36ffcfcc2a3dfc1f/forecastbench_2026_data
- Dataset ForecastBench: https://github.com/forecastingresearch/forecastbench-datasets
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
