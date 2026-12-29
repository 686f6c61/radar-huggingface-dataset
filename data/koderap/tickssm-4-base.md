# koderAP/tickssm-4-base

## Resumen

TickSSM 4 Base es un modelo de espacio de estados (SSM) desarrollado por Anubhav Pandey (IIT Delhi) y publicado por el usuario koderAP, disenado especificamente para la prevision de microestructura de libros de ordenes limitados (LOB, limit order book) en mercados financieros. Con 1.434.717 parametros (1,43 M), es el tier superior de la familia TickSSM 4, que tambien incluye las variantes Nano (178,6 K) y Micro (389,0 K). El modelo resuelve el problema de predecir la volatilidad y el retorno neto a 60 segundos a partir de flujos de ticks, manteniendo un estado de streaming completo en FP32 de solo 72,0 KB con coste O(1) por paso.

Su relevancia radica en el equilibrio entre tamano minimo y robustez fuera de muestra: segun la model card, es el unico modelo de la familia estrictamente rentable en el periodo Far-OOT de 4 a 6 meses con +344,4 bps netos de spread a 60 s y un QLIKE de 0,210, ademas de liderar el ranking de 21 meses en SUIUSDT con un VolIC agrupado de +0,816. La arquitectura emplea un diseno de estados oscilatorios con drive acotado (`d_lob=48`, `d_model=160`, `L=3`, `N_r=8`, `N_c=4`, `a_min=1e-3`), y se distribuye con pesos FP32 con EMA y una variante cuantizada INT8 con QAT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model oscilatorio de drive acotado (TickSSM 4); `d_lob=48`, `d_model=160`, `L=3`, `N_r=8`, `N_c=4`, `a_min=1e-3` |
| Parametros totales | 1.434.717 (1,43 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming sobre ticks con estado recurrente O(1) de 72,0 KB en FP32) |
| Tipos de cuantizacion | FP32 (EMA, `decay=0.995`) e INT8 QAT por canal con estimador straight-through (STE) y acumulacion de estado ZOH en FP32 |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `model_int8_qat.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

TickSSM 4 Base es un modelo de espacio de estados de tipo oscilatorio con drive acotado, orientado a la prevision de microestructura a partir de libros de ordenes limitados. La configuracion concreta de esta variante es `d_lob=48` (dimension de entrada del LOB), `d_model=160`, `L=3` capas, `N_r=8` resonadores, `N_c=4` canales y un limite inferior de decaimiento `a_min=1e-3`. El modelo procesa flujos de ticks de forma secuencial manteniendo un estado completo de 72,0 KB en FP32, con coste constante por tick (O(1)), lo que permite inferencia en streaming sobre datos de mercado en tiempo real sin ventana de contexto fija.

El entrenamiento se realiza en dos fases: un modelo base en FP32 con promedio exponencial de pesos (`decay=0.995`) y una posterior fine-tuning con cuantizacion INT8 aware (QAT) mediante estimador straight-through por canal, que conserva la acumulacion del estado en FP32 con retencion de orden cero (ZOH). No se detallan en la informacion disponible el numero de tokens o ticks de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO, lo cual es coherente con un modelo discriminativo/regresivo de series temporales y no de lenguaje. La implementacion incluye kernels fusionados en Triton para acelerar la inferencia (32x512), alcanzando 96,0 k ticks/s (10,42 microsegundos por tick) en una NVIDIA A40.

## Capacidades

- Prevision de volatilidad a 60 segundos sobre flujos de ticks de libros de ordenes limitados (metrica Vol RankIC y QLIKE).
- Estimacion de retorno neto de spread (PnL a 60 s en puntos basicos) condicionada al flujo del LOB.
- Procesamiento secuencial en streaming con estado recurrente de tamano fijo (72,0 KB en FP32), apto para inferencia tick a tick.
- Inferencia de baja latencia con kernels fusionados de Triton: 10,42 microsegundos por tick en A40.
- Despliegue en dos precisiones: FP32 (EMA) e INT8 QAT por canal, con acumulacion de estado en FP32.
- Capacidad de generalizacion fuera de muestra (OOT) a horizontes de 4 a 6 meses y 21 meses en el par SUIUSDT.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Senalizacion cuantitativa de volatilidad a corto plazo: el modelo produce predicciones de volatilidad a 60 s (RankIC de +0,814 en Near-OOT y +0,891 en Far-OOT) utiles como feature en estrategias de market making y control de inventario.
- Filtrado de ejecucion de ordenes: al estimar el retorno neto de spread a 60 s (+1.015,0 bps Near-OOT, +344,4 bps Far-OOT con INT8), puede emplearse para decidir el timing de ejecucion y reducir slippage en algoritmos de ejecucion.
- Gestion de riesgo intradiario: integrado en un motor de streaming con estado O(1) de 72 KB, permite monitorizar en tiempo real la volatilidad esperada por instrumento y ajustar limites o stops dinamicos.
- Deteccion de regimenes de microestructura en criptomercados: su evaluacion en SUIUSDT a 21 meses (VolIC +0,816, QLIKE 0,346) lo hace adecuado para vigilar cambios de regimen en pares con datos de L1.
- Backtesting e investigacion academica: la licencia Apache 2.0 y los pesos safetensors permiten reproducir los resultados de la model card y extender el estudio a otros activos o libros de ordenes.
- Despliegue en infraestructura de baja latencia: gracias a los 10,42 microsegundos por tick en A40 y a la variante INT8, puede instalarse en servidores de colocation cerca del motor de matching para inferencia por tick.
- Calibracion de modelos de riesgo para opciones o productos derivados: las predicciones de volatilidad a 60 s (QLIKE 0,210 en Far-OOT) sirven como entrada a superficies de volatilidad intradiaria o a modelos de margen.

## Benchmarks y rendimiento

| Benchmark | Metrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT jun 2025 (3,53 M) | 60 s Vol RankIC / QLIKE (menor es mejor) | +0,8140 / 0,383 | +0,8112 / 0,392 |
| Near-OOT jun 2025 (3,53 M) | 60 s Net-of-Spread PnL | +1.015,0 bps (+1,05 por trade) | +810,3 bps |
| Far-OOT ago+oct 2025 (8,37 M) | 60 s Vol RankIC / QLIKE (menor es mejor) | +0,8913 / 0,213 | +0,8903 / 0,210 |
| Far-OOT ago+oct 2025 (8,37 M) | 60 s Net-of-Spread PnL | +129,0 bps | +344,4 bps (unico > 0) |
| 60 dias SUIUSDT (OOT 21 m, L1) | Pooled VolIC / QLIKE (menor es mejor) | +0,816 / 0,346 | no disponible |
| Computo (NVIDIA A40) | Triton fusionado 32x512 | 96,0 k ticks/s (10,42 µs/tick) | no disponible |

Comparativa interna de la familia (datos de la model card):

| Tier | Parametros | Estado FP32 | Jun 2025 60 s Net | Far-OOT 60 s Net / QLIKE |
|---|---|---|---|---|
| TickSSM 4 Nano | 178,6 K | 11,4 KB | +961,8 / +992,1 (I8) | -10,9 / -63,0 (0,225 QLIKE) |
| TickSSM 4 Micro | 389,0 K | 17,0 KB | +862,7 / +844,5 (I8) | -91,2 / -408,0 (+0,895 VolIC) |
| TickSSM 4 Base | 1,43 M | 72,0 KB | +1.015,0 / +810,3 (I8) | +129,0 / +344,4 (0,210 QLIKE) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 1,43 M de parametros; en FP32 ocupa aproximadamente 5,7 MB de pesos, y en INT8 QAT aproximadamente 1,4 MB mas el estado FP32 de 72,0 KB. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: NVIDIA A40 (medida de referencia: 96,0 k ticks/s con kernels Triton), H100, A100, L40S; en consumer, cualquier RTX 30/40 o incluso integradas, dado el tamano minimo.
- Cabe en GPU consumer: si, sin restriccion practica por VRAM; el cuello de botella es la latencia de acceso a datos de mercado y la gestion del flujo de ticks, no la memoria.
- Opciones de despliegue: PyTorch + safetensors (via `huggingface_hub` y la libreria `tickssm4`), con kernels Triton; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 10,42 microsegundos por tick y 96,0 k ticks/s en NVIDIA A40 con Triton fusionado 32x512.

## Comparativa con modelos similares

| Modelo | Parametros | Estado | Licencia | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 4 Base | 1,43 M | 72,0 KB FP32 | Apache 2.0 | +1.015,0 bps Near-OOT; +344,4 bps Far-OOT; QLIKE 0,210 | Hugging Face (`koderAP/tickssm-4-base`) |
| TickSSM 4 Micro | 389,0 K | 17,0 KB FP32 | Apache 2.0 | +862,7 bps Near-OOT; VolIC +0,895 Far-OOT | Hugging Face (`koderAP/tickssm-4-micro`) |
| TickSSM 4 Nano | 178,6 K | 11,4 KB FP32 | Apache 2.0 | +961,8 bps Near-OOT; QLIKE 0,225 Far-OOT | Hugging Face (`koderAP/tickssm-4-nano`) |
| Otros modelos de prevision de LOB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con modelos externos a la familia TickSSM 4.

## Limitaciones y advertencias

- Sesgos y sobreajuste: los resultados de PnL neto positiva proceden de evaluaciones sobre datos historicos de mercados concretos; el rendimiento fuera de muestra puede degradarse en regimenes de mercado no vistos (de hecho, Nano y Micro muestran PnL negative en Far-OOT).
- Riesgo de sobreajuste por busqueda: el modelo se presenta como el unico rentable en Far-OOT, lo que sugiere una seleccion de hiperparametros o calibracion orientada a ese periodo; conviene validar en datos completamente independientes antes de produccion.
- Dependencia del regimen de mercado: los resultados en SUIUSDT (L1) y el periodo 2025 no garantizan generalizacion a otros activos, exchanges o anos.
- Limitacion de licencia: Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte; el usuario asume la responsabilidad del uso financiero.
- Caveats de despliegue: no es un modelo de lenguaje; no admite prompts en texto ni tool calling. La inferencia exige construir manualmente el tensor de entrada del LOB con `d_lob=48` y respetar la convencion de estado ZOH/EMA descrita en el repositorio.
- Repositorio recien creado: con 0 descargas y 0 likes, la documentacion y el codigo de referencia (`tickssm4.model`) no tienen validacion externa de la comunidad; conviene auditar el codigo antes de integrarlo.
- Cambios de cuantizacion: la variante INT8 QAT mejora el PnL en Far-OOT (+344,4 frente a +129,0 bps) pero empeora el PnL en Near-OOT (+810,3 frente a +1.015,0 bps); elegir la precision es una decision de compromiso, no una mejora universal.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/koderAP/tickssm-4-base
- Coleccion de la familia TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- TickSSM 4 Nano: https://huggingface.co/koderAP/tickssm-4-nano
- TickSSM 4 Micro: https://huggingface.co/koderAP/tickssm-4-micro
- Contacto del autor: anubhavpandey.iitd@gmail.com (sin URL asociada)
- Referencia arXiv (pendiente de publicacion, segun citacion del autor): no disponible
