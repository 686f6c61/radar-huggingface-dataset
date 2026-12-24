# ghostcitadel/invoice-delay-risk

## Resumen

`ghostcitadel/invoice-delay-risk` es un clasificador binario tabular basado en CatBoost, desarrollado por el usuario ghostcitadel, que estima la probabilidad de que una factura bloqueada se liquide despues de su fecha de vencimiento contractual en un proceso simulado de cuentas a pagar (FIFO). El modelo se entrena desde cero, sin checkpoint preentrenado, sobre el dataset sintetico `ghostcitadel/the-cost-of-waiting` (commit `de41db30f627ce0407e08352af30051e38482753`), y se distribuye como `model.cbm` bajo licencia MIT.

Su relevancia practica es limitada: el autor documenta un fallo conocido en una variable (`prior_visible_handoffs`) que introduce fuga de informacion futura y aconseja explicitamente no usar esta version para decisiones reales. Ademas, las probabilidades no estan calibradas (el diagrama de fiabilidad muestra desviaciones de 0,03 predicho frente a 0,5-0,7 observado en los deciles mas bajos), por lo que solo el orden relativo de la puntuacion resulta util como insumo de priorizacion.

No es un modelo linguistico ni de proposito general: es un artefacto de tabular-classification con 13 arboles efectivos, entrada de 14 caracteristicas definidas en `feature_schema.json` y salida de probabilidad para la clase `1` ("late").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosting sobre arboles de decision), clasificacion binaria tabular |
| Parametros totales | No disponible (13 arboles, profundidad 6; numero de hojas y parametros efectivos no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 14 caracteristicas) |
| Tipos de cuantizacion | No disponible (no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`); nombres de categoria y documentacion en ingles |
| Licencia | MIT |
| Formato de pesos | CatBoost `.cbm` (`model.cbm`); sin versiones safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un `CatBoostClassifier` con funcion de perdida `Logloss` y metrica de evaluacion `Logloss`, ejecutado sobre CPU (`task_type="CPU"`, `thread_count=4`) con `has_time=True`. Contrato exacto de `fit`: `iterations=600`, `depth=6`, `learning_rate=0.05`, `l2_leaf_reg=5.0`, `random_seed=20261216`, `cat_features=categorical_columns`, `eval_set=(X_valid, y_valid)`, `early_stopping_rounds=50` y `use_best_model=True`, con `y_valid` como conjunto de validacion. El entrenamiento se detuvo con mejor iteracion en 12 y 13 arboles reales.

Los datos provienen de un unico seed (20261216) del dataset sintetico `ghostcitadel/the-cost-of-waiting`, que simula facturas bloqueadas en un proceso de cuentas a pagar bajo revision FIFO en plantas de tres entidades ficticias (PLT-CZ, PLT-HU, PLT-SK). Las caracteristicas incluyen planta, banda de tamano de proveedor, codigo de condiciones de pago, importe en centimos, antiguedad, dias hasta vencimiento, expiracion de descuento, tipo y numero de discrepancias, longitud de cola abierta, handoffs previos, retraso observado en recepcion y tasa historica de tardanza del proveedor. No hay RLHF, DPO ni ajuste fino sobre modelos previos.

La innovacion destacable es, en realidad, una advertencia: `prior_visible_handoffs` se relleno con el numero de revisiones al final de la simulacion, no antes de la decision, lo que constituye una fuga de futuro que aporta el 22 % de la importancia del modelo.

## Capacidades

- Prediccion de probabilidad de liquidacion tardia (clase positiva `1` = "late") para una factura individual en un snapshot inicial.
- Manejo nativo de caracteristicas categoricas mediante `cat_features`, con codificacion de faltantes como `"__MISSING__"` en categoricas y `NaN` en numericas.
- Entrada tabular de 14 caracteristicas con orden fijado en `feature_schema.json`.
- Salida de puntuacion continua apta para ordenar colas; la interpretacion como probabilidad absoluta no es fiable (mal calibrada).
- No dispone de generacion de texto, razonamiento en lenguaje natural, generacion de codigo, matematicas simbologicas, vision, audio ni tool calling.
- Sin soporte de agentes ni de razonamiento multi-paso; su unico rol agentico es servir como componente de puntuacion.

## Casos de uso

- Priorizacion de colas de excepciones en cuentas a pagar simuladas: usar la puntuacion para ordenar facturas bloqueadas y seleccionar primero las de mayor riesgo. En la documentacion del autor, el replay con esta puntuacion congelada redujo el coste economico total entre 12.282 y 17.426 EUR por cada 1.000 facturas frente a FIFO (media -27 %).
- Analisis de coste de espera en investigacion: reproducir el experimento del dataset `the-cost-of-waiting` con un modelo base de referencia para comparar estrategias de priorizacion.
- Baseline de benchmark: usarse como umbral de comparacion para politicas de riesgo alternativas disenadas en la misma simulacion.
- Analisis de segmentacion por planta y banda de proveedor: los diagnósticos publicados en `model_segments.json` permiten estudiar el comportamiento (prevalencia y AP) en PLT-CZ, PLT-HU, PLT-SK y bandas micro, small, medium y large.
- Docencia: ejemplo de caso con fuga de informacion temporal (`prior_visible_handoffs`) y de calibracion deficiente, util para ensenar deteccion de fugas y evaluacion honesta de clasificadores tabulares.
- Integracion en pipelines de scoring tabular con la libreria CatBoost: carga via `hf_hub_download` + `load_model` y prediccion por lotes con `predict_proba`, validada contra `test_vectors.json` con tolerancia 1e-8.

## Benchmarks y rendimiento

Metricas publicadas sobre el split de test (primeros snapshots de julio a diciembre de 2025, n = 13.175):

| Metrica | Valor | Nota |
|---|---|---|
| Average precision (AP) | 0,922 | Modelo publicado con la caracteristica defectuosa |
| Brier score | 0,241 | Probabilidades mal calibradas |
| AP con `prior_visible_handoffs` = 0 | 0,904 | Escenario de decision real |
| Brier con `prior_visible_handoffs` = 0 | 0,288 | Escenario de decision real |
| AP reentrenado sin la caracteristica | 0,947 | Misma receta, sin fuga |
| Brier reentrenado sin la caracteristica | 0,193 | Misma receta, sin fuga |
| AP ordenando solo por `days_to_due` | 0,908 | Baseline trivial comparativa |

Desempeno por segmento del modelo publicado (AP entre 0,917 y 0,929; prevalencia entre 0,736 y 0,756) esta publicado en `model_segments.json`, junto con el diagrama de fiabilidad y la deriva mensual.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento y la carga estan disenados para CPU (`task_type="CPU"`, `thread_count=4`) y 13 arboles de profundidad 6 con 14 caracteristicas implican un coste computacional minimo (miles de operaciones por fila).
- VRAM estimada: no disponible como cifra publicada; por el tamano del modelo (13 arboles) no se requiere GPU.
- GPU recomendadas: no aplica; cualquier CPU sirve. Con GPU el beneficio seria marginal y no esta documentado.
- Cabe en cualquier consumer GPU y en entornos sin GPU; no hay requisito de VRAM relevante.
- Opciones de despliegue: libreria nativa CatBoost (`catboost`) con `load_model("model.cbm")`, carga desde Hugging Face Hub via `huggingface_hub.hf_hub_download`. No se documentan exportaciones a ONNX, GGUF, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los `test_vectors.json` garantizan reproducibilidad en el mismo entorno CPU con tolerancia 1e-8.
- Determinismo: `random_seed=20261216`; la reproduccion exacta depende del entorno CPU fijado.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | AP / Brier en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ghostcitadel/invoice-delay-risk` | CatBoost binario (13 arboles) | 14 features, entrenado en synthetic `the-cost-of-waiting` | 0,922 / 0,241 (con fuga); 0,904 / 0,288 con valor 0 | MIT | Hugging Face Hub, `model.cbm` |
| Regla `days_to_due` (baseline trivial) | Regla ordenada | 1 feature | 0,908 / no disponible | No aplica | Publicado como referencia en la model card |
| Reentrenamiento sin `prior_visible_handoffs` | CatBoost binario | 13 features | 0,947 / 0,193 | MIT (si se mantiene la receta) | No publicado como checkpoint; descrito en la model card |
| Otros clasificadores tabulares comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

Unicos puntos de comparacion documentados: el baseline por vencimiento y la variante sin la caracteristica con fuga. No hay comparacion contra modelos de terceros ni contrapublicos.

## Limitaciones y advertencias

- Fuga temporal confirmada: `prior_visible_handoffs` contiene el numero final de revisiones y aporta el 22 % de la importancia. El autor indica explicitamente "Do not use this version for decisions".
- Probabilidades sin calibrar: los deciles inferiores predicen ~0,03 frente a 0,5-0,7 observados y los superiores ~0,87-0,94 frente a 0,98-0,995 observados; no usar como nivel absoluto de riesgo.
- No es un modelo de solvencia crediticia y no debe emplearse como tal, ni siquiera con fines sustitutivos.
- Datos sinteticos: todas las probabilidades son estimaciones sobre datos generados; no validado en cuentas a pagar reales.
- Efecto adverso documentado: en el replay con la puntuacion congelada, el coste total bajaria un 27 % de media, pero la tasa on-time subiria a 0,943 frente a 0,866 y la cola p95 de retraso de los proveedores mas pequenos se quintuplico (200 dias frente a 36). El autor recomienda una politica economica con salvaguarda para pequenos proveedores.
- Tarea unica e idioma unico: solo ingles, solo una prediccion tabular; no sirve para generacion de texto, codigo, vision ni agentes.
- Reproducibilidad dependiente de entorno: las metricas exactas y `test_vectors.json` (tolerancia 1e-8) presuponen un entorno CPU fijado y el dataset en el commit `de41db30f627ce0407e08352af30051e38482753`.
- Sin evaluacion de sesgos demograficos ni adversarial; no hay resultados de robustez, drift fuera del mes de test ni cobertura de deriva mas alla del diagnostico mensual publicado.
- Riesgo de sobreajuste a la simulacion: entrenado sobre un unico seed, lo que reduce la transferibilidad a distribuciones distintas.
- Licencia MIT permisiva para uso comercial del codigo y los pesos, pero el autor restringe por aviso el uso de esta version concreta en decisiones reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostcitadel/invoice-delay-risk
- Dataset `ghostcitadel/the-cost-of-waiting`: https://huggingface.co/datasets/ghostcitadel/the-cost-of-waiting
- Dataset (commit fijado): https://huggingface.co/datasets/ghostcitadel/the-cost-of-waiting/tree/de41db30f627ce0407e08352af30051e38482753
- Archivos de artefacto: `model.cbm`, `feature_schema.json`, `test_vectors.json`, `source_revision.json`, `model_segments.json`
- Diagrama de fiabilidad: https://huggingface.co/ghostcitadel/invoice-delay-risk/blob/main/assets/reliability_diagram.svg
- Libreria CatBoost: https://catboost.ai
- Otros enlaces (papers, repositorios, demos): no disponible en la informacion proporcionada
