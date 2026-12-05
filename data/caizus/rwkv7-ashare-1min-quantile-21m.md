# Caizus/rwkv7-ashare-1min-quantile-21m

## Resumen

RWKV7 A-share 1min quantile 21M es un modelo de series temporales financieras desarrollado por el usuario Caizus (Hugging Face) que estima nueve cuantiles (q0.1 a q0.9) del precio de cierre de acciones A chinas para los siguientes 1 a 30 minutos bursatiles. Parte de un backbone RWKV7 de 24 capas y anchura 256, con atencion causal por convolucion en la entrada y atencion de caracteristicas, sumando 21.184.078 parametros. El modelo se distribuye como un Transformers standalone con codigo personalizado y pesos en safetensors.

El problema que resuelve es la prediccion cuantilica de retornos intradia a muy corto plazo: en lugar de un unico punto, devuelve una distribucion marginal por paso temporal, lo que permite construir intervalos de prediccion del 80% con q0.1 y q0.9 y estimar probabilidades de toque de barrera mediante muestreo de trayectorias. Es relevante para investigacion cuantitativa y evaluacion de riesgo intradia porque ofrece una alternativa calibrada a los cuantiles empiricos historicos, con una mejora medible en WIS y en anchura de intervalo sobre lineas base.

La version actual usa 17 columnas de entrada derivadas de OHLCV, con caracteristicas de denoising PVW, estandarizacion ajustada en entrenamiento y escalado de volatilidad por ventana. El entrenamiento se detuvo en el paso 5.000 con mejor validacion en el paso 4.000. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV7 (backbone de 24 capas, anchura 256) con convolucion causal y atencion de caracteristicas en la entrada |
| Parametros totales | 21.184.078 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 barras de 1 minuto de entrada; horizonte de prediccion de 1 a 30 barras |
| Tipos de cuantizacion | no disponible (pesos en BF16 para inferencia; no se documentan GGUF ni otras) |
| Idiomas soportados | zh, en (metadatos; la tarea es numerica, no linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.1 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone RWKV7 de 24 capas y anchura 256, una arquitectura recurrente con mecanismo de atencion lineal que permite procesar secuencias con estado recurrente. La entrada pasa por una convolucion causal y una capa de atencion de caracteristicas que transforma las 17 columnas derivadas de OHLCV en representaciones internas. Cada ventana se procesa desde un estado RWKV vacio, lo que hace la inferencia determinista por ventana y apta para despliegue en servicio con prefijos actualizados.

La entrada se construye a partir de las 64 barras completas mas recientes, mas un ancla de retorno en la primera barra del prefijo; se requieren al menos 65 barras originales. Las 17 columnas incluyen caracteristicas PVW de denoising de precios historicos, estadisticas de retorno y volumen, estandarizacion ajustada durante el entrenamiento y escalado por volatilidad de ventana. El modelo se entreno con datos anteriores al 1 de enero de 2024 y se selecciono el paso con menor pinball de validacion en ventanas congeladas de 2024; el mejor resultado fue en el paso 4.000 y se aplico early stopping en el paso 5.000. La salida son cuantiles en unidades de `100 * log(close[t+h] / close[t])`, ordenados por paso para garantizar intervalos coherentes, y se transforman a precio con la funcion exponencial anclada al ultimo cierre real.

## Capacidades

- Prediccion cuantilica multihorizonte: devuelve nueve cuantiles (q0.1 a q0.9) para cada uno de los 30 pasos futuros de 1 minuto.
- Construccion de intervalos de prediccion: q0.1 y q0.9 definen un intervalo del 80% por paso temporal.
- Muestreo de trayectorias: `predict_paths` genera trayectorias simuladas (por ejemplo, 4.096 muestras) para estimar probabilidades de toque de barrera.
- Calculo de probabilidad de toque: `touch_probability` estima la probabilidad de que el cierre alcance un umbral de precio en el horizonte.
- Inferencia desde CSV o tensores: API Python con `prepare_inputs` y soporte de entrada NPZ con caracteristicas precalculadas.
- Procesamiento de barras intradia con manejo explicito de huecos por descanso de mediodia y separacion de sesiones.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; es un modelo puramente numerico de forecasting.

## Casos de uso

- Evaluacion de riesgo intradia: el modelo produce intervalos del 80% por minuto, lo que permite dimensionar stops y limites de exposicion en funcion de la incertidumbre estimada en lugar de la volatilidad historica agregada.
- Prediccion de toque de barrera: con `--barrier-pct 0.5` y 4.096 muestras se estima la probabilidad de que el precio cierre por encima o por debajo de un umbral en 30 minutos, util para estrategias de opciones binarias o cobertura condicionada.
- Senal de ranking transversal: los IC de Pearson y Rank (hasta +0.305 y +0.302 a 1 minuto en las 63 secciones sincronizadas de prueba) permiten usar la mediana predicha para ordenar acciones dentro de una cesta.
- Backtesting de estrategias de alta frecuencia: la salida por pasos y cuantiles se integra en simuladores que necesitan una distribucion de precios futuros, no solo una prediccion puntual.
- Monitorizacion de liquidez y microestructura: el modelo usa volumen y estadisticas de retorno para ajustar la incertidumbre, lo que ayuda a detectar regimenes de volatilidad anomala en tiempo casi real.
- Investigacion academica en series temporales financieras: la comparacion documentada contra cuantiles empiricos con escalado de volatilidad sirve como linea base reproducible para nuevos metodos cuantilicos.
- Servicio de inferencia por minuto: con prefijos actualizados y estado RWKV reiniciado por ventana, el modelo puede ejecutarse en un bucle de 1 minuto sobre datos de mercado en vivo.

## Benchmarks y rendimiento

Resultados sobre 4.096 ventanas de test congeladas, 2.859 acciones y 21 dias de negociacion, con inicios entre enero de 2025 y julio de 2026. WIS y anchura de intervalo en puntos base de retorno logaritmico; MAE normalizado por el precio del origen.

| Metodo | WIS medio 30 pasos | WIS paso 30 | Cobertura 80% paso 30 | Anchura 80% paso 30 |
|---|---:|---:|---:|---:|
| L24D256 + PVW | 25,23 bp | 36,21 bp | 78,93% | 137,29 bp |
| Cuantiles empiricos escalados por volatilidad | 26,12 bp | 37,22 bp | 81,45% | 158,21 bp |
| Cuantiles empiricos por cuartil de volatilidad y franja horaria | 26,20 bp | 37,31 bp | 81,54% | 147,97 bp |

En el paso 30, la mejora frente a la mejor linea base empirica es de un 2,72% en WIS y un 13,22% de reduccion de anchura de intervalo. La diferencia pareada de WIS es de -1,01 bp con intervalo bootstrap del 95% de [-1,29, -0,72] bp. La cobertura media en los 30 pasos es del 79,84%.

| Horizonte | Pearson IC | Rank IC | MAE mediana | MAE cero |
|---|---:|---:|---:|---:|
| 1 minuto | +0,305 | +0,302 | 12,05 bp | 12,17 bp |
| 5 minutos | +0,207 | +0,281 | 23,18 bp | 23,28 bp |
| 15 minutos | +0,172 | +0,216 | 34,98 bp | 35,48 bp |
| 30 minutos | +0,081 | +0,137 | 49,17 bp | 49,44 bp |

En el paso 30, la MAE mediana es de 45,44 bp frente a 45,82 bp del predictor de cero cambio, con intervalo pareado del 95% de [-1,10, +0,41] bp.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 21,2 M de parametros; en BF16 ocupa aproximadamente 42 MB de pesos, por lo que la VRAM dominante sera la del contexto de ejecucion y los kernels CUDA, no los pesos.
- GPU recomendadas: la validacion de la release se realizo en una RTX PRO 6000 Blackwell con PyTorch 2.14.0, CUDA 13.0, FlashRWKV2 0.1.0a18, TileLang 0.1.15 y Triton 3.8.0.
- GPU de consumo: cabe holgadamente en cualquier GPU NVIDIA con soporte BF16; el cuello de botella real es la compilacion y el ajuste de kernels CUDA en el primer arranque.
- Despliegue: el repositorio incluye `inference.py` para CSV y una API Python con `AutoModel.from_pretrained(..., trust_remote_code=True)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta tarea.
- Latencia y throughput: no disponibles de forma numerica; la model card advierte de que la primera ejecucion puede compilar o ajustar kernels CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7 A-share 1min quantile 21M | 21,2 M | 64 barras de entrada, 30 de salida | Cuantiles de cierre intradia | Apache 2.0 | Hugging Face, transformers |
| Cuantiles empiricos escalados por volatilidad | no aplica | ventana historica | Cuantiles de cierre intradia | no aplica | linea base estadistica |
| Cuantiles empiricos por cuartil de volatilidad y franja horaria | no aplica | ventana historica | Cuantiles de cierre intradia | no aplica | linea base estadistica |

No se dispone de comparacion publicada con otros modelos neuronales de forecasting intradia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se limita a acciones A chinas y a datos de 1 minuto; no es transferible sin reentrenamiento a otros mercados, frecuencias o activos.
- Requiere al menos 65 barras originales del mismo dia con prefijo continuo; los huecos por descanso de mediodia deben tratarse segun las reglas de la model card y las sesiones no deben mezclarse.
- Los cuantiles son marginales por paso, no una distribucion conjunta; el muestreo de trayectorias es una aproximacion para estimar toques de barrera.
- La mejora en MAE de mediana frente al predictor de cero cambio no es concluyente: el intervalo pareado del 95% incluye el cero ([-1,10, +0,41] bp).
- La cobertura del 80% en el paso 30 es del 78,93%, ligeramente por debajo del nivel nominal, lo que indica una calibracion imperfecta en la cola.
- La calidad depende de la generacion correcta de las 17 columnas de entrada; el formato de 23 columnas de versiones anteriores es incompatible y requiere regenerar los datos.
- Riesgo de sobreajuste a regimenes de mercado del periodo de entrenamiento (anterior a 2024); no se documenta validacion fuera de la muestra mas alla del test congelado descrito.
- No se documentan sesgos demograficos ni linguisticos por la naturaleza numerica del modelo, pero si un posible sesgo de seleccion de universo (2.859 acciones) y de periodo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre idoneidad para trading real ni sobre perdidas financieras derivadas de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caizus/rwkv7-ashare-1min-quantile-21m
- Snapshot de la version anterior (paso 500): https://huggingface.co/Caizus/rwkv7-ashare-1min-quantile-21m/tree/26fb7031ebb4092329bb79ce3d422283d7a14e3b
- Dataset de referencia: https://huggingface.co/datasets/neigezhu/china-a-share-1min-ohlcv
- Definicion de WIS: https://doi.org/10.1371/journal.pcbi.1008618
