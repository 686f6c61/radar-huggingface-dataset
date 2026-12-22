# liminalplanes/uloc

## Resumen

ULoC (Unified Ladder of Causation) v2.0.0 es un modelo fundacional compacto de 3,1 millones de parametros desarrollado por liminalplanes (autor: Max Pagels) para inferencia causal zero-shot sobre datos tabulares numericos o de tipo mixto. A diferencia de los LLM, no genera texto: resuelve en una sola pasada los tres niveles de la escalera de causalidad de Pearl (asociacion, intervencion y contrafactual) y ademas realiza descubrimiento de grafos causales, incluyendo confusores ocultos.

El modelo se distribuye como pesos `fp32` en safetensors (12,4 MB solo de pesos, 1,0 GB de tamano total del repositorio) con codigo de inferencia incluido y sin dependencias de entrenamiento ni priors. Su propuesta clave es `engine.fit()`, que resume las filas de contexto en una representacion de memoria fija independiente de la longitud de la tabla, con codificacion automatica de categoricas y booleanas y una cabeza de regresion de distribucion de barras de soporte completo con 1024 bins.

Es relevante ahora porque ofrece una alternativa ligera y de licencia Apache 2.0 a los metodos clasicos de inferencia causal (que requieren especificacion manual del DAG y estimadores por tarea) y a los LLM generalistas (que no producen estimaciones causales calibradas). El paper asociado, "ULoC: A Sparse Foundation Model for the Unified Ladder of Causation" (arXiv:2612.27545), corresponde a la version v1.0.0; la v2.0.0 introduce la arquitectura de memoria fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional causal disperso (sparse) para datos tabulares; detalles internos de capas no disponibles |
| Parametros totales | 3.102.819 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (memoria fija independiente de la longitud de la tabla) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo numerico/tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 12,4 MB solo de pesos) |

## Arquitectura y entrenamiento

ULoC es un modelo fundacional disperso disenado especificamente para datos tabulares y razonamiento causal, no un transformer de lenguaje. La innovacion central de la v2.0.0 es `engine.fit()`, que comprime las filas de contexto en una representacion de memoria fija independiente de la longitud de la tabla; esto permite escalar a tablas grandes sin crecimiento del estado interno. Incluye codificacion automatica de variables categoricas y booleanas, y una cabeza de regresion de distribucion de barras de soporte completo con 1024 bins, lo que le permite emitir intervalos credebles del 90 % en las estimaciones de intervencion.

El modelo cubre explicitamente los tres niveles de la escalera de causalidad de Pearl (asociacion, intervencion y contrafactual) y el descubrimiento de grafos causales dirigidos (`a -> b`) y confusores ocultos (`a <-> b`), con decodificacion DAG optima en F1 bayesiana o mediante umbral configurable. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el paper asociado (arXiv:2612.27545) describe la v1.0.0, no la arquitectura de memoria fija de la v2.0.0.

## Capacidades

- Nivel 1 (asociacion): `predict(target, observe=...)` para prediccion distribucional e imputacion.
- Nivel 2 (intervencion): `intervene`, `ate`, `cate`, `att` y `dose_response` para `do()` simple o multi-nodo, con tratamientos continuos o binarios e intervalos credebles del 90 %.
- Fusion de datos observacionales e intervencionales mediante el parametro `interventions=` (mascara booleana de celdas `do()` conocidas).
- Nivel 3 (contrafactual): `counterfactual(row, target, do=...)` y `partial_counterfactual(target, do=..., factual=...)` para abduction a nivel de unidad mediante filas gemelas factuales.
- Descubrimiento causal: `discover()` devuelve aristas causales dirigidas y confusores ocultos, con decodificacion DAG optima en F1 bayesiana o umbral manual.
- Codificacion automatica de variables categoricas y booleanas en tablas de tipo mixto.
- Memoria fija independiente de la longitud de la tabla tras `fit()`.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes.

## Casos de uso

- Analisis de precios y elasticidad: usar `dose_response("price", "revenue", values=[...])` para estimar la curva de respuesta a distintos niveles de precio con intervalos credebles del 90 %, sin especificar manualmente un DAG.
- Evaluacion de campanas de descuento: `ate("discount", "revenue", t1=1.0, t0=0.0)` y `cate` segmentado por variables observadas (`observe={"segment": 2.0}`) para estimar el efecto medio y heterogeneo del descuento por segmento de cliente.
- Fusion de experimentos A/B con datos observacionales: pasar `interventions=iv_mask` con las celdas `do()` conocidas del experimento para combinar evidencia experimental y observacional en una unica estimacion.
- Analisis contrafactual a nivel de cliente: `counterfactual(row=42, target="revenue", do={"discount": 1.0})` para responder "que habria pasado con este cliente concreto si se le hubiera aplicado el descuento", util en churn y retencion.
- Descubrimiento de estructura causal en datos de negocio: `discover()` sobre tablas mixtas para obtener un DAG candidato y confusores ocultos antes de disenar un experimento o un modelo predictivo.
- Imputacion y prediccion distribucional: `predict("revenue", observe={"price": 49.0, "traffic": 1200})` para imputar valores faltantes o predecir la distribucion de una variable objetivo condicionada a observaciones.
- Auditoria de sesgo en datos tabulares: usar `partial_counterfactual` con evidencia factual parcial para comparar resultados bajo intervenciones hipoteticas sobre atributos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos en fp32 ocupan 12,4 MB, por lo que la inferencia cabe en cualquier GPU consumer y probablemente en CPU.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU (incluidas RTX 4090, A100, H100) es sobrada, y el cuello de botella sera el tamano de la tabla, no el modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual.
- Opciones de despliegue: el modelo se instala como paquete Python (`pip install "git+https://huggingface.co/liminalplanes/uloc"`) y se usa mediante `ULoCEngine.from_pretrained("liminalplanes/uloc")`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULoC v2.0.0 | 3,1 M | Memoria fija (longitud no disponible) | Inferencia causal tabular zero-shot (3 niveles + descubrimiento) | Apache 2.0 | Hugging Face |
| DoWhy / EconML | No aplica (librerias estadisticas) | No aplica | Estimadores causales clasicos con DAG manual | MIT (DoWhy) | PyPI |
| CausalML (Uber) | No aplica (librerias ML) | No aplica | Uplift y estimacion de efectos con modelos ML | Apache 2.0 | GitHub / PyPI |

No se dispone de datos de benchmarks para comparar el rendimiento numerico de ULoC frente a estas alternativas; la comparativa es funcional, no de precision.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las estimaciones causales pueden ser incorrectas si los supuestos de identificabilidad no se cumplen; no se documentan garantias de validez.
- Limitacion de contexto: la memoria es fija tras `fit()`, lo que implica una compresion de la tabla de contexto cuyas perdidas de informacion no estan cuantificadas en la informacion disponible.
- Idioma: el modelo no procesa lenguaje; no hay soporte multilingue ni de texto libre.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de NOTICE.
- Caveat de version: el paper publicado (arXiv:2612.27545) corresponde a la v1.0.0, no a la arquitectura de memoria fija de la v2.0.0; la reproducibilidad de resultados de la v2.0.0 no esta documentada.
- El modelo tiene muy poca traccion (320 descargas, 2 likes) y no se indica pipeline en el Hub; para produccion conviene validar la estabilidad de la API antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/liminalplanes/uloc
- Paper (arXiv): https://arxiv.org/abs/2612.27545
- Pagina del proyecto: https://www.liminalplanes.com/uloc
- Commit v1.0.0 (codigo del paper): https://github.com/maxpagels/axiom/commit/3756d03da170efcabde41ec36157cc72fccbd84a
