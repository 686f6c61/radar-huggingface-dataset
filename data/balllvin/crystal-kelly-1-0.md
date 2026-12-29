# balllvin/crystal-kelly-1.0

## Resumen
Crystal Kelly 1.0 es un modelo de prediccion para series temporales financieras orientado a la gestion de carteras, desarrollado por el usuario balllvin y publicado el 28 de diciembre de 2026. Se construye como un ajuste fino del backbone multivariable de mistralai/Timestral-5M y produce, en una sola pasada, cuantiles de retorno, probabilidad de ganancia, excursion adversa maxima dentro del horizonte y tamanos de posicion basados en el criterio de Kelly fraccional.

La propuesta diferencial no es predecir precios, sino fusionar prediccion y dimensionamiento: el modelo optimiza directamente el crecimiento geometrico compuesto a 10 pasos con una penalizacion por exceso de presupuesto de drawdown, garantizando una jerarquia coherente entre quarter-, half-, full- y maximos del 0,80. Todo el pipeline de inferencia corre en CPU con ONNX Runtime.

El repositorio ocupa 0,1 GB, expone 14,7 millones de parametros y declara 0 descargas y 0 likes en el Hub en el momento de la consulta. El autor lo clasifica explicitamente como version de investigacion, sin afirmaciones de beneficio en vivo y con todas las cifras derivadas de simulaciones historicas fuera de muestra.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Timestral en modo multivariable (V=4 variables, L=128 barras diarias), encuadre de 3 miembros (KellyTimestralNet) |
| Parametros totales | 14.725.008 segun metadatos del Hub; 14.724.990 segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 128 barras diarias (ventana de secuencia) mas un vector de contexto de 45 caracteristicas estandarizadas |
| Tipos de cuantizacion | exportacion ONNX opset 18 sin cuantizacion documentada; el modelo base figura como cuantizado en los tags del Hub |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other / mistral-modified-mit (Modified MIT modificada, Copyright 2026 Mistral AI) |
| Formato de pesos | safetensors y ONNX (opset 18), 59,8 MB en ONNX; libreria onnxruntime |

## Arquitectura y entrenamiento
El modelo parte de mistralai/Timestral-5M en configuracion multivariable con 4 variables (activo, volatilidad, SPY y drawdown de cartera) y 128 barras diarias. El bloque principal se replica en 3 miembros independientes (semillas 103, 127 y 211), todos entrenados hasta el paso 2400/2400. La salida cubre 21 cuantiles de retorno, probabilidades derivadas (win_prob, dd_breach_prob) y marcas de Kelly fraccional acotadas a `0 <= quarter_kelly <= half_kelly <= full_kelly <= 0.80`.

El entrenamiento emplea una funcion objetivo diferenciable de crecimiento geometrico compuesto a 10 pasos con coste de ida y vuelta de 10 pb, menos una penalizacion por incumplimiento del presupuesto de drawdown. Los datos son 1.240 carteras sinteticas repartidas en 6 arquetipos (crecimiento concentrado de alta beta, momentum, calidad/valor, tematico, core+satellite y estres de crisis). Los cortes estan bloqueados por fecha con purgas de 73 a 75 dias: entrenamiento 2006-01 a 2023-06, validacion 2023-10 a 2024-06, calibracion 2024-10 a 2025-05, test_seen/test_unseen 2025-09 a 2026-08 y forward_oos 2026-09 a 2026-12. La paridad ONNX respecto al original arroja un error maximo absoluto por lotes de 1,097e-05 y de 7,153e-07 para batch 1, con 0,0 % de cruces entre cuantiles. No se documenta RLHF ni DPO.

## Capacidades
- Prediccion de cuantiles de retorno a traves de 21 cuantiles calibrados, con una cobertura nominal del 90 % declarada entre el 88,07 % y el 90,33 % segun panel.
- Dimensionamiento de posicion con Kelly fraccional: quarter_kelly, half_kelly y full_kelly, ademas de un tamano medio y una probabilidad de exceder el presupuesto de drawdown.
- Estimacion de excursion adversa maxima intrahorizonte y de la probabilidad de ruptura del presupuesto de drawdown.
- Evaluacion por horizonte de 5, 10, 20, 40 y 60 dias con la misma ventana de entrada.
- Entrada multivariable que combina la serie de 4 variables con 45 caracteristicas de operacion y cartera estandarizadas, y un parametro sigma_h de volatilidad.
- Inferencia en CPU exclusivamente con numpy y onnxruntime, con lightgbm opcional si se activan los arboles de calibracion hibrida.
- No dispone de generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues; el pipeline declarado es time-series-forecasting.

## Casos de uso
- Dimensionamiento sistematico de cartera: el modelo recibe la serie de 4 variables y el vector de 45 caracteristicas y devuelve directamente half_kelly acotado al 0,80, lo que evita construir un optimizador de pesos separado y reduce el riesgo de sobreapalancamiento.
- Control de riesgo basado en presupuesto de drawdown: dd_breach_prob permite filtrar o reducir posiciones cuando la probabilidad de romper el presupuesto de perdida supera un umbral definido por la politica de la firma, integrandolo en un pre-trade check.
- Investigacion academica en optimizacion de carteras: la funcion objetivo de crecimiento logaritmico a 10 pasos con coste de 10 pb es replicable, y los ficheros history.json, selection.json y benchmark.json permiten auditar la seleccion de miembros y las semillas.
- Comparativa de estrategias y backtesting: las metricas por panel (utilidad Kelly en pb, Sharpe, P95 max DD, CRPS de retorno y cobertura del 90 %) sirven para confrontar el modelo con LightGBM, Kelly con covarianzas y equiponderacion en el mismo entorno de simulacion.
- Prototipado en entornos sin GPU: al ser un ONNX de 59,8 MB que solo requiere numpy y onnxruntime, se puede desplegar en un contenedor pequeno o en un portatil para validar senales antes de invertir en infraestructura.
- Generacion de senales para horizontes largos: la descomposicion 5d-60d permite seleccionar el horizonte operativo; por ejemplo, el horizonte de 60 dias reporta +478,8 pb de utilidad Kelly y un Sharpe de 1,51 en test_unseen, frente a +90,4 pb y 1,93 en 5d.
- Auditoria de robustez ante activos no vistos: el panel test_unseen con 150 tickers y 240 carteras sinteticas no vistas permite estimar el comportamiento esperado ante nombres nuevos antes de incluirlos en produccion.

## Benchmarks y rendimiento
Todos los paneles simulan capitalizacion intrahorizonte a 10 pasos con 10 pb de coste de ida y vuelta e intervalos de confianza por bootstrap circular de bloques de 5 dias con 3.000 muestras (seed=73) para la diferencia frente a LightGBM.

| Panel | Utilidad Kelly (pb) | Delta vs LGBM (IC 95 %) | LGBM (pb) | Sharpe | P95 Max DD | CRPS retorno | Cobertura 90 % |
|---|---:|---|---:|---:|---:|---:|---:|
| test_seen (64k episodios) | +225,3 | [+26,4, +59,5] | +183,0 | 2,15 | 31,3 % | 0,5786 | 89,69 % |
| test_unseen (32k episodios, 150 valores no vistos) | +267,3 | [-1,3, +10,2] | +262,9 | 2,25 | 19,3 % | 0,5841 | 90,33 % |
| forward_oos (18k episodios, sep-dic 2026) | -1292,0 | [+86,6, +171,3] | -1422,7 | -2,77 | 40,2 % | 0,6784 | 88,07 % |

Baselines adicionales en test_unseen: Cov-Adj Kelly +259,0 pb y Equal Weight +259,6 pb. Desglose por horizonte en test_unseen (150 valores y 240 carteras sinteticas no vistas):

| Horizonte | Episodios | Utilidad Kelly (pb) | Crecimiento log (pb) | Sharpe | P95 Max DD | Tamano medio | CRPS retorno | Cobertura 90 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 5d | 7.237 | +90,4 | +91,6 | 1,93 | 11,2 % | 5,3 % | 0,5771 | 90,85 % |
| 10d | 6.447 | +139,5 | +148,7 | 1,81 | 15,8 % | 7,9 % | 0,5785 | 90,85 % |
| 20d | 6.621 | +267,6 | +293,4 | 1,92 | 18,7 % | 10,0 % | 0,5924 | 89,29 % |
| 40d | 6.054 | +417,7 | +479,6 | 1,63 | 22,9 % | 6,9 % | 0,5927 | 90,34 % |
| 60d | 5.641 | +478,8 | +615,6 | 1,51 | 25,1 % | 8,7 % | 0,5806 | 90,25 % |

No consta ningun resultado en benchmarks genericos de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

## Requisitos de hardware
- VRAM estimada: el artefacto pesa 59,8 MB en ONNX, por lo que la huella de memoria es minima y no requiere GPU.
- GPU recomendadas: no aplica; el autor documenta entrenamiento de los miembros en una Quadro T2000 (serv1) y la inferencia en CPU.
- GPU de consumo: no es necesario; el modelo encaja en cualquier CPU con numpy y onnxruntime.
- Opciones de despliegue: ONNX Runtime (libreria onnxruntime) con predict_cpu.py y requirements-cpu.txt; lightgbm opcional para los arboles de calibracion hibrida. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor solo indica 0,0 s para los pasos de entrenamiento en la Quadro T2000.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | Resultado clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crystal Kelly 1.0 | 14.725.008 | 4 variables x 128 barras + 45 caracteristicas | Utilidad Kelly test_unseen +267,3 pb, Sharpe 2,25 | mistral-modified-mit | Hugging Face (0 descargas, 0 likes) |
| LightGBM (baseline del autor) | no disponible | mismas caracteristicas | +262,9 pb, referencia de CRPS y cobertura | no disponible | baseline interno |
| Cov-Adj Kelly (baseline del autor) | no disponible | covarianzas de cartera | +259,0 pb | no disponible | baseline interno |
| Equal Weight (baseline del autor) | no disponible | equiponderacion | +259,6 pb | no disponible | baseline interno |

Frente a LightGBM, la diferencia de utilidad en test_unseen es de +4,4 pb y el intervalo de confianza cruza el cero ([-1,3, +10,2]), mientras que en test_seen y forward_oos los intervalos son favorables al modelo. Las variantes Crystal Kelly Beta y Alpha se citan en la model card sin datos comparativos en la informacion disponible.

## Limitaciones y advertencias
- Las simulaciones aplican 10 pb de coste de ida y vuelta, pero omiten impacto de mercado, ejecuciones parciales e intereses de margen.
- El dimensionamiento tipo Kelly amplifica el error de estimacion si se le entrega una senal externa sobreconfiada; el autor recomienda half_kelly o quarter_kelly en lugar de full_kelly.
- No se afirma ni se demuestra beneficio en vivo; las cifras del panel forward_oos (sep-dic 2026) son negativas, con -1292,0 pb de utilidad, Sharpe de -2,77 y max DD del 40,2 %.
- La cobertura del intervalo del 90 % baja al 88,07 % en forward_oos, por debajo del valor nominal, y el CRPS empeora de 0,5841 a 0,6784.
- El entrenamiento usa exclusivamente carteras sinteticas en 6 arquetipos; no se documenta validacion con registros de cuentas reales, y la model card afirma que no se incluyen identificadores personales, saldos ni registros de broker.
- La licencia es Modified MIT con copyright de Mistral AI 2026; cualquier uso comercial debe revisar el archivo LICENSE del repositorio, incluido el nombre de licencia "mistral-modified-mit".
- La longitud de entrada queda fijada en 128 barras y un vector de contexto de 45 dimensiones; los horizontes evaluados llegan hasta 60 dias, por lo que usos fuera de ese rango no estan respaldados por evidencia.
- El modelo base figura como cuantizado en los tags, pero no se especifica que esquema de cuantizacion se aplico ni su impacto en precision.
- Repositorio muy reciente (creado el 28 de diciembre de 2026) y sin descargas ni likes, sin comunidad que haya auditado independientemente las cifras.
- Riesgo de alucinacion en sentido predictivo: los cuantiles y probabilidades son estimaciones calibradas en simulacion, no garantias; el 0,0 % de cruces entre cuantiles describe coherencia formal de la salida, no acierto de prediccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/balllvin/crystal-kelly-1.0
- Variante Beta: https://huggingface.co/balllvin/crystal-kelly-beta
- Variante Alpha: https://huggingface.co/balllvin/crystal-kelly-alpha
- Modelo base: mistralai/Timestral-5M
- Ficheros citados en el repositorio: predict_cpu.py, requirements-cpu.txt, history.json, selection.json, SHA256SUMS, benchmark.json, LICENSE, assets/benchmarks_kelly.png, assets/calibration_kelly.png
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
