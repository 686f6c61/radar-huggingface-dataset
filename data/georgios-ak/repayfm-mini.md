# Georgios-Ak/RepayFM-mini

## Resumen
RepayFM-mini es un conjunto de codificadores Transformer pequenos para prediccion de impago (credit-default) a partir de historiales de eventos de pago. Lo desarrolla Georgios-Ak como artefacto de investigacion derivado de los datos publicos de Home Credit Default Risk (307.511 clientes etiquetados). El modelo procesa las 128 ultimas incidencias de credito de un cliente (cuotas, instantaneas mensuales de POS y tarjeta, creditos de buró y solicitudes previas) tokenizadas como secuencias de eventos y emite una probabilidad de impago.

La relevancia es metodologica mas que de producto: el experimento evalua si el preentrenamiento autosupervisado con modelado de eventos enmascarados (MEM) mejora la prediccion de impago, especialmente en clientes "thin-file" con poco historial. El hallazgo principal es negativo: el preentrenamiento aporta una ganancia pequena frente a entrenar desde cero, pero LightGBM con caracteristicas agregadas construidas a mano sobre el mismo historial gana en todos los presupuestos de etiquetas. El encoder tiene 183.232 parametros y los cabezales de MEM 76.765; el contexto es de 128 eventos, con posicion codificada mediante RoPE.

Se publica con licencia de solo investigacion, es de muy reducida dimension (repo de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta) y no debe considerarse un modelo de credito de produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-LayerNorm con RoPE, 2 capas, 4 cabezas, d_model 64, GELU, dropout 0,1 |
| Parametros totales | 183.232 (encoder preentrenado); 76.765 adicionales en los cabezales de MEM (47 clasificadores lineales, uno por campo enmascarable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 eventos de credito mas recientes antes de la fecha de solicitud |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizaciones precalculadas) |
| Idiomas soportados | no disponibles (modelo numerico y categorico sobre secuencias de eventos, no procesa lenguaje natural) |
| Licencia | other / research-only-home-credit-derived (solo investigacion, derivada de Home Credit) |
| Formato de pesos | safetensors (encoder, cabezales MEM y 18 clasificadores afinados); JSON de configuracion, tokenizer y metricas |

## Arquitectura y entrenamiento
Cada campo de cada evento se representa con una tabla de embedding propia; los embeddings de campo se suman y pasan por LayerNorm y una capa lineal, con un token [CLS] aprendido al frente. El encoder es un Transformer pre-LayerNorm de 2 capas y 4 cabezas con d_model 64 y RoPE sobre el orden de eventos (solo los tokens de evento se rotan). Las caracteristicas de la solicitud y los scores externos de buró (EXT_SOURCE_*) no se usan como entrada: el modelo es exclusivamente secuencial. El embedding de cliente concatena el estado del [CLS] con la media de los estados de evento (128 numeros) y un cabezal lineal con dropout produce un unico logit de impago.

El preentrenamiento emplea masked event modelling enmascarando un 15% de campos y un 15% de eventos completos, con perdida promediada por campo para que los campos raros cuenten igual; los campos temporales nunca se enmascaran. Se entreno sobre 215.257 clientes de entrenamiento durante 12.000 pasos (unas 3,6 pasadas), batch 64, AdamW, tasa de aprendizaje 1e-3 con schedule coseno, en 2,6 horas de CPU de portatil. La perdida de validacion MEM bajo de 1,117 en el paso 500 a 0,668 en el paso 12.000; days_late se predice correctamente el 52,3% de las veces frente al 23,7% de predecir siempre su valor mas comun, y el modelo supera esa linea base en los 47 campos, aunque apenas aprende los campos raros de morosidad (ganancias de hasta +0,003). El afinado usa tasa 5e-4, hasta 2.500 pasos y parada temprana por AUC de validacion. Los presupuestos de etiquetas son el 100%, 10% y 1% de los clientes de entrenamiento (215.257, 21.526 y 2.153 clientes, con 17.377, 1.738 y 174 impagos).

## Capacidades
- Prediccion binaria de impago a partir de secuencias de eventos de pago (pipeline tabular-classification).
- Preentrenamiento autosupervisado con modelado de eventos enmascarados: reconstruccion de campos y eventos ocultos.
- Embeddings de cliente de 128 dimensiones aprovechables como caracteristica para otros modelos.
- Inferencia sobre historiales cortos ("thin-file"): sin credito en otras instituciones y con 12 o menos registros de cuotas.
- No dispone de generacion de texto, razonamiento conversacional, codigo, matematicas ni vision.
- Sin soporte documentado de tool calling, function calling ni agentes.
- Capacidades multilingues no aplicables: no es un modelo de lenguaje.

## Casos de uso
- Investigacion comparativa de preentrenamiento autosupervisado: usar el par scratch/pretrained y los tres presupuestos de etiquetas (1%, 10%, 100%) para reproducir el hallazgo de que MEM da ganancias pequenas y LightGBM gana; el repo incluye results_summary.json y las curvas por semilla.
- Analisis de escasez de etiquetas: los tres presupuestos con tres semillas permiten medir el efecto de la cantidad de impagos etiquetados (174, 1.738 y 17.377) sobre la AUC en poblacion general y thin-file.
- Extraccion de caracteristicas secuenciales para stacking: los embeddings de cliente de 128 numeros pueden alimentar un LightGBM o una regresion logistica junto a agregados hechos a mano.
- Estudio de morosidad en clientes thin-file: el subconjunto de prueba de 2.468 clientes thin-file (291 impagos) permite evaluar AUC especifica y la tasa de aprobacion al 5% de impago.
- Reproductibilidad metodologica: el tokenizador (bordes de bins y vocabularios categoricos) se ajusta solo con el split de entrenamiento, lo que lo hace apto como referencia para evitar fuga de datos en pipelines similares.
- Prototipado docente sobre modelado de eventos: el modelo entrena en 2,6 horas de CPU, por lo que sirve para demostrar MEM y RoPE sobre secuencias tabulares sin GPU.
- Pruebas de calibracion y politicas de concesion: el repo reporta la proporcion de clientes aprobables manteniendo un 5% de impago (0,708 general y 0,091 thin-file con preentrenamiento al 100% de etiquetas).

## Benchmarks y rendimiento
ROC-AUC en test: 46.127 clientes (3.724 impagos), de los cuales 2.468 son thin-file (291 impagos). Media de 3 semillas.

| Modelo | Todos, 100% | Todos, 10% | Todos, 1% | Thin-file, 100% | Thin-file, 10% | Thin-file, 1% |
|---|---|---|---|---|---|---|
| Transformer desde cero | 0,697 | 0,666 | 0,573 | 0,627 | 0,606 | 0,536 |
| Transformer con MEM (este repo) | 0,705 | 0,675 | 0,578 | 0,632 | 0,606 | 0,543 |
| LightGBM con agregados de eventos (fuera del repo) | 0,718 | 0,701 | 0,647 | 0,665 | 0,643 | 0,587 |

LightGBM con caracteristicas de solicitud y EXT_SOURCE_* alcanza 0,786 en global. Proporcion de clientes aprobables con tasa de impago del 5% (100% etiquetas): Transformer desde cero 0,690 global y 0,087 thin-file; Transformer preentrenado 0,708 global y 0,091 thin-file.

AUC por modelo individual (todos / thin-file):

| Etiquetas | Semilla | Scratch | Preentrenado |
|---|---|---|---|
| 100% | 0 | 0,698 / 0,622 | 0,705 / 0,631 |
| 100% | 1 | 0,697 / 0,631 | 0,703 / 0,634 |
| 100% | 2 | 0,697 / 0,627 | 0,707 / 0,631 |
| 10% | 0 | 0,666 / 0,592 | 0,677 / 0,597 |
| 10% | 1 | 0,668 / 0,608 | 0,674 / 0,600 |
| 10% | 2 | 0,665 / 0,618 | 0,674 / 0,620 |
| 1% | 0 | 0,556 / 0,537 | 0,555 / 0,538 |
| 1% | 1 | 0,604 / 0,544 | 0,599 / 0,583 |
| 1% | 2 | 0,559 / 0,528 | 0,582 / 0,509 |

Lectura: con 100% y 10% de las etiquetas el preentrenamiento supera a entrenar desde cero; con 1% el resultado es mixto y muy dependiente de la semilla (los rangos se solapan), con varianza alta en ambos casos.

## Requisitos de hardware
- Inferencia en CPU: el modelo tiene 183.232 parametros (mas 76.765 de los cabezales MEM); el propio preentrenamiento se ejecuto en 2,6 horas de CPU de portatil, lo que situa la inferencia en el orden de milisegundos por cliente en CPU sin GPU.
- VRAM estimada: inferior a 1 GB en precisión completa (FP32) para el encoder y el cabezal de clasificacion; no se publica medicion de VRAM.
- GPU recomendadas: no se proporcionan; por tamano, cualquier GPU consumer (por ejemplo GTX 1660, RTX 3060, RTX 4090) es sobrada, e incluso CPU dedicada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con soporte de PyTorch.
- Opciones de despliegue: los pesos son safetensors cargados con PyTorch mediante el loader incluido (repayfm/modeling.py); no se publican artefactos GGUF, Ollama ni configuraciones para vLLM o TGI, y no existe tokenizador de texto aplicable.
- Latencia y throughput: no disponibles. Como referencia indirecta, el preentrenamiento completo (12.000 pasos, batch 64) tardo 2,6 horas en CPU.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto de entrada | ROC-AUC (todos, 100% / 10% / 1%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepayFM-mini (MEM preentrenado) | 183.232 (+76.765 cabezales MEM) | 128 eventos | 0,705 / 0,675 / 0,578 | solo investigacion, derivada de Home Credit | Hugging Face (repo de 0,0 GB) |
| Transformer desde cero del mismo experimento | 183.232 | 128 eventos | 0,697 / 0,666 / 0,573 | solo investigacion | incluido en el mismo repo (18 clasificadores) |
| LightGBM sobre agregados de eventos | no disponible | agregados fijos | 0,718 / 0,701 / 0,647 | no disponible (no esta en el repo) | no disponible |
| LightGBM con solicitud y EXT_SOURCE_* | no disponible | solicitud + agregados | 0,786 (solo 100%) | no disponible | no disponible |

## Limitaciones y advertencias
- Es un artefacto de investigacion de un experimento, no un modelo de credito de produccion, segun indica el propio autor.
- El resultado principal es negativo: LightGBM con caracteristicas agregadas hechas a mano supera al Transformer en todos los presupuestos de etiquetas, tanto en global como en thin-file.
- No usa caracteristicas de la solicitud ni EXT_SOURCE_*; al incorporarlas, LightGBM sube de 0,718 a 0,786, una brecha grande frente al 0,705 del Transformer.
- Aprende mal los campos raros de morosidad (ganancias de hasta +0,003 en MEM), que concentran buena parte de la senal de impago.
- Con el 1% de etiquetas los resultados son inconsistentes entre semillas (AUC global entre 0,555 y 0,582; thin-file entre 0,509 y 0,583), lo que desaconseja conclusiones con pocas etiquetas.
- La licencia research-only-home-credit-derived restringe el uso comercial y se deriva de los datos de Home Credit Default Risk; cualquier uso en produccion requiere revision legal.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si hay riesgo de sobreinterpretar la probabilidad de impago dado el AUC modesto (0,705 global, 0,632 thin-file) y la baja proporcion aprobable al 5% de impago en thin-file (0,091).
- Sin per-customer data, scores, embeddings ni IDs en el repo: no se puede auditar individualmente un cliente a partir de los artefactos publicados.
- El tokenizador (bordes de bins y vocabularios) esta ajustado solo al split de entrenamiento; reutilizarlo con datos nuevos fuera de distribucion puede degradar el rendimiento.
- No hay datos de idioma ni multilingues: no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/Georgios-Ak/RepayFM-mini
- Codigo, pipeline de datos y write-up: https://github.com/sdi1400258/repayfm-mini
- Dataset de referencia (Home Credit Default Risk): https://www.kaggle.com/competitions/home-credit-default-risk
- Licencia: archivo LICENSE en el repositorio de Hugging Face (https://huggingface.co/Georgios-Ak/RepayFM-mini/blob/main/LICENSE)
