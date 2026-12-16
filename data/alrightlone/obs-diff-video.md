# Alrightlone/OBS-Diff-Video

## Resumen

OBS-Diff-Video es un conjunto de checkpoints podados del modelo de generacion de video texto-a-video Wan2.1-T2V-1.3B, publicado por el usuario Alrightlone en Hugging Face. Aplica poda estructurada one-shot mediante el metodo OBS-Diff (descrito en el paper arXiv:2510.06751) y ofrece tambien una linea base de poda por magnitud L1 a la misma esparsidad, sin ningun finetuning posterior a la poda.

El repositorio contiene cuatro variantes: OBS-Diff al 15% y 25% de esparsidad, y L1 al 15% y 25%. La poda reduce las cabezas de atencion (de 12 a 10 o 9) y las neuronas de la FFN (de 8960 a 7616 o 6720) en los 30 bloques del transformer, lo que se traduce en reducciones de MACs del 15,5% y 23,8% y de parametros del 12,1% y 19,5% respectivamente.

Su relevancia radica en que demuestra que es posible comprimir un modelo de difusion de video de 1.300 millones de parametros en un solo paso, sin reentrenamiento, manteniendo la calidad visual (SC 0,9617-0,9621 frente a 0,9445 del modelo sin podar al 15%), lo que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Wan2.1-T2V-1.3B) con poda estructurada |
| Parametros totales | 1.300 millones (modelo base); reduccion del 12,1% (s15) y 19,5% (s25) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible (checkpoints en bfloat16/float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-T2V-1.3B-Diffusers, un transformer de difusion para generacion de video texto-a-video. La poda se realiza de forma estructurada y one-shot sobre los 30 bloques del transformer: se eliminan cabezas de atencion en attn1 y attn2 (de 12 a 10 cabezas al 15% y a 9 al 25%) y neuronas en la FFN (de 8960 a 7616 y 6720 respectivamente). El metodo OBS-Diff utiliza informacion de segundo orden (basado en el algoritmo Optimal Brain Surgeon) para seleccionar que pesos eliminar, mientras que la linea base L1 usa simplemente la magnitud de los pesos.

Un detalle tecnico importante: Wan normaliza Q y K con un unico RMSNorm sobre todas las cabezas, por lo que eliminar filas Q/K de una cabeza reescalaria todas las cabezas supervivientes. Para preservar la estadistica de normalizacion exacta, las filas Q/K eliminadas se mantienen al final de `to_q`/`to_k` (nunca entran en la atencion). Esto explica que la reduccion de parametros sea menor que la de MACs. No hay finetuning de recuperacion tras la poda; los resultados son estrictamente one-shot. El entrenamiento original del modelo base no se detalla en la informacion disponible.

## Capacidades

- Generacion de video texto-a-video a 480p, 81 frames, 50 pasos de inferencia y CFG 5.
- Poda estructurada one-shot con dos niveles de esparsidad (15% y 25%) y dos metodos (OBS-Diff y L1).
- Reduccion de coste computacional: 15,5% menos MACs al 15% y 23,8% al 25%.
- Inferencia en una sola GPU H20 con tiempos de 269-292 segundos por generacion.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (solo ingles).
- No es un modelo de lenguaje: no genera texto ni razona.

## Casos de uso

- Generacion de video en produccion con recursos limitados: el checkpoint obs_s15 reduce un 15,5% los MACs manteniendo SC 0,9617 (superior al modelo sin podar, 0,9445), lo que permite desplegar generacion de video 480p en GPUs con menos VRAM que el modelo completo.
- Investigacion en compresion de modelos de difusion: los cuatro checkpoints (OBS-Diff y L1 a dos esparsidades) sirven como referencia reproducible para comparar metodos de poda one-shot en modelos de video.
- Prototipado rapido de pipelines texto-a-video: la integracion con diffusers y WanPipeline permite cargar el transformer podado y generar clips de 81 frames en una sola GPU.
- Evaluacion de trade-offs calidad-compresion: la tabla VBench con seis dimensiones (SC, BC, MS, DD, AQ, IQ) permite analizar el impacto de la poda en calidad estetica e integridad de movimiento.
- Despliegue en entornos con restricciones de latencia: la reduccion de MACs del 23,8% (s25) acelera la inferencia, aunque con perdida de calidad estetica del 15%.
- Linea base para tecnicas de recuperacion: los checkpoints sin finetuning sirven como punto de partida para experimentos de finetuning post-poda o destilacion.

## Benchmarks y rendimiento

Evaluacion VBench con 6 dimensiones, 5 muestras por prompt, 480p, 81 frames, 50 pasos, CFG 5, en una sola GPU H20.

| Variante | Esparsidad | MACs ↓ | Params ↓ | Tiempo | SC | BC | MS | DD | AQ | IQ |
|---|---|---|---|---|---|---|---|---|---|---|
| obs_s15 | 15% | 15,5% | 12,1% | 292 s | 0,9617 | 0,9749 | 0,9885 | 0,3861 | 0,5727 | 0,6889 |
| obs_s25 | 25% | 23,8% | 19,5% | 269 s | 0,9621 | 0,9786 | 0,9913 | 0,3417 | 0,5230 | 0,6808 |
| l1_s15 | 15% | 15,5% | 12,1% | 292 s | 0,9000 | 0,9675 | 0,9417 | 0,9222 | 0,2695 | 0,4592 |
| l1_s25 | 25% | 23,8% | 19,5% | 269 s | 0,9108 | 0,9554 | 0,9273 | 1,0000 | 0,2413 | 0,5411 |
| Referencia (sin podar) | 0% | 0% | 0% | 342 s | 0,9445 | 0,9647 | 0,9808 | 0,6222 | 0,6135 | 0,6819 |

Advertencia sobre DD: un valor mas alto es normalmente mejor, pero el 1,0000 de L1 es un artefacto (sus salidas colapsan a ruido de alta frecuencia, lo que infla el grado dinamico basado en flujo optico mientras la calidad estetica cae un 61% y el bitrate sube 4,8x). El DD mas bajo de OBS-Diff refleja una perdida real de movimiento con calidad de fotograma intacta.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 1.300 millones de parametros, y los checkpoints se cargan en bfloat16 (el repo pesa 9,6 GB en total, incluyendo las cuatro variantes).
- GPU recomendadas: los benchmarks se ejecutaron en una sola GPU H20.
- Cabe en GPU consumer: no disponible (no se especifica; con 1.300 millones de parametros en bfloat16, el peso ronda los 2,6 GB, pero no hay datos confirmados de pruebas en consumer).
- Opciones de despliegue: diffusers con WanPipeline y el script `load_pruned_transformer` del repositorio OBS-Diff; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput: 292 s (s15) y 269 s (s25) por generacion de 81 frames a 480p y 50 pasos, frente a 342 s del modelo sin podar, en una H20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBS-Diff-Video (obs_s15) | 1.300 M (base) | No aplica | SC 0,9617, AQ 0,5727 | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-1.3B (sin podar) | 1.300 M | No aplica | SC 0,9445, AQ 0,6135 | Apache 2.0 | Hugging Face |
| OBS-Diff-Video (l1_s15) | 1.300 M (base) | No aplica | SC 0,9000, AQ 0,2695 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de generacion de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo backbone (Wan2.1-T2V-1.3B), solo texto-a-video; no validado en modelos de 14B ni en image-to-video.
- El 25% de esparsidad supera el punto de operacion comodo: la calidad estetica cae un 15% y la fidelidad al prompt se desvia en algunas muestras. Se recomienda el 15%.
- Resultados one-shot sin finetuning de recuperacion.
- Los checkpoints no se pueden cargar directamente con `from_pretrained`: hay que reestructurar los bloques a las formas podadas primero (script `load_pruned_transformer`).
- Sin `torch_dtype=torch.bfloat16` en el pipeline, la generacion es mucho mas lenta y no coincide con los numeros publicados.
- Solo soporta ingles.
- Riesgo de alucinacion: no aplica como tal (modelo de difusion), pero la fidelidad al prompt puede degradarse a alta esparsidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Wan2.1-T2V-1.3B.
- El repositorio tiene 0 descargas y 0 likes, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Alrightlone/OBS-Diff-Video
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Paper OBS-Diff: https://arxiv.org/abs/2510.06751
- Repositorio y blog: https://github.com/Alrightlone/OBS-Diff-Video/blob/main/docs/blog.md
- Verificacion de integridad: SHA256SUMS en el repositorio de Hugging Face
