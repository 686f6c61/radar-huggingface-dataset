# balllvin/crystal-meanrev-1.0

## Resumen
Crystal MeanRev 1.0 es un modelo especializado en series temporales financieras que predice la probabilidad de reversión de spreads entre pares de acciones relacionadas, la supervivencia de la reversión a distintos horizontes (5 a 120 días), la distribución del spread y el riesgo de ruptura estructural o "value trap". Lo desarrolla el usuario balllvin y se publica el 28 de diciembre de 2026 como release de investigación.

Se construye sobre el backbone mistralai/Timestral-5M en modo multivariante (V=4 variables, L=256 barras diarias) y consta de 3 miembros del tipo MeanRevTimestralNet con 14.389.594 parámetros totales. El problema que resuelve es el timing de operaciones de pair trading de reversión a la media: estima la probabilidad de que un spread se cierre un 50 % antes de alcanzar un stop de divergencia de +2σ.

Su relevancia radica en que se distribuye como ONNX (opset 18, 58,4 MB) con inferencia solo en CPU (numpy + onnxruntime), sin PyTorch ni GPU. En el holdout de pares con tickers 100 % no vistos alcanza 0,7443 de AUC de reversión frente a 0,7429 de LightGBM, con calibración evaluada (cobertura del intervalo del 90 %: 87,81 %) y particiones estrictamente bloqueadas en el tiempo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MeanRevTimestralNet sobre backbone mistralai/Timestral-5M (transformer temporal), 3 miembros |
| Parametros totales | 14.389.594 |
| Parametros activos | no disponible |
| Longitud de contexto | 256 barras diarias (L=256) por ventana, con 4 variables (V=4) |
| Tipos de cuantizacion | no disponible (exportado a ONNX fp32 de 58,4 MB) |
| Idiomas soportados | no disponible (modelo numérico para series temporales) |
| Licencia | mistral-modified-mit (Modified MIT, Copyright 2026 Mistral AI) |
| Formato de pesos | ONNX (opset 18), safetensors |

## Arquitectura y entrenamiento
El modelo utiliza un backbone Timestral en modo multivariante con V=4 variables por barra diaria (stock_A, stock_B, spread_z y corr_vol) y ventanas de L=256 barras. La salida se compone de una cabeza de hazard de supervivencia en tiempo discreto y monótona, que garantiza P(revertir ≤ h1) ≤ P(revertir ≤ h2) en los horizontes [5, 10, 20, 40, 60, 120] días, junto con predicción de divergencia/ruptura estructural. El modelo se despliega como un ensamblado de 3 miembros (seeds 73, 103 y 127), todos con best step 2600/2600.

El entrenamiento emplea un esquema de particiones bloqueadas por fecha con purga entre conjuntos: train de 2008-01 a 2023-03, val de 2023-10 a 2024-04, cal de 2024-11 a 2025-04, test_seen/test_unseen de 2025-11 a 2026-07 y forward_oos de 2026-08 a 2026-12. Las características incluyen ratios de cobertura causales, fundamentales point-in-time con lag de +45 días (valoración relativa, rentabilidad, apalancamiento y sorpresa de resultados) y definiciones de spread fijadas en la entrada para evitar señales de reversión artificiales por deterioro fundamental. Se reporta paridad ONNX en CPU con error absoluto máximo de 6,199e-06 por batch y 2,384e-06 para batch 1.

## Capacidades
- Predicción de probabilidad y supervivencia de reversión a la media entre pares de acciones correlacionadas en horizontes de 5 a 120 días.
- Estimación de distribución del spread mediante CRPS y cobertura de intervalos cuantílicos (21 cuantiles, 0,0 % de cruces de cuantiles).
- Predicción de divergencia estructural (value trap) mediante una cabeza específica de riesgo de ruptura.
- Estimación de días esperados hasta la reversión.
- Incorporación de variables fundamentales point-in-time y de correlación/volatilidad.
- Calibración híbrida opcional con árboles LightGBM.
- Inferencia exclusivamente en CPU mediante numpy y onnxruntime.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso
- Selección de pares en carteras de pair trading: el modelo puntúa cada par y se seleccionan aquellos con mayor probabilidad de reversión en el horizonte deseado, aprovechando la cabeza de supervivencia que garantiza monotonicidad entre horizontes.
- Filtro de value traps: antes de abrir una operación de reversión, la salida diverge_prob permite descartar pares con elevado riesgo de ruptura estructural por deterioro fundamental.
- Gestión de stops y tamaño de posición: la distribución de spread (CRPS y cobertura del 90 %) permite fijar stops coherentes con el intervalo predicho y dimensionar la exposición.
- Priorización de oportunidad en pantallas de trading intradía semanal: los horizontes cortos (5 y 10 días) presentan mayor AUC (0,8117 y 0,7809) y resultan adecuados para decidir entradas a corto plazo.
- Generación de señales para modelos de horizonte medio (20-60 días): con AUC de 0,7528 a 0,7144 y top-quartile hit de 62,6 % a 77,0 %, encaja en estrategias de swing trading.
- Investigación cuantitativa y backtesting: la exportación ONNX y la disponibilidad de benchmark.json, history.json y SHA256SUMS permiten integrar el modelo en pipelines reproducibles de investigación sin GPU.
- Despliegue en entornos con restricciones de hardware: al requerir solo numpy y onnxruntime, se puede ejecutar en servidores CPU modestos (se cita una Quadro T2000 para el entrenamiento).

## Benchmarks y rendimiento

Resultados comparativos frente a LightGBM y OLS-OU en las particiones de evaluación:

| Panel | Mean AUC | LGBM AUC | Mean Brier | Mean CRPS | 90 % Cov | Div120 AUC |
|---|---:|---:|---:|---:|---:|---:|
| test_seen (2.600 pares) | 0,7207 | 0,7182 | 0,1862 | 0,7488 | 89,26 % | 0,64737 |
| test_unseen (650 pares, 0 solapamiento) | 0,7443 | 0,7429 | 0,1807 | 0,7237 | 87,81 % | 0,67863 |
| forward_oos (ago-dic 2026) | 0,7020 | 0,7032 | 0,1833 | 0,6062 | 90,78 % | n/a |

Desglose por horizonte en test_unseen (650 pares, 383 acciones no vistas):

| Horizonte | Ventanas | Rev AUC | Brier | ECE | Spread CRPS | 90 % Cov | Top-Q Hit | Net Sharpe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5d | 28.000 | 0,8117 | 0,0976 | 0,0262 | 0,2798 | 89,15 % | 32,6 % | -0,18 |
| 10d | 28.000 | 0,7809 | 0,1520 | 0,0498 | 0,3974 | 88,69 % | 48,4 % | +0,74 |
| 20d | 28.000 | 0,7528 | 0,1950 | 0,0547 | 0,5579 | 88,37 % | 62,6 % | +0,99 |
| 40d | 28.000 | 0,7295 | 0,2140 | 0,0602 | 0,7880 | 87,29 % | 73,2 % | +0,70 |
| 60d | 28.000 | 0,7144 | 0,2142 | 0,0533 | 0,9811 | 86,94 % | 77,0 % | +0,51 |
| 120d | 24.526 | 0,6767 | 0,2116 | 0,0421 | 1,3382 | 86,21 % | 80,4 % | +0,68 |

El modelo también obtiene 0,6966 para OLS-OU en test_unseen según el resumen del autor. Los intervalos de confianza se calculan con block bootstrap circular de 3.000 muestras de 5 días (seed=73).

## Requisitos de hardware
- VRAM estimada: 0 GB. La inferencia es solo en CPU con ONNX (58,4 MB) y no requiere GPU ni PyTorch.
- GPU recomendadas: no son necesarias. El entrenamiento se realizó en una Quadro T2000.
- Si cabe en GPU de consumo: sí, aunque el diseño prescinde de ellas.
- Opciones de despliegue: onnxruntime (recomendado y oficial), numpy para el script predict_cpu.py; opcionalmente LightGBM para la calibración híbrida. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo numérico y no generativo.
- Latencia y throughput estimados: no disponibles; el modelo card no incluye mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal MeanRev 1.0 | 14.389.594 | 256 barras diarias | AUC 0,7443 en pares no vistos | mistral-modified-mit | Hugging Face (balllvin/crystal-meanrev-1.0), ONNX |
| LightGBM (baseline del autor) | no disponible | no aplica (árbol) | AUC 0,7429 en pares no vistos | no disponible | baseline interno del benchmark |
| OLS-OU (baseline del autor) | no disponible | no disponible | AUC 0,6966 en pares no vistos | no disponible | baseline interno del benchmark |
| Crystal MeanRev Beta | no disponible | no disponible | no disponible | no disponible | Hugging Face (balllvin/crystal-meanrev-beta) |
| Crystal MeanRev Alpha | no disponible | no disponible | no disponible | no disponible | Hugging Face (balllvin/crystal-meanrev-alpha) |

## Limitaciones y advertencias
- Release de investigación (etapa 1.0, diciembre de 2026): no se reclaman beneficios en vivo ni ejecución real; todas las cifras son simulaciones históricas estrictamente out-of-sample.
- Los retornos simulados de pares incluyen 10 pb de coste ida y vuelta, pero omiten costes de préstamo para cortos, riesgo de recall y suspensiones por acciones corporativas.
- La probabilidad de reversión mide una convergencia del 50 % del spread antes de alcanzar un stop de divergencia de +2,0σ; los resultados en pares individuales siguen siendo ruidosos.
- El Net Sharpe en el horizonte de 5 días es negativo (-0,18), y el Top-Q Hit de 32,6 % sugiere que el horizonte corto no es adecuado para operar pese a su AUC elevado.
- En forward_oos el AUC (0,7020) queda ligeramente por debajo de LightGBM (0,7032).
- No se documentan sesgos específicos, pero al entrenar con datos financieros históricos hasta 2023-03 y calibración hasta 2025-04, puede existir deriva de régimen en mercados posteriores.
- Idiomas no aplicables: es un modelo numérico sin capacidad textual.
- La licencia Modified MIT requiere cumplimiento de las condiciones de Mistral AI (Copyright 2026); verificar la cláusula adicional incluida en el repositorio antes de uso comercial.
- El título del repositorio no declara compatibilidad con cuantización; la cuantización adicional queda a cargo del usuario.

## Enlaces
- Hugging Face: https://huggingface.co/balllvin/crystal-meanrev-1.0
- Crystal MeanRev Beta: https://huggingface.co/balllvin/crystal-meanrev-beta
- Crystal MeanRev Alpha: https://huggingface.co/balllvin/crystal-meanrev-alpha
- Backbone base: mistralai/Timestral-5M (referenciado como base_model)
- Recursos del repositorio citados en la model card: predict_cpu.py, requirements-cpu.txt, history.json, selection.json, SHA256SUMS, benchmark.json
- Imágenes de benchmark y calibración citadas: assets/benchmarks_meanrev.png, assets/calibration_meanrev.png
