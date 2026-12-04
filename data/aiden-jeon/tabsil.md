# aiden-jeon/tabsil

## Resumen

TabSil es un modelo fundacional para datos tabulares desarrollado por Aiden-Jeon. Un unico conjunto de pesos resuelve tanto clasificacion como regresion: recibe una tabla de entrenamiento y predice las filas de test en un solo forward pass mediante aprendizaje en contexto (in-context learning), sin pasos de gradiente sobre los datos del usuario. Se entrenó exclusivamente con tablas sinteticas generadas a partir del prior graph SCM de TabICLv2, ampliado con dos grupos de transformaciones de tabla adaptadas del prior de Kumo-Tabular.

El modelo combina disenos publicados de TabPFN-3.5, Kumo-Tabular y TabICLv2, aunque no es un checkpoint de ninguno de ellos ni incluye sus pesos. La arquitectura `column_row_transformer` encadena etapas de columna y fila con una etapa final de atencion en contexto de 24 capas. Cuenta con 221.553.734 parametros y se distribuye bajo licencia Apache 2.0 en formato safetensors para PyTorch.

Su relevancia actual radica en que elimina el reentrenamiento por tarea en dominios tabulares: un mismo artefacto cubre clasificacion multiclase (hasta 160 clases), regresion cuantilica, columnas categoricas de alta cardinalidad y valores ausentes, con un pipeline de inferencia que gestiona ensamblado, transformaciones numericas y tablas anchas de forma automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (etapas de columna/fila + etapa de atencion en contexto) |
| Parametros totales | 221.553.734 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de filas de entrenamiento y 6.000 caracteristicas en evaluacion; entrenamiento cubierto hasta 10.240 filas y 100 caracteristicas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. Un codificador de celda (herencia de TabPFN-3.5) normaliza z-score cada caracteristica sobre las filas de entrenamiento, marca las celdas ausentes con un indicador y agrupa 3 caracteristicas por token, anadiendo caracteristicas de Fourier aprendidas y rangos ECDF por columna, con anchura 256. Le siguen 6 pares intercalados de bloque de columna (256 puntos inductivos que resumen las filas de entrenamiento) y bloque de fila (4 tokens CLS por fila, 4 cabezas cada uno); las 4 salidas CLS se concatenan en un vector de fila de 1.024 dimensiones. Las filas de test leen los resumenes de las filas de entrenamiento pero nunca entre si. La etapa en contexto final tiene 24 capas, 16 cabezas y anchura 1.024, con atencion de filas de entrenamiento entre si y de filas de test solo hacia entrenamiento. La temperatura de atencion usa RMSNorm q/k sin ganancia multiplicada por un log-scale aprendido (`logscale`; en la etapa de fila `gated_logscale` con puerta de query segun QASSMax de TabICLv2), sin soft-cap de logits.

Las salidas difieren por tarea: clasificacion mediante un decodificador de recuperacion multiclase (TabPFN-3.5) y regresion con 999 cuantiles entrenados con perdida pinball (Kumo-Tabular), convertidos en una distribucion sobre 5.000 buckets. Los codificadores de objetivo y un MLP pre-cabeza son especificos por tarea; el resto se comparte. El entrenamiento sigue dos etapas del curriculum TabICLv2: etapa 1 de 250.000 pasos sobre tablas de 1.024 filas con prior `graph_scm` (32xH100, 49,8 h, 1.593 H100-horas, lr pico 8e-4) y etapa 2 de 10.000 pasos sobre tablas de 400 a 10.240 filas con prior `graph_scm_hicard_missing` (8xH100, 25,1 h, 200 H100-horas, lr pico 1e-4, optimizador reiniciado). Ambos usan lotes de 256 tablas, optimizador Muon (momentum 0,9, weight decay desacoplado 0,01), warmup del 1% con decaimiento coseno, clip de gradiente 10, autocast bf16 con matmuls TF32 y `torch.compile`. La inferencia (tabsil 0.1.1+) emplea un ensemble de 8 miembros con barajado de caracteristicas y clases, columna identificadora de fila, cuatro transformaciones numericas ciclicas (identidad, Yeo-Johnson, escalado robusto y rank-Gauss), one-hot para categoricas de hasta 20 categorias y reparto balanceado en tablas de mas de 768 columnas.

## Capacidades

- Clasificacion tabular multiclase con hasta 160 clases en un solo forward pass.
- Regresion tabular con prediccion cuantilica (999 cuantiles, distribucion sobre 5.000 buckets).
- Aprendizaje en contexto: no requiere entrenamiento ni ajuste fino sobre los datos del usuario.
- Manejo nativo de valores ausentes mediante indicadores de celda y prior de missing dependiente del valor.
- Soporte de columnas categoricas de alta cardinalidad, con columna adicional de log(1 + frecuencia) para categorias de mas de 20 valores.
- Procesamiento de tablas anchas (mas de 768 columnas) mediante reparto balanceado entre miembros del ensemble.
- Transformaciones numericas automaticas por miembro (Yeo-Johnson, escalado robusto, rank-Gauss).
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas: es un modelo exclusivamente tabular.

## Casos de uso

- Scoring de riesgo crediticio: se entrega la tabla historica de solicitudes con su etiqueta de impago y el modelo puntua las nuevas solicitudes en un forward pass, sin reentrenar por cada campana.
- Prediccion de churn en SaaS: con un historico de uso, plan y datos de cuenta, TabSil estima la probabilidad de baja de cada cliente actual, aprovechando el tratamiento automatico de categoricas de alta cardinalidad como el identificador de plan.
- Deteccion de fraude transaccional: la regresion cuantilica permite estimar intervalos de importe esperado por transaccion y marcar desviaciones, con el ensemble de 8 miembros aportando robustez frente a transformaciones dispares de las variables.
- Prediccion de precios inmobiliarios: regresion sobre tablas con mezcla de variables numericas y categoricas (barrio, tipo de inmueble, antiguedad), donde el modelo devuelve una distribucion completa en lugar de un unico punto.
- Triaje clinico: clasificacion de pacientes en categorias de riesgo a partir de analiticas con valores ausentes frecuentes, soportados de forma nativa por el indicador de celda y el prior de missing.
- Mantenimiento predictivo industrial: regresion sobre lecturas de sensores y metadatos de equipo para estimar vida util restante, con tablas de hasta miles de filas y decenas de caracteristicas dentro del rango de entrenamiento.
- Clasificacion de tickets de soporte por categoria: hasta 160 clases posibles en una sola pasada, util para enrutado automatico cuando no se dispone de un modelo supervisado entrenado.
- Exploracion rapida en ciencia de datos: prototipado de baselines tabulares en minutos, ya que `fit` procesa las filas de entrenamiento una vez y `predict` solo ejecuta las filas de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 221,5 millones de parametros, los pesos en bf16 ocupan aproximadamente 0,44 GB, aunque el consumo real depende del tamano de la tabla de entrenamiento en contexto (hasta 1.000.000 de filas y 6.000 caracteristicas en evaluacion) y del ensemble de 8 miembros.
- GPU recomendadas: no disponible; el entrenamiento se realizo en H100, pero no se documentan requisitos minimos de inferencia.
- Cabe en GPU de consumo: probable en terminos de pesos (cualquier GPU con mas de 8 GB en bf16), aunque tablas grandes en contexto pueden exceder la memoria de tarjetas de gama media.
- Opciones de despliegue: libreria `tabsil` (version 0.1.1 o posterior) sobre PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles; la model card solo indica que `fit` ejecuta las filas de entrenamiento una vez y `predict` solo las filas de test.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (filas) | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabSil | 221.553.734 | hasta 1.000.000 en evaluacion; entrenado hasta 10.240 | Clasificacion y regresion | Apache 2.0 | Hugging Face y GitHub |
| TabPFN-3.5 | no disponible | hasta 1.000.000 (referencia citada) | Clasificacion y regresion | no disponible | no disponible |
| TabICLv2 | no disponible | no disponible | Clasificacion y regresion | no disponible | no disponible |
| Kumo-Tabular | no disponible | no disponible | Clasificacion y regresion | no disponible | no disponible |

Los tres modelos de comparacion se citan en la model card como fuentes de diseno y prior, pero no se proporcionan sus especificaciones completas ni resultados comparativos en la informacion disponible.

## Limitaciones y advertencias

- Cobertura de entrenamiento limitada a tablas de hasta 10.240 filas y 100 caracteristicas (la version v1 cubria 60.000 filas); las tablas mayores se evaluan pero quedan fuera del regimen de entrenamiento.
- Los limites de evaluacion (1.000.000 de filas, 6.000 caracteristicas, 160 clases) no garantizan calidad equivalente a la observada dentro del rango entrenado.
- Riesgo de alucinacion estadistica: al no ajustar gradientes sobre los datos del usuario, el modelo puede producir predicciones poco calibradas en distribuciones alejadas del prior sintetico.
- Sesgos potenciales heredados del prior graph SCM y de las transformaciones de Kumo-Tabular; no se documenta una evaluacion de equidad por subgrupos.
- El modelo no procesa texto ni imagenes: cualquier dato no tabular debe preprocesarse externamente.
- La inferencia depende de la libreria `tabsil` 0.1.1 o posterior para reproducir los numeros de la version v1.2; la version 0.1.0 usa una configuracion distinta (sin columnas de recuento, temperatura 0,9).
- No se documentan tipos de cuantizacion ni optimizaciones de despliegue, lo que limita las estimaciones de coste en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/aiden-jeon/tabsil
- Codigo: https://github.com/Aiden-Jeon/tabsil
- Paper TabICLv2: https://arxiv.org/abs/2602.11139
- Paper adicional citado en tags: https://arxiv.org/abs/2609.17895
