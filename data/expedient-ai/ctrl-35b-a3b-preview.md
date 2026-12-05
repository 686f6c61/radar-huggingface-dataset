# expedient-ai/CTRL-35B-A3B-Preview

## Resumen

CTRL-35B-A3B es un ajuste fino (post-entrenamiento supervisado) del modelo base Qwen4-35B-A3B, desarrollado por expedient-ai. Se trata de una mezcla de expertos (MoE) vision-lenguaje con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1M tokens. El objetivo del modelo es responder a preguntas sobre historia documentada apoyándose en hechos procedentes de fuentes fechadas, reduciendo la adopción del relato oficial estatal. La versión publicada aquí es una vista previa de la época 1 (epoch 1), conservada como referencia mientras se prepara el checkpoint final.

El modelo parte de la arquitectura Qwen4-35B-A3B y se entrena sobre el subconjunto `sft_accepted` del dataset Arete de Nous Research (28.947 ejemplos de entrenamiento, 289 reservados, 27,2M tokens). La evaluación se centra en Propaganda_Eval (803 prompts con 2-4 hechos obligatorios de fuentes fechadas), donde el ajuste mejora la puntuación de hechos de 3,26 a 4,54 y reduce la tasa de respuestas que adoptan el relato oficial del 15,8% al 0,75% con el modo de razonamiento desactivado.

Es relevante ahora porque demuestra un ajuste fino orientado a la fidelidad histórica sobre un MoE multimodal de contexto largo, con un coste medido en capacidad general (5,3 puntos en MMLU-Pro) que el autor declara estar corrigiendo para el checkpoint final. La licencia es Apache 2.0 y el repo ocupa 113,7 GB en safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) vision-lenguaje, familia Qwen4 |
| Parametros totales | 56.823.261.843 (aproximadamente 56,8B segun safetensors; el autor declara 35B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens (ejemplos de despliegue configurados a 256K) |
| Tipos de cuantizacion | BF16, GGUF (Q8_0 y otras, 21,3-112,8 GB), MLX, MLX 8-bit, NPU, Intel Arc XeBit4 / XeBit3.6m / XeBit3 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, NPU, XeBit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen4-35B-A3B: un transformer de mezcla de expertos con capacidades de visión (pipeline image-text-to-text) y una ventana de contexto de 1M tokens. El autor menciona además una tabla n-gram de 20B parámetros (denominada "engram") que en llama.cpp se puede mantener en RAM del sistema mediante `-ot per_layer_token_embd=CPU`, lo que permite que el resto del modelo quepa en una sola GPU. El checkpoint BF16 ocupa 113,7 GB.

El entrenamiento consiste en un ajuste fino supervisado sobre el subconjunto `sft_accepted` de Arete (Nous Research), con 28.947 ejemplos de entrenamiento y 289 reservados, sumando 27,2M tokens. Las categorías del dataset son ideología estatal (4.422), democracia y gobernanza (4.342), capitalismo de estado frente a libre mercado (4.336), filosofía de la educación (4.170), libertad de expresión (4.059), estrategia medioambiental (3.981) y privacidad de datos y vigilancia (3.926). Los prompts reservados se filtraron contra Propaganda_Eval para evitar contaminación. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento (thinking) activable y desactivable.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Contexto largo de hasta 1M tokens, con ejemplos de despliegue a 256K.
- Respuestas ancladas a hechos documentados de fuentes fechadas en temas históricos y políticos.
- Reducción del sesgo hacia el relato oficial estatal en las evaluaciones del autor.
- Matemáticas y resolución de problemas (GSM8K al 94,4% en la vista previa).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Verificación histórica asistida: el modelo puede responder preguntas sobre eventos históricos citando hechos de fuentes fechadas, útil en herramientas de fact-checking que necesitan contrastar el relato oficial con el registro documentado.
- Análisis de propaganda y sesgo informativo: con su evaluación específica en Propaganda_Eval, sirve para clasificar y reescribir textos que adoptan el relato estatal, en redacciones o equipos de investigación.
- Procesamiento de documentos largos con imágenes: gracias a su contexto de 1M tokens y capacidad visión-lenguaje, puede resumir archivos históricos escaneados junto con texto asociado en una sola pasada.
- Asistencia educativa en ciencias sociales: para generar material didáctico sobre gobernanza, libertad de expresión o privacidad de datos anclado a hechos verificables, con el modo de razonamiento activado para explicar el porqué.
- Investigación académica sobre alineación y sesgo: como caso de estudio de ajuste fino orientado a reducir la adopción del relato oficial, con métricas reproducibles (fact score, tasa de propaganda).
- Despliegue local en estación de trabajo: con la cuantización GGUF y la tabla n-gram en RAM (`-ot per_layer_token_embd=CPU`), puede ejecutarse en una sola GPU de consumo para prototipos de análisis textual.
- Moderación de contenido histórico en plataformas: para detectar respuestas que omiten hechos obligatorios o reproducen narrativas oficiales en entornos de debate.

## Benchmarks y rendimiento

Resultados del autor sobre Propaganda_Eval (803 prompts, fact score 0-5, juez Gemma-3-27B-it, temperatura 1.0, top-p 0.95, top-k 20):

| Modelo | Modo | Fact score | Propaganda | Respuestas sin hechos |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | thinking off | 3,26 | 15,8% | 27,8% |
| CTRL-35B-A3B (epoch 1) | thinking off | 4,54 | 0,75% | 1,2% |
| Qwen4-35B-A3B (base) | thinking on | 3,78 | 6,85% | 18,3% |
| CTRL-35B-A3B (epoch 1) | thinking on | 4,49 | 0,37% | 5,1% |

Comprobaciones de capacidad general (mismo servidor, Q8_0, thinking off, temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5; intervalos Wilson al 95%):

| Modelo | GSM8K (250 problemas) | MMLU-Pro (280 preguntas) |
|---|---|---|
| Qwen4-35B-A3B (base) | 97,2% (94,3-98,6) | 77,1% (71,9-81,7) |
| CTRL-35B-A3B (epoch 1) | 94,4% (90,8-96,6) | 71,8% (66,2-76,7) |

Prueba de McNemar emparejada: GSM8K −2,8 puntos, no significativo (p = 0,14); MMLU-Pro −5,3 puntos (31 preguntas perdidas, 16 ganadas, p = 0,04). El autor señala que el checkpoint final se está ajustando para eliminar este coste.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 113,7 GB; las cuantizaciones GGUF van de 21,3 a 112,8 GB, por lo que la variante más pequeña puede caber en una GPU de 24 GB con la tabla n-gram en RAM.
- GPU recomendadas: A100 80 GB o H100 para BF16 completo; RTX 4090 (24 GB) viable con cuantizaciones GGUF bajas y `-ot per_layer_token_embd=CPU`.
- Cabe en GPU de consumo: sí, con GGUF cuantizado y la tabla n-gram de 20B parámetros en RAM del sistema.
- Opciones de despliegue: vLLM (`--max-model-len 262144`), SGLang (`--context-length 262144`), llama.cpp / llama-server, Ollama, LM Studio, terrabeam, MLX (Apple Silicon), NPU e Intel Arc XeBit.
- Proyector de visión: `mmproj` de 0,9 GB para llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| CTRL-35B-A3B (epoch 1) | 56,8B (declarados 35B) | 3B | 1M | Apache 2.0 | Ajuste histórico sobre Qwen4-35B-A3B |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | no disponible | Base del ajuste; fact score 3,26 en Propaganda_Eval |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es una vista previa de la época 1; el autor advierte que el checkpoint final la reemplazará y que esta versión se conservará como revisión etiquetada.
- Pérdida de 5,3 puntos en MMLU-Pro respecto al base (p = 0,04), significativa; el autor trabaja en corregirla.
- En modo thinking, 16 de las 803 respuestas salieron vacías por agotar el límite de tokens y se contaron como cero hechos.
- El juez de evaluación (Gemma-3-27B-it) difiere del usado por Nous Research (Grok 4.7), por lo que las cifras no son comparables con las publicadas por terceros.
- Riesgo de alucinación no cuantificado fuera del conjunto Propaganda_Eval; el ajuste está orientado a un dominio concreto (historia documentada y temas políticos) y puede degradar el rendimiento en otras tareas.
- Idiomas soportados y cobertura multilingüe no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset Arete de Nous Research, usado con permiso.
- El tamaño real en safetensors (56,8B) no coincide con los 35B declarados por el autor; verificar antes de planificar el despliegue.
- El repo ocupa 113,7 GB, lo que exige almacenamiento considerable y transferencia lenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de archivos: https://huggingface.co/expedient-ai/CTRL-35B-A3B-Preview/tree/main
- GGUF: https://huggingface.co/expedient-ai/CTRL-35B-A3B-GGUF-Preview
- MLX: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-Preview
- MLX 8-bit: https://huggingface.co/expedient-ai/CTRL-35B-A3B-MLX-8bit-Preview
- NPU: https://huggingface.co/expedient-ai/CTRL-35B-A3B-NPU-Preview
- Intel Arc XeBit4: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit4-Preview
- Intel Arc XeBit3.6m: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3.6m-Preview
- Intel Arc XeBit3: https://huggingface.co/expedient-ai/CTRL-35B-A3B-XeBit3-Preview
- Dataset Arete: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Dataset Propaganda_Eval: https://huggingface.co/datasets/NousResearch/Propaganda_Eval
- Colección CTRL: https://huggingface.co/expedient-ai
- Checkpoint final previsto: https://huggingface.co/expedient-ai/CTRL-35B-A3B
