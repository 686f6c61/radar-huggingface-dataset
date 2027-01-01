# koderAP/tickssm-4-nano

## Resumen

TickSSM 4 Nano es un modelo de series temporales basado en modelos de espacio de estados (SSM) diseñado específicamente para la previsión de microestructura de libros de órdenes límite (LOB). Lo desarrolla Anubhav Pandey (IIT Delhi) como el tier más pequeño de la familia TickSSM 4, junto a las variantes Micro (389,0K parámetros) y Base (1,43M parámetros). Con solo 178.557 parámetros, resuelve el problema de predecir retornos a 60 segundos y volatilidad en flujos de ticks financieros manteniendo un estado de streaming FP32 de tan solo 11,4 KB.

La relevancia del modelo radica en su eficiencia extrema: alcanza 447,9k ticks/s en una GPU NVIDIA A40 usando kernels Triton fusionados, con un coste de 2,23 µs por tick. Su arquitectura de "osciladores de conducción acotada" (bounded-drive oscillatory) permite procesar libros de órdenes completos en streaming con estado constante O(1), lo que lo hace apto para despliegue en entornos de baja latencia.

Se publica bajo licencia Apache 2.0 con pesos en safetensors (FP32 EMA y una variante INT8 con QAT), y viene acompañado del paper arXiv:2612.47039 y del repositorio github.com/koderAP/tickssm-4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State space model oscilatorio de conduccion acotada (TickSSM 4); d_lob=24, d_model=64, L=2, N_r=4, N_c=2, a_min=1e-4 |
| Parametros totales | 178.557 (178,6K) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento en streaming con estado O(1) de 11,4 KB) |
| Tipos de cuantizacion | FP32 (EMA) e INT8 QAT con estimador straight-through (STE) por canal |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` FP32 EMA, `model_int8_qat.safetensors`) + `config.json` |

## Arquitectura y entrenamiento

TickSSM 4 Nano emplea una arquitectura de modelo de espacio de estados oscilatorio de conducción acotada, parametrizada con `d_lob=24`, `d_model=64`, 2 capas (L=2), 4 estados resonantes (N_r=4), 2 componentes de conducción (N_c=2) y `a_min=1e-4`. El diseño mantiene un estado de streaming completo en FP32 de 11,4 KB, lo que proporciona un coste de memoria constante independientemente de la longitud de la secuencia de ticks procesada.

El modelo se entrenó sobre datos de libros de órdenes límite; la model card reporta evaluación sobre dos conjuntos out-of-time: Near-OOT de junio de 2025 (3,53M de ticks) y Far-OOT de agosto y octubre de 2025 (8,37M de ticks). Se publican dos conjuntos de pesos: uno con media móvil exponencial (decay=0,995) en FP32 y otro cuantizado a INT8 mediante QAT con estimador straight-through por canal, manteniendo acumulación de estado ZOH en FP32. No se detalla en la información disponible el número total de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Previsión de series temporales financieras a 60 segundos sobre flujos de ticks de libros de órdenes límite.
- Estimación de volatilidad (Vol RankIC +0,8182 en FP32 sobre Near-OOT; +0,8835 sobre Far-OOT).
- Predicción de retorno del precio medio (Mid-Return IC +0,2057 en FP32 sobre Near-OOT).
- Evaluación de riesgo de cola mediante la métrica QLIKE (0,378 en FP32 sobre Near-OOT; 0,226 sobre Far-OOT).
- Procesamiento en streaming con estado O(1), adecuado para ingesta continua de eventos de mercado.
- Inferencia de alto rendimiento mediante kernels Triton fusionados (447,9k ticks/s en A40 con batches 32×512).
- Cuantización INT8 QAT para despliegue con menor huella de memoria manteniendo el rendimiento (Vol RankIC +0,8176, Mid-Return IC +0,2048).
- No soporta generación de texto, visión, tool calling, agentes ni capacidades multilingües: es un modelo numérico especializado.

## Casos de uso

- Predicción de retornos a corto plazo en mesas de trading algorítmico: el modelo estima el retorno del mid-price a 60 segundos con IC +0,2057, lo que permite generar señales direccionales en estrategias de market making y arbitraje estadístico.
- Estimación de volatilidad en tiempo real para gestión de riesgo: su Vol RankIC de +0,8182 sobre Near-OOT lo hace adecuado para ajustar dinámicamente límites de exposición y márgenes en carteras de alta frecuencia.
- Detección de desequilibrios en el libro de órdenes: al procesar el LOB completo (d_lob=24) en streaming, puede alimentar alertas de liquidez en sistemas de supervisión de mercado.
- Backtesting de estrategias con coste de spread: la métrica Net-of-Spread PnL (+961,8 bps FP32, +992,1 bps INT8 en Near-OOT) permite evaluar estrategias realistas incorporando costes de transacción.
- Despliegue en entornos edge o de baja latencia: con 178,6K parámetros y 11,4 KB de estado, cabe en dispositivos con recursos muy limitados y alcanza 2,23 µs por tick en A40.
- Procesamiento de flujos masivos en pipelines de investigación: los 447,9k ticks/s permiten analizar los 8,37M de ticks del conjunto Far-OOT en segundos, facilitando experimentación iterativa.
- Integración en sistemas de ejecución inteligente de órdenes: el modelo puede priorizar el momento de ejecución en función de la predicción de retorno y volatilidad a 60 segundos.

## Benchmarks y rendimiento

| Benchmark | Metrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT jun 2025 (3,53M) | 60s Vol RankIC | +0,8182 | +0,8176 |
| Near-OOT jun 2025 (3,53M) | 60s QLIKE (↓) | 0,378 | 0,380 |
| Near-OOT jun 2025 (3,53M) | 60s Mid-Return IC | +0,2057 | +0,2048 |
| Near-OOT jun 2025 (3,53M) | 60s Net-of-Spread PnL | +961,8 bps | +992,1 bps |
| Far-OOT ago+oct 2025 (8,37M) | 60s Vol RankIC / QLIKE | +0,8835 / 0,226 | +0,8848 / 0,225 |
| Computo (NVIDIA A40) | Triton fusionado 32×512 | 447,9k ticks/s (2,23 µs/tick) | no disponible |

La model card también reporta para Far-OOT 60s Net de -10,9 bps en FP32 y -63,0 bps en INT8, con QLIKE de 0,225. No se han publicado resultados de benchmarks comparativos con modelos externos a la familia TickSSM 4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo FP32 ocupa ~0,7 MB de pesos (178.557 parámetros × 4 bytes); la variante INT8 ~0,18 MB. El estado de streaming FP32 añade 11,4 KB por instancia.
- GPU recomendadas: NVIDIA A40 (referencia de rendimiento con 447,9k ticks/s), H100 y A100 para máximos de throughput. Cualquier GPU con soporte de Triton es válida.
- Cabe en GPU consumer: sí, con amplio margen, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) dado su tamaño de menos de 1 MB. Incluso es viable en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch + safetensors (quickstart oficial), kernels Triton fusionados, cuantización INT8 QAT. No se mencionan integraciones con vLLM ni llama.cpp (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: 2,23 µs por tick y 447,9k ticks/s en A40 con batches 32×512 y kernel Triton fusionado en FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Estado FP32 | Near-OOT 60s Net | Far-OOT 60s Net / QLIKE | Licencia |
|---|---|---|---|---|---|
| TickSSM 4 Nano | 178,6K | 11,4 KB | +961,8 / +992,1 (I8) | -10,9 / -63,0 (0,225 QL) | Apache 2.0 |
| TickSSM 4 Micro | 389,0K | 17,0 KB | +862,7 / +844,5 (I8) | -91,2 / -408,0 (+0,895 VolIC) | Apache 2.0 |
| TickSSM 4 Base | 1,43M | 72,0 KB | +1.015,0 / +810,3 (I8) | +129,0 / +344,4 (0,210 QL) | Apache 2.0 |

Nota: los tres modelos pertenecen a la misma familia TickSSM 4 del mismo autor. Nano destaca en Near-OOT (mejor PnL neto con INT8) y en velocidad de cómputo, mientras que Base rinde mejor en Far-OOT (datos de agosto y octubre de 2025). No se han identificado en la información disponible modelos externos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo entrenado exclusivamente con datos de libros de órdenes, puede heredar sesgos específicos de los instrumentos, mercados y periodos cubiertos. No se detalla la composición exacta del dataset de entrenamiento.
- Riesgo de alucinación: en el contexto de series temporales, el riesgo equivalente es la extrapolación errónea en regímenes de mercado no vistos. La caída de PnL neto en Far-OOT (-10,9 bps FP32 en Nano frente a +129,0 bps en Base) indica degradación fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica la noción de idioma (modelo numérico); la longitud de secuencia soportada no está especificada en la información disponible, aunque el estado O(1) sugiere capacidad de streaming continuo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de mantener aviso de licencia y atribución.
- Caveats para producción: el modelo ha sido validado sobre datos hasta octubre de 2025; el rendimiento puede degradarse en mercados con dinámicas diferentes. La variante INT8 QAT reduce ligeramente el Mid-Return IC (-0,0009) y produce distorsiones del PnL neto en Far-OOT (-408,0 bps frente a -91,2 en FP32). Se recomienda reentrenamiento periódico y monitorización de drift.
- Dificultad de integración: requiere la librería `tickssm4` (código en github.com/koderAP/tickssm-4) y kernels Triton fusionados para alcanzar el rendimiento reportado; el despliegue sin Triton será más lento.

## Enlaces

- Hugging Face: https://huggingface.co/koderAP/tickssm-4-nano
- Paper: https://arxiv.org/abs/2612.47039
- Repositorio de código: https://github.com/koderAP/tickssm-4
- Colección de la familia TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- TickSSM 4 Micro: https://huggingface.co/koderAP/tickssm-4-micro
- TickSSM 4 Base: https://huggingface.co/koderAP/tickssm-4-base
- Contacto del autor: anubhavpandey.iitd@gmail.com
