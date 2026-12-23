# Nanite-Labs/kogumo-nano-tabular

## Resumen

Kogumo nano es un modelo fundacional tabular a escala nano (2,22 M de parámetros) especializado en regresión, desarrollado por Nanite-Labs y derivado de KumoTabular de NVIDIA (arXiv:2611.23001). Su propósito es resolver tareas de regresión tabular sin entrenamiento por conjunto de datos: un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un único pase hacia delante.

El modelo se ha preentrenado exclusivamente con tablas sintéticas generadas por un prior estructural-causal reducido (2-32 columnas), con aumentos de realismo y valores ausentes en la segunda etapa. Su relevancia radica en que ofrece una alternativa de muy bajo coste computacional (45,0 s de ajuste y 30,5 s de inferencia acumulados sobre 222 particiones de 13 conjuntos de datos) que iguala en precisión a su variante micro de 3,67 M de parámetros (geo-RMSE nano/micro = 1,002) y supera a un RandomForest por defecto en 10 de 13 conjuntos de datos.

La librería de inferencia es `kogumo`, con pesos en `model.pt` (checkpoint de etapa 2) y `stage1.pt` (etapa 1), bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder de tabla con atención de columna inducida y atención de fila intercaladas + transformer ICL (192 de ancho, 6 capas, 6 cabezas) con cabeza de cuantiles de dos capas |
| Parámetros totales | 2,22 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4096 filas de contexto por estimador (receta de inferencia); tablas de entrenamiento de 256 a 4096 filas |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo numérico/tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2) y `stage1.pt` (etapa 1); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura combina un codificador de tabla de tres etapas intercaladas (inducing 64, F16, lectura K3) con embeddings de celda mediante Fourier agrupado en grupos de 3 columnas, atención de columna inducida y atención de fila intercaladas, escalado de atención sensible a la longitud (LogScale) y un transformer ICL de 192 de ancho, 6 capas y 6 cabezas. La salida es una cabeza de cuantiles de dos capas que produce 99 cuantiles; la predicción puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintético. La etapa 1 usa 512 filas, 40 000 pasos con 64 tablas por paso y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 usa entre 256 y 4096 filas, 10 000 pasos, tasa de aprendizaje 4e-5 y aumentos de realismo activados. La función de pérdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, y se emplean los optimizadores Muon y AdamW. El backbone deriva del código de NVIDIA structured-data-models (Apache-2.0) con los avisos conservados.

## Capacidades

- Regresión tabular en contexto (ICL) sin entrenamiento por conjunto de datos: una sola pasada hacia delante predice el objetivo de filas no etiquetadas a partir de filas de contexto etiquetadas.
- Predicción de 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99) en unidades originales del objetivo, lo que permite intervalos de predicción y estimación de incertidumbre.
- Predicción puntual mediante media o mediana de los cuantiles.
- Manejo de valores ausentes y aumentos de realismo aprendidos en la etapa 2.
- Soporte de múltiples estimadores por consulta (`num_estimators`, 4 en la receta recomendada para esta variante).
- No dispone de cabeza de clasificación; no es un modelo de lenguaje ni procesa texto o imágenes.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Predicción de demanda y series de negocio: el modelo puede estimar cuantiles de demanda a partir de tablas históricas de contexto, y los cuantiles 0,1 y 0,9 permiten planificar inventario con márgenes de seguridad explícitos sin reentrenar por producto.
- Valoración y scoring de riesgo en producción: con hasta 4096 filas de contexto etiquetadas y 100 columnas por estimador, se puede obtener una distribución completa del importe o del riesgo esperado en un único pase, lo que facilita umbrales regulatorios basados en intervalos.
- Rellenado de huecos en pipelines analíticos: al manejar valores ausentes entrenados con aumentos de realismo, sirve para imputar o predecir columnas numéricas faltantes en lotes pequeños donde entrenar un modelo por tabla no es rentable.
- Prototipado rápido en cuadernos y portátiles: con 2,22 M de parámetros y 45,0 s de ajuste total sobre 222 particiones, cabe en una GPU de portátil y permite evaluar ideas de modelado tabular en minutos frente a los 272,8 s de ajuste de Kumo-Small.
- Selección de características y análisis de sensibilidad: al evaluar el modelo con subconjuntos de columnas de contexto se puede medir la contribución de cada variable a los cuantiles predichos sin reentrenar.
- Línea base de referencia en competiciones y auditorías: su geo-RMSE de 0,943 frente a RandomForest por defecto en 13 conjuntos de TabArena lo convierte en una línea base fuerte y barata para comparar modelos específicos por conjunto de datos.
- Predicción con incertidumbre en entornos de laboratorio o simulación: los 99 cuantiles permiten construir intervalos de confianza calibrados para experimentos sintéticos o datos de sensores con distribuciones iid.

## Benchmarks y rendimiento

Subconjunto de regresión de TabArena: 13 conjuntos de datos, 222 particiones, métrica RMSE geométrico relativo a RandomForest por defecto. Contexto limitado a 4096 filas, hasta 100 columnas por estimador y 4 estimadores (8 recomendados para zepto).

| Variante | Parámetros | Geo-RMSE vs RF | Victorias vs RF | Ajuste / inferencia totales (222 particiones) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano (este checkpoint) | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18 M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small (referencia upstream) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

La diferencia entre nano y micro es indistinguible en el benchmark (geo nano/micro = 1,002). Los tiempos son mediciones de reloj de pared en una única GPU de portátil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,22 M de parámetros el peso en precisión completa ocupa del orden de decenas de MB, y el consumo dominante proviene de las activaciones de atención sobre hasta 4096 filas de contexto.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que las velocidades se midieron en una GPU de portátil, por lo que cualquier GPU consumer reciente es suficiente.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño del modelo y los tiempos reportados en portátil; no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: librería `kogumo` (`NanoKumoTabular.from_pretrained`), con soporte de PyTorch y del paquete `sdm` para tensores tabulares (`sdm.TableTensors`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 45,0 s de ajuste y 30,5 s de inferencia acumulados sobre 222 particiones (contexto de hasta 4096 filas, 4 estimadores); no se reporta latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo nano (este) | 2,22 M | 4096 filas | 0,943 | 10/13 | Apache-2.0 | Hugging Face (`Nanite-Labs/kogumo-nano-tabular`) |
| Kogumo micro | 3,67 M | 4096 filas | 0,942 | 10/13 | Apache-2.0 | Misma familia |
| Kogumo pico | 0,72 M | 4096 filas | 0,974 | 8/13 | Apache-2.0 | Misma familia |
| Kumo-Small (NVIDIA, upstream) | 28,5 M | No disponible | 0,859 | 12/13 | OpenMDW-1.1 (pesos upstream) | Referencia citada en la model card |

Kogumo nano iguala a micro en precisión con un 40 % menos de parámetros y es entre 6 y 7 veces más rápido en ajuste e inferencia que Kumo-Small, a costa de un geo-RMSE de 0,943 frente a 0,859.

## Limitaciones y advertencias

- Solo regresión con 99 cuantiles; no existe cabeza de clasificación.
- Preentrenado con tablas sintéticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribución agrupados o temporales quedan fuera de alcance, en línea con las limitaciones declaradas de KumoTabular.
- Un único seed de preentrenamiento por variante, lo que limita la estimación de varianza entre ejecuciones.
- Los tiempos reportados son mediciones de reloj de pared en una sola GPU de portátil y no deben extrapolarse a otros entornos sin medir.
- El modelo se ha entrenado desde cero con datos sintéticos; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen, y el backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos conservados.
- No se dispone de información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no procesa lenguaje natural.
- Licencia Apache-2.0 para código y pesos, sin restricciones comerciales conocidas más allá de las obligaciones de atribución de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-nano-tabular
- Repositorio de la librería kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001 (https://arxiv.org/abs/2611.23001)
- Código base de NVIDIA structured-data-models (Apache-2.0): no se proporciona URL en la información disponible
- Resultado de búsqueda web no relacionado (Nanorobot, Wikipedia en francés): https://fr.wikipedia.org/wiki/Nanorobot
