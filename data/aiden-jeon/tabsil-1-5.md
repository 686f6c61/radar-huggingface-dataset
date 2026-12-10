# aiden-jeon/tabsil-1-5

## Resumen

TabSil 1.5 es un modelo fundacional para datos tabulares desarrollado por aiden-jeon. Se trata de un modelo de tipo prior-data-fitted network (PFN) que, con un unico conjunto de pesos, resuelve tanto clasificacion como regresion tabular mediante aprendizaje en contexto: se le proporciona una tabla de entrenamiento y predice las filas de test en un solo pase hacia delante, sin pasos de gradiente sobre los datos del usuario. Con 221.548.733 parametros, esta implementacion concreta (v1.5) emplea una arquitectura denominada `column_row_transformer`, que combina etapas de columnas y filas con una etapa final de atencion en contexto.

El modelo es relevante porque elimina la necesidad de reentrenamiento por tarea en problemas tabulares, un nicho tradicionalmente dominado por gradient boosting (XGBoost, LightGBM, CatBoost). TabSil compite con propuestas recientes como TabPFN y Kumo-Tabular, de cuyos disenos toma prestados componentes (codificador de celdas, etapas columna/fila, decodificador de recuperacion multiclase y prediccion de cuantiles). La version 1.5 mantiene la arquitectura de v1.2 pero amplia el entrenamiento: 500.000 pasos en la etapa 1 (frente a 250.000) y 40.000 en la etapa 2 (frente a 10.000).

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El modelo esta pensado para tablas de hasta 160 clases, 1.000.000 de filas de entrenamiento y 6.000 caracteristicas en evaluacion, aunque su entrenamiento cubrio hasta 10.240 filas y 100 caracteristicas. No dispone de soporte multilingue ni de generacion de texto: es un modelo exclusivamente tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | column_row_transformer (codificador de celdas + etapas columna/fila + etapa en contexto) |
| Parametros totales | 221.548.733 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 1.000.000 de filas de entrenamiento y 6.000 caracteristicas en evaluacion; entrenado hasta 10.240 filas y 100 caracteristicas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se organiza en tres bloques. El codificador de celdas, tomado de TabPFN-3.5, normaliza z-scores cada caracteristica sobre las filas de entrenamiento, marca las celdas ausentes con un indicador y agrupa tres caracteristicas por token; anade caracteristicas de Fourier aprendidas y rangos ECDF dentro de columna, con anchura 256. Las etapas de columna y fila, adaptadas de Kumo-Tabular, consisten en 6 pares intercalados de un bloque de columna (256 puntos inductores que resumen las filas de entrenamiento) y un bloque de fila (4 tokens CLS por fila), con 4 cabezas cada uno; las 4 salidas CLS se unen en un vector de fila de 1.024 dimensiones. Las filas de test leen los resumenes de las filas de entrenamiento pero nunca entre si. La etapa en contexto, de TabPFN-3.5, tiene 24 capas, 16 cabezas y anchura 1.024, donde las filas de entrenamiento se atienden entre si y las de test solo a las de entrenamiento.

La temperatura de atencion sigue el diseno de Kumo-Tabular: RMSNorm sin ganancia en q/k multiplicado por un log-scale aprendido (`logscale`; la etapa de fila usa `gated_logscale` con puerta de consulta segun QASSMax de TabICLv2), sin soft-cap de logits. La salida de clasificacion emplea un decodificador de recuperacion multiclase de TabPFN-3.5; la de regresion predice 999 cuantiles entrenados con perdida pinball, convertidos en una distribucion sobre 5.000 buckets. Los codificadores de objetivo y un MLP pre-cabeza son especificos por tarea; el resto se comparte.

El entrenamiento sigue el curriculum de TabICLv2 en dos etapas (tablas cortas y tablas largas), con lotes de 256 tablas, una tarea por paso, optimizador Muon (momentum 0.9, weight decay desacoplado 0.01), calentamiento del 1% y decaimiento coseno, recorte de gradiente 10, autocast bf16 con matmuls TF32 y `torch.compile`. Los datos son exclusivamente tablas sinteticas del prior graph SCM de TabICLv2, ampliadas con dos grupos de transformaciones de tabla adaptadas del prior de Kumo-Tabular.

## Capacidades

- Clasificacion tabular en contexto hasta 160 clases, sin ajuste fino sobre los datos del usuario.
- Regresion tabular mediante prediccion de 999 cuantiles y distribucion sobre 5.000 buckets.
- Aprendizaje en contexto: un solo pase hacia delante sobre la tabla de entrenamiento y las filas de test.
- Manejo de valores ausentes mediante indicadores de celda.
- Transformaciones numericas multiples por miembro del ensemble (valores crudos, Yeo-Johnson, escalado robusto, rank-Gauss).
- Codificacion one-hot de categoricas con hasta 20 categorias y columna de log-frecuencia para las de mas categorias.
- Gestion de tablas anchas (mas de 768 columnas) repartiendo columnas entre miembros del ensemble.
- Gestion de tablas grandes mediante submuestreo de filas por miembro (mas de 50.000 filas en regresion, 200.000 en clasificacion).
- Ensemble de 8 miembros con mezcla de transformaciones y promedio de softmax (clasificacion) o combinacion de distribuciones (regresion).
- No soporta tool calling, agentes, vision, audio ni generacion de texto.

## Casos de uso

- Scoring de riesgo crediticio: el modelo puede recibir una tabla historica de solicitudes con su etiqueta de impago y predecir la probabilidad de impago de nuevas solicitudes en un solo pase, sin reentrenar por cada cartera ni por cada cambio de poblacion.
- Prediccion de churn en SaaS: con un historico de clientes y su estado de baja, TabSil clasifica en contexto los clientes activos, lo que permite recalcular predicciones a diario sin pipeline de reentrenamiento.
- Regresion de precios inmobiliarios: dada una tabla de inmuebles con caracteristicas y precio, el modelo estima la distribucion de precios de nuevos inmuebles mediante sus cuantiles, util para intervalos de confianza en tasaciones.
- Deteccion de fraude transaccional: la clasificacion en contexto con manejo nativo de valores ausentes y categoricas de alta cardinalidad (log-frecuencia) encaja con tablas de transacciones donde muchas columnas son opcionales.
- Prediccion de demanda y series tabulares agregadas: la regresion por cuantiles permite obtener bandas de prediccion para planificacion de inventario a partir de tablas de historicos agregados por producto y periodo.
- Diagnostico asistido en datos clinicos tabulares: con tablas de pacientes y variables analiticas, el modelo clasifica en contexto sin exponer los datos a reentrenamiento, lo que simplifica el cumplimiento en entornos regulados.
- Baseline rapido en competiciones y prototipado: al no requerir ajuste de hiperparametros ni entrenamiento, sirve como referencia inmediata frente a gradient boosting antes de invertir en ingenieria de caracteristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre TabArena y BeyondArena, pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni de tareas tabulares comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 221,5 millones de parametros; en bf16 los pesos ocupan aproximadamente 0,44 GB, y en fp32 unos 0,89 GB. El consumo real depende del tamano de la tabla de contexto (filas y caracteristicas), que domina la memoria de activaciones.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para tablas de tamano moderado; para tablas grandes (cientos de miles de filas, miles de caracteristicas) se recomienda A100 o H100 por memoria y ancho de banda.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, siempre que la tabla de contexto quepa en memoria.
- Opciones de despliegue: el paquete oficial `tabsil` (version 0.2.3 o superior para tablas grandes) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. La model card indica que `fit` procesa las filas de entrenamiento una vez y `predict` solo las filas de test, lo que reduce el coste por prediccion, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (filas / caracteristicas) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TabSil 1.5 | 221,5 M | 1.000.000 / 6.000 (evaluacion); 10.240 / 100 (entrenamiento) | Clasificacion y regresion tabular en contexto | Apache 2.0 | Hugging Face (aiden-jeon/tabsil-1-5) |
| TabPFN-3.5 | no disponible | hasta 1.000.000 / 6.000 segun la model card de TabSil | Clasificacion y regresion tabular en contexto | no disponible en la informacion | no disponible en la informacion |
| Kumo-Tabular | no disponible | no disponible | Clasificacion y regresion tabular en contexto | no disponible en la informacion | no disponible en la informacion |
| TabICLv2 | no disponible | no disponible | Clasificacion y regresion tabular en contexto | no disponible en la informacion | no disponible en la informacion |

Los datos de TabPFN-3.5, Kumo-Tabular y TabICLv2 se citan solo como referencias de diseno en la model card de TabSil; no se dispone de sus especificaciones completas ni de resultados comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento cubrio hasta 10.240 filas y 100 caracteristicas, aunque la evaluacion se realice con limites mucho mayores (1.000.000 de filas y 6.000 caracteristicas); el rendimiento fuera del regimen de entrenamiento puede degradarse.
- Los pesos estan entrenados exclusivamente con tablas sinteticas del prior graph SCM de TabICLv2 y transformaciones de Kumo-Tabular; pueden existir sesgos derivados de la distribucion sintetica que no reflejen dominios reales.
- Riesgo de calibracion deficiente en clasificacion multiclase con muchas clases o en regresion con colas pesadas, dado el decodificador de recuperacion y la discretizacion en 5.000 buckets.
- No soporta texto, vision, audio ni tool calling; no es un modelo de lenguaje y no debe usarse para tareas generativas.
- La gestion de tablas grandes y anchas depende de la version del paquete `tabsil` (0.2.3 o superior para submuestreo de filas); versiones anteriores no aplican ese comportamiento.
- La model card advierte de que las cifras de benchmarks se midieron con `tabsil` 0.2.2 y no se repitieron con la version posterior, salvo TabArena y BeyondArena.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- No se documentan garantias de robustez ante cambios de distribucion (data drift) ni validacion en dominios regulados.

## Enlaces

- Hugging Face: https://huggingface.co/aiden-jeon/tabsil-1-5
- Repositorio de codigo: https://github.com/Aiden-Jeon/tabsil
- Version anterior (v1 y v1.2): https://huggingface.co/aiden-jeon/tabsil
- Paper TabICLv2: https://arxiv.org/abs/2602.11139
- Paper citado en tags: https://arxiv.org/abs/2611.23001
- Paper citado en tags: https://arxiv.org/abs/2609.17895
