# andreiramani/kronos-ft

## Resumen

Kronos-FT es una familia de modelos fundacionales de series temporales financieras, ajustados por exchange, construidos sobre Kronos (Shi et al., *A Foundation Model for the Language of Financial Markets*, Universidad de Tsinghua, AAAI 2026). Lo desarrolla andreiramani y adapta la arquitectura decoder-only autorregresiva de 102,3 millones de parametros del modelo base a microestructuras concretas de cuatro mercados bursatiles: IDX (Indonesia), NASDAQ (Estados Unidos), TSE (Japon) y NSE (India).

El problema que aborda es la brecha entre los modelos genericos de series temporales y las dinamicas especificas de cada mercado: flujo de ordenes, clustering de volatilidad regional y microestructura particular. Kronos-FT se presenta como una suite de checkpoints "validados en produccion" con tokenizadores precalibrados, serializados en SafeTensors.

Es relevante para equipos de analitica cuantitativa que necesitan pronostico multi-horizonte sobre velas OHLCV (Open, High, Low, Close, Volume, Amount) con integridad temporal estricta (sin lookahead), y para investigadores que quieran comparar el comportamiento de un mismo modelo fundacional entre regimenes de mercado distintos. La ventana de contexto es de 256 velas para los cuatro exchanges.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only autorregresivo (base Kronos) |
| Parametros totales | 102,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 velas |
| Tipos de cuantizacion | no disponible (pesos en SafeTensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kronos-FT hereda la arquitectura del modelo base Kronos: un transformer decoder-only autorregresivo de 102,3 M de parametros que opera sobre tokens discretos. La pieza clave es un tokenizador continuo-a-discreto que proyecta vectores multidimensionales de velas (Open, High, Low, Close, Volume y Amount) en tokens discretos preservando distribuciones de volatilidad no lineales. El ajuste fino se realiza por exchange, con tokenizadores precalibrados por mercado y particionado cronologico estricto del dataset con buffers de separacion temporal para eliminar fugas de informacion futura.

El modelo es agnostico al timeframe: soporta simultaneamente ocho granularidades (1T, 3T, 5T, 15T, 30T, 1H, D y W). La generacion es autorregresiva multi-paso con control de temperatura, top-k y top-p para modelar la incertidumbre del mercado. Los detalles sobre volumen de tokens de entrenamiento, composicion exacta del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Pronostico de trayectorias de precio multi-paso sobre velas OHLCV con muestreo controlable (temperatura, top-k, top-p).
- Modelado multi-resolucion: ocho timeframes (1, 3, 5, 15 y 30 minutos, 1 hora, diario y semanal) en un unico modelo.
- Tokenizacion cuantizada de vectores de vela de seis dimensiones con preservacion de colas de volatilidad.
- Cobertura especifica por exchange: IDX, NASDAQ, TSE y NSE, cada uno con checkpoint propio.
- Integridad temporal sin lookahead gracias al particionado cronologico con buffers.
- Carga rapida con memory-mapping al estar en SafeTensors.
- No se documentan capacidades de tool calling, agentes, vision, audio ni etiquetas think; es un modelo puramente numerico de series temporales.

## Casos de uso

- Senales de swing trading diario en NASDAQ-100: el checkpoint NASDAQ obtiene un 60,0 % de acierto direccional diario en la evaluacion del autor, por lo que puede alimentar un motor de senales de compra/venta con horizonte de varios dias.
- Timing intradiario en NASDAQ: con un 70,0 % de acierto direccional a 1 hora y un MAPE medio de 1,73 % en barras horarias, es adecuado para ajustar entradas y salidas dentro de la sesion.
- Gestion de cartera en Nifty 50: el checkpoint NSE reduce el MAE de retorno semanal un 46,60 % frente al modelo base, lo que lo hace util para rebalanceos semanales sobre acciones del indice.
- Pronostico de acciones del Nikkei 225: el checkpoint TSE esta evaluado sobre 180 escenarios multi-ventana en 10 tickers institucionales (autos, megabancos, semiconductores, sogo shosha, electronica), orientado a analisis de swing en renta variable japonesa.
- Analisis de liquidez y volatilidad en IDX: el checkpoint indonesio, con horizonte primario de 5 velas (swing) y 16 velas (intradiario), sirve para estudiar clustering de volatilidad en un mercado emergente con microestructura propia.
- Validacion cruzada de estrategias cuantitativas: la ventana de 256 velas y el particionado sin lookahead permiten backtesting walk-forward sobre ventanas rodantes, como en la evaluacion NSE con 750 ventanas independientes.
- Investigacion comparada de regimenes de mercado: al compartir arquitectura y tokenizador base, permite comparar como se comporta el mismo modelo fundacional en cuatro regimenes distintos (emergente, EE. UU., Japon, India).

## Benchmarks y rendimiento

NASDAQ (10 tickers institucionales del NASDAQ-100, 40 escenarios de test):

| Metrica | Kronos-Base | Kronos-FT (NASDAQ) |
|---|---|---|
| Acierto direccional diario | 30,0 % | 60,0 % |
| Acierto direccional 1 hora | 80,0 % | 70,0 % |
| Information Coefficient diario | -0,002 | +0,083 |
| MAPE medio diario | 6,54 % | 4,91 % |
| MAPE medio 1 hora | 1,79 % | 1,73 % |
| MAE de retorno global | 2,92 % | 2,50 % |

NSE (10 acciones del Nifty 50, 5 timeframes, 750 ventanas rodantes):

| Metrica | Kronos-Base | Kronos-FT (NSE) |
|---|---|---|
| Acierto direccional diario | 53,33 % | 54,67 % |
| Acierto direccional 30 min | 44,00 % | 50,00 % |
| MAE de retorno diario | 3,337 % | 3,038 % |
| MAE de retorno semanal | 10,953 % | 5,848 % |
| MAE de retorno 30 min | 43,177 % | 38,457 % |
| MAE de retorno 1 hora | 35,344 % | 30,485 % |
| MAPE QQQ diario (generalizacion cruzada) | 2,64 % | 1,91 % |
| Tasa de victorias por regimen | — | 4 victorias, 1 empate, 0 derrotas |

TSE: la model card menciona 180 escenarios multi-ventana sobre 10 tickers del Nikkei 225, pero los resultados numericos no estan disponibles en la informacion proporcionada. IDX: no se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,7 GB en SafeTensors, lo que sugiere pesos en precision completa o media para 102,3 M de parametros; en fp32 serian unos 0,4 GB y en bf16 unos 0,2 GB, mas overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100 y H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, practicamente cualquier RTX (3060 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: carga nativa con safetensors y PyTorch 2.0+; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos de lenguaje, no a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kronos-FT (este) | 102,3 M | 256 velas | Series temporales financieras por exchange | MIT | Hugging Face |
| Kronos-Base | 102,3 M | no disponible | Series temporales financieras generico | no disponible | Referenciado en el paper AAAI 2026 |
| Otros modelos de series temporales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparativa con alternativas como TimesFM, Chronos o Moirai.

## Limitaciones y advertencias

- Los benchmarks son autocontrolados por el autor y se comparan unicamente contra el modelo base, no contra modelos independientes; deben tomarse con cautela.
- En NASDAQ, el acierto direccional a 1 hora baja del 80,0 % (base) al 70,0 % (FT), por lo que el ajuste fino no mejora todas las metricas.
- El acierto direccional diario del 60,0 % en NASDAQ implica que un 40 % de las predicciones de direccion fallan; no es una senal fiable por si sola.
- El modelo esta especializado por exchange: usar el checkpoint NASDAQ sobre datos de IDX o TSE no esta validado y probablemente degrade el rendimiento.
- Ventana de contexto limitada a 256 velas, lo que restringe la captura de dependencias de largo plazo.
- Riesgo de sobreajuste a los periodos historicos de entrenamiento y de degradacion en regimenes de mercado no vistos (crisis, cambios regulatorios).
- No hay informacion sobre sesgos de mercado, cobertura de activos, tratamiento de splits/dividendos ni calidad de datos de entrada.
- Advertencia de uso: no es asesoramiento financiero; cualquier uso en produccion requiere validacion independiente y controles de riesgo.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andreiramani/kronos-ft
- Repositorio GitHub: https://github.com/andreiramani/kronos-ft
- Paper base Kronos (AAAI 2026): https://arxiv.org/abs/2508.02739
- DOI: https://doi.org/10.57967/hf/11625
- SafeTensors: https://github.com/huggingface/safetensors
