# liminalplanes/uloc

## Resumen

ULoC (Unified Ladder of Causation) es un transformer disperso de 48,8 millones de parametros desarrollado por Max Pagels (liminalplanes) que resuelve de forma zero-shot los tres niveles de la escalera de causalidad de Pearl (asociacion, intervencion y contrafactual) ademas de descubrimiento de grafos causales, todo en un unico forward pass sobre tablas numericas o de tipos mixtos. El modelo se distribuye como un foundation model tabular con pesos en fp32 safetensors (195,1 MB) y una libreria de inferencia propia (`uloc`) sin dependencias de entrenamiento.

Su relevancia radica en que unifica tareas que tradicionalmente requieren pipelines estadisticos separados (estimacion de ATE/CATE, dose-response, imputacion, descubrimiento de DAGs y confusores ocultos) en una sola pasada de inferencia, con soporte para fusion de datos observacionales e interventivos mediante una mascara booleana de celdas `do()`. Incluye intervalos credebles del 90 % en las estimaciones interventivas y ensembling de column-ID en tiempo de test (`n_ens=4` por defecto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (sparse transformer), inferencia causal zero-shot |
| Parametros totales | 48.761.637 (48,8 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo tabular, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 195,1 MB solo pesos) |

## Arquitectura y entrenamiento

ULoC es un transformer disperso disenado como foundation model tabular. Acepta tablas con columnas numericas o de tipo mixto y ejecuta en un unico forward pass las cuatro tareas causales: asociacion (Rung 1), intervencion (Rung 2), contrafactual (Rung 3) y descubrimiento de grafo causal con confusores ocultos. El motor `ULoCEngine` activa automaticamente al llamar a `fit()` el cacheo KV de contexto, la codificacion de columnas categoricas y booleanas, y el ensembling de column-ID en test (`n_ens=4` por defecto; `n_ens=1` para una sola pasada).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO. La innovacion tecnica destacable es la decodificacion Bayes-optima de DAG por F1 para el descubrimiento causal (`discover()`), la fusion de datos observacionales e interventivos via parametro `interventions=`, y el soporte de contrafactuales a nivel de unidad mediante filas gemelas factuales (`same_unit_bias`). El paper asociado es arXiv:2612.27545.

## Capacidades

- Rung 1 (asociacion): prediccion distribucional e imputacion mediante `predict(target, observe=...)`.
- Rung 2 (intervencion): `intervene`, `ate`, `cate`, `att` y `dose_response` con `do()` simple o multi-nodo, tratamientos continuos o binarios, intervalos credebles del 90 % y fusion de datos observacionales e interventivos.
- Rung 3 (contrafactual): `counterfactual(row, target, do=...)` y `partial_counterfactual(target, do=..., factual=...)` con abduction a nivel de unidad.
- Descubrimiento causal: `discover()` devuelve aristas dirigidas (`a -> b`) y confusores ocultos (`a <-> b`) con decodificacion Bayes-optima de DAG por F1 o umbral `threshold=0.5`.
- Soporte de tablas numericas y de tipos mixtos (categoricas y booleanas codificadas automaticamente).
- Cacheo KV de contexto y ensembling de column-ID en tiempo de test.
- No se documentan capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes.

## Casos de uso

- Analisis de impacto de precios: estimar el efecto causal de un descuento sobre ingresos con `ate("discount", "revenue", t1=1.0, t0=0.0)` e intervalos credebles del 90 % para cuantificar la incertidumbre antes de aplicar una politica comercial.
- Personalizacion de intervenciones: usar `cate` condicionado a covariables observadas (por ejemplo, `segment`) para decidir a que subpoblacion aplicar un tratamiento y estimar el efecto heterogeneo.
- Optimizacion de precios y curvas de demanda: `dose_response("price", "revenue", values=[...])` permite construir curvas dosis-respuesta sobre multiples niveles de precio en una sola llamada.
- Fusion de ensayos y datos observacionales: combinar registros historicos con celdas `do()` conocidas mediante `interventions=iv_mask` para aprovechar datos interventivos escasos junto con grandes volumenes observacionales.
- Analisis contrafactual a nivel de cliente: `counterfactual(row=42, target="revenue", do={"discount": 1.0})` reescribe una fila factual concreta para estimar que habria ocurrido con otra accion, util en churn o scoring individual.
- Descubrimiento de estructura causal en datos tabulares: `discover()` genera un DAG con aristas dirigidas y confusores ocultos, util como paso previo a modelado predictivo o para auditar relaciones espurias en pipelines de datos.
- Imputacion y prediccion distribucional: `predict("revenue", observe={"price": 49.0, "traffic": 1200})` sirve para completar tablas incompletas o generar predicciones condicionadas en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos fp32 de 195,1 MB; con overhead de cache KV y ensembling `n_ens=4` el consumo es de baja decenas de cientos de MB, apto para GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, al tratarse de un modelo de 48,8 M de parametros en fp32.
- Opciones de despliegue: libreria propia `uloc` (`ULoCEngine.from_pretrained`), instalable via `pip install "git+https://huggingface.co/liminalplanes/uloc"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona `n_ens=1` como opcion de "single-pass speed" frente al ensembling por defecto `n_ens=4`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Tareas causales | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ULoC | 48,8 M | no disponible | Rung 1-3 + descubrimiento | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez en la model card.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las estimaciones causales dependen de la calidad y supuestos de los datos tabulares de entrada; no se reportan garantias de identificabilidad.
- Limitaciones de contexto o idioma: el modelo es tabular, no linguistico; no se especifica longitud de contexto ni limite de columnas o filas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar obligaciones de la licencia en despliegues derivados.
- Caveats para produccion: el motor requiere llamar a `fit()` sobre el dataframe antes de inferir; el ensembling por defecto (`n_ens=4`) multiplica el coste frente a `n_ens=1`; el descubrimiento causal usa decodificacion Bayes-optima de DAG por F1, cuyo comportamiento con umbrales alternativos (`threshold=0.5`) puede variar; no hay benchmarks publicados que respalden el rendimiento frente a metodos clasicos.
- La version `main` es la ultima; para reproducibilidad conviene fijar un tag (por ejemplo `@v1.0.0`).

## Enlaces

- Hugging Face: https://huggingface.co/liminalplanes/uloc
- Paper: https://arxiv.org/abs/2612.27545
