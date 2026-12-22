# Nanite-Labs/kogumo-femto

## Resumen

Kogumo femto es un modelo fundacional tabular de escala nano (0,40 millones de parametros) desarrollado por Nanite-Labs para tareas de regresion. Deriva de la arquitectura KumoTabular de NVIDIA (arXiv:2611.23001) y su propuesta es el aprendizaje en contexto (in-context learning) sobre tablas: un codificador de tabla comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico forward pass y sin entrenamiento por dataset.

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas a partir de un prior estructural-causal reducido (2-32 columnas), con aumentos de realismo y valores ausentes en la segunda etapa. Su relevancia radica en que permite obtener predicciones probabilisticas (cuantiles 0,01 a 0,99) sobre datos tabulares en CPU o GPU de consumo con tiempos de ajuste e inferencia muy bajos: 26,5 s de ajuste y 11,9 s de inferencia acumulados sobre 222 splits de 13 datasets de TabArena.

Es un checkpoint de la gama mas pequena de la familia Kogumo (micro, nano, pico, femto y zepto), pensado para escenarios donde el coste computacional y el tamano del artefacto son criticos, a costa de un rendimiento ligeramente inferior al de un RandomForest por defecto (geo-RMSE 1,017 frente a RF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ICL tabular con codificador de tabla intercalado (cell d32, 2 etapas de encoder con inducing 32, F8, K3 readout) y transformer ICL de 96 de ancho x 4 capas x 4 cabezas |
| Parametros totales | 0,40 M (400.000) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto (protocolo de evaluacion); entrenado con 256-4096 filas en etapa 2 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint etapa 2) y `stage1.pt` (checkpoint etapa 1), formato PyTorch |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla con atencion inducida intercalada entre columnas y filas, embeddings de celda basados en Fourier agrupado (grupos de 3 columnas), escalado de atencion consciente de longitud (LogScale) y una cabeza de cuantiles de dos capas. El transformer ICL tiene 96 dimensiones de ancho, 4 capas y 4 cabezas de atencion. La prediccion puntual se obtiene como media o mediana de los 99 cuantiles predichos (`q001`..`q099`, niveles 0,01 a 0,99).

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 emplea entre 256 y 4096 filas, 10.000 pasos, tasa 4e-5 y aumentos de realismo activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se usan los optimizadores Muon y AdamW. No se ha realizado RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Regresion tabular con prediccion cuantilica: devuelve 99 cuantiles por fila consultada, lo que permite construir intervalos de prediccion y estimar incertidumbre.
- Aprendizaje en contexto (ICL): no requiere entrenamiento por dataset; basta con proporcionar filas de contexto etiquetadas y filas de consulta sin etiquetar.
- Prediccion puntual derivada de los cuantiles (media o mediana).
- Manejo de valores ausentes y aumentos de realismo incorporados durante el preentrenamiento.
- Soporte de hasta 100 columnas por estimador en la receta de inferencia.
- No dispone de cabeza de clasificacion (solo regresion).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Prediccion de demanda con intervalos de confianza: el modelo devuelve 99 cuantiles por observacion, lo que permite planificar inventario usando percentiles altos (por ejemplo, q090) como escenarios conservadores sin entrenar un modelo por serie.
- Estimacion de precios o valoraciones inmobiliarias en frio: con un conjunto de contexto etiquetado de hasta 4096 filas, el modelo predice el precio de nuevas propiedades en un unico forward pass, sin reentrenamiento.
- Deteccion de anomalias basada en incertidumbre: filas cuya prediccion cuantilica presenta una dispersion inusualmente alta pueden marcarse para revision manual en pipelines de control de calidad.
- Modelado de riesgo crediticio o scoring: la salida cuantilica permite fijar umbrales regulatorios sobre percentiles concretos (por ejemplo, q095) y auditar el comportamiento del modelo en distintos tramos.
- Relleno de datos faltantes en tablas cientificas: dado un contexto etiquetado, el modelo puede predecir el valor esperado de columnas ausentes en filas nuevas, con su intervalo de incertidumbre.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,40 M de parametros y ejecutarse en CPU o GPU de consumo, es adecuado para experimentos exploratorios en portatiles o entornos sin GPU dedicada.
- Evaluacion comparativa de modelos tabulares: sirve como linea base ligera en benchmarks de regresion, con tiempos de ajuste e inferencia del orden de decenas de segundos sobre cientos de splits.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE):

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia totales (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto (este checkpoint) | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas, hasta 100 columnas por estimador y 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits. Femto queda justo por debajo del RandomForest por defecto en geo-media (1,017) y la curva de degradacion se acelera a partir de este punto (femto/pico = 1,044).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,40 M de parametros el peso en precision completa ocupa del orden de 1,6 MB en float32, por lo que cabe holgadamente en cualquier GPU o incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta disenado para ejecutarse en CPU o GPU de consumo (la model card menciona mediciones en "single-laptop-GPU").
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con `NanoKumoTabular.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 26,5 s de ajuste y 11,9 s de inferencia acumulados sobre 222 splits en el protocolo de evaluacion, medidos en un unico portatil con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo femto | 0,40 M | 4096 filas | 1,017 | Apache-2.0 | Hugging Face (Nanite-Labs/kogumo-femto) |
| Kogumo pico | 0,72 M | 4096 filas | 0,974 | Apache-2.0 | Hugging Face (familia Kogumo) |
| Kogumo nano | 2,22 M | 4096 filas | 0,943 | Apache-2.0 | Hugging Face (familia Kogumo) |
| Kumo-Small (NVIDIA, upstream) | 28,5 M | no disponible | 0,859 | OpenMDW-1.1 | Hugging Face / NVIDIA |

Femto es la opcion mas ligera de la familia junto con zepto, con un coste de ajuste e inferencia aproximadamente 10 veces menor que Kumo-Small pero con un rendimiento claramente inferior (1,017 frente a 0,859 en geo-RMSE).

## Limitaciones y advertencias

- Solo regresion: no dispone de cabeza de clasificacion.
- Preentrenado exclusivamente con tablas sinteticas iid de hasta 4096 filas y 32 columnas; los desplazamientos de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular.
- La receta de inferencia limita a 100 columnas por estimador.
- Un unico seed de preentrenamiento por tier, lo que limita la estimacion de varianza entre ejecuciones.
- Los tiempos reportados son mediciones de reloj de pared en un unico portatil con GPU, no en hardware de servidor.
- Riesgo de alucinacion no aplica en el sentido habitual de modelos de lenguaje, pero si existe riesgo de extrapolacion incorrecta fuera del dominio sintetico de entrenamiento.
- Licencia Apache-2.0 para codigo y pesos, compatible con uso comercial; el codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos y no redistribuye pesos upstream de KumoTabular (OpenMDW-1.1).
- No se han documentado sesgos especificos ni capacidades multilingues, al no ser un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-femto
- Paper de referencia: arXiv:2611.23001 (KumoTabular, NVIDIA)
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Backbone upstream: NVIDIA structured-data-models (Apache-2.0)
