# liminalplanes/uloc

## Resumen

ULoC (Unified Ladder of Causation) es un modelo fundacional especializado en inferencia causal sobre datos tabulares, desarrollado por Max Pagels bajo el nombre liminalplanes. A diferencia de los modelos de lenguaje, ULoC es un transformer disperso (sparse transformer) de 48,8 millones de parametros que responde en un unico forward pass a las tres capas de la escalera de causalidad de Pearl: asociacion, intervencion y contrafactuales, ademas de descubrimiento de grafos causales.

El modelo resuelve un problema practico recurrente en analitica: obtener estimaciones causales (ATE, CATE, ATT, curvas dosis-respuesta) y contrafactuales a nivel de unidad sin reentrenar un modelo por cada conjunto de datos. ULoC opera como zero-shot sobre cualquier tabla numerica o de tipo mixto, codificando automaticamente columnas categoricas y booleanas, y fusionando datos observacionales con datos intervencionales cuando estan disponibles.

Es relevante porque empaqueta en 195,1 MB de pesos en fp32 (safetensors) una funcionalidad que tradicionalmente requiere pipelines estadisticos ad hoc (DoWhy, EconML, causal-learn) o modelos especificos por tarea. Su licencia Apache 2.0 y la ausencia de dependencias de entrenamiento o priors en el codigo de inferencia facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (sparse transformer), inferencia causal |
| Parametros totales | 48.761.637 (48,8 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

ULoC es un transformer disperso disenado especificamente para datos tabulares, no un modelo de lenguaje adaptado. El motor de inferencia (`ULoCEngine`) aplica `fit()` sobre un DataFrame, lo que activa el cacheo KV de contexto, la codificacion automatica de columnas categoricas y booleanas, y un ensembling de identificadores de columna en tiempo de test (`n_ens=4` por defecto, configurable a `n_ens=1` para velocidad de un solo paso). Esta ultima tecnica reduce la sensibilidad al orden y a la identidad de las columnas.

El modelo cubre de forma nativa las tres capas de la escalera de causalidad: asociacion (prediccion distribucional e imputacion), intervencion (operadores `do()`, ATE, CATE, ATT, dosis-respuesta con intervalos creibles al 90% y fusion de datos observacionales e intervencionales) y contrafactuales a nivel de unidad mediante abduction con filas gemelas factuales (sesgo `same_unit_bias`). Ademas, `discover()` decodifica un DAG causal con F1 bayesiano-optimo, incluyendo aristas dirigidas (`a -> b`) y confusores ocultos (`a <-> b`).

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de RLHF o DPO; la model card no detalla el procedimiento de entrenamiento mas alla de las capacidades de inferencia.

## Capacidades

- Prediccion distribucional e imputacion sobre tablas numericas y mixtas (capa 1: asociacion).
- Estimacion de efectos causales: ATE, CATE, ATT y curvas dosis-respuesta con intervalos creibles al 90%.
- Intervenciones `do()` simples y multi-nodo, con tratamientos continuos o binarios.
- Fusion de datos observacionales e intervencionales mediante el argumento `interventions=`.
- Contrafactuales a nivel de unidad (`counterfactual`) y contrafactuales parciales con evidencia factual (`partial_counterfactual`).
- Descubrimiento de grafos causales dirigidos y deteccion de confusores ocultos (`discover()`).
- Codificacion automatica de variables categoricas y booleanas.
- Ensembling de identificadores de columna en test para mayor robustez.
- Inferencia zero-shot sobre conjuntos de datos no vistos, sin reentrenamiento.
- No soporta tool calling, agentes ni capacidades linguisticas o multimodales.

## Casos de uso

- Analisis de precios y elasticidad: usar `dose_response("price", "revenue", values=[...])` para estimar como varia la facturacion ante distintos niveles de precio, con intervalos creibles que cuantifican la incertidumbre de la estimacion.
- Evaluacion de campanas de marketing: `ate("discount", "revenue", t1=1.0, t0=0.0)` permite estimar el efecto medio del descuento sobre las ventas a partir de datos historicos observacionales, sin necesidad de un experimento A/B completo.
- Segmentacion de efectos heterogeneos: `cate` con `observe={"segment": 2.0}` identifica en que segmentos de clientes la intervencion tiene mayor impacto, util para priorizar esfuerzos comerciales.
- Analisis contrafactual a nivel de cliente: `counterfactual(row=42, target="revenue", do={"discount": 1.0})` responde a preguntas del tipo "que habria pasado con este cliente concreto si hubiera recibido el descuento", reescribiendo la fila factual.
- Descubrimiento de estructura causal en datos operacionales: `discover()` genera un DAG con aristas dirigidas y confusores ocultos, util para construir modelos mentales del negocio o para alimentar pipelines de feature engineering causales.
- Fusion de fuentes de datos heterogeneas: cuando se dispone de datos observacionales combinados con resultados de experimentos controlados, el argumento `interventions=` permite combinar ambas fuentes en una sola estimacion, aprovechando el diseno experimental para corregir sesgos observacionales.
- Imputacion con conciencia causal: `predict(target, observe=...)` puede usarse para imputar valores faltantes condicionados a variables observadas, manteniendo coherencia con la estructura causal aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 195,1 MB; el consumo real en memoria depende del tamano de la tabla y del cacheo KV de contexto, pero en cualquier caso es muy inferior al de un modelo de lenguaje.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM libre (RTX 3060, RTX 4090, etc.), e incluso es viable en CPU para tablas de tamano moderado.
- Opciones de despliegue: el paquete oficial `uloc` (instalable via `pip install "git+https://huggingface.co/liminalplanes/uloc"`), con backend PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles. El coste por inferencia escala con el numero de filas y columnas de la tabla; `n_ens=1` reduce el coste frente al valor por defecto `n_ens=4`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| ULoC | Transformer disperso tabular | 48,8 M | no disponible | Inferencia causal zero-shot (3 capas de Pearl + descubrimiento) | Apache 2.0 |
| DoWhy (Microsoft) | Libreria estadistica | no aplica | no aplica | Modelado causal con grafos y estimadores clasicos | MIT |
| EconML (Microsoft) | Libreria de ML causal | no aplica | no aplica | Estimacion de efectos heterogeneos (CATE, DML) | MIT |
| causal-learn | Libreria de descubrimiento | no aplica | no aplica | Algoritmos de descubrimiento causal (PC, GES, etc.) | MIT |

ULoC se diferencia de estas librerias en que es un modelo entrenado que resuelve multiples tareas causales en un unico forward pass, mientras que las alternativas son frameworks que requieren especificar el estimador y el grafo. No se dispone de comparaciones empiricas directas con modelos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues ni multimodales.
- La calidad de las estimaciones causales depende de los supuestos de identificacion implicitos; el modelo no sustituye un diseno experimental valido ni la validacion de supuestos causales por parte de un experto.
- No se documentan sesgos conocidos ni evaluaciones de robustez sobre dominios especificos; la ausencia de benchmarks publicados impide cuantificar su fiabilidad frente a metodos clasicos.
- El descubrimiento de grafos causales a partir de datos observacionales es, en general, no identificable sin supuestos adicionales; los resultados de `discover()` deben tratarse como hipotesis, no como estructura causal verificada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre el rendimiento en produccion.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion de posibles sesgos de dominio o de distribucion.
- El modelo se publico en 2026 y tiene un ecosistema muy reducido (229 descargas, 1 like en el momento de la consulta), con escasa validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liminalplanes/uloc
- Instalacion: `pip install "git+https://huggingface.co/liminalplanes/uloc"` (o con tag de version, p. ej. `@v1.0.0`)
- Citacion (BibTeX en la model card): Pagels, Max. "ULoC: A Sparse Foundation Model for the Unified Ladder of Causation", 2026.
