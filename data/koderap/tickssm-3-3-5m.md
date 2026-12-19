# koderAP/TickSSM-3-3.5M

## Resumen

TickSSM 3 es un modelo fundacional de 3,54 millones de parámetros para el flujo de órdenes (order flow) en mercados financieros, desarrollado por el usuario koderAP. A diferencia de los transformers generativos, es un modelo de series temporales construido sobre un State-Space Model (SSM) selectivo condicionado por el intervalo temporal $\Delta t$, con discretización Zero-Order Hold (ZOH) de ganancia unitaria en corriente continua. Su objetivo es predecir, tick a tick, variables de microestructura de mercado como volatilidad realizada, número de operaciones, retorno, desequilibrio de flujo de órdenes y probabilidad de salto.

La relevancia del modelo radica en su eficiencia y en su enfoque de streaming: procesa un evento cada vez en tiempo $O(1)$ por tick con un estado recurrente constante de 192,4 KB por símbolo, sin caché KV ni ventana de contexto fija. Incluye una cabeza de decisión anidada multiphorizonte (`DecisionHead`) que emite predicciones monótonas a 5, 15, 30, 60, 300 y 900 segundos, y un adaptador causal en línea (`RunAdapter`) que calibra las predicciones sin modificar los pesos congelados. La model card reporta resultados destacados en transferencia zero-shot a mercados no vistos (SUIUSDT, BTC/ETH, Polymarket).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-Space Model selectivo condicionado por $\Delta t$ (Mamba-like), con discretizacion ZOH y escaneo paralelo Triton |
| Parametros totales | 3.537.111 (3,54M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin ventana fija; estado recurrente constante de 192,4 KB por simbolo, memoria exponencial hasta ~10.000 s (2,8 h) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico de series temporales; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria `pytorch`; tamano del repo 0,0 GB) |

Capas: 6. $d_{\text{model}} = 216$, $d_{\text{state}} = 16$, $d_{\text{conv}} = 4$, entrada causal de 16 dimensiones, $a_{\min} = 10^{-4}\,\text{s}^{-1}$.

## Arquitectura y entrenamiento

TickSSM 3 es un SSM selectivo (familia Mamba) adaptado a series temporales financieras de alta frecuencia. La innovación principal es la condicionación explícita por $\Delta t$ con discretización Zero-Order Hold de ganancia unitaria en DC, lo que permite manejar intervalos irregulares entre ticks propios de los datos de order flow. El modelo incorpora un kernel Triton fusionado para el escaneo ZOH hacia delante y hacia atrás, que según la model card reduce el tiempo por capa de 403,3 ms a 11,8 ms en una A40 (aceleración de 34,2x) con error inferior a $3,8 \times 10^{-6}$ y 4,89 GB de VRAM pico en $B=24, L=1024$.

La entrada consta de 16 canales de microestructura estrictamente causales, con regularización VICReg ($\lambda_{\text{VIC}} = 1.0$, `val_std = 0.94`). La cabeza `DecisionHead` ancla las predicciones multiphorizonte a las ventanas causales previas `(vol_300s, rate_300s)` para garantizar monotonicidad por construcción. El `RunAdapter` calibra en línea estrictamente después de que cada horizonte transcurre, manteniendo congelados los 3,54M de pesos, y puede acoplarse a señales externas de estrategia en $[-1, 1]$ sin alterar su signo direccional. La model card no detalla el volumen de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Predicción de volatilidad realizada a múltiples horizontes (5 s a 900 s).
- Predicción del número de operaciones (trade count) por horizonte.
- Predicción de retorno y de desequilibrio de flujo de órdenes (OFI).
- Estimación de probabilidad de salto (jump probability).
- Procesamiento en streaming tick a tick con coste $O(1)$ por evento.
- Adaptación causal en línea (`RunAdapter`) sin reentrenamiento.
- Acoplamiento a señales externas de estrategia (market making, ejecución).
- Transferencia zero-shot entre mercados y venues (cripto spot, futuros, Polymarket CLOB).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Market making algorítmico: el modelo predice OFI y volatilidad a 5-60 s, lo que permite ajustar cotizaciones Avellaneda-Stoikov en tiempo real; la model card reporta +172,83% de retorno con Sharpe +41,12 en 60 días.
- Ejecución óptima de órdenes: las predicciones de volatilidad y flujo permiten reducir el coste de ejecución frente a TWAP (la model card cita +37,9% de ahorro).
- Gestión de riesgo intradía: la estimación de VaR al 95% (error de 1,67 pp) y la probabilidad de salto sirven para disparar coberturas o reducir exposición.
- Filtrado de señales de estrategia: el `RunAdapter` puede acoplarse a señales externas en $[-1, 1]$ y, según la model card, convierte un libro OFI perdedor de -6.994,4 bps en +15.631,3 bps.
- Monitorización de liquidez en exchanges: el modelo estima el número de operaciones y el desequilibrio de flujo por símbolo en streaming, útil para detectar regímenes anómalos.
- Trading cuantitativo de alta frecuencia: la inferencia $O(1)$ por tick con estado de 192 KB permite desplegar el modelo por símbolo en GPUs modestas sin caché KV.
- Investigación en microestructura: sirve como modelo base para estudiar transferencia entre venues (la model card cita mejora zero-shot en cinco venues, incluido Polymarket CLOB con +0,418 de RankIC).

## Benchmarks y rendimiento

Datos reportados en la model card (últimos 60 días consecutivos hasta el 12 de diciembre de 2026, SUIUSDT no visto, 15M eventos, sin reentrenamiento diario):

| Metrica | TickSSM 3 | Referencia |
|---|---|---|
| Vol-60s RankIC | +0,809 | LightGBM, HAR, EWMA, EventTransformer (inferiores) |
| QLIKE loss | 1,182 | LightGBM 6,379 (5,40x peor) |
| Error VaR 95% | 1,67 pp | no disponible |
| Ahorro de ejecución vs. TWAP | +37,9% | no disponible |
| Retorno market making Avellaneda-Stoikov | +172,83% (Sharpe +41,12) | no disponible |
| PnL direccional 60s zero-shot (L/S) | +43.606,6 bps | no disponible |

Transferencia con gap de 5 días (BTC/ETH retenidos): OFI 4/4 zero-shot (+0,222, +0,180, +0,185, +0,113 frente a LightGBM -0,006 a 5 min); 15s/60s retorno (+0,070, +0,059); trade counts 5min/15min (+0,881, +0,850); Jump AUROC 15min 0,738. En el protocolo de sonda del 8 al 10 de enero, supera a TickSSM v2.0.0 en 19/20 objetivos y gana 13/20 de forma directa.

Acoplamiento a estrategia en 5 sesiones BTC/ETH retenidas: 4/4 benchmarks de PnL bruto en primer lugar; PnL bruto OFI 60s 3,19x sobre Raw (+352,7 a +1.126,2 bps); Momentum 60s +1.609,7 bps; reducción de pérdidas en régimen adverso a 300s del 70,6% al 87,3%.

Transferencia entre mercados: primer puesto zero-shot en Polymarket CLOB (+0,418 frente a LightGBM +0,350) y en cripto spot (+0,480); Jump-30s AUROC 0,768 y OFI-5s +0,254.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el estado recurrente ocupa 192,4 KB por símbolo. El entrenamiento con kernel Triton reporta 4,89 GB de VRAM pico en $B=24, L=1024$ sobre A40.
- GPU recomendadas: la model card cita A40 para el benchmark del kernel Triton; por el tamano (3,54M de parámetros) cabe en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, con margen amplio (RTX 3060, RTX 4090, etc.), dado el reducido numero de parámetros y el estado constante.
- Opciones de despliegue: PyTorch (libreria declarada) y kernel Triton propio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un SSM de series temporales).
- Latencia y throughput: escaneo ZOH por capa de 11,8 ms en A40 (frente a 403,3 ms sin kernel); inferencia $O(1)$ por tick con estado constante de 192,4 KB; no se reporta throughput agregado en ticks por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / estado | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 3 | 3,54M | Estado constante 192,4 KB; memoria hasta ~10.000 s | SSM selectivo con ZOH y $\Delta t$ | MIT | Hugging Face (koderAP/TickSSM-3-3.5M) |
| TickSSM v2.0.0 | no disponible | no disponible | SSM de order flow (version previa) | MIT (segun repo) | GitHub koderAP/tickssm |
| LightGBM (referencia) | no disponible | ventana fija | Gradient boosting sobre features | MIT | libreria publica |
| HAR (referencia) | no disponible | ventana fija | Regresion de volatilidad realizada | no disponible | literatura |

La model card compara TickSSM 3 frente a TickSSM v2.0.0, LightGBM, HAR, EWMA, EventTransformer y Linear-20 en los benchmarks citados; TickSSM 3 supera a todos en los conjuntos evaluados. No se dispone de comparativa con otros SSM financieros de terceros.

## Limitaciones y advertencias

- Modelo especializado en series temporales financieras: no procesa texto ni lenguaje natural; no debe evaluarse con benchmarks de LLM.
- Riesgo de sobreajuste a los mercados y periodos evaluados: los resultados de la model card provienen de conjuntos concretos (SUIUSDT, BTC/ETH, Polymarket) y no garantizan generalizacion a otros activos o regimenes.
- Los resultados de PnL y Sharpe reportados (+172,83%, Sharpe +41,12) son cifras de backtest o simulacion; no constituyen garantia de rendimiento futuro.
- Dependencia de datos de order flow de alta calidad y de reloj sincronizado: la discretizacion ZOH asume $\Delta t$ correctos; errores de marca temporal degradan las predicciones.
- La adaptacion `RunAdapter` requiere que cada horizonte transcurra antes de calibrar, por lo que no hay correccion retroactiva.
- Licencia MIT: permite uso comercial sin restricciones, pero sin garantia alguna del autor.
- No se documentan sesgos ni evaluaciones de robustez ante datos adversarios o manipulacion de mercado.
- La model card no detalla el dataset de entrenamiento ni el numero de tokens/eventos, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-3-3.5M
- Paper arXiv: https://arxiv.org/pdf/2612.26164
- alphaXiv: https://www.alphaxiv.org/abs/2612.tickssm-nested-order-flow-forecasting
- Technical report (PDF en HF): https://huggingface.co/koderAP/TickSSM-3-3.5M/blob/main/tickssm_3_report.pdf
- Descarga directa del PDF: https://huggingface.co/koderAP/TickSSM-3-3.5M/resolve/main/tickssm_3_report.pdf
- GitHub release v3.0.0: https://github.com/koderAP/tickssm/releases/tag/v3.0.0
- Licencia en GitHub: https://github.com/koderAP/tickssm/blob/v3/LICENSE
