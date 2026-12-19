# koderAP/TickSSM-v3-3.5M

## Resumen

TickSSM 3 es un modelo fundacional de flujo de órdenes en tiempo continuo de 3,54 millones de parámetros desarrollado por koderAP. Se basa en un modelo de espacio de estados selectivo (SSM) condicionado por Δt, con discretización Zero-Order Hold (ZOH) de ganancia unitaria exacta en DC, un scan paralelo fusionado en Triton y una cabeza de decisión anidada multi-horizonte (`DecisionHead`) que emite predicciones para horizontes de 5 s a 15 min. Está orientado a finanzas cuantitativas: volatilidad realizada, recuento de operaciones, retorno, desequilibrio de flujo de órdenes y probabilidad de salto.

Su relevancia radica en que procesa un evento de operación cada vez con coste O(1) por tick y un estado recurrente constante de 192,4 KB por símbolo, sin caché KV ni límite fijo de ventana de contexto. Esto lo hace apto para streaming de baja latencia en mercados en vivo, donde los transformers con atención cuadrática resultan inviables. El modelo se publica bajo licencia MIT con pesos en PyTorch y viene acompañado de un informe técnico y un artículo en arXiv.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM selectivo (Mamba) condicionado por Δt, con discretización ZOH y scan paralelo en Triton |
| Parametros totales | 3.537.111 (6 capas, d_model = 216, d_state = 16, d_conv = 4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Sin límite fijo de ventana; estado recurrente constante de 192,4 KB (196.992 bytes) por símbolo; memoria exponencial hasta 10.000 s (~2,8 h) por a_min = 1e-4 s^-1; calentamiento de características de 300 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería pytorch); tamaño del repo 0,0 GB |

## Arquitectura y entrenamiento

TickSSM 3 emplea un modelo de espacio de estados selectivo con condicionamiento explícito por Δt (intervalo temporal entre eventos) y discretización Zero-Order Hold con ganancia unitaria exacta en corriente continua. La entrada es un vector causal de 16 dimensiones de microestructura de mercado. El núcleo recurrente consta de 6 capas con d_model = 216, d_state = 16 y d_conv = 4, y un suelo de decaimiento ultra-lento (a_min = 1e-4 s^-1) que permite retener memoria exponencial hasta 10.000 s de tiempo físico. El scan paralelo se implementa como kernel Triton fusionado (forward y backward) con coalescencia de warps, que reduce el tiempo por capa de 403,3 ms a 11,8 ms en una A40 (aceleración de 34,2x, error < 3,8e-6, pico de VRAM de 4,89 GB con B=24, L=1024).

Sobre el núcleo SSM se añade una `DecisionHead` anclada y anidada multi-horizonte que emite seis predicciones monótonas en tiempo de reloj para H = (5, 15, 30, 60, 300, 900) segundos, cubriendo volatilidad realizada, recuento de operaciones, retorno, desequilibrio de flujo de órdenes y probabilidad de salto. Las predicciones se anclan de extremo a extremo a los valores finales de (vol_300s, rate_300s), lo que garantiza monotonicidad por construcción. Además, un `RunAdapter` causal calibra las predicciones en línea estrictamente después de que cada horizonte haya transcurrido, manteniendo congelados los 3,54M de pesos, y se acopla a cualquier señal de estrategia externa en [-1, 1] sin alterar su signo direccional. El entrenamiento incluye regularización VICReg (lambda_VIC = 1,0, val_std = 0,94). No se dispone de detalles sobre el número total de tokens de entrenamiento ni sobre la composición exacta del dataset.

## Capacidades

- Predicción multi-horizonte de volatilidad realizada, recuento de operaciones, retorno, desequilibrio de flujo de órdenes (OFI) y probabilidad de salto en horizontes de 5 s, 15 s, 30 s, 60 s, 300 s y 900 s.
- Procesamiento en streaming de un evento de operación cada vez con coste O(1) por tick y estado recurrente constante.
- Condicionamiento por Δt para manejar intervalos irregulares entre eventos de mercado.
- Adaptación en línea causal (`RunAdapter`) sin reentrenamiento de pesos.
- Acoplamiento a señales de estrategia externas en [-1, 1] preservando el signo direccional.
- Transferencia zero-shot entre mercados y venues (cripto spot, futuros, CLOB de Polymarket).
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Predicción de volatilidad para gestión de riesgo: la `DecisionHead` emite forecasts de volatilidad realizada a 5 s, 15 s, 30 s, 60 s, 300 s y 900 s anclados a (vol_300s, rate_300s), lo que permite alimentar modelos de VaR y límites de exposición con actualización por tick y sin ventana fija.
- Market making algorítmico: el modelo se acopla a estrategias Avellaneda-Stoikov mediante el `RunAdapter`, calibrando en línea las previsiones de OFI y retorno; en los benchmarks reportados alcanza un retorno del +172,83% con Sharpe +41,12 en 60 días consecutivos sobre SUIUSDT.
- Ejecución óptima de órdenes: las predicciones de OFI y volatilidad a múltiples horizontes permiten ajustar el ritmo de ejecución frente a TWAP; el autor reporta un ahorro de ejecución del +37,9%.
- Detección de saltos y regímenes adversos: la probabilidad de salto a 30 s y 15 min (AUROC 0,768 y 0,738 en los benchmarks) sirve para reducir pérdidas en regímenes adversos, con reducciones reportadas del 70,6% al 87,3% en horizontes de 300 s.
- Filtrado de señales de trading: el acoplamiento a señales externas en [-1, 1] sin alterar su signo permite usar el modelo como capa de gating; en los benchmarks convierte un libro OFI perdedor de -6.994,4 bps en +15.631,3 bps.
- Monitorización de liquidez en CLOB: la transferencia zero-shot a Polymarket CLOB (+0,418 de RankIC frente a +0,350 de LightGBM) lo hace adecuado para vigilar desequilibrios de libro en mercados de predicción.
- Investigación en modelos de espacio de estados para series temporales irregulares: el código Triton y la discretización ZOH documentada sirven como referencia reproducible para experimentos con procesos puntuales temporales.

## Benchmarks y rendimiento

| Benchmark | TickSSM 3 | Referencia |
|---|---|---|
| Vol-60s RankIC (SUIUSDT, 60 días zero-shot) | +0,809 | LightGBM 38/60 días; HAR 40/60; TickSSM v2 46/60 |
| QLIKE loss | 1,182 | LightGBM 6,379 (5,40x menor) |
| Error VaR 95% | 1,67 pp | no disponible |
| Ahorro de ejecución vs. TWAP | +37,9% | no disponible |
| Retorno market making Avellaneda-Stoikov | +172,83% (Sharpe +41,12, 60/60 días rentables) | no disponible |
| PnL direccional 60 s L/S zero-shot | +43.606,6 bps (60/60 días rentables) | no disponible |
| OFI 5 min transferencia BTC/ETH | +0,222 / +0,180 / +0,185 / +0,113 | LightGBM -0,006 |
| Retornos 15 s / 60 s transferencia | +0,070 / +0,059 (1.º) | no disponible |
| Recuento de operaciones 5 min / 15 min | +0,881 / +0,850 (1.º) | no disponible |
| Jump AUROC 15 min | 0,738 (1.º) | no disponible |
| Jump-30s AUROC (récord) | 0,768 | no disponible |
| OFI-5s (récord) | +0,254 | no disponible |
| Polymarket CLOB RankIC | +0,418 | LightGBM +0,350 |
| Cripto spot RankIC | +0,480 | no disponible |
| PnL bruto 60 s OFI con acoplamiento | +1.126,2 bps (3,19x sobre Raw) | Raw +352,7 bps |
| PnL bruto 60 s Momentum | +1.609,7 bps | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el estado recurrente ocupa 192,4 KB por símbolo; el pico de VRAM reportado durante el entrenamiento con el kernel Triton es de 4,89 GB con B=24, L=1024 en una A40. Para inferencia en streaming de un solo símbolo el consumo es muy inferior, aunque no se publica una cifra exacta.
- GPU recomendadas: el autor reporta mediciones en NVIDIA A40; por el tamaño del modelo (3,54M de parámetros) cabe holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no se publican cifras específicas para estas.
- Cabe en GPU consumer: sí, por el reducido número de parámetros y el estado constante.
- Opciones de despliegue: PyTorch con el kernel Triton incluido; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo numérico de series temporales).
- Latencia y throughput: el scan Triton reduce el tiempo por capa de 403,3 ms a 11,8 ms en A40 (34,2x de aceleración); el procesamiento es O(1) por tick. No se publican cifras de latencia extremo a extremo por evento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / estado | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 3 | 3,54M | Estado constante 192,4 KB, memoria hasta 10.000 s | Vol-60s RankIC +0,809; QLIKE 1,182 | MIT | Hugging Face, GitHub |
| TickSSM v2.0.0 | no disponible | no disponible | Vol-60s RankIC inferior (46/60 días vs. 60/60) | no disponible | no disponible |
| LightGBM (referencia) | no disponible | ventana fija | QLIKE 6,379; OFI 5 min -0,006 | no disponible | librería estándar |
| HAR (referencia) | no disponible | ventana fija | 40/60 días en Vol-60s | no disponible | modelo econométrico estándar |
| EventTransformer (referencia) | no disponible | atención | superado en 60/60 días en Vol-60s | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en datos de microestructura de mercados financieros; no es un modelo de lenguaje y no debe evaluarse con benchmarks de NLP.
- Los resultados de benchmarks provienen de un único autor y de mercados concretos (SUIUSDT, BTC/ETH, Polymarket); no se dispone de replicación independiente.
- Riesgo de sobreajuste a las condiciones de mercado del periodo evaluado (hasta diciembre de 2026); el rendimiento en regímenes no vistos no está garantizado.
- El estado recurrente retiene memoria hasta ~2,8 h; eventos anteriores a ese horizonte se olvidan exponencialmente.
- El calentamiento de características requiere 300 s de datos antes de producir predicciones fiables.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni número total de tokens.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantía ni soporte.
- No se documentan tipos de cuantización ni formatos alternativos de pesos; el despliegue requiere PyTorch y, para el scan acelerado, Triton.
- Las cifras de PnL y Sharpe reportadas corresponden a simulaciones y backtests; no constituyen evidencia de rentabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/TickSSM-v3-3.5M
- Artículo arXiv: https://arxiv.org/pdf/2612.26164
- alphaXiv: https://www.alphaxiv.org/abs/2612.tickssm-nested-order-flow-forecasting
- Informe técnico (PDF en Hugging Face): https://huggingface.co/koderAP/TickSSM-3-3.5M/blob/main/tickssm_3_report.pdf
- Descarga directa del informe: https://huggingface.co/koderAP/TickSSM-3-3.5M/resolve/main/tickssm_3_report.pdf
- GitHub (release v3.0.0): https://github.com/koderAP/tickssm/releases/tag/v3.0.0
- Licencia en GitHub: https://github.com/koderAP/tickssm/blob/v3/LICENSE
