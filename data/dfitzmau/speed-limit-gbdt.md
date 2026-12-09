# dfitzmau/speed-limit-gbdt

## Resumen

`dfitzmau/speed-limit-gbdt` es un repositorio de modelo de Hugging Face que contiene el champion de un proyecto de prediccion de impacto de limites de velocidad en carreteras europeas. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de un booster de LightGBM (gradient-boosted decision trees) entrenado para predecir la velocidad media observada (km/h) en un tramo de carretera dada una propuesta de limite de velocidad publicado. El autor es dfitzmau y el repositorio se publica bajo licencia MIT.

El modelo se sirve mediante una aplicacion Gradio incluida en el propio repositorio, que carga tres artefactos: el booster en texto plano (`model.txt`), el escalador ajustado en entrenamiento (`scaler.json`) y un fichero de metadatos con version, run ID y MAE de desarrollo y test (`model_metadata.json`). Al ser un arbol potenciado, la inferencia se ejecuta en CPU y no requiere GPU, lo que permite desplegarlo en el tier gratuito de Hugging Face Spaces.

La relevancia de esta ficha es acotada: el propio autor advierte en la model card que el modelo actual esta entrenado sobre fixtures sinteticos, por lo que las predicciones demuestran la ruta de servicio extremo a extremo y no el comportamiento real de la carretera. No hay informacion sobre arquitectura de red neuronal, parametros, contexto ni idiomas, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted decision trees (LightGBM) |
| Parametros totales | no disponible (no es un modelo neuronal; numero de arboles y hojas no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, una fila por tramo de carretera) |
| Tipos de cuantizacion | no disponible (el booster se guarda como modelo de texto plano de LightGBM) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `model.txt` (booster LightGBM en texto plano), `scaler.json`, `model_metadata.json` |

## Arquitectura y entrenamiento

La arquitectura es un conjunto de arboles de decision potenciados por gradiente implementado con LightGBM. El modelo recibe caracteristicas tabulares de un tramo de carretera, procesadas por un pipeline de features (`features.py`, vendorizado sin dependencias desde el repositorio del proyecto) y normalizadas con un escalador ajustado durante el entrenamiento (`scaler.json`), y devuelve una prediccion de velocidad media observada en km/h bajo un limite de velocidad propuesto.

El entrenamiento se realizo sobre fixtures sinteticos, segun la advertencia explicita de la model card. No se especifican el numero de muestras, la composicion del dataset, el numero de arboles, la profundidad, la tasa de aprendizaje ni si hubo ajuste de hiperparametros mas alla de la seleccion del champion por el pipeline de entrenamiento continuo del proyecto. Los metadatos de procedencia (version, run ID, MAE de desarrollo y test) se almacenan en `model_metadata.json`, pero sus valores no se reproducen en la informacion disponible. La model card menciona un futuro GraphSAGE (red neuronal de grafos) que requerira GPU y que se integraria mediante el decorador `@spaces.GPU`, actualmente comentado en `app.py`.

## Capacidades

- Prediccion de velocidad media observada (km/h) en un tramo de carretera bajo un limite de velocidad propuesto.
- Puntuacion de una unica fila de caracteristicas tabulares por inferencia (no procesa texto ni secuencias).
- Carga de artefactos desde un repositorio de modelos de Hugging Face mediante `huggingface_hub`, configurable con la variable de entorno `HF_MODEL_REPO`.
- Soporte de ejecucion local apuntando `MODEL_DIR` a una exportacion local.
- Interfaz Gradio para entrada manual de caracteristicas y visualizacion de la prediccion.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento.
- No dispone de vision, audio ni generacion de texto.

## Casos de uso

- Demostracion de la ruta de servicio extremo a extremo: el repositorio sirve como ejemplo funcional de como exportar un champion de LightGBM, publicarlo en el Hub y cargarlo desde una app Gradio en el tier gratuito de CPU. Util para equipos que quieran replicar el patron con sus propios modelos tabulares.
- Evaluacion de politicas de limites de velocidad en fase de prototipo: dado un tramo con caracteristicas conocidas, el modelo estima la velocidad media esperada bajo un limite propuesto, lo que permite comparar escenarios antes de disponer de datos reales.
- Pruebas de integracion de pipelines de entrenamiento continuo: los metadatos de procedencia (version, run ID, MAE) permiten verificar que el champion promocionado es el esperado en cada despliegue.
- Validacion de pipelines de features en produccion: `features.py` vendorizado sin dependencias permite comprobar que las features online coinciden con las de entrenamiento mediante el escalador persistido.
- Docencia y formacion en MLOps: el repositorio ilustra el ciclo exportar, publicar, cargar y servir para un modelo de arboles, con separacion clara entre artefactos de modelo y codigo de aplicacion.
- Base para la futura extension con GraphSAGE: la estructura de la app ya contempla el camino ZeroGPU para cuando se incorpore la red neuronal de grafos, lo que facilita la migracion sin reescribir la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que `model_metadata.json` contiene MAE de desarrollo y test, pero no reproduce sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es un arbol potenciado y se ejecuta en CPU.
- GPU recomendadas: ninguna. La model card indica explicitamente que el Space no usa ZeroGPU porque el champion es un arbol de CPU.
- Cabe en cualquier CPU consumer; el tier gratuito de Hugging Face Spaces es suficiente segun el autor.
- Opciones de despliegue: aplicacion Gradio incluida en el repositorio (`app.py`), ejecutable localmente con `MODEL_DIR=./deploy/hf_space/model python deploy/hf_space/app.py`, o desplegable como Space en Hugging Face.
- Latencia y throughput estimados: no disponibles. Al ser un modelo tabular de una sola fila por inferencia, la latencia esperada es del orden de milisegundos en CPU, pero no se aportan mediciones.
- Dependencias: `gradio` sin version fijada (gestionado por Spaces) mas dependencias de inferencia fijadas en `requirements.txt`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (predictores tabulares de velocidad o de cumplimiento de limites de velocidad) ni datos de rendimiento que permitan una comparacion fundamentada.

## Limitaciones y advertencias

- El modelo esta entrenado sobre fixtures sinteticos: las predicciones demuestran la ruta de servicio, no el comportamiento real de la carretera. No debe usarse para decisiones de politica vial o de seguridad sin reentrenamiento con datos reales.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades generativas.
- No hay informacion publicada sobre sesgos, composicion del dataset de entrenamiento ni cobertura geografica real dentro de Europa.
- Riesgo de extrapolacion: al ser un modelo tabular entrenado con datos sinteticos, las predicciones fuera del rango de features visto en entrenamiento pueden ser poco fiables.
- La licencia MIT permite uso comercial, pero la ausencia de validacion con datos reales desaconseja su uso en produccion sin un proceso de validacion propio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- La fecha de creacion y actualizacion del repositorio (2026-12-08) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de los artefactos antes de reutilizarlos.
- No se especifican los valores de MAE de desarrollo y test, por lo que no es posible evaluar la calidad predictiva a partir de la informacion disponible.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/dfitzmau/speed-limit-gbdt
- Documentacion de LightGBM: https://lightgbm.readthedocs.io/
- Documentacion de Gradio: https://www.gradio.app/docs
- Documentacion de `huggingface_hub`: https://huggingface.co/docs/huggingface_hub
- ZeroGPU de Hugging Face Spaces: https://huggingface.co/docs/hub/spaces-zerogpu
