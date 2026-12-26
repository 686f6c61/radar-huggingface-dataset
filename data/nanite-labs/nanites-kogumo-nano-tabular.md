# Nanite-Labs/nanites-kogumo-nano-tabular

## Resumen

Kogumo nano (checkpoint `nanites-kogumo-nano-tabular`) es un modelo fundacional tabular de escala nano, de 2,22 millones de parametros, especializado en regresion sobre datos tabulares. Lo desarrolla Nanite-Labs como version reducida de KumoTabular de NVIDIA (arXiv:2611.23001): un codificador de tabla comprime cada fila en un embedding y un transformer de aprendizaje en contexto (ICL) predice 99 cuantiles (`q001`..`q099`, niveles 0,01..0,99) del objetivo para filas sin etiquetar, usando filas etiquetadas como contexto, en una sola pasada hacia delante y sin entrenamiento por conjunto de datos.

El modelo se ha preentrenado unicamente con tablas sinteticas generadas a partir de un prior estructural-causal reducido (entre 2 y 32 columnas), con aumentos de realismo y de valores ausentes en la segunda etapa. Su relevancia actual radica en que ofrece inferencia tipo few-shot sobre tablas con un coste computacional minimo (45,0 s de ajuste y 30,5 s de inferencia totales en 222 divisiones de TabArena), superando el bosque aleatorio por defecto de AutoGluon en 10 de 13 conjuntos de datos con un geo-RMSE relativo de 0,943, y rivalizando con checkpoints mas grandes de la misma familia. La arquitectura no tiene embeddings posicionales de fila y usa escalado de atencion `LogScale`, lo que permite extrapolar el contexto por encima de las 4096 filas vistas en preentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto con codificador de tabla: celda d64, 3 etapas de codificador intercaladas (inducing 64, F16, lectura K3) y transformer ICL de 192 de ancho x 6 capas x 6 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas), atencion inducida de columna y de fila intercaladas, `LogScale` y cabeza de cuantiles de dos capas |
| Parametros totales | 2.217.887 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 filas durante el preentrenamiento; extrapola a 16384 filas en inferencia con mayor coste de tiempo y memoria (la receta de inferencia limita a 100 columnas por estimador) |
| Tipos de cuantizacion | no disponible (los pesos se publican en float32; no se documentan cuantizaciones GGUF, int8 ni int4) |
| Idiomas soportados | no disponibles (modelo numerico tabular, no de lenguaje natural) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | `model.pt` (checkpoint de etapa 2, PyTorch), `model.safetensors` (espejo exacto en float32 con todas las claves y metadatos) y `stage1.pt` (checkpoint de etapa 1) |

## Arquitectura y entrenamiento

Kogumo nano sigue un diseno de dos bloques: un codificador de tabla y un transformer ICL. En el primer bloque, cada celda se representa con dimension 64 y embeddings de tipo Fourier agrupado en grupos de 3 columnas; tres etapas intercaladas de atencion a columnas inducida y atencion a filas (con 64 tokens inducidos, F16 y lectura K3) comprimen cada fila en un embedding. El transformer ICL, de 192 de ancho, 6 capas y 6 cabezas, predice 99 cuantiles mediante una cabeza de dos capas y atencion con escalado `LogScale`, dependiente de la longitud de la secuencia. La prediccion puntual se obtiene como media o mediana de los cuantiles.

El preentrenamiento consta de dos etapas sobre muestras frescas del prior sintetico: la etapa 1 usa 512 filas, 40.000 pasos por 64 tablas y tasa de aprendizaje 3e-4 con decaimiento coseno; la etapa 2 usa entre 256 y 4096 filas, 10.000 pasos y tasa 4e-5, con aumentos de realismo activados. La funcion de perdida es la pinball promediada sobre los 99 cuantiles aplicada a objetivos estandarizados segun el contexto, y se emplean los optimizadores Muon y AdamW. El entrenamiento se realiza desde cero con datos sinteticos y un unico seed por nivel; no se redistribuyen los pesos de KumoTabular (OpenMDW-1.1), y el codigo del backbone deriva de NVIDIA structured-data-models (Apache-2.0) conservando los avisos correspondientes.

## Capacidades

- Regresion tabular en contexto (ICL): predice el objetivo de filas sin etiquetar a partir de filas etiquetadas de contexto en una sola pasada hacia delante, sin reentrenamiento por conjunto de datos.
- Prediccion con incertidumbre: emitir 99 cuantiles (`q001`..`q099`) en unidades originales del objetivo; la prediccion puntual es la media o la mediana de los cuantiles.
- Extrapolacion de contexto: al carecer de embeddings posicionales de fila y usar `LogScale`, admite contextos de 16384 filas con mejoras medibles en tablas con mas de 4096 filas de entrenamiento.
- Entrada numerica tabular con valores ausentes y aumentos de realismo incorporados en la etapa 2 del preentrenamiento.
- Sin cabeza de clasificacion: no soporta clasificacion ni tareas de lenguaje natural.
- No dispone de tool calling, funciones de agente, razonamiento multi-paso ni modo de pensamiento (no es un modelo de lenguaje).
- Capacidad multilingue: no aplica.

## Casos de uso

- Prediccion de mercado en pipelines de datos: ajustar un regresor sobre tablas historicas etiquetadas y consultar filas nuevas en inferencia, con cuantiles para estimar rangos de riesgo sin entrenar un modelo propio.
- Control de calidad industrial: estimar una variable de proceso (por ejemplo, resistencia o defectos) a partir de lecturas de sensores tabuladas, aprovechando los cuantiles para definir bandas de tolerancia.
- Ciencia de materiales y quimica: usar el modelo como regresor base sobre tablas de propiedades fisicoquimicas de hasta 32 columnas y 4096 filas de contexto, al estilo de los conjuntos `physiochemical_protein` o `superconductivity` evaluados por sus autores.
- Prototipado rapido en AutoML: servir como estimador de referencia ligero en pipelines tipo AutoGluon, con 45,0 s de ajuste y 30,5 s de inferencia totales en 222 divisiones de TabArena, para cribar conjuntos antes de invertir en modelos mayores.
- Evaluacion de riesgo con incertidumbre: en seguros o credito, usar los 99 cuantiles como intervalos de prediccion y la mediana como estimacion puntual, con la advertencia de que se ha entrenado solo con datos sinteticos iid.
- Experimentacion academica en aprendizaje en contexto: reproducir resultados de regresion ICL a escala nano en una GPU de portatil, y estudiar el efecto de ampliar el contexto de 4096 a 16384 filas.
- Inferencia en entornos con recursos limitados: integrar en CPU o GPU consumer para aplicaciones de un solo lote, dado el tamano de 2,22 millones de parametros y los formatos PyTorch y safetensors en float32.

## Benchmarks y rendimiento

Los datos publicados corresponden al subconjunto de regresion de TabArena (13 conjuntos de datos, 222 divisiones, metrica RMSE). "RF" es el RandomForest por defecto de AutoGluon; el protocolo limita el contexto a 4096 filas, con 100 columnas por estimador, 4 estimadores y las mismas divisiones.

| Modelo | Parametros | Geo-RMSE vs RF | Victorias vs RF | Ajuste / Inferencia totales (222 divisiones) |
|---|---|---|---|---|
| micro | 3.67M | 0.942 | 10/13 | 45.6 s / 32.2 s |
| nano (este checkpoint) | 2.22M | 0.943 | 10/13 | 45.0 s / 30.5 s |
| pico | 0.72M | 0.974 | 8/13 | 32.4 s / 17.7 s |
| femto | 0.40M | 1.017 | 7/13 | 26.5 s / 11.9 s |
| zepto (destilado) | 0.18M | 1.025 | 6/13 | 26.1 s / 11.2 s |
| Kumo-Small (upstream, referencia) | 28.5M | 0.859 | 12/13 | 272.8 s / 209.1 s |

La diferencia entre nano y micro es indistinguible (geo nano/micro = 1.002). En extrapolacion de contexto, con distinto numero de estimadores (e4 vs e8):

| Configuracion | Geo-RMSE vs RF | Victorias vs RF | Ajuste | Inferencia | Total |
|---|---|---|---|---|---|
| e4, ctx 4096 (configuracion de referencia) | 0.943 | 10/13 | 45.0 s | 30.5 s | 75.6 s |
| e8, ctx 4096 | 0.938 | 10/13 | 66.3 s | 54.4 s | 120.7 s |
| e8, ctx 16384 | 0.916 | 12/13 | 140.7 s | 65.6 s | 206.3 s |

Ampliar el contexto de 4096 a 16384 filas con e8 mejora el geo-RMSE un 2,30 % y gana dos divisiones, con ganancias concentradas en tablas de mas de 4096 filas de entrenamiento (`physiochemical_protein` -11,9 %, `superconductivity` -7,9 %, `diamonds` -3,5 %); las tablas de 4096 filas o menos no cambian (0,00 %), a costa de 2,12 veces mas tiempo de ajuste y 1,71 veces mas tiempo total respecto a e8 con contexto de 4096 (2,73 veces respecto a e4 con 4096).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 2,22 millones de parametros y pesos en float32, el modelo ocupa aproximadamente decenas de MB, y el consumo dominado por la memoria es el de la atencion, que escala con filas de contexto (hasta 16384) y 100 columnas por estimador.
- GPU: los tiempos del autor se han medido en una GPU de portatil de punto flotante completa sin especificar modelo; no recomienda una GPU concreta.
- GPU consumer: cabe con amplio margen en cualquier GPU consumer; tambien ejecuta en CPU (el codigo usa `cuda` si esta disponible y `cpu` en caso contrario), aunque con mayor latencia.
- Opciones de despliegue: libreria `kogumo` (`pip install kogumo`) y paquetes `torch` y `sdm` (`sdm.TableTensors`); los formatos permiten cargar directo `model.pt` o `model.safetensors`. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 45,0 s de ajuste y 30,5 s de inferencia totales en 222 divisiones (4 estimadores, contexto 4096); con 8 estimadores y contexto 16384, 140,7 s de ajuste y 65,6 s de inferencia totales. Mediciones de reloj de pared en una sola GPU de portatil y con un unico seed.

## Comparativa con modelos similares

| Modelo | Parametros | Metodo | Contexto | Geo-RMSE vs RF (TabArena) | Victorias | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Kogumo nano | 2.22M | ICL tabular, 99 cuantiles | 4096 (extrapola a 16384) | 0.943 | 10/13 | Apache-2.0 | Hugging Face (`Nanite-Labs/nanites-kogumo-nano-tabular`) |
| Kogumo micro | 3.67M | ICL tabular, misma familia | 4096 | 0.942 | 10/13 | no disponible en la informacion | mismo repositorio/familia Nanite-Labs |
| Kumo-Small (upstream NVIDIA) | 28.5M | ICL tabular de NVIDIA (KumoTabular) | no disponible | 0.859 | 12/13 | OpenMDW-1.1 | pesos upstream no redistribuidos por Nanite-Labs |
| RandomForest por defecto de AutoGluon | no aplica (no neuronal) | Arboles | usa todas las filas | 1.000 (referencia) | — | dependiente de AutoGluon | ampliamente disponible |

Respecto a baselines de arboles como RandomForest, el modelo compite con 2,22 millones de parametros y cerca de la sexta parte del tiempo total de Kumo-Small (75,6 s frente a 481,9 s), a cambio de un geo-RMSE peor (0,943 frente a 0,859). No se dispone de comparacion con otros modelos fundacionales tabulares (TabPFN, TabDPT u otros) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo regresion: predice 99 cuantiles; no hay cabeza de clasificacion.
- Entrenado con tablas sinteticas iid de 4096 filas o menos y 32 columnas o menos; los cambios de distribucion agrupados o temporales quedan fuera de alcance (coherente con las limitaciones declaradas de KumoTabular).
- La receta de inferencia limita a 100 columnas por estimador, con 4 u 8 estimadores.
- La extrapolacion por encima de 4096 filas solo aporta ganancias en tablas con mas de 4096 filas de entrenamiento y multiplica el coste computacional.
- Un unico seed de preentrenamiento por nivel y tiempos medidos en un solo portatil con GPU: las cifras de rendimiento pueden ser optimistas o no reproducirse.
- Los pesos se publican en float32 sin cuantizaciones documentadas; la memoria de atencion puede crecer con el contexto y el numero de estimadores.
- Riesgo de sesgo y alucinacion: al entrenarse solo con datos sinteticos, no se documenta validacion sobre datos reales fuera de TabArena; las predicciones cuantiles pueden ser mal calibradas en distribuciones ajenas al prior.
- Licencia Apache-2.0 para codigo y pesos, sin restricciones comerciales adicionales declaradas; el backbone deriva de NVIDIA structured-data-models (Apache-2.0) y conserva sus avisos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-nano-tabular
- Repositorio de codigo `kogumo`: https://github.com/frankiethull/kogumo
- Paper de referencia (KumoTabular): https://arxiv.org/abs/2611.23001
- Tag arXiv declarado en el Hub: arxiv:2611.23001 (no se proporciono otro enlace directo)
- Backbone de NVIDIA structured-data-models: no se proporciono URL en la informacion disponible
