# GlucoseDao/DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42

## Resumen

DUAL_MODE-CITRAS-FM-W34.2 es un checkpoint de la familia CITRAS-FM, una red neuronal para series temporales de glucosa desarrollada por GlucoseDao. El modelo aborda dos tareas con los mismos pesos: el relleno de huecos (inpainting) en lecturas de monitorizacion continua de glucosa (CGM) usando la glucosa posterior al hueco, y la prediccion hacia delante (forecasting) a partir unicamente del pasado. Trabaja con 120 horas de historia previa al hueco y hasta 116 horas posteriores, y admite carbohidratos anunciados en gramos como entrada.

W34.2 es un ajuste fino con mascara conjunta (joint-mask) partiendo de R.8a, el inpainter CITRAS entrenado con carbohidratos, y se entreno exclusivamente sobre MetaboNet, con una tasa de aprendizaje de 3e-5, semilla 42 y ocho epocas de 3.000 actualizaciones. No vio nunca a las personas de iLet ni de AI-READI, por lo que sus puntuaciones en iLet constituyen la referencia de persona no vista dentro de la familia dual-mode.

Su relevancia es metodologica: frente a sus hermanos W38.2 y W38.7, que si entrenaron con periodos de las mismas personas de iLet, W34.2 ofrece la unica cifra libre de adaptacion a personas conocidas, aunque sea el peor inpainter de los tres (MARD de 8,71 en iLet). Se distribuye como artefacto de investigacion privado, en formato ONNX y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CITRAS-FM, red para series temporales (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 120 h de historia antes del hueco y hasta 116 h despues |
| Tipos de cuantizacion | no disponible (bundle ONNX en precision original) |
| Idiomas soportados | no disponible (modelo numerico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`, `onnx_meta.json`, escaladores y entradas de ejemplo) |

## Arquitectura y entrenamiento

CITRAS-FM es una red unica entrenada para dos tareas con los mismos pesos. La inpainting rellena un tramo oculto de lecturas CGM apoyandose en la glucosa posterior al hueco; el forecasting hacia delante predice ese mismo tramo solo con el pasado, conservando el origen y ocultando toda glucosa y tratamiento posteriores. Existe una tercera modalidad, forecasting con carbohidratos anunciados. Durante el entrenamiento el modelo ve partes iguales de mascaras hacia delante y de huecos interiores, y la mitad de las ventanas hacia delante con carbohidratos anunciados. Los carbohidratos se introducen en gramos; las comidas etiquetadas solo con etiqueta se convierten con un mapeo fijo de 20, 40 y 65 g.

W34.2 parte de R.8a (CITRAS-FM reentrenado con gramos de carbohidrato) y se ajusta con mascara conjunta unicamente sobre MetaboNet, con tasa de aprendizaje 3e-5, semilla 42 y ocho epocas de 3.000 actualizaciones. No incorpora cabeza refinadora adicional. La conversion a ONNX se verifico contra PyTorch con entradas sinteticas, incluyendo ventanas con observaciones posteriores al hueco y con esas observaciones ocultas; esa comprobacion mide solo la precision de la conversion. Las entradas de inpainting provienen de `metabonet.inpaint_models.featurize`, y el grafo sigue usando las observaciones posteriores al hueco cuando se le proporcionan, de modo que darselas lo convierte en inpainter y omitirlas lo convierte en forecaster.

## Capacidades

- Inpainting de tramos ocultos de lecturas CGM usando la glucosa posterior al hueco.
- Forecasting hacia delante desde el pasado, sin informacion posterior al origen.
- Forecasting hacia delante con carbohidratos anunciados en gramos.
- Conversion de comidas etiquetadas solo con etiqueta mediante el mapeo fijo de 20, 40 y 65 g.
- Manejo de ventanas de hasta 120 h de historia y 116 h posteriores al hueco.
- Ejecucion en ONNX con bundle autocontenido (grafo, metadatos, escaladores y entradas de ejemplo).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: la entrada es exclusivamente numerica (series temporales de glucosa y tratamientos).

## Casos de uso

- Relleno de huecos en registros CGM retrospectivos: dado un tramo perdido por fallo de sensor o desconexion, el modelo reconstruye las lecturas usando la glucosa posterior, adecuado para limpiar cohortes de investigacion antes del analisis estadistico.
- Prediccion a corto y medio plazo en estudios observacionales: con solo el pasado, genera la trayectoria esperada de glucosa hasta 116 h, util para analisis contrafactuales sin fuga de informacion futura.
- Evaluacion de transferencia a personas no vistas: al no haber entrenado con iLet ni AI-READI, sirve como referencia honesta para medir la generalizacion de la familia dual-mode antes de desplegar variantes adaptadas.
- Simulacion con anuncio de comidas: la modalidad con carbohidratos anunciados permite estudiar escenarios "que pasaria si se anuncia una comida de X gramos" en pipelines de investigacion metabolica.
- Benchmarking interno de modelos de glucosa: sus MARD en iLet (8,71 inpainting; 18,86 forward estricto) proporcionan una linea base reproducible con semilla fija para comparar futuros checkpoints.
- Preprocesado en pipelines ONNX: al ejecutarse como grafo ONNX con escaladores incluidos, puede integrarse en flujos de inferencia por lotes sobre cohorts CGM sin dependencia de PyTorch en produccion.

## Benchmarks y rendimiento

Resultados internos sobre el par iLet corregido (3.173 origenes de 88 personas), MARD en porcentaje promediado sobre los puntos de 30, 60, 90 y 120 minutos. Menor es mejor. Cada modelo usa una sola semilla y no hay estimacion de incertidumbre pareada; diferencias por debajo de 0,03 MARD se consideran ruido de repeticion.

| Metrica (iLet) | W34.2 | W38.2 | W38.7 |
|---|---|---|---|
| Inpainting MARD | 8,71 | 7,21 | 7,35 |
| Forward estricto MARD | 18,86 | 18,84 | 18,55 |
| Forward con carbohidratos anunciados | 18,84 | 18,69 | 18,41 |
| Personas iLet vistas en entrenamiento | no | si (otros periodos) | si (otros periodos) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni resultados en tableros externos en vivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio figura como 0.0 GB y no se declara el numero de parametros).
- GPU recomendadas: no disponible; al ser un grafo ONNX de series temporales, es probable que quepa en GPU consumer, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: ONNX Runtime (formato nativo del bundle); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Origen | Personas de entrenamiento | Inpainting MARD (iLet) | Forward estricto MARD (iLet) | Arquitectura extra | Licencia |
|---|---|---|---|---|---|---|
| W34.2 | R.8a (CITRAS-FM con carbohidratos) | MetaboNet solo | 8,71 | 18,86 | ninguna | no disponible |
| W38.2 | W37.2 (joint CITRAS-FM mixto) | MetaboNet 72 %, iLet 3 %, AI-READI 25 % | 7,21 | 18,84 | ninguna | no disponible |
| W38.7 | W37.3b (CITRAS-FM con refiner) | MetaboNet 65 %, iLet 10 %, AI-READI 25 % | 7,35 | 18,55 | cabeza refinadora global/local + channel-attention | no disponible |

Segun el autor, W38.2 y W38.7 quedan dentro del ruido en una regla equilibrada que pondera ambas tareas por igual, por lo que ninguno es claramente superior. W34.2 es el unico con puntuaciones iLet libres de adaptacion a personas conocidas. No se conocen otros modelos comparables fuera de esta familia en la informacion disponible.

## Limitaciones y advertencias

- Es el peor inpainter de los tres checkpoints (8,71 frente a 7,21 y 7,35 de MARD en iLet).
- Los MARD son lecturas internas, no puntuaciones de tableros en vivo, y provienen de una sola semilla sin estimacion de incertidumbre pareada.
- El forecasting estricto ronda 18,8 MARD, muy por encima del inpainting: la prediccion sin informacion futura es sustancialmente menos precisa.
- Entrenado solo con MetaboNet; su comportamiento en poblaciones con distinta distribucion (iLet, AI-READI) no esta validado mas alla de la evaluacion de referencia.
- Las comidas etiquetadas solo con etiqueta se convierten con un mapeo fijo (20, 40, 65 g), lo que introduce aproximacion en la entrada de carbohidratos.
- El grafo ONNX usa las observaciones posteriores al hueco si se le proporcionan; un uso descuidado de las entradas puede convertir inadvertidamente un forecasting en un inpainting con fuga de informacion futura.
- Licencia no declarada: no hay autorizacion explicita de uso comercial.
- Artefacto de investigacion privado; no es un dispositivo medico y no debe usarse para decisiones clinicas.
- No hay datos publicados sobre sesgos poblacionales, riesgo de alucinacion (no aplica en sentido generativo) ni limites de idioma.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42
- Instrucciones de ejecucion ONNX: ONNX.md dentro del repositorio de Hugging Face
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
