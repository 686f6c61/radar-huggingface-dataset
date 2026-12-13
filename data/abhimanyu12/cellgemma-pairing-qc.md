# abhimanyu12/cellgemma-pairing-qc

## Resumen

LockStep es un adaptador LoRA para el modelo base `google/cellgemma-e4b`, desarrollado por el usuario abhimanyu12 (equipo liderado por @Abm32) en el marco de la competición White Circle Halo (track `ft-gemma`). Su función es detectar emparejamientos erróneos entre registros de ARN y registros de proteína de superficie en experimentos CITE-seq de célula única. Dado el vector de 128 características de ARN filtradas de una célula (sin genes housekeeping `RPL`/`RPS`/`MT-`), el adaptador predice los 17 cuartiles de anticuerpos en escala CLR (centered log-ratio) por célula; un revisor puntúa cada unión existente por la log-verosimilitud negativa de sus cuartiles observados e inspecciona el 1 % de filas más sospechosas.

La relevancia del adaptador radica en que resuelve un problema de control de calidad específico de datos multiómicos: los errores de emparejamiento ARN-proteína en CITE-seq degradan silenciosamente los análisis posteriores y son difíciles de detectar manualmente. El adaptador demuestra transferencia entre donantes y entre librerías sin estadísticas del lote objetivo, con mejoras notables frente a la versión v1 y frente a líneas base estadísticas (ridge, logística).

La revisión v2 (5 de diciembre de 2026) sustituye la normalización `log1p` por CLR por célula con vista de genes filtrada, lo que elimina la dependencia de estadísticas del lote objetivo y aporta equivarianza total a permutaciones de filas. El repositorio ocupa 0,4 GB e incluye pesos complementarios en el subdirectorio `aoarm/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Gemma (base `google/cellgemma-e4b`) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es Gemma E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | PEFT |
| Tamano del repositorio | 0,4 GB |
| Modelo base | google/cellgemma-e4b (revision 6212145e0131d3744171739ea5232afc6aaa7c76) |
| Dataset de entrenamiento | abhimanyu12/cellgemma-pairing-qc-data |
| Tarea | Prediccion de 17 cuartiles CLR de anticuerpos a partir de 128 features de ARN filtradas |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con Halo 1.3.0 SFT sobre el modelo `google/cellgemma-e4b`. La entrada es un vector de 128 características de ARN filtradas por célula (se eliminan genes housekeeping `RPL`/`RPS`/`MT-` y se priorizan marcadores inmunes canónicos); la salida son los 17 cuartiles CLR de anticuerpos por célula. El entrenamiento se realizó con 1.600 pasos y semilla 44 bajo la configuración `--gene-view filtered --protein-norm clr`, y se verificó con tres semillas (s42, s43, s44).

La innovación principal de la v2 es la normalización CLR por célula, que elimina la captura de gotas y la dilución del cóctel de anticuerpos por célula sin usar estadísticas del lote objetivo y con equivarianza total a permutaciones de filas (100 %). Esto mejora la transferencia entre donantes sin adaptación. El adaptador se acompaña de pesos universales panel-agnósticos (Universal AO-ARM + Amortized-Null PMI) en el subdirectorio `aoarm/`. El scoring puede realizarse en modo martingale (`--score-mode martingale`) sin reentrenamiento, en evaluación tokenless sobre A100.

## Capacidades

- Predicción de cuartiles CLR de 17 anticuerpos a partir de 128 features de ARN filtradas por célula.
- Detección de emparejamientos erróneos ARN-proteína en datos CITE-seq mediante scoring de log-verosimilitud negativa.
- Transferencia entre donantes y librerías sin estadísticas del lote objetivo (zero-adaptation).
- Equivarianza a permutaciones de filas (100 %) gracias a la normalización CLR por célula.
- Scoring en modo martingale sin reentrenamiento.
- Pesos complementarios panel-agnósticos (AO-ARM + Amortized-Null PMI) en `aoarm/`.
- Tarea nativa de perturbación (regresión) con baja deriva KL frente al modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo general; el adaptador está especializado en la tarea de control de calidad.

## Casos de uso

- Control de calidad en pipelines de CITE-seq: el adaptador puntúa cada unión ARN-proteína existente por la log-verosimilitud negativa de sus cuartiles observados, permitiendo al revisor inspeccionar solo el 1 % de filas más sospechosas en lugar de revisar manualmente todo el dataset.
- Transferencia entre donantes sin adaptación: en el cohorte GSE161918 (11 donantes nuevos, 33.242 células) el adaptador detecta 593 emparejamientos erróneos frente a 122 de la v1, sin usar estadísticas del lote objetivo.
- Transferencia entre librerías: en Next GEM 5′ (11.715 células, 1.062 plantados) detecta 371 emparejamientos erróneos frente a 222 de la v1, lo que lo hace adecuado para entornos con protocolos de librería distintos al de entrenamiento.
- Auditoría de datasets públicos: dado que el adaptador es panel-agnóstico (con los pesos `aoarm/`), puede aplicarse a paneles de anticuerpos distintos de los del entrenamiento para auditar repositorios públicos antes de reutilizarlos.
- Detección de errores en experimentos de perturbación: la tarea nativa de perturbación (Tahoe KL 0,0102 nats; K562 KL 0,0186 nats) permite usar el adaptador como control de calidad en experimentos con edición génica.
- Integración en pipelines de análisis single-cell: el adaptador se puede cargar con PEFT y `transformers` sobre el modelo base y ejecutarse en modo tokenless sobre A100, lo que facilita su inclusión en flujos automatizados de preprocesamiento.
- Validación de lotes con presupuesto de revisión limitado: el diseño con presupuesto del 1 % (inspeccionar solo las filas más sospechosas) encaja en equipos con recursos humanos limitados para revisión manual.

## Benchmarks y rendimiento

Resultados en células fuente held-out (10x PBMC 5′, 1.652 células, 144 plantados, presupuesto de revisión del 1 %):

| Metodo | Val Caught (de 480) | Test Caught (de 144) | Test Mean AP | Clean Alerts (de 1.652) |
|---|---:|---:|---:|---:|
| Base CellGemma | 3 (0,0127) | 3 | 0,0141 | 30 |
| v1 `log1p` top (`1aae89af`) | 198 (0,4172) | 62 | 0,4307 | 23 |
| Ridge, ARN completo → CLR proteína residual | 223 (0,4689) | 67 | 0,4527 | 19 |
| Logística cuartil NLL sobre vista ARN emparejada | 211 (0,4435) | 69 | 0,4776 | 17 |
| Este adaptador (`impute1600-s44-clr-filtered`) | 214 (0,4608) | 68 | 0,4832 | 19 |
| Este adaptador + Ridge CLR ARN completo (ponderado en val) | 232 (0,5141) | 71 | 0,4999 | 17 |
| Companion `aoarm/` | 222 (0,4661) | 67 | 0,4699 | 16 |

Reproducibilidad con tres semillas (s42/s43/s44): Val 217/204/214 (media 211,7; AP 0,4631), Test 69/65/68 (media 67,3; AP 0,4752), +Ridge 69/72/71 (media 70,7; AP 0,4988).

Transferencia entre librerías y laboratorios (adaptador congelado, entrenado solo en células fuente):

| Cohorte held-out | v1 `log1p` | Este adaptador | Companion `aoarm/` |
|---|---:|---:|---:|
| Next GEM 5′ (11.715 células, 1.062 plantados) | 222 raw / 293 ratio (0,2579) | 371 raw / 379 ratio (0,3537); +ridge 472 (0,4469) | 375 raw / 374 PMI / 376 ratio (0,3558) |
| GSE161918 (11 donantes, 33.242 células, 15ch, sin estadísticas objetivo) | 122 (0,0229) | 593 raw / 663 ratio (0,1712); media 3 semillas 653,3 | 674 raw / 688 2-order / 710 ratio (0,1955) |
| GSE161918 (15ch, cuantiles por lane invariantes a permutación) | 577 raw / 688 ratio (0,1920) | 609 raw / 712 ratio (0,2078) | 711 raw / 732 PMI / 754 ratio (0,2235) |
| GSE161918 (17ch, sensibilidad) | 565 raw / 720 ratio (0,2029) | 665 raw / 765 ratio (0,2274) | no disponible |

Scoring martingale (sin reentrenamiento, evaluación tokenless A100): 73/144 (AP 0,5060) en semillas 11/22/33 y 70/144 (AP 0,4943) en semillas nuevas 101/202/303; total 143/288 en 18 ensayos frente a 131 del ridge CLR ARN completo (p = 0,0002), 134 de la logística CLR emparejada (p = 0,0203) y 4 del CellGemma base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 0,4 GB y se carga sobre el modelo base `google/cellgemma-e4b`.
- GPU recomendadas: evaluaciones realizadas en A100 (modo tokenless); el contenedor de referencia es `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` o `hopper-1.3.0`.
- ¿Cabe en GPU consumer? No disponible en la información proporcionada.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base); contenedor Halo 1.3.0 para evaluación y entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Test Caught / AP) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | LoRA sobre Gemma E4B | no disponible | 68 / 0,4832 | Apache 2.0 | Hugging Face |
| v1 `log1p` (`1aae89af`) | LoRA sobre Gemma E4B | no disponible | 62 / 0,4307 | Apache 2.0 | Hugging Face (histórico) |
| Ridge CLR ARN completo | no aplica | no aplica | 67 / 0,4527 | no aplica | línea base estadística |
| Logística CLR emparejada | no aplica | no aplica | 69 / 0,4776 | no aplica | línea base estadística |
| Companion `aoarm/` | LoRA sobre Gemma E4B | no disponible | 67 / 0,4699 | Apache 2.0 | Hugging Face (subdirectorio) |

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (detección de emparejamientos erróneos ARN-proteína en CITE-seq) y no es un modelo de propósito general.
- Los resultados de transferencia entre donantes y librerías, aunque positivos, se han validado en un número limitado de cohortes (GSE161918, Next GEM 5′); no se garantiza el mismo rendimiento en otros protocolos o paneles de anticuerpos.
- La detección se plantea con presupuesto de revisión del 1 %; aumentar el presupuesto o reducir el umbral puede incrementar las alertas limpias (19 sobre 1.652 en el conjunto fuente).
- El scoring martingale mejora los resultados sin reentrenamiento, pero requiere el modo `--score-mode martingale` en `assay.py`; no está claro si es compatible con todos los entornos de despliegue.
- No se documentan sesgos demográficos ni de otro tipo; el adaptador opera sobre features de expresión, no sobre texto libre.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa lenguaje natural en su tarea principal.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `google/cellgemma-e4b` y de los datos de entrenamiento (`abhimanyu12/cellgemma-pairing-qc-data`) antes de producción.
- El adaptador se entrenó con Halo 1.3.0 y depende de esa versión para la reproducción; cambios en la librería pueden afectar la reproducibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abhimanyu12/cellgemma-pairing-qc
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/abhimanyu12/cellgemma-pairing-qc-data
- Repositorio Halo: https://github.com/whitecircle/halo
- Contenedor de evaluación: `public.ecr.aws/whitecircle/halo:blackwell-1.3.0` (o `hopper-1.3.0`)
