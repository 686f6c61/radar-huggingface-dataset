# balllvin/crystal-vol-1.0

## Resumen

crystal-vol-1.0 es un modelo de series temporales especializado en la prediccion de volatilidad realizada (realized volatility) para acciones y ETF. Lo desarrolla el autor independiente balllvin y se construye mediante ajuste fino del modelo base mistralai/Timestral-209M, un transformer de 209 millones de parametros orientado originalmente a series temporales. El modelo resuelve un problema concreto de las finanzas cuantitativas: estimar, a partir de precios de cierre recientes, como de turbio o tranquilo sera el comportamiento de un activo en los proximos 1 a 20 barras, devolviendo bandas de incertidumbre calibradas.

La propuesta es relevante porque funciona en zero-shot sobre tickers nunca vistos, sin reentrenamiento por activo, y se ejecuta en CPU estandar en torno a 37 ms por ticker. Se distribuye como grafo ONNX en FP32 (800 MB) y como pesos safetensors, con dependencias minimas (numpy y onnxruntime) y sin necesidad de GPU, PyTorch ni pandas en inferencia.

El modelo cubre cinco temporalidades (5m, 15m, 1h, 1d y 1W) con una unica ventana de contexto de hasta 256 barras (minimo 30) y fue entrenado con datos de 1.071 acciones y ETF estadounidenses e internacionales con historico desde 1990. Su salida son cuantiles de volatilidad anualizada, bandas p10-p90 y una senal de expansion o enfriamiento de la volatilidad frente al regimen reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de mistralai/Timestral-209M) para series temporales |
| Parametros totales | 209.312.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256 barras de entrada (minimo 30); horizonte de prediccion de 1 a 20 barras |
| Tipos de cuantizacion | FP32 (grafo ONNX por defecto); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | mistral-modified-mit |
| Formato de pesos | ONNX (onnx/model_fp32.onnx, 800 MB) y safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Timestral-209M, un transformer de 209 millones de parametros disenado para series temporales, y se ajusta para una tarea de regresion cuantilica sobre volatilidad realizada. La representacion de entrada elegida tras una ablacion controlada es un unico canal: la volatilidad realizada logaritmica anualizada con ventana causal de 20 barras, calculada como log(clip(sqrt(bars_per_year * mean_20(r^2)) * 100, 2, 300)). En la ablacion de 120 pasos sobre una NVIDIA L4, esta representacion univariante (0,29639 CRPS) supero a una variante de tres canales que anadia shocks de retorno estandarizados y ruido de alta frecuencia (0,29728 CRPS).

El entrenamiento se realizo sobre 1.071 acciones y ETF estadounidenses e internacionales con datos desde 1990, cubriendo multiples temporalidades. La evaluacion out-of-sample abarca del 2025-08-01 al 2026-12-09, con 79.163 ventanas de prediccion sobre 1.067 activos, incluidos 80 tickers no vistos en entrenamiento. No se detalla en la informacion disponible el volumen exacto de tokens ni la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo de regresion numerica). La innovacion principal es la calibracion cuantilica de la incertidumbre y la generalizacion zero-shot a activos no vistos.

## Capacidades

- Prediccion de volatilidad realizada anualizada para horizontes de 1 a 20 barras.
- Generacion de bandas de incertidumbre calibradas (cuantiles p10 a p90) sobre la volatilidad futura.
- Deteccion de expansion o enfriamiento de volatilidad respecto al regimen reciente (vol_expansion_20d).
- Soporte multi-temporalidad: 5m, 15m, 1h, 1d, 1W y 1M, con recuentos de barras anualizadas predefinidos y posibilidad de pasar bars_per_year personalizado (por ejemplo, para cripto 24/7 o mercados regionales).
- Generalizacion zero-shot a tickers no vistos sin reentrenamiento.
- Inferencia por lotes (batch-32) para cribado de carteras o trabajos programados.
- Ejecucion en CPU sin GPU, PyTorch ni pandas.
- No dispone de tool calling, capacidades de agente, vision, audio ni generacion de texto; es un modelo puramente numerico de regresion.

## Casos de uso

- Gestion de riesgo de cartera: estimar la volatilidad futura a 20 barras de cada posicion para dimensionar exposiciones y calcular VaR condicional, aprovechando las bandas p10-p90 calibradas al 90,4% de cobertura.
- Cribado de activos en lote: procesar listas de vigilancia completas con predict_raw en batch-32 (10,2 ms por simbolo) para priorizar activos con volatilidad creciente.
- Trading algoritmico y senales de regimen: usar la senal vol_expansion_20d para ajustar tamanos de posicion o activar coberturas cuando la volatilidad se expande.
- Valoracion de opciones y derivados: alimentar modelos de pricing con previsiones de volatilidad realizada a distintos horizontes como referencia frente a la volatilidad implicita.
- Monitorizacion en produccion de bajo coste: desplegar el grafo ONNX en un worker CPU con onnxruntime, reutilizando la instancia de CrystalVolForecaster entre peticiones y sin infraestructura GPU.
- Investigacion cuantitativa y backtesting: comparar la prevision del modelo con baselines clasicos (RV20, EWMA, HAR-RV) en estudios de series temporales financieras.
- Analisis de activos internacionales y microcaps: aplicar el modelo a nombres poco liquidos o de mercados regionales (por ejemplo, SIVE.ST con volatilidad estimada del 102,6%) gracias a su entrenamiento multi-mercado.

## Benchmarks y rendimiento

Evaluacion out-of-sample del 2025-08-01 al 2026-12-09, 79.163 ventanas sobre 1.067 activos (80 no vistos). Menor CRPS es mejor.

| Modelo | CRPS global | CRPS tickers vistos | CRPS 80 tickers no vistos | Cobertura banda 90% | Tiempo inferencia (CPU Xeon) | Tamano paquete |
|---|---:|---:|---:|---:|---:|---:|
| Trailing Persistence (RV20) | 0,29349 | 0,28630 | 0,33497 | 87,9% | baseline | baseline |
| EWMA (lambda = 0,94) | 0,28281 | 0,27502 | 0,32772 | 87,2% | baseline | baseline |
| HAR-RV-Leverage Ridge | 0,27588 | 0,26860 | 0,31786 | 86,7% | baseline | baseline |
| LightGBM Quantile (250k filas) | 0,26467 | 0,25932 | 0,29553 | 87,9% | CPU | baseline |
| crystal-vol-1.0 | 0,23830 | 0,23641 | 0,24920 | 90,4% | 37,1 ms (1 accion, 4 hilos) | 800 MB (FP32) |

Datos adicionales reportados: reduccion del 15,7% del error distribucional frente a LightGBM en los 80 tickers no vistos (0,24920 frente a 0,29553); MAE a 20 barras del 8,76%; correlacion de rango de Spearman de 0,868; throughput de 98,3 acciones/s en batch-32 sobre Intel Xeon W-1250 (325,4 ms por lote a 6 hilos).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. El grafo ONNX FP32 ocupa 800 MB en disco y necesita memoria RAM proporcional al lote.
- GPU recomendadas: no requeridas. La model card solo menciona una NVIDIA L4 para la ablacion de entrenamiento, no para inferencia.
- Cabe en cualquier CPU consumer moderna; no necesita GPU dedicada ni grafica integrada.
- Despliegue: onnxruntime con numpy; se recomienda instanciar CrystalVolForecaster una vez por proceso worker y reutilizarlo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 37,1 ms por ticker (4 hilos intra-op) para latencia de una sola accion; 325,4 ms por lote de 32 a 6 hilos (10,2 ms por simbolo); throughput de 98,3 acciones/s en batch-32 sobre Intel Xeon W-1250.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CRPS (no vistos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| crystal-vol-1.0 | Transformer (Timestral) | 209 M | 256 barras | 0,24920 | mistral-modified-mit | Hugging Face (ONNX + safetensors) |
| LightGBM Quantile | Arboles gradient boosting | no disponible | no disponible | 0,29553 | no disponible | Implementacion propia |
| HAR-RV-Leverage Ridge | Regresion lineal | no disponible | no disponible | 0,31786 | no disponible | Implementacion propia |
| EWMA (lambda = 0,94) | Media movil exponencial | no disponible | no disponible | 0,32772 | no disponible | Implementacion propia |
| Trailing Persistence (RV20) | Persistencia | no disponible | no disponible | 0,33497 | no disponible | Implementacion propia |

Los cuatro baselines son metodos estadisticos clasicos sin pesos publicados; la comparativa se basa en la evaluacion del propio autor. No se dispone de comparacion con otros modelos neuronales de volatilidad en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo puramente numerico: no procesa texto, no soporta tool calling ni agentes; cualquier uso linguistico esta fuera de su alcance.
- Sesgo de datos: entrenado con 1.071 acciones y ETF estadounidenses e internacionales desde 1990; el comportamiento en clases de activos no representadas (materias primas, divisas, cripto) no esta validado, aunque admite bars_per_year personalizado.
- Riesgo de error en regimenes extremos: la calibracion del 90,4% es agregada; en episodios de volatilidad extrema las bandas pueden quedarse cortas.
- Dependencia de la calidad de los precios de cierre: entradas con huecos, splits no ajustados o datos intradia incompletos degradan la prevision.
- Requiere un minimo de 30 barras y usa como maximo 256; series mas cortas no son validas.
- Licencia mistral-modified-mit: conviene revisar el archivo LICENSE antes de uso comercial, ya que las condiciones modificadas pueden imponer restricciones adicionales.
- Sin validacion independiente: los benchmarks los reporta el propio autor; no se han publicado resultados de terceros.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no estan contrastados.
- No debe usarse como unica base para decisiones de inversion; es una herramienta de estimacion estadistica sujeta a error.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/crystal-vol-1.0
- Modelo base: https://huggingface.co/mistralai/Timestral-209M
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/balllvin/crystal-vol-1.0/blob/main/LICENSE
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos.
