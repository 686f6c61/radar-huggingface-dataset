# Nanite-Labs/nanites-kogumo-pico-tabular

## Resumen

Nanite-Labs/nanites-kogumo-pico-tabular es un modelo fundacional tabular de escala "pico" (0,72 millones de parametros) especializado en regresion, derivado de KumoTabular de NVIDIA (arXiv:2611.23001). Implementa un enfoque de aprendizaje en contexto (ICL): un codificador de tabla comprime cada fila en un embedding y un transformer en contexto predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, todo en un unico pase hacia adelante y sin entrenamiento por conjunto de datos.

El modelo se ha preentrenado exclusivamente con tablas sinteticas generadas a partir de un prior estructural-causal reducido (2-32 columnas), lo que evita dependencias de datos reales y simplifica la distribucion. Su relevancia radica en que demuestra que un modelo de menos de un millon de parametros puede acercarse al rendimiento de un RandomForest por defecto (geo-RMSE 0,974 frente a RF) en el subconjunto de regresion de TabArena, con tiempos de ajuste e inferencia muy reducidos (32,4 s y 17,7 s acumulados en 222 particiones).

La ficha se centra en un checkpoint concreto de la familia Kogumo (pico), con licencia Apache-2.0 y distribuido en formato PyTorch (`model.pt` y `stage1.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tabla con atencion de columna y fila inducida + transformer ICL (128 de ancho, 4 capas, 4 cabezas) con embeddings de celda grouped-Fourier y cabeza de cuantiles de dos capas |
| Parametros totales | 0,72 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto en el protocolo de evaluacion; el prior de preentrenamiento cubre 2-32 columnas y hasta 4096 filas (receta de inferencia: maximo 100 columnas por estimador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico tabular, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | PyTorch (`model.pt` checkpoint de etapa 2, `stage1.pt` checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de KumoTabular adaptada a escala nano. Un codificador de tabla con celda de dimension 48 y dos etapas intercaladas (inducing 48, F12, lectura K2) procesa las filas mediante atencion de columna y de fila inducida, con escalado de atencion sensible a la longitud (LogScale) y embeddings de celda grouped-Fourier en grupos de 3 columnas. La salida del codificador alimenta un transformer de aprendizaje en contexto de 128 dimensiones, 4 capas y 4 cabezas, seguido de una cabeza de cuantiles de dos capas que produce 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99). La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico. La etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 emplea entre 256 y 4096 filas, 10.000 pasos, tasa 4e-5 y aumentos de realismo y valores faltantes activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se usan los optimizadores Muon y AdamW. No se ha utilizado RLHF ni DPO, ya que el modelo no es generativo de texto.

## Capacidades

- Regresion tabular en contexto (ICL): predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico pase hacia adelante y sin reentrenamiento por conjunto de datos.
- Prediccion puntual derivada de los cuantiles (media o mediana) y estimacion de incertidumbre mediante la distribucion de cuantiles.
- Manejo de tablas con valores faltantes y aumentos de realismo incorporados durante el preentrenamiento.
- Soporte de hasta 4096 filas de contexto y hasta 100 columnas por estimador en la receta de inferencia.
- Numero configurable de estimadores (`num_estimators`, 4 en el protocolo de evaluacion).
- No dispone de cabeza de clasificacion.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Prediccion de demanda y series de negocio con incertidumbre: el modelo devuelve 99 cuantiles por fila, lo que permite construir intervalos de prediccion calibrados para planificacion de inventario o prevision de ingresos sin entrenar un modelo por producto.
- Regresion en conjuntos de datos tabulares pequenos y medianos: al funcionar por aprendizaje en contexto, basta con proporcionar filas etiquetadas como contexto y consultar filas nuevas, lo que resulta adecuado para escenarios con cambios frecuentes de datos donde reentrenar es costoso.
- Evaluacion rapida de modelos en pipelines de ciencia de datos: con 0,72 M de parametros y tiempos de ajuste e inferencia de decenas de segundos en 222 particiones, sirve como linea base ligera frente a RandomForest o Gradient Boosting.
- Analisis de riesgo y scoring con cuantiles: la prediccion de cuantiles extremos (`q001`, `q099`) permite estimar escenarios pesimistas y optimistas en tareas de credito, seguros o mantenimiento predictivo.
- Prototipado en entornos con recursos limitados: al caber en CPU y en GPU de consumo, es util para experimentar con modelos fundacionales tabulares en portatiles o entornos sin acelerador dedicado.
- Rellenado y auditoria de datos sinteticos: al estar preentrenado solo con tablas sinteticas, puede emplearse para validar pipelines tabulares sobre datos generados antes de pasar a datos reales.
- Investigacion sobre aprendizaje en contexto tabular: su escala reducida y su codigo abierto facilitan reproducir experimentos de ICL tabular y comparar con las variantes micro, nano, femto y zepto de la misma familia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el subconjunto de regresion de TabArena (13 conjuntos de datos, 222 particiones, metrica RMSE):

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico (este checkpoint) | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Protocolo: contexto limitado a 4096 filas (zepto recomienda 8192), maximo 100 columnas por estimador y 4 estimadores (zepto recomienda 8). RF corresponde a los valores por defecto de AutoGluon RandomForest sobre las mismas particiones. El cociente geo pico/nano es 1,032, lo que marca el primer tier con una degradacion medible frente a nano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,72 M de parametros los pesos ocupan unos pocos megabytes, por lo que la memoria dominante sera la de las activaciones y el contexto tabular.
- GPU recomendadas: no se especifican; el modelo cabe en cualquier GPU de consumo y en CPU. La model card indica que los tiempos se midieron en una unica GPU de portatil.
- Cabe en GPU de consumo: si, con margen amplio dado el tamano del modelo.
- Opciones de despliegue: la libreria `kogumo` (`NanoKumoTabular.from_pretrained`) sobre PyTorch, con seleccion automatica de CUDA o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el protocolo de TabArena, 32,4 s de ajuste y 17,7 s de inferencia acumulados sobre 222 particiones (13 conjuntos de datos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / filas | Rendimiento (geo-RMSE vs RF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo pico (este) | 0,72 M | 4096 filas, max. 100 cols/estimador | 0,974, 8/13 victorias | Apache-2.0 | Hugging Face (Nanite-Labs) |
| Kogumo nano | 2,22 M | 4096 filas | 0,943, 10/13 victorias | Apache-2.0 (familia) | Hugging Face |
| Kogumo femto | 0,40 M | 4096 filas | 1,017, 7/13 victorias | Apache-2.0 (familia) | Hugging Face |
| Kumo-Small (NVIDIA) | 28,5 M | No disponible | 0,859, 12/13 victorias | OpenMDW-1.1 | Upstream NVIDIA |

La comparativa se limita a la familia Kogumo y a Kumo-Small, ya que la informacion disponible no incluye otros modelos fundacionales tabulares.

## Limitaciones y advertencias

- Solo regresion: no existe cabeza de clasificacion en este checkpoint.
- Preentrenado sobre tablas sinteticas iid de hasta 4096 filas y 32 columnas; los cambios de distribucion agrupados o temporales quedan fuera del alcance, en linea con las limitaciones declaradas de KumoTabular.
- La receta de inferencia limita a 100 columnas por estimador; no se garantiza comportamiento fuera de ese rango.
- Un unico seed de preentrenamiento por tier, lo que limita la estimacion de varianza entre ejecuciones.
- Los tiempos publicados corresponden a una unica GPU de portatil, no a un entorno de servidor controlado.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de extrapolacion incorrecta en regiones del espacio tabular no cubiertas por el prior sintetico.
- Sesgos conocidos: no disponibles; al entrenarse solo con datos sinteticos, el modelo puede no reflejar sesgos presentes en datos reales.
- Licencia Apache-2.0 para codigo y pesos, con avisos de NVIDIA structured-data-models retenidos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-pico-tabular
- Paper de referencia: https://arxiv.org/abs/2611.23001
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
