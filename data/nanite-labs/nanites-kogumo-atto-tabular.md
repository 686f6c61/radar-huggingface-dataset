# Nanite-Labs/nanites-kogumo-atto-tabular

## Resumen

Kogumo atto es un modelo fundacional tabular de escala nano (0,35 millones de parametros) especializado en regresion, desarrollado por Nanite-Labs como derivado reducido de KumoTabular de NVIDIA (arXiv:2611.23001). Su proposito es resolver tareas de regresion tabular mediante aprendizaje en contexto (*in-context learning*): un codificador de tablas comprime cada fila en un embedding y un transformer ICL predice 99 cuantiles (`q001`..`q099`, niveles 0.01..0.99) del objetivo para filas sin etiquetar a partir de filas de contexto etiquetadas, en una sola pasada y sin entrenamiento por dataset.

Es relevante porque demuestra que un modelo de 0,35M de parametros, entrenado exclusivamente con tablas sinteticas de un prior estructural-causal reducido, puede competir con un RandomForest por defecto de AutoGluon en el subconjunto de regresion de TabArena: 10/13 victorias y geo-RMSE de 0,948 en su configuracion de inferencia recomendada (8 estimadores, contexto de 16384 filas, tope de 250 columnas). Combina las lecciones de los niveles femto y zepto: enfasis en el codificador (3 etapas intercaladas) mas destilacion de un profesor nano.

La arquitectura es un transformer de atencion intercalada columna/fila con celdas de d32 y un transformer ICL de 96 de ancho por 3 capas y 4 cabezas. El contexto de preentrenamiento es de 4096 filas y hasta 32 columnas, aunque la configuracion recomendada de inferencia extrapola a 16384 filas. Se publica bajo licencia Apache-2.0 con pesos en formato PyTorch (`model.pt`, `stage1.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tabular ICL con codificador de filas en 3 etapas intercaladas (atencion inducida por columna y por fila, inducidas 32, F8, lectura K3) y transformer ICL de 96 de ancho x 3 capas x 4 cabezas; embeddings de celda con Fourier agrupado (grupos de 3 columnas); escalado de atencion segun longitud (LogScale); cabeza de cuantiles de dos capas |
| Parametros totales | 0,35M (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 filas en preentrenamiento (etapa 2); configuracion recomendada de inferencia: 16384 filas (extrapolacion), tope de 250 columnas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular numerico, sin interfaz de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`model.pt`, `stage1.pt`) |

## Arquitectura y entrenamiento

El modelo procesa tablas mediante un codificador que transforma cada fila en un embedding: celdas de dimension 32, embeddings de celda con Fourier agrupado en grupos de 3 columnas, y tres etapas intercaladas de atencion inducida por columna y por fila (32 inducidas, F8, lectura K3). Sobre ese codificador actua un transformer ICL de 96 dimensiones de ancho, 3 capas y 4 cabezas con escalado de atencion sensible a la longitud (LogScale), rematado por una cabeza de cuantiles de dos capas. La prediccion puntual se obtiene como media o mediana sobre los 99 cuantiles previstos.

El preentrenamiento consta de dos etapas sobre extracciones frescas de un prior estructural-causal reducido (2-32 columnas): la etapa 1 usa 512 filas, 40K pasos con 64 tablas, lr 3e-4 con scheduling coseno; la etapa 2 usa entre 256 y 4096 filas, 10K pasos, lr 4e-5 y aumentos de realismo y valores faltantes. La funcion de perdida es *pinball* promediada sobre 99 cuantiles con objetivos estandarizados por contexto, optimizada con Muon y AdamW. Autor citado: NVIDIA KumoTabular (arXiv:2611.23001).

Adicionalmente se aplica destilacion con un profesor congelado de nivel nano (perdida = pinball-99 + MSE entre cuantiles del estudiante y del profesor) a alpha=1.0, seguida de una continuacion de etapa 2 a alpha=3.0 inicializada desde el checkpoint alpha=1. Segun el autor, alpha=3 aporta unos 0,3 puntos porcentuales de mejora en geo-RMSE frente a alpha=1; el checkpoint publicado como `model.pt` es la continuacion alpha=3 final, y `stage1.pt` es el checkpoint alpha=1.

## Capacidades

- Regresion tabular en contexto: prediccion de un objetivo numerico sin entrenamiento por dataset, con codificador y transformador en una sola pasada.
- Prediccion cuantilica: 99 cuantiles (`q001`..`q099`, niveles 0.01..0.99) por fila de consulta, en unidades originales del objetivo.
- Prediccion puntual derivada como media o mediana de los cuantiles.
- Aprendizaje en contexto sobre filas etiquetadas de contexto y filas no etiquetadas de consulta.
- Extrapolacion a 16384 filas de contexto (mas alla de las 4096 filas de preentrenamiento) y a 250 columnas.
- Sin cabeza de clasificacion (solo regresion).
- Idiomas: no disponible (no aplica; entrada numerica tabular).
- Tool calling y agentes: no aplica / no disponible.

## Casos de uso

- Prediccion de rendimiento fisico en ingenieria (por ejemplo, superconductividad, capacidad termica o resistencia de materiales): el modelo estima la distribucion del objetivo a partir de tablas experimentales etiquetadas, y los 99 cuantiles permiten construir intervalos de prediccion sin reentrenar por dataset.
- Pronostico de propiedades moleculares en quimica computacional (QSAR-TID-11 en el benchmark): se usa como estimador cuantilico en pipelines de cribado, aunque en tablas con muchas columnas conviene respetar el tope de 250 y combinar con estimadores clasicos.
- Valoracion de inmuebles o seguros (mercados con tablas de miles de filas): la prediccion cuantilica permite ofrecer no solo el valor esperado, tambien cuantiles de riesgo (por ejemplo, el percentil 90 o 10) para pricing y provisiones.
- Analisis de demanda y series con variables tabulares de contexto: en problemas de regresion sobre tablas de hasta 4096-16384 filas, el modelo ofrece un baseline rapido sin entrenamiento por tarea; sirve como estimador inicial en comparacion con RandomForest o boosting.
- Evaluacion de riesgo crediticio o scoring con censura asimetrica: el uso de cuantiles permite modelar colas y escenarios de perdida sin asumir normalidad.
- Investigacion sobre modelos fundacionales tabulares: el checkpoint y el stage1 permiten reproducir la comparativa entre destilacion alpha=1 y alpha=3 y estudiar extrapolacion en contexto de 16384 filas.
- Benchmarking reproducible de pipelines: al ser un modelo de 0,35M y de inferencia rapida, se puede ejecutar en portatil con GPU o CPU y usarse como prueba de integracion en herramientas comparativas de TabArena.

## Benchmarks y rendimiento

Subconjunto de regresion de TabArena: 13 datasets, 222 splits, metrica RMSE. RF = AutoGluon RandomForest con valores por defecto y los mismos splits. La fila de `atto` distingue la configuracion comparable entre niveles (4 estimadores, contexto 4096) de la recomendada (8 estimadores, contexto 16384, 250 columnas).

| Nivel | Parametros | geo-RMSE vs RF | Victorias vs RF | Tiempo total ajuste / inferencia (222 splits) |
|---|---|---|---|---|
| micro | 3,67M | 0,942 | 10/13 | 45,6s / 32,2s |
| nano | 2,22M | 0,943 | 10/13 | 45,0s / 30,5s |
| pico | 0,72M | 0,974 | 8/13 | 32,4s / 17,7s |
| femto | 0,40M | 1,017 | 7/13 | 26,5s / 11,9s |
| atto (destilado, alpha3) | 0,35M | 0,985 comparable / 0,948 recomendada | 7/13 comparable / 10/13 recomendada | 85s / 36s en configuracion recomendada |
| zepto (destilado) | 0,18M | 1,025 (1,000 @8est/ctx8192) | 6/13 (8/13 recomendada) | 26,1s / 11,2s |
| Kumo-Small (referencia upstream) | 28,5M | 0,859 | 12/13 | 272,8s / 209,1s |

Precisiones del autor: las derrotas restantes con la configuracion recomendada son QSAR-TID-11 (tope de columnas en tabla ancha), superconductividad (+0,6%) y Fiat500 (+0,13%, margen de moneda al aire). Con contexto 16384 (extrapolacion mas alla de las 4096 filas de preentrenamiento) se invierten resultados en diamonds y protein; contexto 32768 tambien alcanza 10/13 con geo-RMSE 0,952.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano de checkpoint (0,35M de parametros, repo de 0,0 GB) es muy reducido, por lo que cabe en CPU y GPU de consumo.
- GPU recomendadas: no especificadas; el autor menciona mediciones en GPU de portatil (wall-clock).
- Cabe en cualquier GPU de consumo actual y, segun su tamano, es viable en CPU para tablas pequenas; el autor no indica limites concretos.
- Opciones de despliegue: libreria propia `kogumo` (`pip install kogumo`, https://github.com/frankiethull/kogumo), con carga via `NanoKumoTabular.from_pretrained("Nanite-Labs/nanites-kogumo-atto-tabular", "model.pt", device=...)` y dependencia de PyTorch y del paquete `sdm`. No se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: 85s de ajuste total / 36s de inferencia sobre 222 splits en configuracion recomendada (8 estimadores, contexto 16384, 250 columnas), medidos en GPU de portatil segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | geo-RMSE vs RF | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| nanites-kogumo-atto-tabular | 0,35M | 4096 filas (preentrenamiento); 16384 recomendado | 0,948 (recomendada) / 0,985 (comparable) | 10/13 / 7/13 | Apache-2.0 | HF + `kogumo` |
| kogumo-pico (mismo autor) | 0,72M | 4096 filas | 0,974 | 8/13 | Apache-2.0 | mismo ecosistema |
| kogumo-femto (mismo autor) | 0,40M | 4096 filas | 1,017 | 7/13 | Apache-2.0 | mismo ecosistema |
| Kumo-Small (NVIDIA, upstream) | 28,5M | no disponible | 0,859 | 12/13 | OpenMDW-1.1 | no redistribuido por Nanite-Labs |

## Limitaciones y advertencias

- Solo regresion con 99 cuantiles; no dispone de cabeza de clasificacion.
- Preentrenado con tablas sinteticas iid de hasta 4096 filas y 32 columnas; el contexto recomendado de 16384 filas es extrapolacion mas alla de la longitud de preentrenamiento (el autor lo indica y lo benchmarkea, pero conviene validar en el dominio propio).
- Los cambios de distribucion agrupados o temporales estan fuera de alcance, en linea con las limitaciones declaradas de KumoTabular upstream.
- Los resultados dependen de la configuracion de inferencia: en la configuracion comparable entre niveles las victorias bajan a 7/13 y el geo-RMSE a 0,985; cambios en estimadores, tope de columnas y contexto alteran las cifras.
- Sesgos y riesgo de alucinacion: no se documentan sesgos concretos en la informacion disponible; para un modelo tabular el error relevante es la calibracion de cuantiles fuera de la distribucion del prior sintetico.
- Se uso un unico seed de preentrenamiento y las velocidades son mediciones en GPU de portatil, por lo que la variabilidad puede ser mayor.
- Licencia Apache-2.0 cubre codigo y pesos; los pesos de KumoTabular upstream (OpenMDW-1.1) no se redistribuyen, el codigo backbone deriva de structured-data-models de NVIDIA (Apache-2.0) con avisos retenidos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular
- Repositorio `kogumo`: https://github.com/frankiethull/kogumo
- Paper KumoTabular (NVIDIA): arXiv:2611.23001 (https://arxiv.org/abs/2611.23001)
- Backbone structured-data-models (NVIDIA, Apache-2.0): no se ha proporcionado URL directa en la informacion disponible
