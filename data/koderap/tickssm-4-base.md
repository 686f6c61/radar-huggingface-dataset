# koderAP/tickssm-4-base

## Resumen

TickSSM 4 Base es un modelo de espacios de estado (SSM) orientado a la prediccion de series temporales financieras de alta frecuencia, en concreto a la microestructura del libro de ordenes limite (LOB). Lo desarrolla Anubhav Pandey (IIT Delhi) como escalon intermedio de la familia TickSSM 4, que incluye variantes Nano, Micro y Base. Con 1,43 millones de parametros, resuelve el problema de predecir volatilidad y rentabilidad neta a 60 segundos sobre flujos de ticks, manteniendo un estado de streaming de solo 72 KB en FP32 y un coste de inferencia de orden O(1).

Su relevancia actual radica en que combina una arquitectura de estado acotado con entrenamiento cuantizado INT8 (QAT) y kernels Triton fusionados, lo que permite procesar 96.000 ticks por segundo en una NVIDIA A40 (10,42 µs por tick). Frente a transformers de ventana fija, el modelo procesa el flujo de ticks de forma recursiva sin crecer en memoria, algo critico en produccion de baja latencia. El modelo se publica bajo licencia Apache 2.0, con pesos en safetensors y articulo asociado en arXiv (2612.47039).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model (SSM) oscilatorio de drive acotado, `d_lob=48, d_model=160, L=3, N_r=8, N_c=4, a_min=1e-3` |
| Parametros totales | 1.434.717 (1,43 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo recursivo de estado O(1); el estado FP32 ocupa 72,0 KB) |
| Tipos de cuantizacion | FP32 y INT8 QAT (por canal, con estimador straight-through y acumulacion de estado ZOH en FP32) |
| Idiomas soportados | no disponible (modelo numerico de series temporales, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` FP32 EMA, `model_int8_qat.safetensors` INT8) |

## Arquitectura y entrenamiento

TickSSM 4 Base es un modelo de espacios de estado con drive acotado y dinamica oscilatoria, disenado especificamente para la microestructura del libro de ordenes limite. La configuracion publicada indica una proyeccion de entrada de 48 dimensiones sobre el LOB, un `d_model` de 160, tres capas (L=3), 8 y 4 componentes oscilatorios (N_r y N_c) y un `a_min` de 1e-3 que acota la tasa de decaimiento del estado. Al ser un SSM puro, la actualizacion del estado es recursiva y de coste constante por tick, sin atencion cuadratica ni ventana deslizante.

El repo incluye dos conjuntos de pesos: uno con pesos FP32 promediados por EMA (decay=0,995) y otro con pesos INT8 QAT afinados mediante un estimador straight-through, manteniendo la acumulacion de estado en FP32 (ZOH). El entrenamiento se apoya en kernels Triton fusionados para el bloque de 32×512. La model card no detalla el volumen total de tokens de ticks, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Prediccion de volatilidad a 60 segundos sobre flujos de ticks del libro de ordenes limite, con metricas de RankIC y QLIKE.
- Estimacion de rentabilidad neta de spread (Net-of-Spread PnL) por operacion a 60 segundos.
- Procesamiento en streaming recursivo con estado de tamano constante (72 KB en FP32), adecuado para pipelines de baja latencia.
- Inferencia cuantizada INT8 QAT con acumulacion de estado en FP32.
- Ejecucion rapida mediante kernels Triton fusionados (32×512).
- Evaluacion en regimen out-of-time prolongado (hasta 21 meses en el caso SUIUSDT), lo que sugiere capacidad de generalizacion temporal.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo, vision ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Prediccion de volatilidad intradia en mesas de trading algoritmico: el modelo estima la volatilidad a 60 segundos con RankIC +0,8913 en el regimen Far-OOT (8,37 millones de eventos), lo que permite alimentar motores de gestion de riesgo y ajuste de spreads dinamicos.
- Ejecucion optima de ordenes: con una senal de PnL neto de spread a 60 segundos (+1.015,0 bps en Near-OOT de junio de 2025), puede integrarse en un ejecutor que decida agresividad pasiva o activa segun la prediccion de microestructura.
- Market making en pares cripto (por ejemplo SUIUSDT): el modelo mantiene un VolIC agrupado de +0,816 y QLIKE de 0,346 en 21 meses OOT, lo que lo hace util para cotizar spreads y gestionar inventario en mercados L1.
- Monitorizacion de riesgo en tiempo real: el estado constante de 72 KB y el coste de 10,42 µs por tick en A40 permiten desplegarlo junto al motor de ejecucion para recalcular el riesgo en cada evento del libro.
- Backtesting y calibracion OOT institucional: la variante Base esta pensada como nivel de calibracion multi-mes; sirve para validar estrategias antes de produccion con datos de 3 a 6 meses fuera de muestra.
- Investigacion academica en microestructura: el modelo y los pesos INT8 QAT permiten reproducir los resultados del paper arXiv:2612.47039 y comparar arquitecturas SSM frente a transformers en prediccion de LOB.
- Despliegue en entornos con GPU de gama media: al requerir solo 1,43 M de parametros y 72 KB de estado, es viable en GPUs de memoria moderada para prototipado y experimentacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | FP32 EMA | INT8 QAT |
|---|---|---|---|
| Near-OOT jun 2025 (3,53 M) | 60s Vol RankIC / QLIKE (↓) | +0,8140 / 0,383 | +0,8112 / 0,392 |
| Near-OOT jun 2025 (3,53 M) | 60s Net-of-Spread PnL | +1.015,0 bps (+1,05/operacion) | +810,3 bps |
| Far-OOT ago+oct 2025 (8,37 M) | 60s Vol RankIC / QLIKE (↓) | +0,8913 / 0,213 | +0,8903 / 0,210 |
| Far-OOT ago+oct 2025 (8,37 M) | 60s Net-of-Spread PnL | +129,0 bps | +344,4 bps (unico > 0) |
| 60 dias SUIUSDT (21 meses OOT, L1) | Pooled VolIC / QLIKE (↓) | +0,816 / 0,346 | — |
| Computo (NVIDIA A40) | Triton fusionado 32×512 | 96,0k ticks/s (10,42 µs/tick) | — |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB tanto en FP32 como en INT8, dado que el modelo tiene 1,43 M de parametros y un estado de 72 KB.
- GPU recomendadas: NVIDIA A40 segun los datos de referencia del paper (96,0k ticks/s con Triton fusionado 32×512); cualquier GPU consumer moderna (por ejemplo RTX 3060 o superior) puede ejecutar el modelo, ya que la memoria necesaria es minima.
- Cabe en GPU consumer: si, con margen amplio, al no superar 1 GB de VRAM.
- Opciones de despliegue: PyTorch + safetensors (quickstart oficial); kernels Triton fusionados del paquete `tickssm4`; la model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no estan disenados para este tipo de modelo.
- Latencia y throughput estimados: 10,42 µs por tick y 96,0k ticks/s en NVIDIA A40 con el kernel Triton mencionado; no se han publicado cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Estado FP32 | Near-OOT 60s Net (jun 2025) | Far-OOT 60s Net / QLIKE | Licencia |
|---|---|---|---|---|---|
| TickSSM 4 Nano | 178,6 K | 11,4 KB | +961,8 / +992,1 (I8) | -10,9 / -63,0 (0,225 QLIKE) | Apache 2.0 |
| TickSSM 4 Micro | 389,0 K | 17,0 KB | +862,7 / +844,5 (I8) | -91,2 / -408,0 (+0,895 VolIC) | Apache 2.0 |
| TickSSM 4 Base | 1,43 M | 72,0 KB | +1.015,0 / +810,3 (I8) | +129,0 / +344,4 (0,210 QLIKE) | Apache 2.0 |

No se han publicado resultados comparativos frente a modelos de la misma categoria fuera de la familia TickSSM 4 en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no responde a prompts ni soporta tool calling. Su unico dominio es la prediccion de series temporales de microestructura.
- Riesgo de sobreajuste a los activos y periodos del estudio: los benchmarks se centran en datos de 2025 (junio a octubre) y en pares como SUIUSDT; el rendimiento en otros mercados o regimenes no esta documentado.
- En Far-OOT, la variante FP32 obtiene +129,0 bps mientras que INT8 QAT alcanza +344,4 bps, lo que muestra sensibilidad al esquema de cuantizacion y advierte de que los pesos FP32 no son estrictamente superiores en todos los regimenes.
- Las metricas de PnL neto de spread pueden variar con la profundidad del libro, costes de transaccion y latencia de ejecucion; los numeros del paper deben reproducirse en el entorno concreto antes de usarlos en produccion.
- La prediccion de microestructura no esta exenta de alucinacion estadistica: cambios de regimen (noticias macro, eventos de liquidez) pueden degradar la senal fuera de la distribucion de entrenamiento.
- El modelo no proporciona probabilidades calibradas fuera de las metricas reportadas (QIKE y RankIC); no debe interpretarse como asesoramiento financiero.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte de produccion; el contacto indicado es un correo personal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koderAP/tickssm-4-base
- Coleccion TickSSM 4: https://huggingface.co/collections/koderAP/tickssm-4-6b33ed20b4cfd3cb0cd662ef
- Variante Nano: https://huggingface.co/koderAP/tickssm-4-nano
- Variante Micro: https://huggingface.co/koderAP/tickssm-4-micro
- Paper: https://arxiv.org/abs/2612.47039
- Codigo: https://github.com/koderAP/tickssm-4
