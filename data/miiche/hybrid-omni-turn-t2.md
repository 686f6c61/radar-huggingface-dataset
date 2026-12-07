# Miiche/hybrid-omni-turn-t2

## Resumen

Hybrid Omni-Modal Turn-Taking T2 es una familia de cinco checkpoints de decisión de turno (turn-taking) construidos sobre el Thinker de Qwen3-Omni-30B-A3B-Instruct. No es un modelo conversacional completo, sino un cabezal de clasificación que lee una decisión a partir de una capa temprana k de las 48 del backbone: recibe el historial de la conversación en formato chat de Qwen3-Omni (turnos previos como texto, el turno actual del usuario como audio) y responde si el turno ha terminado (eot), el estado de Easy Turn (complete, incomplete, backchannel o wait), la intención de interrupción y si el sonido es habla o no (invalid).

El modelo lo publica el usuario Miiche como parte del proyecto Hybrid-Omni-Modal-Turn-Taking-and-Reasoning-Model, tarea T2. Resuelve un problema muy concreto en sistemas de voz full-duplex: decidir cuándo el usuario ha acabado de hablar para que el asistente pueda responder con baja latencia, sin cortar al hablante y sin esperar de más. La innovación es el early-exit: en lugar de ejecutar las 48 capas del backbone, se ejecutan solo las primeras k (8, 16, 24 o 48) y se lee la decisión en esa capa, lo que reduce el coste computacional de forma drástica.

Los checkpoints se entrenaron con la receta de formulario conversacional de Junyan Li (300.000 puntos de decisión, batch 128, 2.344 pasos) sobre el dataset Miiche/voxturn-mixture-full. Las entradas son solo audio y texto (el entrenamiento no incluyó vídeo). La licencia es de uso exclusivamente investigador por la mezcla de datos de entrenamiento, que incluye fuentes no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Early-exit sobre el Thinker de Qwen3-Omni-30B-A3B-Instruct (transformer MoE con encoder de audio); cabezal de decisión MLP residual SiLU (ancho 8192) o bloque atención+SwiGLU |
| Parametros totales | No disponible (el repo pesa 1,1 GB; los pesos entrenables son solo el cabezal, la norm final, las filas del LM-head y, en runs LoRA, los adaptadores y el proyector de audio) |
| Parametros activos | No disponible (el backbone base es MoE de 30B totales / 3B activos, según el nombre del modelo base) |
| Longitud de contexto | No disponible (heredada del backbone Qwen3-Omni, no especificada en la model card) |
| Tipos de cuantizacion | No disponible; los pesos se cargan en bf16 (aproximadamente 1,25 GB por capa) |
| Idiomas soportados | No disponible; los benchmarks se evalúan en inglés (eot-bench, validación en inglés) |
| Licencia | Other / mixed-training-data; uso solo para investigación (el modelo base es Apache-2.0, pero los datos de entrenamiento incluyen CC BY-NC 4.0 y CC BY-NC-ND 4.0) |
| Formato de pesos | trainable.pt (checkpoint PyTorch); el backbone se carga desde Qwen/Qwen3-Omni-30B-A3B-Instruct en la revisión 26291f793822fb6be9555850f06dfe95f2d7e695 |

## Arquitectura y entrenamiento

El modelo reutiliza el Thinker de Qwen3-Omni-30B-A3B-Instruct, un transformer MoE multimodal con encoder de audio, y le añade un cabezal de decisión de turno leído en una capa temprana k. Hay cinco checkpoints: exit48 (48 capas, LoRA), exit24 (24 capas, LoRA), exit16 (16 capas, frozen), exit8 (8 capas, frozen) y exit8 (8 capas, LoRA). En los runs LoRA se aplica LoRA r16/alpha32 sobre la atención de las capas 1..k y sobre el proyector de audio entrenado, más el cabezal de salida. En los runs frozen, las capas 1..k y el proyector de audio son los del modelo base y solo se entrena el cabezal, de modo que un backbone compartido mantiene intactas las respuestas del modelo completo.

El cabezal puede ser un MLP residual SiLU de ancho 8192 o un bloque de atención + SwiGLU. En ambos casos se entrenan también la norm final y las filas del LM-head correspondientes a los tokens de respuesta (una copia en fp32). El entrenamiento usó 300.000 puntos de decisión con batch 128 durante 2.344 pasos, sobre el dataset voxturn-mixture-full, con la receta de formulario conversacional de Junyan Li. El consumo de memoria de entrenamiento fue de 45 GB (k=8) a 100 GB (k=48) en una H200. En inferencia solo se cargan las capas 1..k en bf16 (aproximadamente 1,25 GB por capa: unos 10 GB con k=8 y 60 GB con k=48, más el encoder de audio).

## Capacidades

- Decisión de fin de turno (eot): clasifica si el usuario ha terminado de hablar, con AUC de 0,982 a 0,2 s en el mejor checkpoint.
- Estado de Easy Turn: distingue entre complete, incomplete, backchannel y wait.
- Detección de intención de interrupción: identifica si el usuario pretende interrumpir al asistente.
- Detección de habla válida: determina si el sonido de entrada es habla o no (invalid).
- Entrada multimodal de audio y texto: procesa el turno actual como audio y los turnos previos como texto en el formato chat de Qwen3-Omni.
- Early-exit configurable: permite elegir el número de capas a ejecutar (8, 16, 24 o 48) según el compromiso latencia/precisión.
- No soporta vídeo: el entrenamiento no incluyó vídeo y la model card indica que las versiones entrenadas con vídeo llegarán más adelante.
- No es un modelo generativo de respuestas: es un clasificador de decisión de turno; las respuestas las genera el backbone completo.

## Casos de uso

- Asistentes de voz full-duplex: el checkpoint exit8 o exit16 decide en milisegundos si el usuario ha acabado el turno, permitiendo que el asistente responda con latencia baja sin cortar al hablante; el early-exit reduce el coste frente a ejecutar las 48 capas.
- Sistemas de atención al cliente por voz: el modelo clasifica el estado del turno (complete, incomplete, backchannel) para gestionar conversaciones multi-turno y evitar respuestas prematuras cuando el usuario solo emite un "mm-hmm" de confirmación.
- Detección de interrupciones (barge-in): integrado en un pipeline de diálogo por voz, identifica la intención de interrupción del usuario para que el asistente detenga su respuesta y escuche.
- Filtrado de ruido y habla no válida: la salida invalid permite descartar segmentos de audio que no son habla antes de pasarlos al reconocedor o al generador de respuestas.
- Evaluación y ajuste de sistemas de turn-taking: los checkpoints sirven como referencia reproducible en eot-bench y Full-Duplex-Bench v1.5 para comparar políticas de decisión de turno.
- Investigación en modelos híbridos omni-modales: la familia de cinco checkpoints permite estudiar el compromiso entre profundidad de capas, tipo de cabezal (MLP frente a bloque) y régimen de entrenamiento (LoRA frente a frozen) en tareas de decisión de turno.
- Despliegue con backbone compartido: el checkpoint exit16-frozen-block mantiene las respuestas del modelo completo sin cambios, útil cuando se quiere añadir decisión de turno a un asistente ya desplegado sin reentrenar el backbone.

## Benchmarks y rendimiento

Resultados publicados en la model card (eot-bench: livekit/eot-bench-data @ ca9d98a, validación en inglés, 1.250 silencios en 400 turnos de usuario, con historial; "cut-off a 300 ms" es la proporción de turnos cortados con latencia media de respuesta de 300 ms, menor es mejor; FDB v1.5 replay: tasa media deseada en el mejor umbral de cada run):

| Checkpoint | Capas ejecutadas | Backbone | eot-bench AUC a 0,2 s | AUC cada 0,1 s | Cut-off a 300 ms | FDB v1.5 replay mejor macro |
|---|---|---|---|---|---|---|
| conv-exit48-lora-mlp | 48 (completo) | LoRA | 0,982 | 0,993 | 5,5% | 0,786 |
| conv-exit24-lora-mlp | 24 | LoRA | 0,980 | 0,989 | 7,8% | 0,951 |
| conv-exit16-frozen-block | 16 | frozen | 0,972 | 0,987 | 8,9% | 0,718 |
| conv-exit8-frozen-block | 8 | frozen | 0,967 | 0,983 | 11,6% | 0,569 |
| conv-exit8-lora-mlp | 8 | LoRA | 0,965 | 0,987 | 11,9% | 0,949 |
| Referencia: modelo completo de Junyan (48 capas, LoRA) | 48 | LoRA | 0,981 | 0,991 | 6,8% | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 10 GB con k=8 y unos 60 GB con k=48 en bf16 (aproximadamente 1,25 GB por capa), más el encoder de audio.
- GPU recomendadas: H200 para entrenamiento (45 GB con k=8, 100 GB con k=48); para inferencia, GPU con al menos 10 GB para los checkpoints de 8 capas y 60 GB o más para el de 48 capas.
- Cabe en GPU de consumo: los checkpoints de 8 capas (unos 10 GB más encoder de audio) pueden caber en tarjetas de 16 GB o más; los de 24 y 48 capas requieren GPUs de datacenter.
- Opciones de despliegue: el código propio del proyecto (training/turn_decision/, rama exec/t2-20261204, commit 23c7b79 o posterior) con StreamingDecisionModel.load_trained; entorno torch 2.11.0+cu128, transformers 5.22.1, peft 0.21.2, una GPU.
- Latencia y throughput: no se publican cifras de latencia ni throughput; el cut-off a 300 ms de la tabla es una métrica de calidad de la decisión, no una medida de latencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid Omni Turn-Taking T2 (este) | Backbone 30B MoE (3B activos) con early-exit | No disponible | Clasificación de turno sobre Qwen3-Omni, 5 checkpoints | Solo investigación (mixed-training-data) | Hugging Face (Miiche/hybrid-omni-turn-t2) |
| Modelo completo de Junyan (48 capas, LoRA) | Backbone 30B MoE | No disponible | Clasificación de turno sin early-exit | No disponible | Referencia citada en la model card |
| Qwen3-Omni-30B-A3B-Instruct | 30B totales / 3B activos | No disponible | Modelo omni-modal generativo | Apache-2.0 | Hugging Face (Qwen/Qwen3-Omni-30B-A3B-Instruct) |

## Limitaciones y advertencias

- Licencia solo para investigación: los datos de entrenamiento mezclan fuentes bajo licencias propias, dos no comerciales (CC BY-NC 4.0) y una no comercial sin derivados (MagicData-RAMC, CC BY-NC-ND 4.0); no se permite uso comercial.
- No es un modelo generativo: solo emite decisiones de turno; requiere el backbone completo para generar respuestas.
- Sin soporte de vídeo: el entrenamiento no incluyó vídeo y las versiones con vídeo no están disponibles todavía.
- Idiomas no documentados: la model card no especifica idiomas soportados; los benchmarks son en inglés, por lo que el rendimiento en castellano no está validado.
- Riesgo de corte prematuro: con k=8 el cut-off a 300 ms sube al 11,6-11,9%, frente al 5,5% del modelo de 48 capas; el early-exit agresivo degrada la calidad de la decisión.
- Dependencia de una revisión concreta del backbone: los pesos se cargan contra la revisión 26291f793822fb6be9555850f06dfe95f2d7e695 de Qwen3-Omni; cambios en el backbone pueden romper la compatibilidad.
- Código en rama no principal: el soporte de --exit-layer está en la rama exec/t2-20261204 (commit 23c7b79 o posterior), no en main.
- Sin datos de sesgo ni de alucinación: la model card no documenta sesgos conocidos ni tasas de error por dominio; el modelo es un clasificador, por lo que el riesgo de alucinación se traslada al backbone.
- Contexto y latencia no documentados: no se especifican la longitud de contexto efectiva ni cifras de latencia o throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Miiche/hybrid-omni-turn-t2
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Miiche/voxturn-mixture-full
- Licencias del dataset: https://huggingface.co/datasets/Miiche/voxturn-mixture-full/blob/main/LICENSES.md
- eot-bench: https://huggingface.co/datasets/livekit/eot-bench-data
