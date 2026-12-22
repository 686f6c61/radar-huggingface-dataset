# chenxuan520/QuantLab-MultiMarket-Models

## Resumen

QuantLab-MultiMarket-Models es una coleccion de modelos de aprendizaje automatico tabular orientados a finanzas cuantitativas, publicada por el usuario chenxuan520 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: se trata de un conjunto de modelos predictivos de factores (Ridge, LightGBM, GatedResMLP y MicroTCN) entrenados con validacion walk-forward y disenados para evitar fuga de informacion futura (zero-lookahead, con un purge gap de 8 dias de trading).

El repositorio cubre cuatro mercados: acciones A de China (indice CSI 300), ETFs chinos, acciones estadounidenses de gran capitalizacion (en version long-only y market-neutral) y microestructura de 40 criptomonedas en contratos perpetuos (horizontes de 1 hora y 15 minutos). Los pesos se exportan en JSON plano y se validan contra un motor de inferencia en Go con una tolerancia numerica inferior a 1e-7.

Su relevancia actual reside en la rigorosidad metodologica: incluye informes de backtest walk-forward 2021-2026 con costes de transaccion, slippage y funding rates reales, ademas de fixtures de paridad Python-Go. Es un recurso util para investigadores que necesitan replicar pipelines de factores sin sesgo de anticipacion, aunque sus metricas de rendimiento son modestas y el proyecto tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de modelos tabulares: Ridge, LightGBM, GatedResMLP (GPU) y MicroTCN (CNN 1D causal dilatada de 3 capas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos tabulares; ventana de factores de 30 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos exportados en JSON plano) |
| Idiomas soportados | zh, en (documentacion y etiquetas) |
| Licencia | MIT |
| Formato de pesos | JSON plano (artifacts/models_*.json) con fixtures de paridad Python-Go |

## Arquitectura y entrenamiento

El proyecto agrupa varios tipos de modelo segun el mercado. Para acciones y ETFs se emplean modelos de factores tabulares de 30 dimensiones con arquitecturas Ridge y LightGBM, combinados en un ensemble. Para criptomonedas se anaden dos componentes de deep learning: un GatedResMLP ejecutado en GPU y un MicroTCN, una red convolucional 1D causal con dilatacion en 3 capas pensada para capturar microestructura de series temporales a 1H y 15M.

El entrenamiento sigue un esquema walk-forward con purga de 8 dias de trading entre conjuntos de entrenamiento y validacion, lo que elimina el solapamiento temporal que introduce lookahead en backtests financieros. El autor declara cumplimiento estricto de zero-lookahead (delta = 0.0). Los modelos se exportan a JSON y se verifican contra un motor de inferencia en Go con alineacion numerica inferior a 1e-7, lo que facilita despliegues deterministas fuera de Python. No se especifican en la informacion disponible el numero de tokens de entrenamiento (no aplica a modelos tabulares), la composicion exacta de los datasets ni si hubo tecnicas de regularizacion o ajuste fino adicionales.

## Capacidades

- Prediccion de factores cuantitativos para acciones A (CSI 300), ETFs chinos, acciones estadounidenses y 40 criptomonedas en contratos perpetuos.
- Generacion de senales long-only y market-neutral (long/short) segun el modelo.
- Modelado de microestructura de mercado a granularidad de 1 hora y 15 minutos para criptoactivos.
- Inferencia determinista en Go con paridad numerica frente a Python (tolerancia < 1e-7).
- Evaluacion walk-forward con costes de transaccion, slippage y funding rates reales de 8 horas.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es un modelo predictivo tabular, no un LLM.
- Soporte multilingue limitado a la documentacion (zh, en); las etiquetas del modelo no implican capacidades linguisticas.

## Casos de uso

- Investigacion academica de factores: el modelo sirve como referencia reproducible para estudiar el impacto del purge gap y del zero-lookahead en la estimacion de rendimiento fuera de muestra, gracias a los scripts de walk-forward incluidos en `research/`.
- Backtesting de estrategias long-only en acciones estadounidenses: el modelo Ridge/ensemble reporta un 31,75% neto anualizado con Sharpe 1,14 frente a SPY en +12,75%, lo que permite comparar tecnicas de seleccion de factores en un entorno controlado.
- Estrategias market-neutral en cripto: el modelo LightGBM a 1H alcanza +13,09% neto con Sharpe 0,64 y RankIC diario de +0,0764, util para disenar carteras neutrales al mercado en contratos perpetuos.
- Validacion de motores de ejecucion: los fixtures de paridad Python-Go permiten verificar que un motor de trading en produccion reproduce exactamente las predicciones del modelo antes de desplegarlo.
- Analisis de microestructura en cripto: el MicroTCN a 15M y 1H se puede emplear para estudiar senales de corto plazo y su sensibilidad a funding rates y slippage.
- Educacion y formacion en quant finance: el repositorio documenta formulas de factores y scripts de entrenamiento, lo que lo hace adecuado como material didactico para entender pipelines walk-forward sin fuga de informacion.
- Benchmarking de frameworks tabulares: comparar Ridge, LightGBM, GatedResMLP y MicroTCN sobre los mismos datos y periodos (2021-2026) ofrece una referencia para evaluar herramientas de ML tabular en finanzas.

## Benchmarks y rendimiento

Resultados de backtest walk-forward 2021-2026 publicados en la model card (incluyen comisiones, slippage y funding rates reales de 8h):

| Mercado | Modelo | Neto anualizado | Sharpe | RankIC diario/barra | Periodo holdout 2026 |
|---|---|---:|---:|---:|---:|
| A股 (`cn_stock`, benchmark -2,50%) | ensemble | +3,99% | 0,07 | +0,0229 | +2,03% |
| A股 ETF (`cn_etf`, benchmark -2,50%) | lgbm | +7,50% | 0,33 | +0,0434 | +2,30% |
| EE. UU. long (`us_stock`, SPY +12,75%) | ridge / ensemble | +31,75% / +25,64% | 1,14 / 0,86 | +0,0294 | +31,33% / +32,09% |
| EE. UU. market-neutral (`us_stock_ls`) | ridge | +12,93% | 1,01 | No disponible | +11,74% |
| Cripto 1H market-neutral (`crypto_1h_ls`) | lgbm | +13,09% | 0,64 | +0,0764 | +17,03% |

No se han publicado resultados de benchmarks estandar de ML (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser modelos tabulares con pesos en JSON y un MicroTCN de 3 capas, el consumo de memoria es previsiblemente bajo (del orden de megabytes), pero no se especifica.
- GPU recomendadas: no disponible. El GatedResMLP se entrena en GPU, pero no se indica el modelo concreto utilizado.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido de los modelos, aunque no hay confirmacion explicita en la informacion disponible.
- Opciones de despliegue: motor de inferencia en Go incluido por el autor con paridad numerica < 1e-7 frente a Python; los pesos JSON pueden cargarse en Python para inferencia con Ridge, LightGBM o frameworks de deep learning.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables directamente en la informacion proporcionada. Como referencia cualitativa, existirian librerias como Qlib (Microsoft) o frameworks de factores como Alphalens, pero no se han aportado datos comparativos de parametros, contexto, rendimiento ni licencia para construir una tabla rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantLab-MultiMarket-Models | No disponible | No aplica | Ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento modesto en acciones A y ETFs chinos: Sharpe de 0,07 y 0,33 respectivamente, con RankIC bajo (+0,0229 y +0,0434), lo que sugiere capacidad predictiva debil en esos mercados.
- Riesgo de sobreajuste y de generalizacion limitada: los resultados provienen de un unico backtest walk-forward 2021-2026; no se aportan validaciones en periodos o mercados adicionales.
- Dependencia de la calidad de los datos de mercado: los modelos tabulares son sensibles a errores en precios, volumen, funding rates y slippage; no se documenta el proveedor de datos.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento, atencion al cliente ni tareas de NLP, pese a las etiquetas zh/en.
- Restricciones de licencia: MIT permite uso comercial con atribucion, pero el autor incluye un descargo explicito de que el proyecto es solo para investigacion y simulacion fuera de muestra y no constituye asesoria de inversion.
- No se especifican sesgos conocidos ni tasas de alucinacion (no aplica a modelos predictivos tabulares), pero si existe riesgo de sesgo de seleccion derivado de los universos de activos elegidos (CSI 300, grandes capitalizaciones de EE. UU. y 40 criptomonedas principales).
- Los backtests con costes y funding rates reales reducen el sesgo optimista, pero no eliminan el riesgo de sobreajuste por seleccion de hiperparametros en el periodo de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxuan520/QuantLab-MultiMarket-Models
- No se han encontrado otros enlaces relevantes (papers, blogs, repositorios o demos) en la informacion proporcionada.
