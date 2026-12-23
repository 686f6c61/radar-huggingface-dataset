# Nanite-Labs/kogumo-zepto-tabular

## Resumen

Kogumo zepto es un modelo fundacional tabular de escala nano (0,18 millones de parametros) desarrollado por Nanite-Labs para tareas de regresion sobre datos tabulares. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001) y aplica un esquema de aprendizaje en contexto (in-context learning): un codificador de tablas comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en un unico forward pass y sin entrenamiento por dataset.

Su relevancia radica en que ofrece predicciones cuantilicas (niveles 0,01 a 0,99) con un coste computacional minimo: 26,1 s de ajuste y 11,2 s de inferencia acumulados sobre 222 splits de 13 datasets de TabArena, frente a 272,8 s y 209,1 s del modelo upstream Kumo-Small de 28,5M de parametros. Se ha entrenado exclusivamente con tablas sinteticas generadas por un prior de modelos causales estructurales reducido, y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de tablas con atencion de columnas y filas inducida (2 etapas intercaladas, inducing 16, F6, K2 readout) mas transformer ICL de 64 de ancho, 3 capas y 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); escalado de atencion sensible a longitud (LogScale); cabeza cuantil de dos capas |
| Parametros totales | 0,18M (tier zepto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto de hasta 4096 filas en el protocolo de evaluacion; recomendado 8192 filas; hasta 100 columnas por estimador (32 columnas en preentrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo tabular, no linguistico) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | Checkpoints PyTorch (`model.pt` etapa 2, `stage1.pt` etapa 1) |

## Arquitectura y entrenamiento

El modelo sigue un diseno en dos bloques. Primero, un codificador de tablas con dos etapas intercaladas de atencion inducida sobre columnas y filas comprime cada fila en un embedding de celda de dimension 32, usando embeddings de Fourier agrupados en grupos de tres columnas y escalado de atencion LogScale sensible a la longitud. Despues, un transformer ICL de 64 de ancho, 3 capas y 4 cabezas procesa las filas de contexto etiquetadas junto con las filas de consulta y una cabeza cuantil de dos capas emite 99 cuantiles (`q001`..`q099`, niveles 0,01 a 0,99). La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico: la etapa 1 usa 512 filas, 40.000 pasos con 64 tablas por paso y learning rate 3e-4 con schedule coseno; la etapa 2 usa entre 256 y 4096 filas, 10.000 pasos y learning rate 4e-5, con aumentos de realismo y missingness activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados por contexto, optimizada con Muon y AdamW. El checkpoint zepto se destila desde un profesor nano congelado (perdida = pinball-99 + 1,0 x MSE entre cuantiles del estudiante y del profesor), lo que mejora el geo-RMSE frente a Random Forest de 1,07x (extrapolacion por encogimiento simple) a 1,025x.

## Capacidades

- Regresion tabular en contexto: predice 99 cuantiles del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, sin reentrenamiento por dataset.
- Prediccion puntual derivada de los cuantiles (media o mediana).
- Cuantificacion de incertidumbre mediante la distribucion completa de 99 cuantiles.
- Manejo de tablas con hasta 100 columnas por estimador y contexto de hasta 8192 filas en la configuracion recomendada.
- Aumentos de realismo y missingness durante el preentrenamiento, lo que le permite operar con valores ausentes.
- Soporte de multiples estimadores (`num_estimators`, recomendado 8) para promediar predicciones.
- No soporta clasificacion, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Prediccion de demanda y series de negocio: el modelo puede estimar la distribucion completa de una variable continua (ventas, consumo) a partir de un contexto de filas historicas etiquetadas, y los cuantiles permiten construir intervalos de prediccion sin entrenamiento adicional.
- Scoring de riesgo crediticio: con un contexto de solicitudes etiquetadas, el modelo devuelve 99 cuantiles de la probabilidad o severidad de impago, lo que facilita umbrales de decision calibrados por percentil.
- Estimacion de precios y valoracion de activos: la regresion cuantilica permite obtener no solo el valor esperado sino rangos de confianza utiles para pricing dinamico.
- Mantenimiento predictivo: estimar el tiempo hasta fallo de equipos a partir de variables de sensores, aprovechando los cuantiles para priorizar intervenciones segun el riesgo en cola superior.
- Analisis de experimentos y ciencias sociales: estimar efectos continuos sobre datos tabulares pequenos (hasta 8192 filas de contexto) con incertidumbre explicita, sin necesidad de ajustar un modelo por estudio.
- Prototipado rapido en entornos con recursos limitados: con 0,18M de parametros y 26,1 s de ajuste total en 222 splits, es adecuado para pipelines de validacion en portatil o GPU de consumo donde no cabe un modelo fundacional tabular mayor.
- Rellenado de valores ausentes con distribucion: los cuantiles permiten imputar valores continuos de forma probabilistica en tablas con missingness.

## Benchmarks y rendimiento

Evaluacion en el subconjunto de regresion de TabArena (13 datasets, 222 splits, metrica RMSE):

| Tier | Parametros | Geo-RMSE vs RF-default | Victorias vs RF | Ajuste / inferencia total (222 splits) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| zepto (destilado) | 0,18M | 1,025 | 6/13 | 26,1 s / 11,2 s |
| Kumo-Small upstream (referencia) | 28,5M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Notas del protocolo: contexto limitado a 4096 filas (recomendado para zepto: 8192), hasta 100 columnas por estimador y 4 estimadores (recomendado para zepto: 8). Random Forest corresponde a los valores por defecto de AutoGluon sobre los mismos splits. Con la configuracion de inferencia recomendada, zepto alcanza geo-RMSE vs RF de 1,000 y 8/13 victorias.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 0,18M de parametros los pesos ocupan menos de 1 MB en fp32, por lo que la memoria dominante es la del contexto tabular (hasta 8192 filas x 100 columnas).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo esta pensado para ejecutarse en portatil con GPU de consumo y tambien en CPU (`device = "cuda" if torch.cuda.is_available() else "cpu"`).
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: libreria `kogumo` (instalable con `pip install kogumo`), con carga mediante `NanoKumoTabular.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,2 s de inferencia acumulada sobre 222 splits en la configuracion evaluada (4 estimadores, contexto 4096); las velocidades son mediciones de reloj en un unico portatil con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo-RMSE vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kogumo zepto (este) | 0,18M | 4096 filas (recomendado 8192) | 1,025 (1,000 recomendado) | Apache-2.0 | Hugging Face, libreria kogumo |
| Kogumo femto | 0,40M | 4096 filas (protocolo) | 1,017 | Apache-2.0 | Hugging Face |
| Kogumo nano | 2,22M | 4096 filas (protocolo) | 0,943 | Apache-2.0 | Hugging Face |
| Kumo-Small (upstream NVIDIA) | 28,5M | No disponible | 0,859 | OpenMDW-1.1 (pesos upstream) | No redistribuido por Nanite-Labs |

## Limitaciones y advertencias

- Solo regresion: no dispone de cabeza de clasificacion.
- Preentrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; la receta de inferencia limita a 100 columnas por estimador.
- Los cambios de distribucion agrupados o temporales quedan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular.
- Un unico seed de preentrenamiento por tier, por lo que la varianza entre ejecuciones no esta caracterizada.
- Las mediciones de velocidad provienen de un unico portatil con GPU y no de un entorno de produccion estandarizado.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las predicciones sobre datos fuera de la distribucion sintetica de entrenamiento pueden ser poco fiables.
- Licencia Apache-2.0 para codigo y pesos, sin restricciones de uso comercial; los pesos upstream de KumoTabular (OpenMDW-1.1) no se redistribuyen y el modelo se entreno desde cero sobre datos sinteticos.
- El codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) con avisos retenidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/kogumo-zepto-tabular
- Repositorio de la libreria kogumo: https://github.com/frankiethull/kogumo
- Paper de referencia KumoTabular: arXiv:2611.23001 (https://arxiv.org/abs/2611.23001)
