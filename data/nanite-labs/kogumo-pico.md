# Nanite-Labs/kogumo-pico

## Resumen

Kogumo pico es un modelo fundacional tabular de escala nano (0,72 M de parametros) especializado en regresion, desarrollado por Nanite-Labs como una version reducida e independiente de KumoTabular de NVIDIA (arXiv:2611.23001). Su proposito es resolver tareas de regresion sobre datos tabulares sin entrenamiento por dataset: un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, todo en un unico forward pass.

El modelo se entrena exclusivamente con tablas sinteticas generadas a partir de un prior de modelo causal estructural reducido (2-32 columnas), con aumentos de realismo y valores ausentes en la segunda etapa. Su relevancia radica en que ofrece inferencia tabular con cuantiles calibrados en un tamano apto para CPU o GPU de consumo, con una licencia Apache-2.0 permisiva y sin redistribuir pesos del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con atencion de columna y fila inducida (2 etapas intercaladas, inducing 48, F12, K2 readout) + transformer ICL de 128 de ancho, 4 capas y 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); atencion con escalado LogScale; cabeza de cuantiles de dos capas |
| Parametros totales | 0,72 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto (protocolo de benchmark); el prior de preentrenamiento cubre hasta 4096 filas y 32 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`model.pt` como checkpoint de etapa 2, `stage1.pt` como checkpoint de etapa 1) |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla que procesa cada fila mediante embeddings de celda basados en Fourier agrupado (en grupos de 3 columnas) y dos etapas intercaladas de atencion inducida sobre columnas y filas, con un transformer de aprendizaje en contexto de 128 dimensiones, 4 capas y 4 cabezas que produce 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99). La prediccion puntual se obtiene como media o mediana de los cuantiles. El escalado de atencion consciente de longitud (LogScale) permite manejar contextos de hasta 4096 filas.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40 000 pasos con 64 tablas por paso y learning rate 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10 000 pasos, learning rate 4e-5 y aumentos de realismo activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por el contexto, y se emplean los optimizadores Muon y AdamW. No se usa RLHF ni DPO; el entrenamiento es puramente supervisado sobre datos sinteticos.

## Capacidades

- Regresion tabular con prediccion de 99 cuantiles por fila consultada, lo que permite intervalos de prediccion calibrados y estimaciones de incertidumbre.
- Aprendizaje en contexto: no requiere entrenamiento por dataset, basta con proporcionar filas de contexto etiquetadas y filas de consulta.
- Prediccion puntual derivada de los cuantiles (media o mediana).
- Manejo de valores ausentes y aumentos de realismo incorporados en la etapa 2 del preentrenamiento.
- Soporte de hasta 100 columnas por estimador en la receta de inferencia, con contexto de hasta 4096 filas.
- No dispone de cabeza de clasificacion; solo regresion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo linguistico.

## Casos de uso

- Prediccion de precios o valoraciones inmobiliarias: el modelo puede estimar el valor de una vivienda a partir de un conjunto de inmuebles etiquetados en contexto, devolviendo ademas los cuantiles 0,01 a 0,99 para construir intervalos de confianza utiles en tasacion automatizada.
- Estimacion de demanda y prevision de ventas: con series historicas tabulares de contexto (hasta 4096 filas), el modelo predice la demanda de nuevos productos o periodos sin reentrenar, y los cuantiles permiten planificar stock con margenes de seguridad.
- Analisis de riesgo crediticio: a partir de una cartera etiquetada de clientes, el modelo predice la probabilidad o severidad de impago para nuevas solicitudes, y la distribucion de cuantiles facilita la definicion de umbrales de decision.
- Mantenimiento predictivo industrial: usando lecturas de sensores tabulares etiquetadas como contexto, el modelo estima el tiempo hasta fallo o el desgaste de componentes para nuevas lecturas, con cuantiles para priorizar inspecciones.
- Experimentacion rapida en ciencia de datos: al no requerir entrenamiento por dataset y caber en CPU o GPU de consumo, es adecuado para prototipado de pipelines de regresion tabular en entornos con recursos limitados.
- Evaluacion de incertidumbre en modelos de regresion: los 99 cuantiles permiten analizar la calibracion de predicciones y detectar casos con alta varianza, util en auditoria de modelos y analisis de sensibilidad.
- Procesamiento en el borde (edge): con 0,72 M de parametros y tiempos de ajuste e inferencia de decenas de segundos en 222 splits, puede desplegarse en dispositivos con recursos muy limitados para regresion tabular en linea.

## Benchmarks y rendimiento

Resultados publicados en el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE):

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste total / inferencia (222 splits) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico (este checkpoint) | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), maximo 100 columnas por estimador, 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre los mismos splits. El ratio geo pico/nano es 1,032, el primer tier con una degradacion medible frente a nano.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,72 M de parametros los pesos ocupan unos pocos MB en fp32, y la memoria dominante sera la del contexto tabular (hasta 4096 filas por 100 columnas).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe con holgura en RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe en GPU de consumo: si, y tambien en CPU; el codigo de ejemplo selecciona CUDA si esta disponible y CPU en caso contrario.
- Opciones de despliegue: libreria `kogumo` (PyTorch), con `NanoKumoTabular.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: los totales del benchmark (32,4 s de ajuste y 17,7 s de inferencia sobre 222 splits) se midieron en un unico portatil con GPU; no hay cifras de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo pico | 0,72 M | 4096 filas | 0,974 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo nano | 2,22 M | 4096 filas | 0,943 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo femto | 0,40 M | 4096 filas | 1,017 | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kumo-Small (NVIDIA, upstream) | 28,5 M | no disponible | 0,859 | OpenMDW-1.1 | no disponible |

Frente a nano, pico sacrifica precision (0,974 frente a 0,943) a cambio de menor tamano y tiempos de ajuste e inferencia mas bajos. Frente a femto, pico mejora el rendimiento (0,974 frente a 1,017) con el doble de parametros. Kumo-Small supera a todos los tiers reducidos en precision, pero con 40 veces mas parametros y tiempos de ejecucion aproximadamente ocho veces mayores.

## Limitaciones y advertencias

- Solo regresion: no existe cabeza de clasificacion, por lo que no cubre tareas de clasificacion tabular.
- Preentrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera del alcance del modelo, en linea con las limitaciones declaradas de KumoTabular.
- Un unico seed de preentrenamiento por tier, lo que limita la evaluacion de la varianza entre ejecuciones.
- Los tiempos reportados son mediciones de reloj en un unico portatil con GPU, no de un entorno de produccion.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de extrapolacion deficiente fuera del dominio sintetico de entrenamiento.
- La licencia Apache-2.0 permite uso comercial de codigo y pesos; el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos, y no se redistribuyen pesos de KumoTabular (OpenMDW-1.1).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-pico
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001
- Backbone de NVIDIA structured-data-models: no disponible (referenciado en la model card sin URL)
