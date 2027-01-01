# icosalab/mosaic-poker

## Resumen

Mosaic Poker es un paquete de dos modelos de pesos abiertos para No-Limit Hold'em desarrollado por icosalab, orientado a la toma de decisiones en juegos de informacion imperfecta mediante aprendizaje por refuerzo. Incluye Mosaic2, especializado en heads-up (dos jugadores), y Mosaic6, que cubre mesas de tres a seis jugadores con stacks variables. Ambos ejecutan una unica pasada forward por decision, sin busqueda en vivo, lo que permite inferencia de baja latencia en CPU.

La relevancia practica del paquete reside en su combinacion de rendimiento y eficiencia: Mosaic2 empata con Slumbot en 735.000 manos heads-up (+0.56 ± 3.6 bb/100) y Mosaic6 alcanza un regret medio de 0.03 bb en flop y 0.80 bb en river frente a decisiones de solver en datos retenidos. La latencia mediana en un hilo de CPU es de 7,80 ms para Mosaic2 y 11,10 ms para Mosaic6.

Los modelos se distribuyen en formatos ONNX y safetensors FP32 bajo licencia Apache-2.0, e incluyen un SDK en Python (`mosaic-poker`) con motor en Rust y ONNX Runtime para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de cartas (704 salidas) + transformer de historial de 4 capas (ancho 384, 8 cabezas) + transformer de asientos (solo Mosaic6, 2 capas, ancho 384, 4 cabezas) + trunk ReLU + cabeza de accion condicionada por tamano |
| Parametros totales | Mosaic2: 25.403.041; Mosaic6: 23.370.785 (solo actor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de texto; historial de 32 x 5 (Mosaic2) y 64 x 22 (Mosaic6) de entradas estructuradas |
| Tipos de cuantizacion | solo FP32 en la release; no se distribuyen pesos cuantizados |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX (ambos FP32, solo actor) |

## Arquitectura y entrenamiento

Cada actor combina una CNN de cartas con 704 salidas, un transformer de historial de cuatro capas con ancho 384 y ocho cabezas, un trunk ReLU y una cabeza de accion condicionada por el tamano. Mosaic2 emplea anchos de trunk 2880/2880/1472/704; Mosaic6 usa 2176/2176/1088 y anade un transformer de asientos de dos capas con ancho 384 y cuatro cabezas, cuya atencion masquea asientos ausentes y conserva los asientos retirados. Las entradas difieren entre modelos: Mosaic2 (`obs_version=1`) recibe `card_matrix` 3x4x13, 87 escalares, historial 32x5 y 10x8 slot features; Mosaic6 (`obs_version=2`) recibe `card_matrix` 3x4x13, 48 escalares, `seat_blocks` 5x38, historial 64x22 y 10x8 slot features.

Mosaic2 se entreno con SPR de stack propio y estadisticas de oponente en cinco bins, a 200bb con self-play y supervision de solver de river. Mosaic6 se entreno entre 12 y 400bb con self-play y destilacion de objetivos de solver de preflop, flop y calles posteriores, incluyendo 1.000 millones de pasos de self-play con stacks desiguales y anclas de preflop y flop; la campana de subjuegos cubrio 2.000 turnos heads-up, 1.800 turnos multiway y 25.000 rivers. La salida del modelo son `logits[B,10]` sobre los slots `v3_geo10` (fold, check/call, subida minima, seis fracciones del bote tras igualar y all-in efectivo), resueltos con temperatura 0,05 y softmax en float64.

## Capacidades

- Toma de decisiones en No-Limit Hold'em heads-up (Mosaic2, dos jugadores) y en mesas de tres a seis jugadores con stacks variables (Mosaic6).
- Inferencia de una sola pasada forward por decision, sin busqueda en vivo ni lookahead.
- Calculo de frecuencias de accion por rango (`range_probs`) y analisis de la mano (`analyze`) via SDK.
- Gestion de asientos retirados y stacks desiguales en Mosaic6, con SPR efectivo y tasas continuas con conteos de confianza.
- Resolucion de topes de stack y acciones duplicadas por parte del motor del SDK.
- Soporte de muestreo estocastico (`decision.sample(rng)`) y modo greedy (`decision.argmax()`).
- No soporta tool calling, agentes, vision, audio ni generacion de texto libre.
- Multilingue: no; el modelo no procesa lenguaje natural.

## Casos de uso

- Bots de poker heads-up para investigacion: Mosaic2 permite integrar una politica entrenada en entornos de simulacion o evaluacion contra referencias como Slumbot sin infraestructura GPU, con 7,80 ms de latencia mediana en CPU.
- Mesas multijugador de 3 a 6 asientos en produccion: Mosaic6 resuelve decisiones con stacks desiguales y asientos retirados, con un regret medio de 0,03 bb en flop frente a decisiones de solver.
- Anonimizacion o analisis de manos: el SDK expone `bot.range_probs(view)` para obtener frecuencias de accion por rango, util en herramientas de estudio o revision de historiales.
- Entrenamiento de nuevos agentes por destilacion: el ejemplo de fine-tuning usa Mosaic6 como profesor a T=0,5, sirviendo de base para entrenar politicas derivadas.
- Benchmarks de juegos de informacion imperfecta: los modelos sirven como linea base reproducible, con verificacion offline del manifiesto y pesos mediante SHA-256.
- Simulacion de rivales en entornos de entrenamiento: las politicas pueden usarse como oponentes sinteticos en plataformas de RL que necesiten comportamiento realista en No-Limit Hold'em.
- Despliegue en dispositivos con CPU: al usar ONNX Runtime y no requerir busqueda, el motor puede ejecutarse en entornos sin GPU con un hilo de CPU.

## Benchmarks y rendimiento

| Metrica | Mosaic2 | Mosaic6 |
|---|---:|---:|
| Resultado vs Slumbot (735k manos heads-up) | +0.56 ± 3.6 bb/100 | no aplica |
| Regret medio vs decisiones de solver en flop | no disponible | 0.03 bb |
| Regret medio vs decisiones de solver en river | no disponible | 0.80 bb |
| Latencia mediana (1 hilo CPU) | 7.80 ms | 11.10 ms |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,4 GB en total; ambos actores son FP32 de ~25 y ~23 millones de parametros, por lo que caben en memoria de CPU sin GPU.
- GPU recomendadas: no se especifican en la documentacion; la ejecucion de referencia es en CPU con ONNX Runtime.
- Cabe en GPU consumer: si, por tamano de pesos (del orden de decenas de MB por actor en FP32), aunque no se dan cifras oficiales por hardware.
- Opciones de despliegue: ONNX Runtime via SDK `mosaic-poker` (CPython 3.11+ con motor Rust), y PyTorch con `mosaic-poker[torch]` importando `mosaic.nn` y desactivando TF32 antes de la inferencia.
- Latencia y throughput: latencia mediana de 7,80 ms (Mosaic2) y 11,10 ms (Mosaic6) en un hilo de CPU; throughput no disponible.
- Almacenamiento adicional: el motor construye una cache de equity de 416 MB en el primer uso (configurable con `MOSAIC_CACHE_DIR`).

## Comparativa con modelos similares

| Modelo | Parametros (actor) | Jugadores | Entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Mosaic2 | 25.403.041 | 2 | Self-play + solver de river | Apache-2.0 | Hugging Face, ONNX y safetensors |
| Mosaic6 | 23.370.785 | 3-6 | Self-play 12-400bb + destilacion de solver | Apache-2.0 | Hugging Face, ONNX y safetensors |
| Slumbot | no disponible | 2 | no disponible | no disponible | Referencia cerrada, no open-weight |

No se dispone de datos de otros modelos open-weight de poker comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre No-Limit Hold'em; no es un modelo de lenguaje ni procesa texto libre.
- El resultado de Mosaic2 frente a Slumbot (+0.56 ± 3.6 bb/100) tiene un intervalo que incluye el empate, por lo que no establece superioridad estadistica.
- La release solo incluye actores FP32; no hay pesos cuantizados ni variantes de menor precision oficiales.
- El muestreo a baja temperatura es sensible a errores de redondeo; en PyTorch es obligatorio desactivar TF32 antes de inferir.
- La inferencia directa sobre ONNX requiere ordenar las dos cartas privadas por ID descendente y respetar el contrato de observacion; un orden incorrecto produce decisiones invalidas.
- La validacion del ejemplo de fine-tuning mide perdida y no demuestra mejora en fuerza de juego.
- No se distribuyen corpus de entrenamiento, software de solver, historiales brutos, criticos ni estados de optimizador, lo que limita la reproducibilidad completa del entrenamiento.
- La cache de equity de 416 MB se genera en el primer uso y requiere un directorio escribible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/icosalab/mosaic-poker
- Repositorio SDK y ejemplos: https://github.com/icosalab/mosaic-poker
- Archivos del Hub: https://huggingface.co/icosalab/mosaic-poker/tree/main
- Auditoria de metricas y procedencia: https://github.com/icosalab/mosaic-poker/blob/main/docs/PROVENANCE_AND_METRICS_AUDIT.md
- Contrato de observacion: https://github.com/icosalab/mosaic-poker/blob/main/docs/OBSERVATION_CONTRACT.md
- Manifiesto: https://huggingface.co/icosalab/mosaic-poker/blob/main/manifest.json
