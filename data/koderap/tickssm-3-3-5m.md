# koderAP/TickSSM-3-3.5M

## Resumen

TickSSM 3 es un modelo fundacional de flujo de ordenes (order-flow) en tiempo continuo de 3,54 millones de parametros, desarrollado por koderAP y publicado bajo licencia MIT. Se basa en un State-Space Model (SSM) selectivo condicionado por el intervalo temporal Δt, con discretizacion Zero-Order Hold (ZOH) de ganancia unitaria en continua, un kernel de scan paralelo fusionado en Triton y una cabeza de decision anidada multi-horizonte (`DecisionHead`) que emite pronosticos a 5, 15, 30, 60, 300 y 900 segundos.

El modelo aborda la prediccion de microestructura de mercado (volatilidad realizada, numero de operaciones, retorno, desequilibrio de flujo de ordenes y probabilidad de salto) a partir de eventos de tick individuales, procesando un evento cada vez en tiempo O(1) con un estado recurrente constante de 192,4 KB por simbolo, sin KV-cache ni limite fijo de ventana de contexto. Su relevancia actual radica en que combina un tamano muy reducido (3,54M de parametros) con resultados zero-shot competitivos frente a LightGBM, HAR y EventTransformer en datos no vistos, lo que facilita su despliegue en entornos de baja latencia y recursos limitados.

La arquitectura consta de 6 capas con d_model = 216, d_state = 16, d_conv = 4 y una entrada causal de 16 dimensiones, con un suelo de decaimiento ultra-lento (a_min = 1e-4 s^-1) que retiene memoria exponencial hasta aproximadamente 10.000 segundos (unas 2,8 horas) de tiempo fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-Space Model (SSM) selectivo condicionado por Δt, con discretizacion ZOH exacta y scan paralelo en Triton |
| Parametros totales | 3.537.111 (3,54M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Sin limite fijo de ventana; estado recurrente constante de 192,4 KB por simbolo, memoria exponencial hasta ~10.000 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch; tamano del repo 0,0 GB) |

## Arquitectura y entrenamiento

TickSSM 3 es un SSM selectivo de 6 capas (d_model = 216, d_state = 16, d_conv = 4) que procesa una entrada causal de 16 dimensiones de microestructura. La innovacion principal es la discretizacion Zero-Order Hold con ganancia unitaria en continua, que permite un scan paralelo fusionado en Triton con una aceleracion de 34,2x (de 403,3 ms a 11,8 ms por capa en una A40, con error inferior a 3,8e-6 y 4,89 GB de VRAM pico en B=24, L=1024). El modelo incorpora ademas una cabeza `DecisionHead` anidada y anclada que emite seis pronosticos monotonos a H = (5, 15, 30, 60, 300, 900) segundos, anclados de extremo a extremo a las ventanas causales (vol_300s, rate_300s) para garantizar monotonicidad por construccion.

El entrenamiento utiliza regularizacion VICReg (lambda_VIC = 1,0, val_std = 0,94) y un adaptador causal `RunAdapter` que calibra los pronosticos online estrictamente despues de que cada horizonte transcurre, manteniendo congelados los 3,54M de pesos. El adaptador puede acoplarse a cualquier senal de estrategia externa en [-1, 1] sin alterar su signo direccional. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion proporcionada.

## Capacidades

- Pronostico multi-horizonte de volatilidad realizada, numero de operaciones, retorno, desequilibrio de flujo de ordenes (OFI) y probabilidad de salto a 5, 15, 30, 60, 300 y 900 segundos.
- Procesamiento de eventos de tick individuales en tiempo O(1) por tick con estado recurrente constante de 192,4 KB por simbolo.
- Transferencia zero-shot entre mercados y venues (evaluado en SUIUSDT no visto, BTC/ETH en hold-out, cinco venues y futuros en 24 shards con 40,97M de eventos).
- Adaptacion online causal mediante `RunAdapter` sin reentrenamiento de pesos.
- Acoplamiento a senales de estrategia externas en [-1, 1] preservando el signo direccional.
- Capacidades multilingues: no aplica (modelo de series temporales).
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Prediccion de volatilidad realizada en tiempo real: el modelo emite pronosticos de volatilidad a seis horizontes (5 s a 15 min) con RankIC de +0,809 en datos no vistos, adecuado para motores de riesgo y calculo de margenes dinamicos.
- Market making algoritmico: acoplado a una estrategia Avellaneda-Stoikov, el modelo logro un retorno market-neutral de +172,83% con Sharpe de +41,12 en 60 dias consecutivos, gracias a sus pronosticos de OFI y volatilidad a corto plazo.
- Ejecucion optima de ordenes: el modelo logra un ahorro de ejecucion del +37,9% frente a TWAP al pronosticar el desequilibrio de flujo de ordenes y ajustar el ritmo de ejecucion.
- Gestion de riesgo y VaR: con un error de VaR al 95% de 1,67 puntos porcentuales, el modelo sirve para calcular exposiciones y limites de perdida en carteras de criptoactivos.
- Deteccion de regimenes adversos: el acoplamiento de estrategia reduce las perdidas en regimenes adversos a 300 s entre un 70,6% y un 87,3%, util para sistemas de circuit breaker y control de drawdown.
- Prediccion de saltos de precio: con AUROC de 0,768 en Jump-30s, el modelo puede alimentar sistemas de alerta temprana ante eventos de liquidez o discontinuidades de mercado.
- Investigacion cuantitativa y backtesting: su estado recurrente constante y su coste O(1) por tick permiten simular estrategias sobre millones de eventos (40,97M en futuros) sin cuello de botella de memoria.
- Despliegue en entornos de baja latencia: con latencia p50 de 1,33 ms en CPU (PyTorch eager, B=1), es viable en infraestructura sin GPU para simbolos individuales.

## Benchmarks y rendimiento

| Metrica | TickSSM 3 | Comparativa |
|---|---|---|
| Vol-60s RankIC (SUIUSDT no visto, 60 dias) | +0,809 | EventTransformer y EWMA: 60/60 dias; TickSSM v2.0.0: 46/60 dias; HAR: 40/60 dias; LightGBM: 38/60 dias |
| QLIKE loss | 1,182 | LightGBM: 6,379 (5,40x mayor) |
| Error VaR 95% | 1,67 pp | no disponible |
| Ahorro de ejecucion vs. TWAP | +37,9% | no disponible |
| Retorno market-making Avellaneda-Stoikov | +172,83% (Sharpe +41,12, 60/60 dias rentables) | no disponible |
| PnL direccional 60s market-neutral (gross) | +43.606,6 bps (60/60 dias rentables) | Libro OFI sin gating: -6.994,4 bps |
| Transferencia OFI 5-day-gap (BTC/ETH hold-out) | +0,222, +0,180, +0,185, +0,113 | LightGBM: -0,006 a 5 min |
| Transferencia retornos 15s/60s | +0,070, +0,059 | no disponible |
| Transferencia trade counts 5min/15min | +0,881, +0,850 | no disponible |
| Jump AUROC 15min | 0,738 | no disponible |
| Jump-30s AUROC | 0,768 | no disponible |
| OFI-5s | +0,254 | no disponible |
| Transferencia Polymarket CLOB | +0,418 | LightGBM: +0,350 |
| Transferencia Spot Crypto | +0,480 | no disponible |
| PnL bruto 60s OFI (5 sesiones BTC/ETH) | +1.126,2 bps (3,19x sobre Raw) | LightGBM: +300 bps por debajo |
| PnL bruto 60s Momentum | +1.609,7 bps | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 4,89 GB de VRAM pico en entrenamiento con B=24, L=1024 en A40; para inferencia en streaming con B=1 el estado recurrente es de 192,4 KB por simbolo, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el benchmark de entrenamiento se realizo en NVIDIA A40; para inferencia en produccion es suficiente una RTX 4090 o inferior.
- Cabe en GPU consumer: si, con amplio margen (3,54M de parametros y estado de 192,4 KB).
- Opciones de despliegue: PyTorch (libreria declarada); el kernel Triton requiere GPU NVIDIA para el scan paralelo, aunque existe modo CPU (PyTorch eager, p50 de 1,33 ms, p99 de 1,75 ms, B=1).
- Latencia y throughput: p50 de 1,33 ms y p99 de 1,75 ms en CPU (PyTorch eager, B=1, `step()` completo + `DecisionHead` con 6 horizontes); el throughput en GPU no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Rendimiento destacado | Licencia |
|---|---|---|---|---|
| TickSSM 3 | 3,54M | Estado constante 192,4 KB; memoria hasta ~10.000 s | Vol-60s RankIC +0,809; QLIKE 1,182 | MIT |
| TickSSM v2.0.0 | no disponible | no disponible | Vol-60s RankIC inferior (46/60 dias vs. 60/60) | no disponible |
| LightGBM | no disponible (arbol) | no disponible | QLIKE 6,379; OFI 5min -0,006 | no disponible |
| HAR | no disponible | no disponible | 40/60 dias en Vol-60s | no disponible |
| EventTransformer | no disponible | no disponible | 60/60 dias en Vol-60s (empatado con EWMA) | no disponible |

## Limitaciones y advertencias

- Entrenado y evaluado principalmente en mercados de criptoactivos (SUIUSDT, BTC/ETH, Polymarket); la generalizacion a otros activos no esta documentada.
- Las metricas de rendimiento provienen del informe tecnico del autor y no se han verificado de forma independiente.
- El modelo es un componente de pronostico, no un sistema de trading completo; los resultados de PnL dependen del acoplamiento con estrategias externas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero los pronosticos pueden degradarse en regimenes de mercado no representados en el entrenamiento.
- La latencia p50 de 1,33 ms en CPU es para B=1 y un solo simbolo; el escalado a multiples simbolos o lotes mayores no esta cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar el aviso de licencia del repositorio para atribucion.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni procesos de RLHF/DPO (no aplicables a un modelo de series temporales).

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-3-3.5M
- alphaXiv (paper): https://www.alphaxiv.org/abs/2612.tickssm-nested-order-flow-forecasting
- Informe tecnico (PDF en Hugging Face): https://huggingface.co/koderAP/TickSSM-3-3.5M/blob/main/tickssm_3_report.pdf
- Descarga directa del PDF: https://huggingface.co/koderAP/TickSSM-3-3.5M/resolve/main/tickssm_3_report.pdf
- GitHub (release v3.0.0): https://github.com/koderAP/tickssm/releases/tag/v3.0.0
- Licencia en GitHub: https://github.com/koderAP/tickssm/blob/v3/LICENSE
