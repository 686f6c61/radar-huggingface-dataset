# balllvin/crystal-momentum-1.0

## Resumen

Crystal Momentum 1.0 es un modelo especializado en prediccion de momentum bursatil transversal (cross-sectional) y de series temporales, entrenado por el usuario balllvin sobre el backbone Mistral AI Timestral-5M. Su tarea es predecir cuantiles de retorno excedente (excess return) a horizontes de 1, 3, 6 y 12 meses (21, 63, 126 y 252 dias) para acciones y ETFs, junto con probabilidades de continuacion y una puntuacion de riesgo de crash bursatil segun el criterio Daniel-Moskowitz.

El modelo parte de una arquitectura Timestral (familia de transformers de Mistral para series temporales) en la que la secuencia se modela con quatro variates diarias (activo, fuerza relativa frente al S&P 500, S&P 500 y volatilidad) y una ventana de 256 barras diarias. La version publicada emplea dos miembros entrenados con una perdida de IC transversal diferenciable, pinball loss sobre 21 cuantiles y focal loss para deteccion de crash. Pesos completos: 9.509.848 parametros; exportado a ONNX (opset 18, 38,6 MB) para ejecucion puramente en CPU.

El lanzamiento es una investigacion (stage 1.0, diciembre de 2026) con resultados out-of-sample sobre 1.800 activos multiplaza, 220 de ellos totalmente no vistos en test. La relevancia practica reside en que combina intervalos de confianza calibrados con un riesgo de crash explicitado, y puede ejecutarse sin GPU, lo que lo hace adecuado para investigacion cuantitativa reproducible y para prototipado en entornos de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Timestral (multivariante), backbone mistralai/Timestral-5M, 2 miembros en ensamble |
| Parametros totales | 9.509.848 (metadatos Hub); 9.509.828 en la model card (discrepancia de 20 parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 barras diarias por variate (V=4) |
| Tipos de cuantizacion | ONNX opset 18 (FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo numerico, sin entrada de texto) |
| Licencia | mistral-modified-mit + MIT + NO CLAUDE License (MITNC-1.0) |
| Formato de pesos | ONNX (opset 18) y safetensors |

## Arquitectura y entrenamiento

El modelo hereda el backbone self-supervised Timestral de Mistral AI (5M parametros en su version base) y lo adapta a modo multivariante con cuatro variates (activo, fuerza relativa frente a SPY, SPY y volatilidad) y ventana L=256. La cabeza de salida produce cuantiles de retorno excedente a cuatro horizontes (21, 63, 126 y 252 dias), puntuaciones de ranking transversal y probabilidades de crash. El notebook de inferencia expone `rank_score` (1M, 3M, 6M, 12M) y `crash_prob`.

El entrenamiento usa dos miembros (semillas 73 y 103) sobre splits bloqueados por fecha sin fugas: train 2000-01 a 2022-06, val 2023-07 a 2024-03, cal 2024-05 a 2024-12, test_seen/test_unseen 2025-02 a 2026-06 y forward_oos 2026-07 a 2026-12, con periodos de purga entre segmentos. La perdida combina IC transversal diferenciable (conjunta a la misma fecha), pinball loss sobre 21 cuantiles y focal loss para deteccion de crash. Existe una calibracion hibrida opcional con arboles LightGBM (dependencia opcional declarada en `requirements-cpu.txt`). La exportacion ONNX se documento como paridad exacta: `max_abs_err_batch=3.052e-05` y `max_abs_err_b1=1.192e-06` en opset 18, con 0,0 % de cruces de cuantiles.

## Capacidades

- Prediccion de retorno excedente en cuantiles (21 quantiles) a horizontes 1M, 3M, 6M y 12M.
- Ranking transversal de activos y fuerza relativa entre activos del universos de acciones y ETFs.
- Probabilidad de continuacion del momentum y puntuacion de riesgo de crash estilo Daniel-Moskowitz.
- Intervalos de cobertura calibrados (90 % de cobertura nominal) sin cruces de cuantiles.
- Inferencia exclusivamente en CPU via `numpy` y `onnxruntime` (LightGBM opcional para calibracion).
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision, tool calling ni agentes.
- No se documentan capacidades multilingues ni procesamiento de texto.

## Casos de uso

- Investigacion de factores cuantitativos: el modelo genera scores de ranking transversal y cuantiles de retorno excedente listos para evaluar en backtests; su ejecucion en CPU y su paridad ONNX permiten reproducir resultados con `predict_cpu.py` sin GPU.
- Construccion de carteras long-short de momentum: los scores Q5 frente a Q1 permiten seleccionar la cola superior e inferior de activos, validando el spread con el Sharpe reportado (+0,46 en test_unseen y +1,85 en forward_oos).
- Gestion de riesgo y cobertura de caidas: la salida `crash_prob` sirve para reducir exposicion o cubrir con opciones en activos con alta probabilidad de crash de momentum; el AUC (0,697 en test_unseen) es una metrica util para calibrar umbrales de cobertura.
- Senalizacion para asignacion por ETFs y acciones multiplaza: la evaluacion incluye 220 activos no vistos de EE. UU., internacionales y ETFs, lo que permite usar el modelo en universos distintos del entrenamiento con las metricas de generalizacion reportadas.
- Prototipado en entornos de bajos recursos: sin PyTorch ni GPU drivers, un `numpy` + `onnxruntime` minimo ejecuta el parametro de 9,5M (38,6 MB), útil para notebooks, contenedores ligeros o pipelines de datos.
- Integracion como modelo auxiliar o "joiner" en pipelines cuantitativos con otros modelos del autor (Crystal Perf, Crystal Vol, Crystal Intra): al compartir taxonomia de salida y formato ONNX, se puede combinar en un ranking multi-senal.
- Analisis de calibracion y evaluacion out-of-sample: la calibracion por 21 quantiles y la cobertura al 90 % con cifras por panel (84,72 % / 86,49 % / 88,92 %) permiten auditar la fiabilidad de las distribuciones prognosticas en estudios de riesgo de mercado.

## Benchmarks y rendimiento

Datos reportados en la model card (simulaciones historicas out-of-sample, sin reclamacion de beneficios reales):

| Panel | Mean Rank IC | LGBM IC | Mean L/S Sharpe | Mean CRPS (Δ vs LGBM CI95) | 90% Cov | Crash AUC |
|---|---:|---:|---:|---|---:|---:|
| `test_seen` (1.575 simbolos) | +0,0146 | -0,0316 | -0,66 | 0,6764 ([-0,0260, -0,0077]) | 84,72 % | 0,68837 |
| `test_unseen` (220 activos) | +0,0845 | -0,0109 | +0,46 | 0,6377 ([-0,0289, -0,0110]) | 86,49 % | 0,69704 |
| `forward_oos` (Jul-Dic 2026) | +0,0831 | +0,0636 | +1,85 | 0,5964 ([-0,0286, -0,0015]) | 88,92 % | 0,66555 |

Desglose por horizonte en `test_unseen`:

| Horizonte | Ventanas | Rank IC | ICIR | Spread Q5-Q1 | L/S Sharpe | CRPS | 90% Cov | Crash AUC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 21d | 14.737 | +0,0357 | +0,35 | +0,29 % | +0,26 | 0,5939 | 87,78 % | 0,69254 |
| 63d | 12.756 | +0,0802 | +0,92 | +1,54 % | +0,51 | 0,6154 | 86,80 % | 0,70054 |
| 126d | 10.118 | +0,1097 | +1,15 | +3,95 % | +0,56 | 0,6586 | 86,10 % | 0,70499 |
| 252d | 4.618 | +0,1123 | +3,15 | +3,76 % | +0,52 | 0,6829 | 82,35 % | 0,69007 |

Otros datos reportados: CRPS de retorno excedente unseen 0,6377 frente a LightGBM 0,6769 y DM Dynamic 0,6944; IC 12-1M frente a JT en forward_oos de +0,0831 frente a -0,1359.

## Requisitos de hardware

- VRAM estimada: 0 GB; la inferencia CPU es la via documentada y el repo ocupa 0,1 GB.
- Backbone original (mistralai/Timestral-5M) tiene 5M de parametros; el modelo final suma 9,5M en el checkpoint ONNX, lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles como requisito; el autor entreno en una Quadro T2000 (serv1) con `0.0s` citados por paso (dato reportado literalmente en la model card y probablemente truncado/redondeado). Cualquier RTX o incluso CPU moderna es suficiente.
- Cabe en GPU consumer: si, en todas las NVIDIA/AMD actuales o incluso sin GPU.
- Opciones de despliegue: `onnxruntime` (CPU) via `predict_cpu.py`; tambien se puede cargar con `safetensors` y ejecutar en PyTorch, aunque la documentacion de referencia es ONNX. Dependencias minimas: `numpy`, `onnxruntime` y `lightgbm` opcional.
- Latencia y throughput: no publicados. Con 9,5M de parametros la latencia por lote sera de milisegundos en CPU, pero no hay medidas oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Momentum 1.0 | 9,51M | 256 barras x 4 variates | Forecasting financiero cuantilico | mistral-modified-mit + MITNC-1.0 | Hugging Face (`balllvin/crystal-momentum-1.0`) |
| LightGBM (baseline en card) | no disponible | tabular | GBDT sobre features | MIT | libre |
| DM Dynamic (Daniel-Moskowitz) | no disponible | tabular | modelo clasico de momentum | no disponible | referencia academica |
| JT 12-1M (Jegadeesh-Titman) | no disponible | ventana 12-1M | momentum clasico | no disponible | referencia academica |

Otros modelos cuantitativos comparables de la misma gama: no disponible en la informacion proporcionada. El autor mantiene variantes del mismo linaje: Crystal Momentum Beta y Crystal Momentum Alpha (enlaces en la model card).

## Limitaciones y advertencias

- Sensibilidad a regimenes de mercado: el momentum sufre reversiones abruptas tras drawdowns (por ejemplo, primavera de 2009, 2020 y julio-diciembre de 2026); el propio autor lo declara y el modelo se ha entrenado y evaluado en ese contexto.
- Resultados simulados sin costes reales: los spreads long-short son brutos sin costes de prestamo de acciones ni slippage por turnover; no se reclaman beneficios reales.
- No hay ejecucion en vivo ni validacion con dinero real.
- Universo y periodos limitados: entrenamiento 2000-2022, test hasta 2026, sobre 1.800 activos; la generalizacion fuera de ese universo y de ese periodo es una extrapolacion no verificada.
- Requiere datos de entrada especificos: 4 variates x 256 barras y vector de 65 features cross-sectional/regimen estandarizadas; no hay pipeline de feature engineering publicado.
- El modelo no es generativo de texto ni plurilingue: cualquier aplicacion que espere capacidades de LLM no aplica.
- Licencia compuesta: el uso comercial debe respetar tanto la Modified MIT (Copyright 2026 Mistral AI) como la MIT + NO CLAUDE License (MITNC-1.0), que restringe el uso en Claude; verificar el arbol de licencias antes de un lanzamiento.
- Reputacion y soporte limitados: 0 descargas y 0 likes en el Hub en la fecha de la ficha; el modelo es una release de investigacion stage 1.0 sin garantia de mantenimiento.
- Discrepancia de 20 parametros entre los metadatos del Hub (9.509.848) y la model card (9.509.828) para el parametro total.
- Riesgo de alucinacion: no se aplica en sentido LLM; en su lugar, la fiabilidad de probabilidades y cuantiles depende de la cobertura reportada (82,35 %-88,92 % para 90 % nominal) y puede degradarse fuera de muestra.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-momentum-1.0
- Variante Beta: https://huggingface.co/balllvin/crystal-momentum-beta
- Variante Alpha: https://huggingface.co/balllvin/crystal-momentum-alpha
- Backbone base: https://huggingface.co/mistralai/Timestral-5M
- Licencia MITNC-1.0 (fuente): https://github.com/the-shop/mitnc
- Artefactos en el repo del modelo: `predict_cpu.py`, `requirements-cpu.txt`, `history.json`, `selection.json`, `SHA256SUMS`, `benchmark.json`, `LICENSE`, `LICENSE-MITNC`, `assets/benchmarks_momentum.png`, `assets/calibration_momentum.png` (no disponibles como URL independiente; se accede desde el repo del archivo)
