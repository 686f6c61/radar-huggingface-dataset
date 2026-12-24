# balllvin/crystal-vol-1.1

## Resumen
Crystal Vol 1.1 es un modelo de prediccion de volatilidad realizada anualizada para acciones y ETF, desarrollado por el usuario «balllvin» sobre el modelo base mistralai/Timestral-209M. No es un modelo generativo de propósito general: es un nodo de prediccion multivariante que toma series de precios en cierre y devuelve cuantiles de volatilidad futura para horizontes de 1 a 20 barras, con 21 cuantiles por barra en seis marcos temporales (5m, 15m, 1h, 1d, 1W y 1M).

El interés actual radica en su enfoque de cuantificacion selectiva a INT8 con ejecucion en CPU: el autor reporta 32,6 ms de latencia por inferencia en un procesador estándar sin GPU, con un grafo ONNX de 273,5 MB (INT8 selectivo) y otro de 800,0 MB (FP32). Supera a la versión 1.0 del propio modelo y a baselines clásicos y tabulares (LightGBM, HAR-RV, EWMA y persistencia) en CRPS, QLIKE y AUROC de estrés en ventanas de evaluación solapadas con datos hasta 2026.

La ficha se basa exclusivamente en la model card y metadatos del Hub, creada y actualizada el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Timestral (modelo base mistralai/Timestral-209M), variante multivariante de 3 canales |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en barras; la API exige al menos 30 barras de entrada |
| Tipos de cuantizacion | INT8 selectivo (ONNX) y FP32 (ONNX); cuantizacion de pesos en safetensors no especificada |
| Idiomas soportados | no disponible (modelo numerico de series temporales, sin procesamiento de lenguaje) |
| Licencia | mistral-modified-mit (campo license: other) |
| Formato de pesos | safetensors, ONNX (model_int8_selective.onnx y model_fp32.onnx) |

## Arquitectura y entrenamiento
Crystal Vol 1.1 conserva exactamente la arquitectura de la versión 1.0: un backbone Timestral de 209 millones de parametros configurado como predictor multivariante de 3 canales, con ponderación de horizontes tipo `inv_sqrt`, tasa de aprendizaje `lr=1e-4`, regularizacion por weight decay `wd=0.01`, dropout `0.10` y media móvil exponencial `ema=0.997`. La entrada es una secuencia de cierres en orden senescente (como minimo 30 barras) y la salida son 21 cuantiles de volatilidad anualizada por barra y horizonte, para horizontes de 1 a 20 barras.

El entrenamiento es el principal cambio respecto a 1.0: se ejecuta de forma estable durante 2.000 pasos en precisions fp16 con acumulación fp32, sin descartes por inestabilidad numerica (skipped=0), eliminando el filtro de baja volatilidad de la version anterior (0 caidas fijadas) y añadiendo pesos causales ex-ante de aceleración de volatilidad acotados a 1,61x. El conjunto de entrenamiento usa 1.000.000 de filas estratificadas de 977 simbolos con corte estricto antes de 2026-07-01, y aplica embargos por intervalo (3 meses en 1M, 8 semanas en 1W, 25 barras en 1d/1h/15m/5m) en lugar del purgado global de ±45 barras de 1.0, que dejaba ciega a la version anterior desde abril de 2016 en 1M y desde abril de 2019 en 1W. Los 150 tickers no vistos y los 24 tickers `intra_blind` quedan excluidos de entrenamiento.

## Capacidades
- Prediccion de volatilidad realizada anualizada cuantílica: 21 cuantiles por barra para horizontes de 1 a 20 barras, incluyendo medianas y percentiles p10/p90 reportados por la API.
- Cobertura multi-marco: seis intervalos de grafico (5m, 15m, 1h, 1d, 1W, 1M) mediante predicciones independientes por intervalo.
- Deteccion de expansion de volatilidad: la salida incluye `vol_expansion_20d`, el ratio de expansion a 20 dias.
- Prediccion ante crisis: capacidad de identificar regimenes de estres (AUROC de 74,03% en las ventanas 2020 y 2022 no vistas). Es una salida de cuantiles; no es un generador de lenguaje ni un modelo de chat.
- Ejecucion en CPU sin GPU: 32,6 ms por inferencia con el grafo INT8.
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso
- Gestion de riesgos de cartera: la salida de 21 cuantiles permite construir intervalos de confianza de volatilidad para limites de VaR y warning temprano de aumento de volatilidad; el AUROC de estres de 74,03% es directamente relevante para alertas en regimenes turbulentos.
- Dimensionamiento por vol-targeting: el autor reporta que 1.1 reduce el error de dimensionamiento al 15% de objetivo de 23,70% a 23,52% en H2 2026, lo que lo hace util para planes de asignacion entre activos con objetivo de volatilidad fija.
- Valoracion de derivados y primas de opciones: los cuantiles permiten feed de volatilidad realizada esperada por horizonte de 1 a 20 barras en 1d y en intervalos intradiarios (5m, 15m, 1h), util para comparar volatilidad implícita frente a realizada.
- Investigacion cuantitativa de señales: la combinacion de 6 intervalos y 20 horizontes da 120 series de volatilidad, empleables como features en modelos de momentum, reversion o tamaño de posicion.
- Despliegue edge o en infraestructura sin GPU: con numpy y onnxruntime (>=1.18) y 32,6 ms de latencia en CPU, puede ejecutarse en contenedores baratos, servidores de backoffice o pipelines batch nocturnos sin aprovisionar aceleradores.
- Monitorizacion en tiempo real de alertas: el formato de salida por horizonte con mediana y p10/p90 permite disparar alertas en funcion del cambio de cuantiles (p. ej. p90 > umbral) sin modelos auxiliares.

## Benchmarks y rendimiento

| Ventana de evaluacion | Metrica | Crystal Vol 1.1 | Crystal Vol 1.0 | LightGBM | HAR-RV | EWMA | Persistence |
|---|---|---:|---:|---:|---:|---:|---:|
| H2 2026 (jul-dic, 289,6k filas) | CRPS (menor es mejor) | 0,24801 | 0,24967 | 0,27014 | 0,30954 | 0,31635 | 0,33358 |
| Jul-oct 2026 (203,0k) | CRPS (menor es mejor) | 0,24117 | 0,24283 | 0,26498 | 0,30405 | 0,31077 | 0,32687 |
| 10-23 dic 2026 forward (44,5k) | CRPS (menor es mejor) | 0,25981 | 0,26036 | 0,27468 | 0,31479 | 0,32575 | 0,34830 |
| 150 tickers no vistos (18,3k) | CRPS (menor es mejor) | 0,25258 | 0,25673 | 0,26852 | 0,29805 | 0,30160 | 0,31628 |
| 150 tickers no vistos (18,3k) | QLIKE (menor es mejor) | 1,0394 | 1,0972 | 1,1706 | 1,4216 | 1,4450 | 1,9014 |
| Estrés no visto (2020 y 2022) | AUROC (mayor es mejor) | 74,03% | 72,25% | 72,56% | 63,87% | 65,58% | 46,34% |
| H2 2026, todos los intervalos | CRMSE/QLIKE mediana | 0,1528 | 0,1536 | no disponible | no disponible | no disponible | no disponible |
| H2 2026, cobertura 90% 1h | tasa de cola superior/inferior | 5,1% / 5,1% | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales del autor: 1.1 gano 78 de 128 dias de trading en H2 2026 (60,9%), con las mayores mejoras en 1W (-0,00804 CRPS), 1M (-0,00634) y en el estres COVID de 2020 (-0,02245) sobre tickers no vistos. Los baselines estan reajustados en el mismo conjunto de entrenamiento (<2026-07-01) y no se reporta ningun benchmark estandar de LLM (MMLU, HumanEval, GSM8K), al no ser un modelo de lenguaje generativo.

## Requisitos de hardware
- Inferencia en CPU: el uso principal reportado, con 32,6 ms por inferencia usando el grafo INT8 selectivo (273,5 MB) y dependencias numpy>=1.26 y onnxruntime>=1.18.
- VRAM estimada: el modelo puede ejecutarse sin GPU (0 VRAM). En GPU, el grafo FP32 (800,0 MB) ocupa menos de 1 GB de memoria además de los buffers de entrada.
- GPU recomendadas: no hay aceleradores recomendados en la model card; no se especifican beneficios de GPU. El autor reporta un fallo previo de 1.0 por desbordamiento de `sinh()` en MPS en el paso 2.000; 1.1 se entrena en fp16.
- Cabe en cualquier GPU de consumo y también en CPU; no hay requisito minimo de tarjeta.
- Opciones de despliegue: onnxruntime (CPU), con los grafos `onnx/model_int8_selective.onnx` y `onnx/model_fp32.onnx` y el script `predict_cpu.py`; también se publican pesos safetensors. No se menciona soporte de vLLM, llama.cpp ni Ollama.
- Latencia: 32,6 ms por inferencia en CPU (INT8); no se reporta throughput por lote ni latencia en GPU.
- Repositorio: 2,0 GB en total, incluyendo grafos ONNX, safetensors y artefactos de evaluación.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (CRPS menor es mejor, 150 tickers no vistos) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Crystal Vol 1.1 | Predictor de volatilidad (Timestral 3 canales) | 209M | minimo 30 barras de entrada | 0,25258 | mistral-modified-mit | Hugging Face (balllvin/crystal-vol-1.1) |
| Crystal Vol 1.0 | Predictor de volatilidad (misma arquitectura) | 209M | no disponible | 0,25673 | mistral-modified-mit | Hugging Face (balllvin/crystal-vol-1.0) |
| LightGBM (baseline) | Modelo tabular GBDT | no disponible | no disponible | 0,26852 | no disponible (baseline refit) | Artefacto de evaluación en el repo |
| HAR-RV / EWMA / Persistence | Baselines estadisticos | no disponible | no disponible | 0,29805 / 0,30160 / 0,31628 | no disponible | Artefactos de evaluación en el repo |

No hay datos publicados que comparen Crystal Vol 1.1 con otros modelos de prediccion de volatilidad de la misma categoria fuera de los baselines recogidos por el autor.

## Limitaciones y advertencias
- Prediccion financiera: los resultados presentados por el autor corresponden a ventanas solapadas con el corte de 2026-07-01 y a un periodo de tres meses; no hay evidencia de rendimiento a mayores plazos, y los datos de 1M en H2 2026 cubren solo horizontes 1 a 5 (h=20 sin celdas maduras).
- Riesgo de error de modelo y de cuantiles: la distribucion de 21 cuantiles asume validez de la calibracion; no se publican pruebas de calibracion mas alla de las tasas de cola del 5,1% en 1h. El modelo no genera texto ni explica su prediccion, de modo que no hay riesgo de alucinacion textual pero si de un cuantil mal calibrado que no se autodetecte.
- Sesgo de mercado y cobertura: entrenado con 977 simbolos de acciones y ETF y 150 tickers no vistos de evaluacion; no hay datos de otros activos (cripto, divisas, commodities) ni de mercados no estadounidenses, y no se especifica la composicion del dataset.
- Licencia restrictiva: la licencia es `mistral-modified-mit` (campo `other`), derivada de la del modelo base Timestral; hay que revisar el archivo LICENSE antes de uso comercial, ya que no es una MIT estándar.
- Reproducibilidad: el conjunto de datos de entrenamiento no se publica; solo se indica el origen temporal y el numero de filas. No hay datos de evaluacion en el repositorio que permitan repetir los benchmarks.
- Dependencias de infraestructura: la inferencia depende de onnxruntime (>=1.18) y del script de inferencia no estándar `predict_cpu.py`; no hay integracion publicada con frameworks de despliegue habituales.
- Uso de `int8` selectivo: no se reporta el coste en precision de la cuantizacion INT8 frente a FP32 mas alla de que el autor lo recomienda en el ejemplo de inicio rapido; no hay tabla comparativa INT8/FP32.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.1
- Repositorio de la version anterior: https://huggingface.co/balllvin/crystal-vol-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia: archivo LICENSE del repositorio (https://huggingface.co/balllvin/crystal-vol-1.1/blob/main/LICENSE)
- Graficos de benchmarks: assets/benchmarks_vol.png en el repositorio (https://huggingface.co/balllvin/crystal-vol-1.1/blob/main/assets/benchmarks_vol.png)
