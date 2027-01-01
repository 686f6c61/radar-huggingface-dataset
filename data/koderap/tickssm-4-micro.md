# koderAP/tickssm-4-micro

## Resumen

TickSSM 4 Micro es un modelo de espacio de estados (SSM) de 389.021 parámetros (389,0 K) desarrollado por Anubhav Pandey (IIT Delhi) y publicado por el usuario koderAP en Hugging Face. Pertenece a la familia TickSSM 4, orientada a la previsión de microestructura de libros de órdenes límite (limit order book, LOB) a partir de flujos de ticks financieros, con horizontes de 5, 15 y 60 segundos.

El modelo resuelve el problema de predecir volatilidad y rentabilidad neta de spread en datos de alta frecuencia manteniendo un estado de streaming de tamaño constante (O(1)) de 17,0 KB en FP32. Esta propiedad lo hace adecuado para despliegue en producción con requisitos de memoria predecibles, independientemente de la longitud de la secuencia procesada.

Es relevante ahora porque la familia TickSSM 4 introduce modelos SSM oscilatorios de accionamiento acotado ("bounded-drive oscillatory SSM") específicamente diseñados para LOB completo, publicados junto al paper arXiv:2612.47039 y con implementación en Triton que alcanza 385,5 k ticks/s en una NVIDIA A40. Micro ocupa el rol de modelo de horizonte corto con el mejor RankIC de volatilidad Far-OOT de la familia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | State-space model (SSM) oscilatorio de accionamiento acotado, `d_lob=32, d_model=96, L=2, N_r=4, N_c=2, a_min=1e-3` |
| Parámetros totales | 389.021 (389,0 K) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP32 (EMA) e INT8 QAT por canal con STE |
| Idiomas soportados | No disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model_int8_qat.safetensors`) |

## Arquitectura y entrenamiento

TickSSM 4 Micro implementa un modelo de espacio de estados oscilatorio con accionamiento acotado, configurado con `d_lob=32` (dimensión de entrada del LOB), `d_model=96`, `L=2` capas, `N_r=4` componentes resonantes, `N_c=2` componentes de acoplamiento y `a_min=1e-3`. El estado de streaming en FP32 ocupa 17,0 KB y su coste es O(1) respecto a la longitud de la secuencia, lo que permite procesar flujos de ticks continuos sin crecimiento de memoria.

Los pesos publicados en `model.safetensors` corresponden a una media móvil exponencial (EMA) con `decay=0.995`. El repositorio incluye además una variante INT8 QAT ajustada con straight-through estimator (STE) por canal, manteniendo la acumulación de estado en FP32 con retención de orden cero (ZOH). El autor no detalla en la model card el volumen ni la composición exacta del conjunto de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este dominio). La model card reporta evaluación sobre datos Near-OOT de junio de 2025 (3,53 M de eventos) y Far-OOT de agosto y octubre de 2025 (8,37 M de eventos).

## Capacidades

- Previsión de series temporales financieras de alta frecuencia sobre libros de órdenes límite completos.
- Predicción de volatilidad a horizontes de 5, 15 y 60 segundos (RankIC Far-OOT de +0,7439 / +0,8352 / +0,8950).
- Estimación de QLIKE a 60 segundos (0,421 en FP32 y 0,410 en INT8 QAT sobre Near-OOT).
- Cálculo de PnL neto de spread a 60 segundos (+862,7 bps FP32 y +844,5 bps INT8 en Near-OOT; +5.620 / +2.444 bps a 5 y 15 segundos en Far-OOT).
- Streaming con estado constante O(1) de 17,0 KB en FP32.
- Inferencia acelerada mediante kernels Triton fusionados (32×512) a 385,5 k ticks/s en NVIDIA A40.
- Variante cuantizada INT8 QAT con pérdida mínima de rendimiento respecto a FP32.
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Predicción de volatilidad en tiempo real para mesas de trading algorítmico: el modelo consume eventos del LOB y produce estimaciones de volatilidad a 5, 15 y 60 segundos con estado O(1), lo que permite mantener una sesión de streaming continua sin acumulación de memoria.
- Generación de señales de ejecución de órdenes: los PnL netos de spread reportados (+5.620 bps a 5 s en Far-OOT) permiten usar el modelo como componente de una estrategia de market making o ejecución pasiva.
- Filtro de riesgo pre-trade: usar el RankIC de volatilidad (+0,8950 a 60 s en Far-OOT) para ajustar límites de exposición o ampliar spreads dinámicamente en función de la volatilidad prevista.
- Backtesting de estrategias de microestructura: el modelo sirve como predictor de referencia en simulaciones sobre datos históricos de LOB, con métricas QLIKE y PnL netas comparables entre versiones FP32 e INT8.
- Despliegue en infraestructura de baja latencia: la variante INT8 QAT reduce el ancho de banda de memoria manteniendo métricas casi idénticas (+0,8948 frente a +0,8950 de RankIC a 60 s en Far-OOT), adecuada para FPGA o GPUs de gama media.
- Monitorización de calidad de mercado: detección de regímenes de volatilidad anómala a partir de las predicciones a corto plazo, con umbrales calibrados sobre las métricas Near-OOT y Far-OOT publicadas.
- Investigación académica en SSM para datos financieros: el modelo sirve como referencia reproducible (paper arXiv:2612.47039 y código en github.com/koderAP/tickssm-4) para comparar arquitecturas SSM en tareas de microestructura.

## Benchmarks y rendimiento

| Benchmark | Métrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT Jun 2025 (3,53 M) | 60 s Vol RankIC | +0,8060 | +0,7992 |
| Near-OOT Jun 2025 (3,53 M) | 60 s QLIKE (↓) | 0,421 | 0,410 |
| Near-OOT Jun 2025 (3,53 M) | 60 s Net-of-Spread PnL | +862,7 bps | +844,5 bps |
| Far-OOT Ago+Oct 2025 (8,37 M) | 5 s / 15 s / 60 s Vol RankIC | +0,7439 / +0,8352 / +0,8950 | +0,7402 / +0,8323 / +0,8948 |
| Far-OOT Ago+Oct 2025 (8,37 M) | 5 s / 15 s Net-of-Spread PnL | +5.620 / +2.444 bps | +5.543 / +2.374 bps |
| Cómputo (NVIDIA A40) | Throughput Triton 32×512 | 385,5 k ticks/s (2,59 µs/tick) | No disponible |

## Requisitos de hardware

- El modelo tiene 389.021 parámetros (aproximadamente 1,55 MB en FP32 y 0,39 MB en INT8), por lo que la huella de VRAM es mínima.
- Estado de streaming FP32: 17,0 KB por sesión, independiente de la longitud de la secuencia.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU; la restricción real es la latencia, no la memoria.
- Throughput medido en NVIDIA A40 con kernels Triton fusionados (32×512): 385,5 k ticks/s, equivalente a 2,59 µs por tick. No se han publicado cifras para otras GPU.
- Opciones de despliegue: PyTorch con safetensors (flujo documentado en la model card), integración con kernels Triton del repositorio `github.com/koderAP/tickssm-4`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo numérico de series temporales.

## Comparativa con modelos similares

| Modelo | Parámetros | Estado FP32 | Jun 2025 60 s Net | Far-OOT 60 s Net / QLIKE | Licencia |
|---|---|---|---|---|---|
| TickSSM 4 Nano | 178,6 K | 11,4 KB | +961,8 / +992,1 (I8) | -10,9 / -63,0 (0,225 QL) | Apache-2.0 |
| TickSSM 4 Micro | 389,0 K | 17,0 KB | +862,7 / +844,5 (I8) | -91,2 / -408,0 (+0,895 VolIC) | Apache-2.0 |
| TickSSM 4 Base | 1,43 M | 72,0 KB | +1.015,0 / +810,3 (I8) | +129,0 / +344,4 (0,210 QL) | Apache-2.0 |

Micro se sitúa entre Nano y Base en tamaño y estado. Nano obtiene mejor PnL en junio de 2025 pero degrada en Far-OOT; Base obtiene el mejor QLIKE Far-OOT (0,210) y PnL Far-OOT a 60 s (+344,4 bps). Micro destaca en RankIC de volatilidad Far-OOT a los tres horizontes (+0,7439 / +0,8352 / +0,8950) y en PnL Far-OOT a 5 y 15 segundos. No se han identificado en la información disponible modelos externos comparables (por ejemplo, arquitecturas LOB de otros autores) con métricas directamente contrastables.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en microestructura de libros de órdenes; no es un modelo generalista y no admite entrada de texto ni otro tipo de datos.
- La model card no documenta sesgos específicos ni análisis de robustez frente a cambios de régimen de mercado fuera de los períodos OOT evaluados (junio, agosto y octubre de 2025).
- Riesgo de sobreajuste a las condiciones de mercado de los datos de entrenamiento: las métricas Near-OOT y Far-OOT muestran degradación en algunos indicadores entre períodos (por ejemplo, el PnL Far-OOT a 60 s de Micro es negativo, -91,2 bps en FP32).
- No se detalla el conjunto de entrenamiento, la composición de activos, el venue ni el período exacto, lo que limita la reproducibilidad completa y la evaluación de transferencia a otros mercados.
- No se documentan longitudes de contexto ni límites de secuencia.
- La licencia Apache-2.0 permite uso comercial con atribución, pero el uso en trading real conlleva riesgos financieros que la model card no evalúa (deslizamiento, latencia de ejecución, costes de transacción más allá del spread).
- Solo 48 descargas y 1 like en el momento de la consulta: el modelo tiene muy poca validación comunitaria independiente.
- La variante INT8 QAT requiere acumulación de estado en FP32 (ZOH) para mantener el rendimiento reportado; no debe asumirse que un despliegue INT8 completo preserve las métricas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/koderAP/tickssm-4-micro
- Paper: https://arxiv.org/abs/2612.47039
- Código: https://github.com/koderAP/tickssm-4
- Colección TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- TickSSM 4 Nano: https://huggingface.co/koderAP/tickssm-4-nano
- TickSSM 4 Base: https://huggingface.co/koderAP/tickssm-4-base
- Contacto: anubhavpandey.iitd@gmail.com
