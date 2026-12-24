# GlucoseDao/DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42

## Resumen

DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42 es un checkpoint de series temporales para glucemia desarrollado por GlucoseDAO mediante ajuste fino del modelo base hitachi-nlp/citras-fm. El modelo resuelve dos tareas con los mismos pesos: relleno de huecos (inpainting) en lecturas de monitorizacion continua de glucosa (CGM) usando la glucosa posterior al hueco, y prediccion hacia delante (forecasting) usando solo el historial previo. Trabaja con ventanas de 120 horas de historial y hasta 116 horas posteriores al hueco, y acepta como entrada glucosa, insulina y carbohidratos en gramos.

La relevancia de este checkpoint concreto (variante W34.2) radica en que se entreno exclusivamente con el conjunto MetaboNet, sin exponerlo a personas de iLet ni de AI-READI. Por ello, sus metricas sobre iLet constituyen la referencia de transferencia a personas no vistas dentro de la familia dual-mode. Emplea un learning rate de 3e-5, semilla 42, mascaras conjuntas de hueco interior y prediccion hacia delante al 50 %, y ocho epocas de 3.000 actualizaciones. Se distribuye como paquete ONNX para inferencia; no cuenta con licencia ni idiomas declarados, y el autor lo califica como artefacto privado de investigacion, no apto para decisiones clinicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer para series temporales (CITRAS-FM), modalidad dual inpainting/forecasting con mascara conjunta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 horas de historial previo al hueco y hasta 116 horas posteriores |
| Tipos de cuantizacion | no disponible (paquete ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (tarea numérica de series temporales, sin idioma natural asociado) |
| Licencia | no disponible (el autor indica "private research artifact") |
| Formato de pesos | ONNX (model.onnx, onnx_meta.json, escaladores y entradas de ejemplo) |

## Arquitectura y entrenamiento

El modelo parte de hitachi-nlp/citras-fm y se ajusta mediante la version propia de GlucoseDAO entrenada con carbohidratos (R.8a). La innovacion principal es el modo dual con mascaras conjuntas: durante el entrenamiento se muestran partes iguales de mascaras de hueco interior (inpainting) y de prediccion hacia delante, y la mitad de las ventanas de prediccion incluyen carbohidratos anunciados. Los carbohidratos se introducen en gramos; las comidas etiquetadas solo con etiqueta se convierten con el mapeo fijo de 20, 40 y 65 g.

El ajuste fino de W34.2 se realizo solo sobre MetaboNet, con learning rate 3e-5, semilla 42 y ocho epocas de 3.000 actualizaciones. No incorpora cabeza refinadora adicional (a diferencia de la variante W38.7) ni ha visto datos de iLet ni de AI-READI. El grafico ONNX se verifico frente a PyTorch sobre entradas sinteticas, en ventanas con observaciones posteriores al hueco y con esas observaciones ocultas; esa comprobacion valida la conversion, no el rendimiento. Las entradas de inpainting se obtienen con `metabonet.inpaint_models.featurize`, y el grafico usa las observaciones posteriores al hueco si se le proporcionan: con ellas actua como inpaintor y sin ellas como forecaster.

## Capacidades

- Relleno de huecos en series de CGM (inpainting): reconstruye un tramo oculto de glucosa usando la glucosa posterior al hueco, la insulina y los carbohidratos.
- Prediccion hacia delante (forecasting): estima el mismo tramo usando solo el historial previo, con el origen conservado y los valores posteriores de glucosa y tratamientos ocultos.
- Prediccion hacia delante con carbohidratos anunciados: variante en la que se informan los gramos de carbohidratos futuros.
- Modo dual con los mismos pesos: un unico checkpoint sirve ambas tareas segun se aporten o no observaciones posteriores al hueco.
- Entrada multimodal numerica: glucosa de CGM, insulina y carbohidratos en gramos (con conversion fija de comidas etiquetadas a 20, 40 y 65 g).
- Horizonte de trabajo: 120 horas de historial previo y hasta 116 horas posteriores al hueco.
- Inferencia en ONNX: incluye `model.onnx`, metadatos, escaladores y entradas de ejemplo.
- No se documentan capacidades de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Relleno de huecos en registros de CGM para investigacion: cuando un sensor pierde lecturas durante horas, el modelo reconstruye ese tramo a partir de la glucosa posterior, la insulina y los carbohidratos, lo que permite recuperar series completas para analisis retrospectivos.
- Evaluacion de transferencia a personas no vistas: al no haberse entrenado con iLet ni AI-READI, sus metricas sobre iLet sirven como referencia honesta de generalizacion dentro de la familia dual-mode.
- Prediccion a corto y medio plazo con historial de cinco dias: a partir de 120 horas de glucosa, insulina y carbohidratos, el modelo proyecta hasta 116 horas hacia delante, util para estudios de planificacion terapeutica en entorno de investigacion.
- Prediccion con comidas planificadas: la modalidad con carbohidratos anunciados permite incorporar los gramos previstos de una comida para estimar la evolucion glucémica posterior.
- Comparacion de variantes de la familia dual-mode: W34.2 se usa como linea base sin adaptacion a personas conocidas frente a W38.2 (mejor inpainting) y W38.7 (mejor forecasting con cabeza refinadora).
- Integracion en pipelines de investigacion sobre metabolismo: al distribuirse como ONNX, puede ejecutarse en entornos sin PyTorch y alimentar flujos de analisis de GlucoSuite/MetaboNet.
- Auditoria de conversion de modelos: el grafico ONNX verificado frente a PyTorch permite reproducir la comprobacion de equivalencia en ventanas con y sin observaciones posteriores.

## Benchmarks y rendimiento

Metricas internas declaradas por el autor sobre el par iLet corregido (3.173 origenes de 88 personas), MARD en porcentaje promediado en los puntos de 30, 60, 90 y 120 minutos (menor es mejor). Semilla unica, sin estimacion de incertidumbre pareada; diferencias inferiores a unos 0,03 MARD se consideran ruido de repeticion.

| Modelo | Inpainting MARD (iLet) | Forward estricto MARD (iLet) | Forward con carbohidratos anunciados (iLet) | Personas iLet vistas en entrenamiento |
|---|---|---|---|---|
| W34.2 (este modelo) | 8.71 | 18.86 | 18.84 | No (modelo de persona no vista) |
| W38.2 | 7.21 | 18.84 | 18.69 | Si (otros periodos de las mismas personas) |
| W38.7 | 7.35 | 18.55 | 18.41 | Si (otros periodos de las mismas personas) |

Segun el autor, estas cifras son lecturas internas, no puntuaciones de tablero en vivo. W34.2 es el peor inpaintor de los tres, pero el unico con cifras iLet libres de adaptacion a personas conocidas.

## Requisitos de hardware

- VRAM estimada: no disponible (el numero de parametros no se documenta).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; el paquete ONNX sugiere ejecucion en CPU o GPU via runtime ONNX, pero no se especifican requisitos.
- Opciones de despliegue: runtime ONNX (paquete `model.onnx`, `onnx_meta.json`, escaladores y entradas de ejemplo descritos en ONNX.md); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Tamano del repositorio en Hugging Face: 0.0 GB declarado.

## Comparativa con modelos similares

| Modelo | Origen | Datos de entrenamiento | Cabeza extra | Inpainting MARD (iLet) | Forward estricto MARD (iLet) | Forward con carbohidratos (iLet) | iLet visto |
|---|---|---|---|---|---|---|---|
| W34.2 | R.8a (CITRAS-FM con carbohidratos) | MetaboNet solo | No | 8.71 | 18.86 | 18.84 | No |
| W38.2 | W37.2 (joint CITRAS-FM mixto previo) | MetaboNet 72 %, iLet 3 %, AI-READI 25 % | No | 7.21 | 18.84 | 18.69 | Si |
| W38.7 | W37.3b (CITRAS-FM con refiner head) | MetaboNet 65 %, iLet 10 %, AI-READI 25 % | Si (convolucion global/local y atencion de canal) | 7.35 | 18.55 | 18.41 | Si |
| hitachi-nlp/citras-fm (base) | Modelo original de Hitachi | no disponible | No | no disponible | no disponible | no disponible | no disponible |

Criterio de eleccion segun el autor: W34.2 es la cifra honesta para personas nunca vistas; W38.2 rellena huecos mejor y mantiene la mezcla poblacional mas cercana al conjunto general; W38.7 predice mejor pero es el mas complejo de servir por la cabeza refinadora. W38.2 y W38.7 quedan dentro del ruido en una regla equilibrada que pondera ambas tareas por igual.

## Limitaciones y advertencias

- Licencia no disponible: el autor lo describe como artefacto privado de investigacion, por lo que el uso comercial no esta autorizado de forma explicita.
- No es un dispositivo medico ni debe usarse para decisiones clinicas.
- Metricas con una sola semilla y sin estimacion de incertidumbre pareada; diferencias inferiores a unos 0,03 MARD son ruido de repeticion.
- Las cifras de iLet de W34.2 son de persona no vista, pero las de W38.2 y W38.7 miden adaptacion a personas conocidas, no transferencia; no son directamente comparables.
- Entrenado solo con MetaboNet: el comportamiento en otras cohortes (iLet, AI-READI) es transferencia no vista y puede degradarse.
- La conversion ONNX solo se verifico frente a PyTorch sobre entradas sinteticas; no valida el rendimiento predictivo.
- El grafico usa las observaciones posteriores al hueco si se le proporcionan; para pronosticar hay que ocultarlas explicitamente.
- Conversion de comidas etiquetadas a carbohidratos mediante mapeo fijo de 20, 40 y 65 g: aproximacion que introduce error en la entrada.
- No se documentan sesgos, idiomas, cuantizaciones ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42
- Modelo base CITRAS-FM: https://huggingface.co/hitachi-nlp/citras-fm
- Instrucciones ONNX: https://huggingface.co/GlucoseDao/DUAL_MODE-CITRAS-FM-W34.2-120h_past-116h_post-jointmask-carbgrams-s42/blob/main/ONNX.md
- Perfil del autor: https://huggingface.co/GlucoseDao
