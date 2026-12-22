# axiomorph-research/Axiomorph-Chronos-3-Base-v1

## Resumen

Axiomorph-Chronos-3-Base-v1 es un modelo fundacional de predicción probabilística de series temporales publicado por axiomorph-research. Se trata de un ajuste fino (finetune) de amazon/chronos-3-base, con 473.358.766 parámetros, que mantiene intacta la arquitectura, el recuento de parámetros y la interfaz de inferencia Chronos3Pipeline del modelo base, de modo que funciona como sustituto directo sin necesidad de código remoto (trust_remote_code=False).

El modelo aborda la predicción zero-shot de series temporales con incertidumbre cuantificada (cuantiles en 9 deciles) y soporta series univariantes, multivariantes y con covariables exógenas conocidas en el futuro. Su relevancia radica en que, según los datos publicados por el autor, cierra entre el 43,6 % y el 49,4 % de la brecha de rendimiento entre el modelo base de 473 M y amazon/chronos-3-large de 1,5 B en el benchmark Salesforce GIFT-Eval (97/97 configuraciones), situándose como el mejor modelo abierto zero-shot por debajo de 1 B de parámetros.

La ficha se apoya únicamente en los metadatos del Hub y en la model card del autor; no se dispone de información adicional sobre datos de entrenamiento ni de documentación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales basado en la familia Chronos 3 de amazon; la model card no detalla la arquitectura interna) |
| Parametros totales | 473.358.766 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (evaluado en float16, bfloat16 y float32 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compatible con trust_remote_code=False) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo, más allá de indicar que es un finetune de amazon/chronos-3-base y que conserva exactamente su arquitectura, número de parámetros (473 M), soporte multivariante y de covariables, y la interfaz de inferencia zero-shot Chronos3Pipeline. La librería declarada en el Hub es chronos-forecasting.

Tampoco se detallan los datos de entrenamiento: no se indica el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card sí documenta el perfil de comportamiento verificado tras recargar en frío desde safetensors: ausencia de salidas no finitas (NaN/Inf) en float16, bfloat16 y float32 (incluidos huecos de valores ausentes y contextos cortos), monotonicidad de cuantiles sin inversiones, y equivarianza de escala en rangos de magnitud de 1e-6 a 1e8. La evaluación se realizó con cross_learning=True, use_multivariate_data=True, trend_differencing y 9 deciles (0,1 a 0,9).

## Capacidades

- Predicción probabilística de series temporales mediante cuantiles (9 deciles, de 0,1 a 0,9).
- Predicción puntual derivada de la distribución de cuantiles.
- Soporte de series univariantes y multivariantes (cross_learning=True y False).
- Soporte de covariables exógenas conocidas en el futuro.
- Inferencia zero-shot sin reentrenamiento por serie.
- Manejo de valores ausentes (huecos NaN) y contextos cortos con estabilidad numérica verificada.
- Equivarianza de escala en rangos de 1e-6 a 1e8.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso

- Previsión de demanda en energía: el modelo puede generar distribuciones de cuantiles para carga eléctrica y consumo en horizontes cortos, medios y largos; la model card reporta mejoras en las 32 configuraciones de dominio Energy de GIFT-Eval (CRPS -0,232 %, MASE -0,405 %, MSIS -0,830 % frente al base).
- Planificación financiera y económica: con soporte de covariables exógenas y predicción probabilística, resulta adecuado para escenarios de ingresos, tipos de cambio o indicadores macro; en el dominio Econ/Fin reporta CRPS -7,754 % frente al base en 6/6 configuraciones.
- Monitorización sanitaria de series clínicas: la capacidad de manejar valores ausentes y cuantiles permite construir intervalos de confianza para series de constantes vitales o consumo hospitalario; en Healthcare reporta MSIS -7,336 % frente al base en 5/5 configuraciones.
- Gestión de inventario y cadena de suministro: la predicción multivariante permite modelar simultáneamente demanda de varios productos y covariables de calendario o promociones, generando intervalos para políticas de stock de seguridad.
- Detección de anomalías operativas: los cuantiles extremos (0,1 y 0,9) permiten definir bandas de normalidad y alertar cuando una lectura cae fuera de ellas en telemetría industrial o de infraestructura.
- Sustitución directa en pipelines existentes de Chronos 3: al conservar la interfaz Chronos3Pipeline y el formato safetensors con trust_remote_code=False, puede desplegarse como reemplazo del modelo base sin cambios de código ni de arquitectura.
- Evaluación comparativa de modelos de forecasting: su integración con GIFT-Eval y fev-bench permite usarlo como referencia en estudios internos de selección de modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark oficial Salesforce GIFT-Eval (97/97 configuraciones, float16, cross_learning=True, sin fuga de datos de test, normalizado frente a Seasonal_Naive):

| Metrica (menor es mejor) | amazon/chronos-3-base (473M) | Axiomorph-Chronos-3-Base-v1 (473M) | Delta vs. base | amazon/chronos-3-large (1,5B) | Brecha base-large cerrada |
|---|---|---|---|---|---|
| Normalized CRPS / WQL | 0,43537 | 0,43277 | -0,597 % (49/97 victorias) | 0,42994 | 47,9 % |
| Normalized MASE[0.5] | 0,64449 | 0,64129 | -0,496 % (47/97 victorias) | 0,63716 | 43,6 % |
| Normalized MSIS | 0,36479 | 0,36086 | -1,077 % (61/97 victorias) | 0,35683 | 49,4 % |

Resultados publicados por el autor en AutoGluon fev-bench (100/100 tareas no vistas, float16, cross_learning=True, as_univariate=False):

| Metrica | amazon/chronos-3-base (473M) | Axiomorph-Chronos-3-Base-v1 (473M) | Delta vs. base | amazon/chronos-3-large (1,5B) | Brecha base-large cerrada |
|---|---|---|---|---|---|
| Skill Score (1 - Rel. SQL, mayor es mejor) | 53,127 % | 53,252 % | +0,125 pp | 53,503 % | 33,3 % |
| Pairwise Win Rate (vs. 69 modelos) | 88,56 % | 90,44 % | +1,88 pp | 91,07 % | 74,9 % |
| SQL (Rel. GMean, menor es mejor) | 0,46873 | 0,46748 | -0,268 % (56/100 victorias) | 0,46497 | 33,3 % |
| WQL (Rel. GMean, menor es mejor) | 0,42731 | 0,42528 | -0,474 % (59/100 victorias) | 0,42446 | 71,2 % |
| MASE (Rel. GMean, menor es mejor) | 0,57359 | 0,57198 | -0,282 % (55/100 victorias) | 0,56970 | 41,4 % |
| WAPE (Paired GMean Ratio, menor es mejor) | 1,0000 | 0,9956 | -0,443 % (50/100 victorias) | 0,9927 | 60,4 % |

Desglose por régimen y horizonte en GIFT-Eval (datos del autor): horizonte corto (55 configuraciones) con CRPS -1,096 %, MASE -1,036 % y MSIS -1,597 %; horizonte medio (21 configuraciones) con MSIS -0,588 % pero CRPS +0,320 % y MASE +0,439 %; horizonte largo (21 configuraciones) con victoria en las tres métricas (CRPS -0,201 %, MASE -0,010 %, MSIS -0,197 %). En univariante (54 configuraciones) reporta CRPS -1,050 % y MSIS -1,694 %; en multivariante (43 configuraciones) CRPS -0,026 %, MASE -0,080 % y MSIS -0,298 %. El autor lo sitúa como número 1 entre modelos abiertos zero-shot de menos de 1 B de parámetros y número 2 global en GIFT-Eval, y número 2 global en fev-bench.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño de pesos (473 M de parámetros), en float16 serían aproximadamente 0,95 GB de pesos y en float32 unos 1,9 GB, sin contar activaciones ni contexto; el tamaño total del repositorio en el Hub es de 1,9 GB.
- GPU recomendadas: no disponible. Por tamaño, el modelo debería caber en GPUs de consumo actuales con al menos 4-8 GB de VRAM en float16, aunque no hay datos oficiales de consumo ni de latencia.
- Opciones de despliegue: la librería oficial es chronos-forecasting (Chronos3Pipeline); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GIFT-Eval CRPS (menor es mejor) | fev-bench Skill Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiomorph-Chronos-3-Base-v1 | 473 M | no disponible | 0,43277 | 53,252 % | Apache-2.0 | Hugging Face, safetensors |
| amazon/chronos-3-base | 473 M | no disponible | 0,43537 | 53,127 % | Apache-2.0 | Hugging Face |
| amazon/chronos-3-large | 1,5 B | no disponible | 0,42994 | 53,503 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente de la model card del autor; no se ha encontrado validación independiente en la información disponible.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni posibles sesgos de dominio.
- No se especifica la longitud de contexto máxima; la model card menciona estabilidad con contextos cortos, pero no el límite superior.
- El modelo está especializado exclusivamente en series temporales; no es un modelo de lenguaje y no ofrece capacidades de texto, código, visión ni agentes.
- En horizonte medio, los datos del autor muestran un empeoramiento en CRPS (+0,320 %) y MASE (+0,439 %) frente al modelo base, por lo que la mejora no es uniforme en todos los regímenes.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo deriva de amazon/chronos-3-base, por lo que conviene verificar las condiciones del modelo base.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica una validación comunitaria nula.
- La model card no documenta el pipeline de inferencia estándar (campo pipeline no disponible en el Hub).

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Chronos-3-Base-v1
- Modelo base: https://huggingface.co/amazon/chronos-3-base
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluación: evals@axiomorph-research.org
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
