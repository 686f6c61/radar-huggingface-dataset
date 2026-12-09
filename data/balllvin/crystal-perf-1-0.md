# balllvin/crystal-perf-1.0

## Resumen

`crystal-perf-1.0` es un modelo de series temporales financieras desarrollado por el usuario `balllvin` y publicado en Hugging Face. Toma como base `mistralai/Timestral-209M` (209,3 millones de parametros) y lo especializa para pronosticar la distribucion completa de retornos de precio de acciones y ETF en horizontes de 1 a 20 barras, en lugar de ofrecer un unico precio objetivo. El modelo estima cuantiles (casos bajistas conservadores, mediana esperada, casos alcistas), probabilidad de cierre al alza y una puntuacion de entrada ajustada al riesgo, todo ello sobre cualquier intervalo de vela (5m, 15m, 1h, diario, semanal o mensual).

Se entrena como un modelo universal sobre 1.071 acciones estadounidenses, cotizaciones internacionales y ETF principales con historicos que se remontan a 1990. Con tan solo 30 cierres recientes de cualquier ticker, incluso uno no visto en entrenamiento, produce escenarios calibrados. Su rasgo diferencial es la eficiencia: se sirve como grafo ONNX en CPU sin GPU, con una latencia de aproximadamente 18 ms por accion y un paquete INT8 de 273,5 MB.

La relevancia actual radica en que combina una arquitectura transformer preentrenada de Mistral con normalizacion por volatilidad y cuantiles calibrados, lo que permite un despliegue de bajo coste en produccion (solo `numpy` y `onnxruntime`) para screening de carteras, senales de entrada y gestion de riesgo cuantitativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `mistralai/Timestral-209M`), exportado a ONNX Runtime |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256 barras de cierre (minimo 30) |
| Tipos de cuantizacion | INT8 selectiva (273,5 MB) y FP32 exacta (800,0 MB) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | mistral-modified-mit (`license: other`) |
| Formato de pesos | safetensors (PyTorch), ONNX (INT8 y FP32) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Timestral-209M`, un transformer de 209 millones de parametros orientado a series temporales, y lo especializa para pronostico de retornos financieros. La innovacion central es la normalizacion estandarizada por volatilidad: cada ventana de contexto se convierte en unidades adimensionales de volatilidad trailing ancladas a la barra de prediccion `t`, mediante `r_k = log(C_k) - log(C_{k-1})`, `sigma_20(t) = max(std(r[t-19 : t+1], ddof=1), 1e-4)` y `x_t[j] = (log(C_{t-255+j}) - log(C_t)) / sigma_20(t)`. Esto permite comparar un microcap sueco a 12 SEK con un ETF de indice a 700 USD. La salida son cuantiles normalizados `y_t[h] = (log(C_{t+h}) - log(C_t)) / sigma_20(t)` para `h = 1..20`, que en inferencia se reescalan mediante `exp(q_norm * sigma_20) - 1`.

El entrenamiento cubre 1.071 acciones y ETF con historicos desde 1990, y la evaluacion out-of-sample se realizo entre 2025-08-01 y 2026-12-09 sobre 79.163 ventanas de pronostico, incluyendo 80 tickers no vistos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; al tratarse de un modelo numerico, estos conceptos no aplican de forma directa. La exportacion incluye un grafo INT8 selectivo con una deriva de CRPS de +0,255% respecto al FP32.

## Capacidades

- Pronostico de distribucion completa de retornos: cuantiles p10, p50 y p90 para horizontes de 1 a 20 barras.
- Estimacion de probabilidad de cierre al alza (`prob_up`) por horizonte.
- Puntuacion de entrada ajustada al riesgo (`entry_score`).
- Soporte multi-timeframe: 5m, 15m, 1h, diario, semanal y mensual.
- Generalizacion a tickers no vistos en entrenamiento con solo 30 cierres.
- Inferencia en CPU sin GPU, con latencia de aproximadamente 18 ms por accion.
- Procesamiento por lotes: 115,2 acciones por segundo en lotes de 32 sobre CPU Xeon de 6 nucleos.
- Padding automatico con `NaN` para historiales cortos o cotizaciones recientes.
- No soporta tool calling, agentes ni capacidades linguisticas o multimodales; es un modelo puramente numerico de forecasting.

## Casos de uso

- Screening de carteras: pasar lotes de cierres de una watchlist a `predict_raw` para obtener cuantiles y `entry_score` de cientos de tickers en segundos, priorizando candidatos por riesgo-retorno.
- Senales de entrada y salida: usar `prob_up` y los cuantiles p10/p50/p90 en el horizonte deseado para definir umbrales de compra o venta en estrategias sistematicas.
- Gestion de riesgo: los cuantiles conservadores (p10) permiten dimensionar posiciones y fijar stops en funcion de la cola bajista estimada por el modelo.
- Pronostico intradia: con velas de 5m, 15m o 1h el modelo genera escenarios para las siguientes 1-20 barras, util para mesas de trading de alta frecuencia moderada.
- Analisis de activos internacionales: la normalizacion por volatilidad permite aplicar el mismo modelo a microcaps suecos y ETF estadounidenses sin reentrenamiento.
- Servicio REST de pronosticos: integrar `CrystalPerfForecaster` en un worker con `onnxruntime` y `numpy`, reutilizando la sesion entre peticiones con 4-6 hilos en hosts compartidos.
- Investigacion cuantitativa: comparar la calibracion de rangos del 90% frente a baselines como Random Walk o LightGBM Quantile en backtests propios.
- Evaluacion de activos recien listados: el padding con `NaN` permite pronosticar tickers con historial corto sin sintetizar datos.

## Benchmarks y rendimiento

Evaluacion out-of-sample entre 2025-08-01 y 2026-12-09 sobre 79.163 ventanas de pronostico en 1.067 acciones y ETF, incluyendo 80 tickers no vistos, en velas de 5m, 15m, 1h, 1d y 1W. Menor CRPS es mejor.

| Modelo | CRPS global | CRPS tickers vistos | CRPS 80 tickers no vistos | Cobertura rango 90% | Tiempo inferencia (CPU Xeon) | Tamano paquete |
|---|---:|---:|---:|---:|---:|---:|
| Random Walk (historico empirico) | 1,91462 | 1,90164 | 1,98943 | 89,0% | baseline | baseline |
| LightGBM Quantile (250k filas) | 1,90699 | 1,89136 | 1,99712 | 88,6% | CPU | baseline |
| `crystal-perf-1.0` | 1,87954 | 1,87020 | 1,93343 | 88,6% | 17,9 ms (1 accion, 6t) | 273,5 MB (INT8) |

El modelo supera a ambos baselines en global, en tickers vistos y en tickers no vistos, y de forma individual en velas de 5m, 15m, 1h y 1d. El throughput es de 115,2 acciones por segundo en lotes de 32 sobre un Intel Xeon W-1250 de 6 nucleos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- Memoria RAM: RSS en regimen estable de aproximadamente 3,05-3,32 GB al cargar las tres sesiones de ablacion en benchmarking; una unica sesion `int8_selective` es mas ligera y apta para contenedores multi-worker.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna.
- Cabe en consumer GPU: irrelevante, no usa GPU; cabe en cualquier equipo de escritorio o servidor con CPU.
- Opciones de despliegue: `onnxruntime` (unica dependencia junto a `numpy`), con `predict_cpu.py` para CLI y `CrystalPerfForecaster` para Python o servicio REST.
- Latencia y throughput: 17,9 ms por accion (1 accion, 6 hilos) y 115,2 acciones por segundo en lotes de 32 sobre Xeon W-1250 de 6 nucleos; INT8 ofrece aproximadamente el doble de velocidad por ticker que FP32 y un 65,8% menos de tamano en disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | CRPS global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `crystal-perf-1.0` | 209,3 M | 256 barras | Transformer cuantilico multi-timeframe | 1,87954 | mistral-modified-mit | Hugging Face, ONNX CPU |
| LightGBM Quantile (baseline del autor) | no disponible | no disponible | Arboles con cuantiles | 1,90699 | no disponible | baseline propio |
| Random Walk (baseline del autor) | no aplica | no aplica | Historico empirico | 1,91462 | no aplica | baseline propio |

No se dispone en la informacion proporcionada de comparativas con otros modelos de forecasting financiero de terceros (por ejemplo, modelos de series temporales tipo Chronos, TimesFM o Moirai); no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en acciones estadounidenses, cotizaciones internacionales y ETF principales; el comportamiento en mercados emergentes, divisas, cripto o materias primas no esta documentado.
- Riesgo de alucinacion: como modelo probabilistico de mercado, sus escenarios no garantizan resultados y pueden fallar en regimenes de volatilidad extrema o eventos no vistos.
- Limitaciones de contexto: solo utiliza hasta 256 barras recientes; historiales mas largos se truncan y el minimo operativo es de 30 cierres.
- Limitaciones de idioma: no aplica; el modelo es numerico y no procesa texto.
- Restricciones de licencia: licencia `mistral-modified-mit` (`license: other`), derivada de la licencia de Mistral; es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Caveats para produccion: el modelo no es un asesor financiero; cualquier uso en trading real requiere validacion propia, backtesting y gestion de riesgo. La deriva de CRPS del INT8 es de +0,255% respecto al FP32, aceptable pero no nula. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-perf-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia: archivo LICENSE del repositorio (https://huggingface.co/balllvin/crystal-perf-1.0/blob/main/LICENSE)
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
