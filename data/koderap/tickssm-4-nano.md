# koderAP/tickssm-4-nano

## Resumen
TickSSM 4 Nano es un modelo de espacio de estados (SSM) de tipo oscilatorio con entrada acotada, disenado por Anubhav Pandey (IIT Delhi) y publicado bajo el identificador `koderAP/tickssm-4-nano`. Se especializa en prediccion de series temporales financieras de alta frecuencia: microestructura de libro de ordenes limite (LOB), volatilidad futura y retorno a 60 segundos.

Con 178.557 parametros (178,6K) y un estado de streaming completo en FP32 de solo 11,4 KB, el modelo esta pensado como la capa mas ligera de la familia TickSSM 4, orientada a inferencia en el borde y a throughput extremo (447,9 k ticks/s en Triton fusionado sobre NVIDIA A40, 2,23 us por tick). Es relevante ahora porque combina coste computacional y memoria minimos con metricas de ranking de volatilidad (RankIC +0,88) y de retorno intradia (IC +0,2057), algo atipico en modelos de menos de 200K parametros.

La distribucion incluye pesos FP32 (EMA con decay 0,995) y una variante INT8 con QAT mediante estimador straight-through, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model oscilatorio (TickSSM 4), `d_lob=24`, `d_model=64`, L=2, N_r=4, N_c=2, `a_min=1e-4` |
| Parametros totales | 178.557 (178,6K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; estado de streaming O(1) de 11,4 KB en FP32 |
| Tipos de cuantizacion | FP32 y INT8 QAT (per-channel, straight-through estimator) |
| Idiomas soportados | no disponible (modelo de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model_int8_qat.safetensors`) |

## Arquitectura y entrenamiento
TickSSM 4 Nano es un modelo de espacio de estados con dinamica oscilatoria y entrada acotada ("bounded-drive"), parametrizado con `d_lob=24` para la representacion del libro de ordenes, `d_model=64`, dos capas (L=2) y los parametros de oscilacion `N_r=4`, `N_c=2` con `a_min=1e-4`. La inferencia mantiene un estado recurrente de orden O(1) por tick: 11,4 KB en FP32 para el modelo completo, lo que permite procesar flujos de LOB de forma estrictamente causal sin ventana de contexto creciente.

Los pesos publicados son de tipo EMA (media movil exponencial con factor de decaimiento 0,995). El repositorio incluye ademas una version cuantizada a INT8 entrenada con quantisation-aware training (STE per-channel), manteniendo la acumulacion de estado en FP32 mediante mantenimiento de orden cero (ZOH). El autor referencia un preprint (Pandey, 2026, arXiv) sobre la familia TickSSM 4; no se detallan en la informacion disponible el volumen exacto de tokens/ticks de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Prediccion de microestructura de libro de ordenes limite (LOB) a nivel de tick y eventos.
- Pronostico de volatilidad futura (metrica de evaluacion Vol RankIC y QLIKE a 60 segundos).
- Pronostico de retorno a 60 segundos (Mid-Return IC) sobre datos Near-OOT y Far-OOT.
- Inferencia autoregresiva causal con estado recurrente O(1) reciclable entre ticks.
- Aceleracion con kernels Triton fusionados (reportados 447,9 k ticks/s en A40).
- Soporte nativo de cuantizacion INT8 QAT para despliegues con restricciones de memoria.
- No dispone de capacidades linguisticas ni de generacion de texto, tool calling o razonamiento multi-paso.

## Casos de uso
- Prediccion de volatilidad intradia para mesas de trading sistematico: el modelo emite pronosticos de volatilidad a 60 s a partir del LOB y se evalua con QLIKE/RankIC; su coste O(1) permite recalcular en cada tick sin latencia acumulada.
- Senales de retorno a corto plazo en estrategias de market making: el Mid-Return IC de +0,2057 sobre Near-OOT Jun 2025 permite ordenar oportunidades de cotizacion con un modelo de 178K parametros en produccion de baja latencia.
- Despliegue en hardware periferico (edge/colocation): con 11,4 KB de estado y 178K parametros cabe en memoria cache; el throughput de 447,9 k ticks/s sobre A40 permite alimentar varias pasarelas de datos por GPU.
- Filtrado de ordenes y deteccion de regimen de microestructura: usar la representacion interna del SSM como features comprimidas para clasificadores aguas abajo, aprovechando la entrada acotada `a_min=1e-4` para evitar saturaciones ante pumps bruscos.
- Evaluacion y monitorizacion de riesgo en tiempo real: inferencia sobre flujos de LOB para detectar cambios de volatilidad previos a eventos de liquidez, con el modelo en version INT8 QAT para entornos de memoria restringida.
- Investigacion academica en SSM para microestructura: base ligera para ablaciones de parametros N_r, N_c, `a_min` y comparacion frente a modelos de la misma familia (Micro, Base) sin requerir clústeres de GPU.
- Benchmarking de kernels Triton y despliegues CUDA personalizados: referencia reproducible para medir latencias por tick en el rango microsegundo (2,23 us/tick en A40).

## Benchmarks y rendimiento

| Benchmark | Metrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT Jun 2025 (3,53M) | 60s Vol RankIC | +0,8182 | +0,8176 |
| Near-OOT Jun 2025 (3,53M) | 60s QLIKE (reducir) | 0,378 | 0,380 |
| Near-OOT Jun 2025 (3,53M) | 60s Mid-Return IC | +0,2057 | +0,2048 |
| Near-OOT Jun 2025 (3,53M) | 60s Net-of-Spread PnL | +961,8 bps | +992,1 bps |
| Far-OOT Ago+Oct 2025 (8,37M) | 60s Vol RankIC / QLIKE | +0,8835 / 0,226 | +0,8848 / 0,225 |
| Computo (NVIDIA A40) | Fused Triton 32x512 | 447,9 k ticks/s (2,23 us/t) | no disponible |

## Requisitos de hardware
- VRAM estimada: inferior a 1 MB para pesos y estado en FP32 (178,6K parametros + 11,4 KB de estado); en INT8, aun menor.
- GPU recomendadas: NVIDIA A40 (medicion reportada), H100 o A100 para mayor paralelismo de lotes; cualquier GPU CUDA moderna es suficiente.
- Cabe en GPU de consumo: si; entra en cualquier GPU con soporte CUDA, incluso integradas, por el reducido tamano.
- Opciones de despliegue: PyTorch + safetensors (quickstart oficial con `tickssm4.model`), kernels Triton fusionados del repo, y exportacion a los backends propios del codigo `tickssm4`. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: 2,23 us por tick y 447,9 k ticks/s en NVIDIA A40 con kernel Triton fusionado (batch 32x512). No disponibles estimaciones en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Estado (FP32) | Near-OOT 60s Net | Far-OOT 60s Net / QLIKE | Licencia |
|---|---|---|---|---|---|
| TickSSM 4 Nano (este) | 178,6K | 11,4 KB | +961,8 / +992,1 (I8) bps | -10,9 / -63,0 (0,225 QL) | Apache 2.0 |
| TickSSM 4 Micro | 389,0K | 17,0 KB | +862,7 / +844,5 (I8) bps | -91,2 / -408,0 (+0,895 VolIC) | no disponible |
| TickSSM 4 Base | 1,43M | 72,0 KB | +1.015,0 / +810,3 (I8) bps | +129,0 / +344,4 (0,210 QL) | no disponible |

Nano lidera en Near-OOT Net PnL en la version INT8 (+992,1 bps) y empata con Base en QLIKE Far-OOT (0,225 frente a 0,210). Base obtiene el mejor resultado en el extremo Far-OOT. Otros modelos de microestructura tipo transformer o LSTM sobre LOB no se han listado en la informacion disponible.

## Limitaciones y advertencias
- Es un modelo de microestructura financiera; no genera texto ni sirve para tareas linguisticas. No hay datos de idiomas porque no aplican.
- Las metricas son autoreportadas en la model card del autor y sobre conjuntos definidos por el propio autor (Jun 2025, Ago+Oct 2025); no se dispone de validacion independiente.
- El PnL neto Far-OOT es negativo para Nano (-10,9 FP32, -63,0 INT8), lo que sugiere posible deriva de regimen fuera del periodo de entrenamiento; requiere reentrenamiento o recalibracion antes de uso en produccion.
- Riesgo de sobreajuste a caracteristicas del LOB del mercado/instrumento concreto: no se detallan en la informacion disponible los instrumentos, exchanges ni el pipeline de normalizacion.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue en estrategias reales conlleva riesgo financiero y obligaciones regulatorias ajenas al modelo (MiFID II, controles de riesgo, etc.).
- El estado recurrente O(1) hace que la deteccion de eventos fuera de rango dependa de la cota `a_min=1e-4`; ante regimenes extremos no documentados el comportamiento no esta garantizado.
- La cuantizacion INT8 QAT mantiene el estado en FP32 y no se reportan evaluaciones en otras arquitecturas (ARM, edge) para verificar precision.

## Enlaces
- Hugging Face: https://huggingface.co/koderAP/tickssm-4-nano
- Coleccion de la familia TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- TickSSM 4 Micro: https://huggingface.co/koderAP/tickssm-4-micro
- TickSSM 4 Base: https://huggingface.co/koderAP/tickssm-4-base
- Preprint citado (Pandey, 2026, arXiv): no disponible enlace directo en la informacion proporcionada
- Contacto del autor: anubhavpandey.iitd@gmail.com
