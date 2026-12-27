# Nanite-Labs/nanites-kogumo-atto-tabular

## Resumen

Kogumo atto es un modelo fundacional tabular de escala nano (0,35 M de parametros) desarrollado por Nanite-Labs para regresion sobre datos tabulares mediante aprendizaje en contexto. Deriva de KumoTabular de NVIDIA (arXiv:2611.23001) y comprime en un unico checkpoint el enfoque de dos variantes anteriores: enfasis en el codificador (tres etapas intercaladas) y destilacion desde un profesor de tier nano.

El modelo recibe filas etiquetadas como contexto y filas sin etiqueta como consulta, y predice en una sola pasada hacia delante 99 cuantiles del objetivo (`q001` a `q099`, niveles 0,01 a 0,99) sin entrenamiento por conjunto de datos. La prediccion puntual se obtiene como media o mediana de los cuantiles. Se preentreno exclusivamente con tablas sinteticas generadas por un prior estructural-causal reducido, de 2 a 32 columnas.

Su relevancia radica en que demuestra que un modelo de 0,35 M de parametros puede igualar o superar a RandomForest por defecto en 10 de 13 conjuntos de datos de la suite TabArena de regresion cuando se usa su configuracion de inferencia recomendada (8 estimadores, contexto de 16 384 filas, tope de 250 columnas), con un coste de ajuste e inferencia muy inferior al de modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de aprendizaje en contexto (ICL) con codificador de tabla de 3 etapas intercaladas (inducing 32, F8, lectura K3), embeddings de celda con Fourier agrupado (grupos de 3 columnas), atencion inducida por columnas intercalada con atencion por filas, escalado de atencion dependiente de longitud (LogScale) y cabeza de cuantiles de dos capas; transformer ICL de 96 de ancho, 3 capas y 4 cabezas |
| Parametros totales | 349 515 (0,35 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Preentrenamiento hasta 4096 filas; configuracion recomendada de inferencia a 16 384 filas (extrapolacion); se han evaluado 32 768 filas |
| Tipos de cuantizacion | No disponible (checkpoint en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (modelo numerico tabular, sin procesamiento de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) y safetensors float32 (`model.safetensors`); checkpoint intermedio `stage1.pt` |

## Arquitectura y entrenamiento

La arquitectura consta de dos bloques. Primero, un codificador de tabla que comprime cada fila en un embedding de dimension 32 mediante embeddings de celda con Fourier agrupado en grupos de tres columnas, seguido de tres etapas intercaladas de atencion a columnas inducida y atencion a filas con lectura K3. Despues, un transformer de aprendizaje en contexto de 96 unidades de ancho, 3 capas y 4 cabezas que predice los 99 cuantiles del objetivo para las filas de consulta a partir de las filas de contexto etiquetadas. El modelo carece de embeddings posicionales de fila y usa un escalado de consulta `LogScale` proporcional a log(n), lo que permite extrapolar el contexto por encima de la longitud vista en preentrenamiento.

El preentrenamiento se hizo en dos etapas sobre tablas sinteticas generadas por un prior estructural-causal reducido con 2 a 32 columnas. La etapa 1 uso 512 filas, 40 000 pasos con 64 tablas por lote y tasa de aprendizaje 3e-4 con decaimiento coseno. La etapa 2 uso tablas de 256 a 4096 filas, 10 000 pasos y tasa de aprendizaje 4e-5, con aumentos de realismo y de valores faltantes activados. La funcion de perdida es pinball promediada sobre los 99 cuantiles con objetivos estandarizados respecto al contexto, y se emplearon los optimizadores Muon y AdamW. Posteriormente se aplico destilacion desde un profesor congelado de tier nano con perdida pinball-99 mas MSE entre los cuantiles del estudiante y del profesor, primero con alpha 1,0 y despues una continuacion de etapa 2 con alpha 3,0, que aporto aproximadamente un 0,3 % de mejora en geo-RMSE frente a alpha 1,0.

## Capacidades

- Regresion tabular en contexto: predice 99 cuantiles del objetivo para filas sin etiqueta a partir de filas etiquetadas, en una sola pasada hacia delante y sin entrenamiento especifico por conjunto de datos.
- Estimacion de incertidumbre: la salida completa de cuantiles permite construir intervalos de prediccion y distribuciones condicionales.
- Uso como estimador conjunto (ensemble) interno: la configuracion recomendada usa 8 estimadores.
- Extrapolacion de contexto por encima de 4096 filas hasta 16 384 (y evaluado a 32 768) con hasta 250 columnas.
- Destilado de un modelo de mayor capacidad, lo que traslada parte del rendimiento del tier nano a un checkpoint de 0,35 M.
- Solo regresion: no soporta clasificacion, generacion de texto, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prediccion de precios o comportamiento de tratamientos en tablas estructuradas de pequeno y medio tamano: al no requerir entrenamiento por conjunto de datos, basta pasar filas historicas como contexto y consultar filas nuevas para obtener la prediccion en una sola pasada.
- Regresion con cuantificacion de incertidumbre en entornos de riesgo: la salida de 99 cuantiles permite obtener intervalos de confianza calibrados para decidir umbrales de aprobacion crediticia o alertas operativas.
- Sustitucion ligera de RandomForest en pipelines de datos: en la configuracion recomendada gana en 10 de 13 conjuntos de TabArena, por lo que puede actuar como linea base automatizada de bajo coste computacional en entornos con CPU o GPU modesta.
- Prototipado rapido de modelos tabulares sin ingenieria de caracteristicas ni ajuste de hiperparametros: al operar en contexto, el usuario solo necesita separar filas de contexto y de consulta.
- Prediccion sobre tablas anchas de hasta 250 columnas: el tope de columnas recomendado cubre conjuntos de datos con muchas variables, como los de quimica cuantitativa o sensores, en experimentos de evaluacion.
- Evaluacion comparativa de metodos fundacionales: sirve como referencia para medir cuanto rendimiento se obtiene con solo 0,35 M de parametros frente a tieres nano y micro en estudios de escalado.

## Benchmarks y rendimiento

Resultados publicados en el subconjunto de regresion de TabArena (13 conjuntos de datos, 222 particiones, metrica RMSE geomean respecto a RandomForest por defecto):

| Tier | Parametros | Geo-RMSE vs RF | Victorias vs RF | Ajuste / inferencia total (222 particiones) |
|---|---|---|---|---|
| micro | 3,67 M | 0,942 | 10/13 | 45,6 s / 32,2 s |
| nano | 2,22 M | 0,943 | 10/13 | 45,0 s / 30,5 s |
| pico | 0,72 M | 0,974 | 8/13 | 32,4 s / 17,7 s |
| femto | 0,40 M | 1,017 | 7/13 | 26,5 s / 11,9 s |
| atto (destilado, alpha 3) | 0,35 M | 0,985 comparable / 0,948 recomendada | 7/13 comparable / 10/13 recomendada | 85 s / 36 s en configuracion recomendada |
| zepto (destilado) | 0,18 M | 1,025 (1,000 con 8 estimadores y contexto 8192) | 6/13 (8/13 recomendada) | 26,1 s / 11,2 s |
| Kumo-Small (referencia) | 28,5 M | 0,859 | 12/13 | 272,8 s / 209,1 s |

Extrapolacion de contexto del checkpoint atto (TabArena regresion, 222 particiones):

| Configuracion | Geo vs RF | Victorias vs RF | Ajuste | Inferencia | Total |
|---|---|---|---|---|---|
| e4, ctx 4096 (comparable) | 0,985 | 7/13 | 31,2 s | 15,9 s | 47,1 s |
| e8, ctx 4096 | 0,977 | 8/13 | 39,2 s | 26,6 s | 65,8 s |
| e8, ctx 8192 | 0,963 | 8/13 | 55,8 s | 29,7 s | 85,5 s |
| e8, ctx 16384 (cols 100) | 0,954 | 10/13 | 73,5 s | 31,1 s | 104,6 s |
| e8, ctx 16384, cols 250 (recomendada) | 0,948 | 10/13 | 84,7 s | 36,4 s | 121,2 s |
| e8, ctx 32768 (cols 100) | 0,952 | 10/13 | 91,6 s | 34,0 s | 125,5 s |

Derrotas restantes en la configuracion recomendada: QSAR-TID-11 (limite de columnas en tabla ancha), superconductivity (+0,6 %) y Fiat500 (+0,13 %, margen de lanzamiento de moneda). Segun el autor, ampliar el contexto de 4k a 16k con 8 estimadores y 100 columnas aporta -2,27 % de geo-RMSE y convierte dos conjuntos de datos en victorias (diamonds -5,2 %, physiochemical_protein -9,8 %; superconductivity -8,7 %), a costa de 1,87x de tiempo de ajuste y 1,59x de tiempo total frente a e8/c4k.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 349 515 parametros en float32 el modelo pesa aproximadamente 1,4 MB, y la memoria dominante sera la de las representaciones de contexto (hasta 16 384 filas y 250 columnas en la configuracion recomendada), que crece con el tamano de la tabla y el numero de estimadores.
- GPU recomendadas: no disponible; el ejemplo de uso selecciona CUDA si esta disponible y CPU en caso contrario, por lo que el modelo puede ejecutarse en ambos.
- Cabe en GPU de consumo: si, dado el tamano del modelo; la restriccion real es la memoria necesaria para el codificador con contextos largos, no los pesos.
- Opciones de despliegue: paquete Python `kogumo` (`NanoKumoTabular.from_pretrained`) sobre PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en TabArena completo (222 particiones) con la configuracion recomendada, 84,7 s de ajuste y 36,4 s de inferencia; en la configuracion comparable e4/ctx 4096, 31,2 s de ajuste y 15,9 s de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Geo vs RF (TabArena regresion) | Victorias vs RF | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kogumo atto (destilado) | 0,35 M | 4096 (recomendado 16 384) | 0,985 / 0,948 recomendada | 7/13 / 10/13 | Apache 2.0 | Hugging Face y GitHub (`kogumo`) |
| Kogumo femto | 0,40 M | 4096 en protocolo comparable | 1,017 | 7/13 | No disponible | Mismo ecosistema Kogumo |
| Kogumo zepto (destilado) | 0,18 M | 4096 (8192 con 8 estimadores) | 1,025 (1,000 a 8192 con 8 estimadores) | 6/13 (8/13 recomendada) | No disponible | Mismo ecosistema Kogumo |
| Kumo-Small (referencia) | 28,5 M | No disponible | 0,859 | 12/13 | No disponible | Referencia de NVIDIA KumoTabular (arXiv:2611.23001) |

## Limitaciones y advertencias

- Solo regresion: no soporta tareas de clasificacion ni otras modalidades.
- Preentrenado exclusivamente con tablas sinteticas de un prior estructural-causal reducido de 2 a 32 columnas; el comportamiento en tablas reales fuera de ese rango de columnas no esta garantizado.
- La configuracion recomendada (contexto 16 384 filas) extrapola por encima de la longitud maxima vista en preentrenamiento (4096 filas), con coste mayor de tiempo y memoria; el propio autor la describe como extrapolacion.
- Peor rendimiento en tablas anchas (QSAR-TID-11) y en dos conjuntos de datos con diferencias pequenas frente a RandomForest.
- La metrica de referencia es RMSE geomean frente a RandomForest por defecto en una suite concreta (13 conjuntos de datos, 222 particiones); no hay garantias fuera de ese protocolo.
- No se documentan sesgos, idiomas ni riesgos de alucinacion al tratarse de un modelo numerico sin salida de texto.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se han declarado restricciones adicionales en la informacion disponible.
- Checkpoint publicado en float32 sin versiones cuantizadas; no hay datos sobre soporte de cuantizacion.
- Repositorio con 69 descargas y 0 me gusta: adopcion muy baja y ecosistema de herramientas joven (`kogumo`), lo que implica menor soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Nanite-Labs/nanites-kogumo-atto-tabular
- Repositorio del paquete: https://github.com/frankiethull/kogumo
- Articulo de referencia (NVIDIA KumoTabular): https://arxiv.org/abs/2611.23001
