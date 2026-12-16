# koderAP/TickSSM-v3-3.5M

## Resumen

TickSSM 3 (3.54M) es un modelo fundacional de flujo de ordenes en tiempo continuo para mercados financieros, desarrollado por koderAP. Se trata de un State-Space Model (SSM) selectivo condicionado por Δt, con discretizacion Zero-Order Hold (ZOH) de ganancia unitaria DC exacta, un kernel Triton de scan paralelo fusionado y una cabeza de decision anidada multi-horizonte (`DecisionHead`) que emite predicciones monotonicas a 5, 15, 30, 60, 300 y 900 segundos.

Con 3.537.111 parametros (6 capas, d_model = 216, d_state = 16, d_conv = 4, entrada causal de 16 dimensiones), el modelo procesa un evento de trade cada vez en O(1) por tick con un estado recurrente constante de 192 KB por simbolo, sin KV-cache ni limite fijo de ventana de contexto. Incorpora ademas un `RunAdapter` causal que calibra las predicciones online estrictamente despues de que cada horizonte transcurre, manteniendo congelados los 3.54M pesos.

Es relevante porque aborda la prediccion de microestructura de mercado (volatilidad realizada, numero de trades, retorno, desequilibrio de flujo de ordenes y probabilidad de salto) con transferencia zero-shot entre activos y venues, y se acopla a estrategias externas sin alterar su signo direccional. El modelo se publica bajo licencia MIT y esta orientado a investigacion en finanzas cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-Space Model (SSM) selectivo condicionado por Δt, con discretizacion ZOH |
| Parametros totales | 3.537.111 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Sin limite fijo de ventana; estado recurrente constante de 192,4 KB (196.992 bytes) por simbolo; memoria exponencial hasta ~10.000 s (~2,8 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria `pytorch`); tamano del repo 0,0 GB |

## Arquitectura y entrenamiento

TickSSM 3 es un SSM selectivo (familia Mamba) condicionado por el intervalo temporal Δt entre eventos, con discretizacion Zero-Order Hold de ganancia unitaria DC exacta. Consta de 6 capas con d_model = 216, d_state = 16, d_conv = 4 y una entrada causal de 16 dimensiones de microestructura. El suelo de decaimiento ultra-lento (a_min = 1e-4 s^-1) permite retener memoria exponencial hasta unos 10.000 segundos de tiempo fisico de reloj. La implementacion incluye un kernel Triton forward/backward fusionado con coalescencia de warp que reduce el tiempo por capa de 403,3 ms a 11,8 ms en una A40 (aceleracion de 34,2x, error inferior a 3,8e-6, pico de VRAM de 4,89 GB con B=24, L=1024).

La cabeza `DecisionHead` es anidada y multi-horizonte, anclada de extremo a extremo a los valores trailing (vol_300s, rate_300s) para garantizar monotonicidad del 100% por construccion. Emite seis pronosticos de reloj monotonicos en H = (5, 15, 30, 60, 300, 900) segundos para volatilidad realizada, numero de trades, retorno, desequilibrio de flujo de ordenes y probabilidad de salto. El entrenamiento emplea VICReg (lambda_VIC = 1.0, val_std = 0.94) y un esquema de adaptacion causal `RunAdapter` que calibra online sin modificar los pesos. No se detalla en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Prediccion de volatilidad realizada a multiples horizontes (5 s a 900 s).
- Prediccion del numero de trades (intensidad de llegada de eventos) en los mismos horizontes.
- Prediccion de retorno direccional a corto y medio plazo.
- Prediccion de desequilibrio de flujo de ordenes (OFI).
- Estimacion de probabilidad de salto (jump probability) con metricas AUROC reportadas.
- Procesamiento de flujo de ordenes en tiempo continuo con condicionamiento por Δt.
- Inferencia en streaming en O(1) por tick con estado recurrente constante.
- Adaptacion online causal (`RunAdapter`) sin reentrenamiento de pesos.
- Acoplamiento a senales de estrategia externas en [-1, 1] sin alterar su signo direccional.
- Transferencia zero-shot entre activos (SUIUSDT no visto, BTC/ETH retenidos) y entre venues (5 venues, incluido Polymarket CLOB).
- No dispone de capacidades de generacion de texto, vision, audio ni tool calling: es un modelo numerico de series temporales financieras.

## Casos de uso

- Prediccion de volatilidad para gestion de riesgo: el modelo emite pronosticos de volatilidad realizada a 5, 15, 30, 60, 300 y 900 segundos, utiles para calcular VaR (error de 1,67 pp en el 95% VaR reportado) y ajustar margenes en tiempo real.
- Market making algoritmico: acoplado a una estrategia Avellaneda-Stoikov, el modelo alcanza un retorno market-neutral reportado de +172,83% con Sharpe +41,12 en 60 dias consecutivos, gracias a sus pronosticos de OFI y volatilidad.
- Ejecucion optima de ordenes: el modelo reporta un ahorro de ejecucion del +37,9% frente a TWAP, aprovechando las predicciones de flujo de ordenes para decidir el timing de las ordenes.
- Gating de estrategias de trading: la senal zero-shot del modelo convierte un libro OFI perdedor de -6.994,4 bps en +15.631,3 bps (mejora de +22.625,6 bps), actuando como filtro de regimen adverso.
- Deteccion de regimenes de salto: la probabilidad de salto predicha (AUROC 0,768 en Jump-30s) permite reducir perdidas en regimenes adversos entre un 70,6% y un 87,3% en sesiones BTC/ETH retenidas.
- Monitoreo de liquidez en mercados de prediccion: el modelo logra transferencia zero-shot al 1er puesto en Polymarket CLOB (+0,418 vs LightGBM +0,350), util para estimar intensidad de trades y volatilidad en mercados poco liquidos.
- Investigacion en microestructura: como modelo fundacional de 3,54M parametros con estado recurrente de 192 KB, sirve como base para experimentos de transferencia entre activos y venues sin reentrenamiento.

## Benchmarks y rendimiento

| Benchmark / Metrica | TickSSM 3 | Referencia comparada |
|---|---|---|
| Vol-60s RankIC (SUIUSDT, 60 dias zero-shot) | +0,809 | v2.0.0 46/60 dias; HAR 40/60; LightGBM 38/60 |
| QLIKE loss | 1,182 | LightGBM 6,379 (5,40x inferior) |
| Error 95% VaR | 1,67 pp | no disponible |
| Ahorro de ejecucion vs TWAP | +37,9% | no disponible |
| Retorno Avellaneda-Stoikov (market-neutral) | +172,83% (Sharpe +41,12) | no disponible |
| PnL direccional 60s zero-shot (gross) | +43.606,6 bps | libro OFI sin gating: -6.994,4 bps |
| Transferencia OFI (BTC/ETH, 5-day gap) | +0,222 / +0,180 / +0,185 / +0,113 | LightGBM -0,006 a 5 min |
| Retornos 15s / 60s (transferencia) | +0,070 / +0,059 | 1er puesto reportado |
| Trade counts 5min / 15min | +0,881 / +0,850 | 1er puesto reportado |
| Jump AUROC 15min | 0,738 | 1er puesto reportado |
| PnL bruto 60s OFI (coupling) | +1.126,2 bps (3,19x sobre Raw) | +300 bps sobre LightGBM |
| PnL bruto 60s Momentum | +1.609,7 bps | no disponible |
| Polymarket CLOB (zero-shot) | +0,418 | LightGBM +0,350 |
| Spot Crypto (zero-shot) | +0,480 | 1er puesto reportado |
| Jump-30s AUROC | 0,768 | nuevo maximo reportado |
| OFI-5s | +0,254 | nuevo maximo reportado |

Nota: los datos de benchmarks provienen de la model card del autor y no han sido verificados de forma independiente en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el estado recurrente es de 192,4 KB por simbolo; el pico de VRAM reportado durante el entrenamiento con el kernel Triton es de 4,89 GB con B=24, L=1024. Para inferencia en streaming el consumo es muy inferior.
- GPU recomendadas: el kernel Triton se midio en una A40 (403,3 ms a 11,8 ms por capa). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano de 3,54M parametros y el estado de 192 KB; no se detallan modelos concretos de GPU consumer.
- Opciones de despliegue: PyTorch (libreria oficial); kernel Triton para el scan paralelo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un SSM numerico de este tipo).
- Latencia y throughput: en CPU con PyTorch eager (B=1, simbolo unico), latencia p50 de 1,33 ms y p99 de 1,75 ms para el `step()` completo con `DecisionHead` de 6 horizontes. El throughput y las cifras en GPU no estan completos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / Estado | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 3 (3.5M) | 3,54M | Sin limite fijo; estado 192,4 KB; memoria ~10.000 s | Vol-60s RankIC +0,809; QLIKE 1,182 | MIT | Hugging Face (koderAP/TickSSM-v3-3.5M) |
| TickSSM v2.0.0 | no disponible | no disponible | Vol-60s RankIC inferior (46/60 dias vs 60/60); 19/20 targets superados por v3 | no disponible | no disponible |
| EventTransformer | no disponible | no disponible | Referencia superada en Vol-60s (60/60 dias) | no disponible | no disponible |
| LightGBM | no disponible | no disponible | QLIKE 6,379; OFI 5min -0,006; Polymarket +0,350 | no disponible | no disponible |
| HAR | no disponible | no disponible | 40/60 dias en Vol-60s | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan sesgos especificos; al ser un modelo financiero, su rendimiento depende de las condiciones de mercado del periodo evaluado (60 dias hasta el 12 de diciembre de 2026).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones de volatilidad, retorno y probabilidad de salto son estimaciones probabilisticas que pueden fallar en regimenes no vistos.
- Limitaciones de contexto o idioma: no es un modelo linguistico; no soporta idiomas. La ventana de calentamiento de features causales es de 300 s y la memoria exponencial maxima es de ~10.000 s (~2,8 horas); eventos mas alla de ese horizonte no se retienen.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial con atribucion; no se reportan restricciones adicionales.
- Caveats para produccion: los benchmarks son autoinformados por el autor y no se han verificado de forma independiente; el modelo se evaluo principalmente en cripto (SUIUSDT, BTC/ETH, Polymarket) y su generalizacion a otros activos o clases de activos no esta documentada; requiere integracion con un pipeline de datos de flujo de ordenes en tiempo real y el `RunAdapter` necesita calibracion online; el estado por simbolo de 192,4 KB implica gestion de memoria por instrumento en despliegues multi-simbolo.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-v3-3.5M
- alphaXiv (paper): https://www.alphaxiv.org/abs/2612.tickssm-nested-order-flow-forecasting
- Technical Report PDF (Hugging Face): https://huggingface.co/koderAP/TickSSM-3-3.5M/blob/main/tickssm_3_report.pdf
- Descarga directa del PDF: https://huggingface.co/koderAP/TickSSM-3-3.5M/resolve/main/tickssm_3_report.pdf
- GitHub release v3.0.0: https://github.com/koderAP/tickssm/releases/tag/v3.0.0
- Licencia en GitHub: https://github.com/koderAP/tickssm/blob/v3/LICENSE
