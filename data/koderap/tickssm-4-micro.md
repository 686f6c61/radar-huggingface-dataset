# koderAP/tickssm-4-micro

## Resumen

TickSSM 4 Micro es el modelo de tamano intermedio de la familia TickSSM 4, una coleccion de modelos de espacio de estados (state-space models) disenados especificamente para la prediccion de microestructura de libros de ordenes limite (limit order book, LOB) en mercados financieros. Lo desarrolla Anubhav Pandey (IIT Delhi) y se publica bajo licencia Apache 2.0 con 389.021 parametros, lo que lo situa en la gama de modelos ultraligeros orientados a inferencia de alta frecuencia.

La propuesta tecnica del modelo es un SSM oscilatorio de "impulso acotado" (bounded-drive oscillatory state space model) que procesa ticks del libro de ordenes manteniendo un estado de streaming en FP32 de solo 17,0 KB, con coste O(1) por tick. Esta combinacion de tamano minimo y estado constante lo hace apto para despliegues en entornos de baja latencia, donde la prediccion de volatilidad a horizontes cortos (5, 15 y 60 segundos) y la senal de PnL neto de spread son los objetivos principales.

Su relevancia actual radica en que la model card reporta el mejor RankIC de volatilidad Far-OOT de la familia en los tres horizontes (+0,7439 / +0,8352 / +0,8950) y los mejores PnL netos a 5s y 15s en Far-OOT (+5.620 / +2.444 bps), ademas de un rendimiento de 385,5k ticks/s con kernels Triton fusionados en una NVIDIA A40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model oscilatorio (SSM) de impulso acotado, con `d_lob=32, d_model=96, L=2, N_r=4, N_c=2, a_min=1e-3` |
| Parametros totales | 389.021 (389,0K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por streaming con estado O(1) de 17,0 KB en FP32) |
| Tipos de cuantizacion | FP32 (EMA, decay=0.995) e INT8 QAT por canal con estimador straight-through y acumulacion de estado FP32 ZOH |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` FP32 y `model_int8_qat.safetensors` INT8) |

## Arquitectura y entrenamiento

El modelo es un SSM recurrente de tipo oscilatorio con control de impulso acotado, configurado con `d_lob=32` (dimension de entrada del libro de ordenes), `d_model=96`, `L=2` capas, `N_r=4` y `N_c=2` componentes (resonantes y de acoplamiento, segun la nomenclatura de la configuracion) y `a_min=1e-3` como cota inferior del parametro de decaimiento. El estado de streaming completo ocupa 17,0 KB en FP32 y su coste computacional por tick es O(1), lo que elimina la dependencia de la longitud de la ventana de atencion y permite procesar flujos continuos de ticks sin crecimiento de memoria.

Se distribuyen dos variantes de pesos: una EMA en FP32 (con decay 0,995) y una version INT8 QAT por canal entrenada con estimador straight-through, que mantiene la acumulacion de estado en FP32 (ZOH). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; son modelos de prediccion numerica, por lo que esos metodos no aplicarian de forma estandar. Si se indica que el benchmark compute se evaluo con kernels Triton fusionados sobre una NVIDIA A40.

## Capacidades

- Prediccion de volatilidad a horizontes cortos (5s, 15s y 60s) sobre flujos de ticks de libros de ordenes limite.
- Estimacion de senal de PnL neto de spread (net-of-spread PnL) a 5s, 15s y 60s.
- Regresion de series temporales en modo streaming con estado constante O(1) y 17,0 KB en FP32.
- Inferencia cuantizada en INT8 (QAT) con acumulacion de estado en FP32, pensada para despliegue de baja latencia.
- Ejecucion acelerada mediante kernels Triton fusionados (385,5k ticks/s en A40 con bloque 32x512).
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo numerico especializado en microestructura de mercado.

## Casos de uso

- Prediccion de volatilidad intradiaria: alimentar el modelo con ticks del libro de ordenes para obtener el RankIC de volatilidad a 5, 15 y 60 segundos y usarlo como entrada en modelos de gestion de riesgo o sizing de posiciones.
- Senal de trading de alta frecuencia: aprovechar el PnL neto de spread reportado (+5.620 bps a 5s y +2.444 bps a 15s en Far-OOT) como senal de ejecucion en estrategias de market making o arbitraje de microestructura.
- Deteccion de regimenes de liquidez: monitorizar la evolucion del estado O(1) para detectar cambios de volatilidad o de profundidad del libro con un coste de memoria de 17,0 KB por instancia, lo que permite escalar a cientos de simbolos simultaneamente.
- Motor de features en pipelines de investigacion cuantitativa: usar las predicciones del modelo como features para modelos de nivel superior (gradient boosting, redes profundas) entrenados sobre datos historicos de LOB.
- Despliegue embebido o en edge: el tamano de 389K parametros y el estado de 17 KB permiten ejecutar el modelo en CPU o en GPU consumer con latencia minima, apto para prototipos en estaciones de trabajo.
- Backtesting y evaluacion de estrategias: el modelo incluye variantes FP32 e INT8 QAT que permiten replicar condiciones de produccion (cuantizacion) en simulacion y comparar el impacto de la cuantizacion en el PnL.
- Investigacion academica en microestructura: el modelo se publica con paper asociado (arXiv preprint, 2026) y pesos abiertos, lo que facilita reproducir resultados y extender la arquitectura SSM a otros activos o libros de ordenes.

## Benchmarks y rendimiento

| Benchmark | Metrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT Jun 2025 (3,53M) | 60s Vol RankIC | +0,8060 | +0,7992 |
| Near-OOT Jun 2025 (3,53M) | 60s QLIKE (menor es mejor) | 0,421 | 0,410 |
| Near-OOT Jun 2025 (3,53M) | 60s Net-of-Spread PnL | +862,7 bps | +844,5 bps |
| Far-OOT Aug+Oct 2025 (8,37M) | 5s / 15s / 60s Vol RankIC | +0,7439 / +0,8352 / +0,8950 | +0,7402 / +0,8323 / +0,8948 |
| Far-OOT Aug+Oct 2025 (8,37M) | 5s / 15s Net-of-Spread PnL | +5.620 / +2.444 bps | +5.543 / +2.374 bps |
| Compute (NVIDIA A40) | Fused Triton 32x512 | 385,5k ticks/s (2,59 us/tick) | no disponible |

En comparacion con los otros modelos de la familia, la model card reporta:

| Tier | Parametros | Estado (FP32) | Jun 2025 60s Net | Far-OOT 60s Net / QLIKE |
|---|---|---|---|---|
| TickSSM 4 Nano | 178,6K | 11,4 KB | +961,8 / +992,1 (I8) | -10,9 / -63,0 (0,225 QL) |
| TickSSM 4 Micro | 389,0K | 17,0 KB | +862,7 / +844,5 (I8) | -91,2 / -408,0 (+0,895 VolIC) |
| TickSSM 4 Base | 1,43M | 72,0 KB | +1.015,0 / +810,3 (I8) | +129,0 / +344,4 (0,210 QL) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es de 389K parametros; en FP32 ocupa aproximadamente 1,5 MB de pesos y 17,0 KB de estado por instancia. En INT8, aproximadamente 0,4 MB de pesos. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: la model card reporta mediciones en NVIDIA A40 (385,5k ticks/s con Triton). Por el tamano, cualquier GPU Ampere o posterior (RTX 3090, RTX 4090, A100, H100) puede ejecutarlo con holgura; no se han publicado mediciones especificas en otras GPUs.
- GPU consumer: si, cabe en cualquier GPU consumer, incluso en GPUs integradas y CPU.
- Opciones de despliegue: el modelo se carga con PyTorch y safetensors (`safetensors.torch.load_file`), y la model card menciona kernels Triton fusionados para la inferencia rapida. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo numerico de series temporales).
- Latencia y throughput estimados: 2,59 microsegundos por tick y 385,5k ticks/s en NVIDIA A40 con kernels Triton fusionados (bloque 32x512). No hay datos de latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Far-OOT 60s Net / QLIKE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TickSSM 4 Nano | 178,6K | no disponible (estado 11,4 KB) | -10,9 / -63,0 (0,225 QL) | Apache 2.0 | Hugging Face (`koderAP/tickssm-4-nano`) |
| TickSSM 4 Micro (este) | 389,0K | no disponible (estado 17,0 KB) | -91,2 / -408,0 (+0,895 VolIC) | Apache 2.0 | Hugging Face (`koderAP/tickssm-4-micro`) |
| TickSSM 4 Base | 1,43M | no disponible (estado 72,0 KB) | +129,0 / +344,4 (0,210 QL) | Apache 2.0 | Hugging Face (`koderAP/tickssm-4-base`) |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a los tres tiers de la familia TickSSM 4, que comparten arquitectura, licencia y esquema de cuantizacion, y difieren en numero de parametros, tamano de estado y rendimiento en los distintos horizontes.

## Limitaciones y advertencias

- Riesgo de sobreajuste y de degradacion fuera de distribucion: los propios resultados muestran valores negativos de PnL neto a 60s en Far-OOT (-91,2 / -408,0), lo que indica que el modelo no garantiza rentabilidad en regimenes de mercado distintos a los de entrenamiento.
- Dependencia de datos de mercado especificos: la model card no detalla los activos, mercados ni periodo exacto de entrenamiento; el rendimiento en otros instrumentos o bolsas no esta validado.
- No es un modelo de lenguaje ni multimodal: no soporta generacion de texto, agentes, tool calling ni idiomas; cualquier aplicacion debe ser numerica sobre series de ticks.
- La cuantizacion INT8 QAT degrada ligeramente las metricas (por ejemplo, 60s Net PnL pasa de +862,7 a +844,5 bps en Near-OOT), por lo que en produccion debe elegirse la variante segun la tolerancia a esa perdida.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero el autor no ofrece garantias sobre el rendimiento financiero del modelo; los resultados de PnL son de backtesting y no constituyen asesoramiento financiero.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el paper asociado es un preprint (2026), por lo que la validacion independiente es limitada.
- Los parametros exactos de contexto y la metodologia de entrenamiento no estan publicados en la model card; la reproducibilidad dependera del codigo de la libreria `tickssm4`, que no se enlaza explicitamente en la informacion disponible.
- La velocidad de 385,5k ticks/s se midio en una NVIDIA A40 con kernels Triton; en otras plataformas el rendimiento puede variar significativamente y no se han publicado mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/tickssm-4-micro
- Coleccion TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- TickSSM 4 Nano: https://huggingface.co/koderAP/tickssm-4-nano
- TickSSM 4 Base: https://huggingface.co/koderAP/tickssm-4-base
- Contacto del autor: anubhavpandey.iitd@gmail.com
- Paper asociado: Pandey, A. (2026). "TickSSM 4: Bounded-Drive Oscillatory State Space Models for Full Limit Order Book Microstructure Forecasting", arXiv preprint (enlace no proporcionado)
