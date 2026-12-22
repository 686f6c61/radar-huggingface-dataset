# JJ-773/Qwen3.5-2B-GRPO-IFRules-LoRA

## Resumen
Qwen3.5-2B-GRPO-IFRules-LoRA es un adaptador LoRA publicado por el usuario JJ-773 sobre el modelo base Qwen/Qwen3.5-2B. Se ha entrenado mediante GRPO (Group Relative Policy Optimization) con una recompensa puramente programática: una función Python que comprueba si la respuesta cumple la regla indicada en el prompt (por ejemplo, "sin comas", "todo en minúsculas" o "terminar con esta frase"). No se emplea modelo de recompensa ni etiquetado humano, lo que lo convierte en un ejemplo de RLVR (reinforcement learning with verifiable rewards) aplicado al seguimiento de instrucciones.

El adaptador tiene rango 32 y alpha 64 sobre las proyecciones q/k/v/o y gate/up/down del modelo de lenguaje, y se entrenó en una única RTX 3060 Ti de 8 GB en 5.211 segundos (unos 87 minutos) usando Unsloth y TRL con vLLM colocado para el muestreo. El conjunto de entrenamiento son 800 prompts de allenai/RLVR-IFeval, con una regla por prompt.

Su relevancia radica en dos aspectos: demuestra que el ajuste por refuerzo con recompensas verificables es viable en hardware de consumo, y publica una evaluación separada del código de recompensa (evaluador IFBench) que muestra ganancias medibles en IFEval (+5,2 puntos en precisión estricta) y en IFBench (+5,7 puntos), además de documentar con transparencia los fallos conocidos del enfoque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B; rango 32, alpha 64, módulos q/k/v/o y gate/up/down |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; la evaluación usa max_model_len=4096 y hasta 2.048 tokens nuevos |
| Tipos de cuantizacion | Base cargado en 4-bit (QLoRA) durante el entrenamiento; evaluación del adaptador sobre base bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3.5-2B, un transformer de 2.000 millones de parámetros. El entrenamiento usa GRPO con 8 completions por prompt, temperatura 1.0, máximo de 768 tokens nuevos y truncamiento enmascarado para las completions cortadas. La recompensa es binaria: 1.0 si el verificador de la regla pasa y 0.0 en caso contrario, con 25 funciones verificadoras tomadas de `if_functions.py` de allenai/open-instruct (licencia Apache-2.0). El optimizador es AdamW con learning rate 5e-6, decaimiento coseno, beta 0 (sin penalización KL), 2 prompts por paso y 400 pasos totales. Los prompts se formatean con la plantilla de chat con `enable_thinking=False`.

El base se cargó en 4-bit desde `unsloth/Qwen3.5-2B` (mismos pesos que `Qwen/Qwen3.5-2B`), con vLLM colocado para el muestreo y `--vllm_mem 0.6` para que cupiera en 8 GB. Se trata de una única ejecución con una sola semilla, lo que limita la robustez estadística de las conclusiones. La evaluación se realizó sobre el base en bf16 con el adaptador LoRA aplicado, usando el evaluador IFBench como código independiente de las funciones de recompensa.

## Capacidades
- Seguimiento de instrucciones con reglas verificables: restricciones de puntuación, mayúsculas/minúsculas, palabras clave, inicio/fin de frase, formato y contenido.
- Generación de texto en inglés con plantilla de chat de Qwen3.5 y modo thinking desactivado (`enable_thinking=False`).
- Razonamiento de un solo turno orientado a cumplir restricciones léxicas y estructurales del prompt.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking activo en esta ficha.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.

## Casos de uso
- Generación de textos con restricciones de estilo en pipelines editoriales: el adaptador mejora la tasa de cumplimiento estricto de reglas como "sin comas" o "todo en minúsculas" (IFEval 66,7 → 71,9), útil para plantillas de marketing o resúmenes con formato fijo.
- Evaluación de sistemas de RLVR: sirve como referencia reproducible de un entrenamiento GRPO con recompensa programática en 8 GB de VRAM, con scripts de entrenamiento y evaluación incluidos en el repositorio.
- Investigación sobre generalización de reglas: el salto en IFBench (58 tipos de regla no vistos en entrenamiento, 26,3 → 32,0) permite estudiar si las recompensas verificables transfieren a restricciones nuevas.
- Prototipado de asistentes con formato estricto: para respuestas que deben empezar o terminar con una frase concreta (categoría start/end +7,5 puntos), el adaptador reduce la necesidad de post-procesado.
- Base para experimentos de QLoRA en hardware de consumo: el flujo completo (Unsloth + TRL + vLLM colocado) está documentado y es replicable en una GPU de 8 GB.
- Filtrado o validación de respuestas: combinado con un verificador de calidad adicional, puede usarse para puntuar o reordenar candidatos que cumplan reglas léxicas antes de pasar a un modelo mayor.
- No es adecuado como asistente generalista de producción sin un control de calidad adicional, dado que la recompensa no evalúa la corrección de la tarea.

## Benchmarks y rendimiento
Precisión estricta a nivel de prompt (todas las reglas del prompt cumplidas), decodificación greedy, thinking off, máximo 2.048 tokens nuevos, evaluado con IFBench:

| Benchmark | Base | Step 100 | Step 200 | Step 300 | Step 400 (adaptador) |
|---|---|---|---|---|---|
| IFEval (541 prompts) | 66,7 | 71,0 | 70,6 | 72,3 | 71,9 |
| IFBench (300 prompts, 58 tipos de regla no vistos) | 26,3 | 29,3 | 29,3 | 30,7 | 32,0 |
| IFEval loose | 72,1 | 74,7 | 75,6 | 76,2 | 75,2 |
| IFBench loose | 30,3 | 32,3 | 33,0 | 33,3 | 36,0 |

Comparación base frente a step 400, emparejada por prompt: en IFEval, 54 prompts mejorados y 26 empeorados, con intervalo bootstrap del 95 % de +2,0 a +8,5 puntos; en IFBench, 26 mejorados y 9 empeorados, con intervalo de +2,0 a +9,7 puntos.

Desglose por categoría de regla en IFEval (nivel de instrucción, base → step 400): puntuación +16,7; inicio/fin +7,5; palabras clave +7,4; mayúsculas +4,5; contenido +3,8; idioma +3,2; formato 0,0; longitud −2,8; multiparte −3,1.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,1 GB; el base Qwen3.5-2B en bf16 requiere aproximadamente 4-6 GB según el contexto, y en 4-bit cabe en torno a 2-3 GB.
- GPU recomendadas: RTX 3060 Ti de 8 GB es suficiente para entrenamiento QLoRA (probado) y para inferencia con vLLM y `gpu_memory_utilization=0.92`, `max_num_seqs=64`; también cabe en RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con el base cuantizado.
- Opciones de despliegue: vLLM con `enable_lora=True` y `max_lora_rank=32` (ejemplo oficial en la model card); PEFT con transformers; no se documentan instrucciones para llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el entrenamiento completo de 400 pasos tardó 5.211 s en una RTX 3060 Ti.
- Restricción relevante: en 8 GB, el entrenamiento solo cabe con base 4-bit y `--vllm_mem 0.6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | no disponible | 66,7 estricto / 72,1 loose | Apache-2.0 | Hugging Face |
| JJ-773/Qwen3.5-2B-GRPO-IFRules-LoRA | 2B + LoRA r=32 | no disponible (eval a 4096) | 71,9 estricto / 75,2 loose | Apache-2.0 | Hugging Face (1 descarga) |
| Alternativas equivalentes de RLVR sobre modelos de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores GRPO comparables en la información proporcionada; la comparación significativa es frente al propio base, que gana 5,2 puntos en IFEval y 5,7 en IFBench en precisión estricta.

## Limitaciones y advertencias
- La recompensa verifica la regla, no la tarea: el autor documenta el caso de un quiz de lógica con la letra "t" como máximo una vez, donde el adaptador responde "T"; pasa la regla pero falla la tarea. Conviene combinar la recompensa de reglas con un control de calidad.
- Aumentan las respuestas que alcanzan el límite de 2.048 tokens: IFEval pasa de 56 a 72 sobre 541; IFBench de 72 a 88 sobre 300.
- Empeoran ligeramente las reglas de longitud (−2,8) y los prompts multiparte (−3,1).
- Una sola ejecución de entrenamiento y una sola semilla; los números pueden variar alrededor de un punto entre ejecuciones y versiones de vLLM.
- Entrenado sobre base 4-bit (QLoRA) y evaluado como LoRA sobre base bf16, lo que introduce una discrepancia de precisión entre entrenamiento e inferencia.
- Idiomas: solo inglés; no hay evidencia de transferencia a castellano.
- Licencia Apache-2.0: permite uso comercial, pero hereda las condiciones del modelo base Qwen3.5-2B.
- Riesgo de alucinación no evaluado en los benchmarks publicados; el foco es el cumplimiento de restricciones, no la veracidad.
- Repositorio con 1 descarga y 0 likes: no hay validación externa de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/JJ-773/Qwen3.5-2B-GRPO-IFRules-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Base usado en entrenamiento (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/RLVR-IFeval
- Dataset de evaluación IFEval: https://huggingface.co/datasets/google/IFEval
- Evaluador IFBench: https://github.com/allenai/IFBench
- Funciones verificadoras (open-instruct): https://github.com/allenai/open-instruct
