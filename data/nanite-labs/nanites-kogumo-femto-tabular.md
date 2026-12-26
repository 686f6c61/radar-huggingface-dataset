# Nanite-Labs/nanites-kogumo-femto-tabular

## Resumen

Kogumo femto es un modelo fundacional tabular de escala "nano" (0,40 M de parámetros) desarrollado por Nanite-Labs para regresión sobre datos tabulares. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001), pero se ha reducido drásticamente de tamaño y se ha entrenado de forma independiente desde cero sobre tablas sintéticas generadas por un prior estructural-causal. Su función es predecir 99 cuantiles del objetivo (`q001`..`q099`) para filas sin etiquetar a partir de filas etiquetadas en contexto, en un único forward pass y sin entrenamiento por conjunto de datos.

La arquitectura combina un codificador de tabla basado en atención inducida por columnas y filas con un transformer de aprendizaje en contexto (ICL) de 4 capas y 96 dimensiones, más una cabeza de cuantiles de dos capas. El modelo está pensado para escenarios donde el coste de entrenamiento por dataset es prohibitivo y se requiere una estimación con intervalos de predicción cuantílicos, con un coste total de ajuste e inferencia de 38,4 s en 222 particiones de TabArena.

Es relevante ahora porque demuestra que un modelo de 0,40 M de parámetros se aproxima al rendimiento de un RandomForest por defecto (geo-RMSE 1,017 frente a RF, 7/13 victorias) y mejora hasta 0,985 ampliando el contexto a 16.384 filas, lo que sitúa la inferencia tabular en contexto al alcance de hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de tabla con atencion inducida por columnas y filas (2 etapas, inducing 32, F8, K3) + transformer ICL de 96 dimensiones, 4 capas y 4 cabezas, con embeddings de celda grouped-Fourier (grupos de 3 columnas) y cabeza de cuantiles de dos capas |
| Parametros totales | 395.499 (0,40 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado hasta 4.096 filas; extrapolacion validada a 16.384 filas; hasta 100 columnas por estimador en la receta de inferencia |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible (modelo tabular, no textual) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2), `model.safetensors` (espejo exacto en float32), `stage1.pt` (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos bloques. Primero, un codificador de tabla comprime cada fila en un embedding de celda de dimensión 32 mediante embeddings grouped-Fourier que agrupan las columnas de tres en tres, seguido de dos etapas de atención inducida que alternan atención por columnas y atención por filas. Después, un transformer ICL de 96 dimensiones, 4 capas y 4 cabezas procesa el contexto etiquetado y las consultas sin etiquetar. La atención usa un escalado dependiente de la longitud (LogScale, proporcional a log n) y el modelo carece de embeddings posicionales de fila, lo que permite extrapolar a contextos mayores que los vistos en entrenamiento.

El preentrenamiento se hizo únicamente sobre tablas sintéticas de un prior estructural-causal reducido, con 2 a 32 columnas, sin destilación (la destilación desde un profesor solo se empleó en el tier zepto). Se ejecutaron dos etapas sobre muestras frescas del prior: la etapa 1 con 512 filas, 40.000 pasos por 64 tablas y learning rate 3e-4 con decaimiento coseno; la etapa 2 con 256 a 4.096 filas, 10.000 pasos, learning rate 4e-5 y augmentaciones de realismo y valores ausentes activadas. La pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se usaron los optimizadores Muon y AdamW.

## Capacidades

- Regresión tabular con 99 cuantiles por fila (`q001`..`q099`, niveles 0,01 a 0,99); la predicción puntual se obtiene como media o mediana de los cuantiles.
- Aprendizaje en contexto: una sola pasada hacia delante predice sobre filas sin etiquetar usando filas etiquetadas como contexto, sin entrenamiento por dataset.
- Inferencia con múltiples estimadores (`num_estimators`), con ablaciones publicadas para 4 y 8 estimadores.
- Manejo de tablas con valores ausentes gracias a las augmentaciones de missingness de la etapa 2.
- Extrapolación de contexto más allá de las 4.096 filas de entrenamiento hasta 16.384 filas.
- No incluye cabeza de clasificación, tool calling, agentes, visión ni capacidades multilingües.

## Casos de uso

- Predicción de precios inmobiliarios: el modelo puede estimar el valor de viviendas a partir de tablas de características con contexto de hasta 16.384 filas, donde la ablación publicada muestra mejoras del 3,1 % en `miami_housing`.
- Modelado de propiedades fisicoquímicas de proteínas: en el conjunto `physiochemical_protein` la ampliación de contexto a 16.384 filas reduce el error un 11,9 %, por lo que es adecuado para cribados tabulares con miles de muestras.
- Evaluación de riesgo con intervalos de confianza: los 99 cuantiles permiten construir intervalos de predicción calibrados sin entrenamiento adicional, útil en scoring crediticio o seguros.
- Prototipado rápido en entornos sin GPU: con 0,40 M de parámetros el ajuste e inferencia sobre 222 particiones tarda 38,4 s en una GPU de portátil, lo que permite iterar sobre pipelines de datos en cuestión de segundos.
- Benchmarking de modelos tabulares: sirve como línea base de escala nano en estudios comparativos frente a RandomForest o modelos fundacionales mayores como Kumo-Small.
- Predicción de propiedades de materiales: aplicable a conjuntos como `diamonds` (mejora del 9,5 % con contexto extendido), aunque con cautela en `superconductivity`, donde empeora un 1,7 %.
- Rellenado de valores ausentes y análisis de incertidumbre: la distribución cuantílica completa permite derivar medianas y rangos intercuantílicos para imputación o detección de valores atípicos.

## Benchmarks y rendimiento

Subconjunto de regresión de TabArena: 13 conjuntos de datos, 222 particiones, métrica RMSE geométrico (geo-RMSE) frente a RandomForest por defecto de AutoGluon. Protocolo: contexto limitado a 4.096 filas, hasta 100 columnas por estimador y 4 estimadores.

| Tier | Parametros | geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto (este checkpoint) | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Ablación de extrapolación de contexto (8 estimadores, 222 particiones):

| Configuracion | geo vs RF | Victorias vs RF | Ajuste | Inferencia | Total |
|---|---:|---:|---:|---:|---:|
| e4, ctx 4096 (configuracion principal) | 1,017 | 7/13 | 26,5 s | 11,9 s | 38,4 s |
| e8, ctx 4096 | 1,006 | 7/13 | 33,7 s | 19,8 s | 53,5 s |
| e8, ctx 16384 | 0,985 | 9/13 | 52,3 s | 22,7 s | 75,0 s |

Pasar de contexto 4k a 16k con 8 estimadores reduce el geo-RMSE un 2,09 % y multiplica el tiempo de ajuste por 1,55 y el total por 1,40 frente a e8/c4k. Las tablas de 4.096 filas o menos no cambian (0,00 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo (0,40 M de parámetros, pesos en float32) y el contexto máximo de 16.384 filas, el consumo está dominado por las activaciones de atención y no por los pesos.
- GPU recomendadas: cualquiera con CUDA, incluida una GPU de portátil; los tiempos publicados (38,4 s totales para 222 particiones) se midieron en una GPU de portátil única.
- Cabe en GPU de consumo: sí, con margen amplio; también funciona en CPU, ya que el código de ejemplo selecciona `cuda` si está disponible y `cpu` en caso contrario.
- Opciones de despliegue: librería Python `kogumo` (clase `NanoKumoTabular.from_pretrained`), soporte de `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: 26,5 s de ajuste y 11,9 s de inferencia acumulados sobre 222 particiones con 4 estimadores; 52,3 s y 22,7 s con 8 estimadores y contexto 16.384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo femto | 0,40 M | 4.096 filas (hasta 16.384) | 1,017 (7/13) | Apache-2.0 | Hugging Face |
| Kogumo pico | 0,72 M | 4.096 filas | 0,974 (8/13) | Apache-2.0 | Mismo repositorio / familia |
| Kogumo micro | 3,67 M | 4.096 filas | 0,942 (10/13) | Apache-2.0 | Mismo repositorio / familia |
| Kumo-Small (NVIDIA, upstream) | 28,5 M | no disponible | 0,859 (12/13) | OpenMDW-1.1 | Upstream |
| RandomForest por defecto (AutoGluon) | no aplica | no aplica | 1,000 (referencia) | Apache-2.0 | AutoGluon |

## Limitaciones y advertencias

- Solo regresión con 99 cuantiles; no existe cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de 4.096 filas o menos y 32 columnas o menos; la receta de inferencia admite hasta 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales están fuera de alcance, en línea con las limitaciones declaradas de KumoTabular.
- En `superconductivity` el contexto extendido empeora el error un 1,7 %, a diferencia del resto de conjuntos.
- Un único seed de preentrenamiento por tier y velocidades medidas en un solo portátil con GPU, no en un entorno controlado.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo tabular, el error se manifiesta como predicciones mal calibradas más que como texto inventado.
- Licencia Apache-2.0 para código y pesos, con uso comercial permitido; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen y el código del backbone deriva de NVIDIA structured-data-models (Apache-2.0) conservando avisos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-femto-tabular
- Paper de referencia (KumoTabular): arXiv:2611.23001
- Repositorio de la librería: https://github.com/frankiethull/kogumo
- Dependencia `sdm` (structured-data-models de NVIDIA): mencionada en la model card, sin URL explícita
