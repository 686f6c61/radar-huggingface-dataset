# fteschner/marketcausal-pfn

## Resumen

MarketCausal-PFN es una red neuronal ajustada a datos previos (Prior-Data Fitted Network o PFN) de 15,6 millones de parámetros desarrollada por fteschner, orientada a marketing mix modeling (MMM) e inferencia causal sobre series temporales. El modelo se entrena exclusivamente con modelos causales estructurales (SCM) sintéticos de marketing, con supervisión de intervenciones `do()` exactas, de modo que aprende un procedimiento de inferencia bayesiana amortizada en lugar de ajustar un MMM bayesiano desde cero para cada marca.

La propuesta central es estimar de forma zero-shot el incremental lift, las curvas de rendimientos decrecientes y los intervalos creíbles calibrados al 50 % y 90 % en menos de 150 ms en CPU, y actualizar el resultado en contexto cuando se aportan pruebas reales como geo-lift o holdout. La versión actual de los pesos es la V3, entrenada durante 20.000 pasos con tamaño de lote 16, lo que equivale a 320.000 mundos sintéticos de marca generados en Kaggle T4 x2 en 1 hora y 45 minutos.

Es relevante ahora porque propone un cambio de paradigma en la medición de marketing: en lugar de reajustar un modelo por marca, un PFN preentrenado actúa como juez causal con incertidumbre calibrada y coste de inferencia muy bajo. El estado del proyecto es experimental y la versión V4, con 1.000.000 de mundos y mediación de Brand Search, está en entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prior-Data Fitted Network (PFN) sobre modelos causales estructurales sinteticos |
| Parametros totales | 15,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (actualizacion en contexto con datos reales; no se especifica ventana) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; solo se documenta ejecucion en CPU y GPU) |
| Idiomas soportados | no disponibles (modelo numerico sobre series temporales, sin interfaz de lenguaje natural documentada) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, archivo `marketcausal_latest.pt`) |

## Arquitectura y entrenamiento

MarketCausal-PFN es un Prior-Data Fitted Network entrenado exclusivamente sobre modelos causales estructurales (SCM) sinteticos de marketing con supervision de intervenciones `do()` exactas. El modelo no se ajusta por marca: aprende un prior de tareas causales y realiza inferencia amortizada sobre nuevas series en una sola pasada. Con 15,6 millones de parametros y un repositorio de 0,2 GB, el checkpoint cabe holgadamente en memoria de CPU.

El entrenamiento de la version V3 se realizo durante 20.000 pasos con tamaño de lote 16, lo que suma 320.000 mundos sinteticos de marca, en 1 hora y 45 minutos sobre Kaggle T4 x2. La evaluacion held-out se organiza en tres regimenes de prior: `prior_v1_clean`, `prior_v2_realistic` y `prior_v3_adversarial`. La actualizacion en contexto permite incorporar geo-lift o pruebas holdout reales para corregir las estimaciones. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Estimacion zero-shot de incremental lift y efectos causales de palancas de media (TV, search, social, etc.) sobre las ventas.
- Estimacion de curvas de respuesta con rendimientos decrecientes para cada palanca de media.
- Optimizacion de presupuesto con restricciones de multiplicador minimo y maximo y aversion al riesgo configurable.
- Cuantificacion de incertidumbre con intervalos creibles calibrados al 50 % y 90 %.
- Actualizacion en contexto al aportar anclas reales como geo-lift o pruebas holdout.
- Inferencia rapida: latencia documentada de 10,9 ms a 25,6 ms en GPU segun regimen, y menos de 150 ms en CPU.
- Ejecucion en CPU y GPU, con API de servicio (`MarketCausalToolService`) y carga de datos de marca en CSV.
- Integracion desde Python y desde R mediante `reticulate`.

## Casos de uso

- Planificacion de presupuesto de marketing: cargar las series historicas de la marca con `load_brand_data` y ejecutar `optimize_budget` con limites de multiplicador (por ejemplo, 0,5 a 1,5) y aversion al riesgo para obtener una asignacion de presupuesto con intervalos de confianza en segundos.
- Evaluacion rapida de palancas de media: obtener curvas de respuesta por canal con `estimate_response_curves` para identificar saturacion y retornos marginales sin reajustar un MMM bayesiano completo.
- Auditoria de modelos MMM existentes: usar el PFN como segunda opinion causal sobre las estimaciones de ROI de un MMM en produccion, con intervalos creibles calibrados que ayudan a detectar sobreajuste predictivo.
- Calibracion con experimentos reales: incorporar un geo-lift o un holdout como ancla en contexto para reducir el error sobre variables endogenas (hasta un 64,9 % de reduccion de MAE a 26 semanas segun el informe Tier 3).
- Analisis de marcas con historial corto: estimar efectos e incertidumbre en escenarios cold start de 26 semanas, donde el error de ROI frente a una linea base Ridge baja del 567,0 % al 131,8 %.
- Herramienta interactiva en cuadernos o paneles: al ejecutarse en CPU con latencias de decenas o centenas de milisegundos, es viable integrarlo en flujos exploratorios o informes periodicicossin GPU dedicada.
- Flujos en R para equipos de analitica: invocar el servicio desde R mediante `reticulate` para reutilizar pipelines existentes de marketing analytics.

## Benchmarks y rendimiento

Evaluacion sintetica held-out (`eval_report.json`):

| Regimen | NLL (init) | R² | Pearson r | Sign Acc | cov50 | cov90 | Latencia GPU |
|---|---|---|---|---|---|---|
| `prior_v1_clean` | -1,590 (+2,445) | +0,702 | 0,839 | 100,0 % | 52,2 % | 92,3 % | 10,9 ms |
| `prior_v2_realistic` | -2,953 (+2,400) | +0,618 | 0,786 | 99,8 % | 47,4 % | 92,5 % | 25,6 ms |
| `prior_v3_adversarial` | -3,259 (+2,399) | +0,610 | 0,782 | 99,7 % | 48,5 % | 95,3 % | 24,4 ms |

Benchmark Tier 3 contra linea base real (`mmm_stan`, `tier3_report.json`):

| Horizonte | Error de ROI vs. Ridge | Precision direccional | cov90 | Reduccion de MAE endogeno (1 ancla geo-lift) |
|---|---|---|---|---|
| 26 semanas (cold start) | 131,8 % vs. 567,0 % | 100,0 % | 100,0 % | -64,9 % (23,17M → 8,14M) |
| 52 semanas (1 año) | 64,7 % vs. 202,3 % | 100,0 % | 93,8 % | -22,7 % (11,94M → 9,23M) |
| 156 semanas (3 años) | 54,5 % vs. 260,5 % | 100,0 % | 95,8 % | -36,1 % (8,88M → 5,67M) |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 15,6 millones de parametros y el repositorio pesa 0,2 GB, por lo que la inferencia cabe en cualquier GPU de consumo y tambien en CPU; no se publica una estimacion de VRAM especifica.
- GPU recomendadas: el entrenamiento se realizo en Kaggle T4 x2; no se documentan recomendaciones de GPU para inferencia mas alla de que la latencia medida en GPU es de 10,9 a 25,6 ms.
- GPU de consumo: si, cabe en cualquier GPU de consumo contemporanea por el tamaño del checkpoint, y funciona en CPU con latencia inferior a 150 ms.
- Opciones de despliegue: el paquete se instala desde el repositorio git (`pip install "git+https://github.com/flovv/marketcausal-pfn.git"`) junto con `huggingface_hub`; se ejecuta mediante `MarketCausalToolService` en Python o R con `reticulate`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,9 ms en `prior_v1_clean`, 25,6 ms en `prior_v2_realistic` y 24,4 ms en `prior_v3_adversarial` en GPU; menos de 150 ms en CPU. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MarketCausal-PFN V3 | 15,6 M | no disponible | PFN causal zero-shot para MMM | MIT | Hugging Face + GitHub |
| MMM bayesiano en Stan (`mmm_stan`) | no disponible | no disponible | Ajuste MMM bayesiano por marca | no disponible | Referenciado como linea base Tier 3 |
| Linea base Ridge | no disponible | no disponible | Regresion lineal | no disponible | Referenciado como linea base Tier 3 |

No se dispone de comparaciones con otros modelos de la misma categoria (PFN causales para marketing) en la informacion proporcionada.

## Limitaciones y advertencias

- Brand Search: la V3 se entreno antes de incorporar el arquetipo de mediacion de demanda de Brand Search; el informe `brand_search_report.json` muestra una alucinacion de 3 a 4 veces menor que Ridge pero una cobertura zero-in-CI90 del 0 %. Si se modela Brand Search con incremento nulo, conviene esperar a la V4.
- Ensanchamiento de intervalos por colinealidad: todavia es ligeramente plano a 20.000 pasos, con Δ(ρ=0,9 − 0,0) = -0,0062.
- No es un sustituto directo de experimentos reales: las decisiones presupuestarias criticas deben anclarse con geo-lift o pruebas holdout cuando sea posible.
- Estado experimental: el proyecto esta en desarrollo activo y la V4 (1.000.000 de mundos, mediacion de Brand Search, KPIs de marca y palancas discretas de promocion en retail) esta entrenando.
- Licencia MIT: permite uso comercial con las obligaciones habituales de atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales.
- Riesgo de alucinacion: propio de la inferencia causal zero-shot; las metricas de precision direccional (99,7-100 %) son sobre mundos sinteticos y no garantizan el mismo comportamiento en datos reales sin anclaje.

## Enlaces

- Hugging Face: https://huggingface.co/fteschner/marketcausal-pfn
- GitHub: https://github.com/flovv/marketcausal-pfn
- Chen & Lim (2026), *When Predictive Fit Misleads*: https://arxiv.org/abs/2611.06111v3
- Thumm & Chen (2026), *CausalTimePrior*: https://arxiv.org/abs/2603.11090v3
- Balik, Marttinen & Lahdesmaki (2026), *MTS-CFM*: https://arxiv.org/abs/2612.05159v1
- Petrovic et al. (2026), *Predict and Intervene (IPFN)*: https://arxiv.org/abs/2612.22012v1
