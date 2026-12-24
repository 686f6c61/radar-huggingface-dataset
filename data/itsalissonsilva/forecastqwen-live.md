# itsalissonsilva/ForecastQwen-Live

## Resumen

ForecastQwen-Live es un repositorio de evaluacion publicado por itsalissonsilva que contiene las predicciones guardadas y el evaluador usado para medir el rendimiento de Qwen3.5-9B en un conjunto congelado de 256 preguntas binarias de ForecastBench. No es un modelo entrenado desde cero, sino un artefacto de investigacion que documenta experimentos de forecasting probabilistico con LLMs, incluyendo una comparativa frente al estudio previo ForecastGemma y frente a un prior de mercado congelado.

El repositorio se centra en la calibracion de probabilidades: evalua el Brier score y el log score brutos y tras aplicar un ajuste de calibracion entrenado con 55 preguntas de validacion separadas. El resultado principal del estudio es que la calibracion empeora ambos scores de Qwen3.5-9B en el conjunto de test, y que el prior de mercado congelado obtiene mejores metricas que el modelo.

La relevancia actual del artefacto reside en su utilidad metodologica para investigadores que quieran reproducir evaluaciones de forecasting con LLMs, reutilizar el evaluador o auditar el pipeline de snapshots de preguntas de ForecastBench, todo bajo una especificacion de revision fijada del checkpoint base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de evaluacion, no de pesos) |
| Parametros totales | no disponible (el checkpoint evaluado es Qwen3.5-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible en la model card; los snapshots de preguntas de ForecastBench son CC BY-SA 4.0 |
| Formato de pesos | no aplica; contiene evaluation.json y evaluate_forecast_qwen.py |

## Arquitectura y entrenamiento

El repositorio no incluye pesos ni entrena un modelo propio. Su objeto es evaluar el checkpoint base Qwen3.5-9B en la revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a` sobre 256 preguntas resueltas de ForecastBench. Cada prompt proporciona la fecha de pronostico como corte de informacion e incluye una probabilidad de mercado de YES con su propia fecha de congelacion. Se desactiva el modo thinking y se normalizan las puntuaciones del modelo sobre los dos tokens permitidos (`1` para YES y `0` para NO); la probabilidad bruta es la masa normalizada asignada a YES.

El pipeline completo se reproduce con `evaluate_forecast_qwen.py`, que carga el checkpoint fijado y recupera los snapshots originales de validacion y test desde el repositorio ForecastGemma. Depende de CUDA, PyTorch, Transformers con soporte para Qwen3.5, Accelerate, NumPy, PyArrow y huggingface-hub, y genera un informe local. Las preguntas provienen de ForecastBench (Karger et al., ICLR 2025) y se conservan bajo CC BY-SA 4.0 con sus referencias originales.

## Capacidades

- Evaluacion de predicciones binarias (YES/NO) sobre preguntas de forecasting con fecha de corte de informacion.
- Normalizacion de la distribucion de salida del modelo sobre dos tokens permitidos.
- Calculo de Brier score y log score para evaluacion probabilistica.
- Aplicacion de una funcion de calibracion ajustada en un conjunto de validacion de 55 preguntas.
- Desactivacion del modo thinking del checkpoint para producir una probabilidad directa.
- Reproduccion completa del pipeline con un script y un fichero `evaluation.json` con IDs de pregunta, probabilidades, IDs de ajuste de calibracion y puntuaciones exactas.
- Comparacion directa entre condiciones: Qwen3.5-9B bruto, Qwen3.5-9B calibrado, Gemma adaptado calibrado y prior de mercado congelado.

## Casos de uso

- Reproducir el estudio original sobre el conjunto congelado de ForecastBench: ejecutar `evaluate_forecast_qwen.py` con el checkpoint fijado de Qwen3.5-9B y verificar que los valores de `evaluation.json` se obtienen de forma determinista gracias a la revision fijada.
- Auditar metodologias de calibracion en forecasting con LLMs: comparar el efecto del ajuste sobre Brier score y log score en train (validacion) y test, tal como muestra la tabla del repositorio.
- Reutilizar el evaluador como base para nuevos modelos: cambiar el checkpoint y mantener las mismas puntuaciones de referencia frente a Qwen3.5-9B y el prior de mercado para obtener comparaciones homogeneas.
- Integrar ForecastBench como benchmark en un pipeline de investigacion: los snapshots de preguntas permiten evaluar nuevos LLMs frente a un baseline de mercado congelado.
- Estudiar la incertidumbre del propio estimador: el caso documenta efectos de sobreajuste de la calibracion con solo 55 preguntas de validacion frente a 256 de test.
- Enriquecer un benchmark interno de evaluacion con un subset pequeno y de dominio especifico (preguntas binarias con fechas de corte) sin requerir predicciones ex-post.

## Benchmarks y rendimiento

Resultados publicados en el repositorio sobre 256 preguntas resueltas en test:

| Condicion | Brier score (menor es mejor) | Log score (menor es mejor) |
|---|---:|---:|
| Qwen3.5-9B, bruto | 0.15076 | 0.48045 |
| Qwen3.5-9B, calibrado | 0.15770 | 0.50338 |
| Gemma adaptado, calibrado | 0.15833 | 0.49507 |
| Prior de mercado congelado | 0.10156 | 0.32981 |

La calibracion empeora ambos scores de Qwen3.5-9B en el holdout. El prior de mercado congelado obtiene el mejor Brier y log score de la comparativa.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio; depende del checkpoint Qwen3.5-9B usado (tamano no especificado en la informacion disponible) y del motor de inferencia.
- GPU recomendadas: el autor indica ejecucion con CUDA, por lo que se requiere GPU NVIDIA; no se especifican modelos concretos.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no se listan; el script referencia PyTorch, Transformers con soporte Qwen3.5, Accelerate, NumPy, PyArrow y huggingface-hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo o artefacto | Parametros | Contexto | Rendimiento en test (Brier) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForecastQwen-Live (evaluacion de Qwen3.5-9B) | 9B en el checkpoint evaluado (revision fijada) | no disponible | 0.15076 bruto / 0.15770 calibrado | no disponible | Hugging Face |
| Adapted Gemma (calibrado, referencia del propio estudio) | no disponible | no disponible | 0.15833 | no disponible | ForecastGemma, Hugging Face |
| Prior de mercado congelado | no es un LLM | no aplica | 0.10156 | no disponible | snapshot de ForecastBench (CC BY-SA 4.0) |

No se han publicado comparaciones con otros modelos en la informacion disponible mas alla de las tres alternativas incluidas en la tabla del repositorio.

## Limitaciones y advertencias

- No es un modelo entrenado ni fine-tuneado: no incluye pesos ni configura innovaciones arquitectonicas; su utilidad es exclusivamente de evaluacion y reproduccion.
- Licencia del repositorio no disponible en la model card; los snapshots de preguntas provienen de ForecastBench bajo CC BY-SA 4.0, con obligaciones de compartir-al-igual y atribucion.
- Los pronosticos se generaron retrospectivamente sobre snapshots guardados de las preguntas, lo que limita la validez como evaluacion prospectiva.
- El ajuste de calibracion se estimo con solo 55 preguntas de validacion y empeoro los scores en el holdout, lo que indica riesgo de sobreajuste.
- La comparativa muestra que el prior de mercado congelado supera al modelo, por lo que el artefacto no demuestra ventaja predictiva de Qwen3.5-9B frente a una referencia trivial.
- Solo hay soporte documentado en ingles y un unico tamano de modelo evaluado (9B); no se reportan resultados con otros tamanos ni idiomas.
- La evaluacion fija una revision concreta del checkpoint de Qwen; otros checkpoints o cuantizaciones pueden dar resultados distintos.
- No consta informacion sobre sesgos del modelo subyacente ni sobre alucinaciones en este formato de preguntas binarias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/itsalissonsilva/ForecastQwen-Live
- Checkpoint evaluado (Qwen3.5-9B): https://huggingface.co/Qwen/Qwen3.5-9B
- Estudio previo ForecastGemma: https://huggingface.co/itsalissonsilva/forecastgemma-interp
- Snapshot de preguntas de ForecastGemma: https://huggingface.co/itsalissonsilva/forecastgemma-interp/tree/dd19d55cdc321a444e55956f36ffcfcc2a3dfc1f/forecastbench_2026_data
- Repositorio de ForecastBench: https://github.com/forecastingresearch/forecastbench-datasets
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
