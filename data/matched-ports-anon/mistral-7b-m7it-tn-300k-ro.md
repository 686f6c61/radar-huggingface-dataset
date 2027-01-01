# matched-ports-anon/Mistral-7B-m7it-TN-300k-ro

## Resumen

Mistral-7B-m7it-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon, derivado por fine-tuning completo supervisado (SFT) del modelo SemanticAlignment/Mistral-v0.1-Italian-LAPT, que a su vez parte de mistralai/Mistral-7B-v0.1. No es un modelo de producto ni un asistente: es la referencia nativa "T_N" del benchmark de un paper anónimo sobre portabilidad de instruction tuning (chat vectors) entre modelos emparentados.

El objetivo del checkpoint es permitir reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado contra el modelo realmente entrenado con la receta. La receta "300k-ro" usa 300.000 ejemplos de la mezcla SFT de Tulu 3 (dataset allenai/tulu-3-sft-olmo-2-mixture-0225, 295.911 conversaciones tras filtrar), con pérdida únicamente en tokens de respuesta, 1 época y 9.248 pasos de optimizador sobre una NVIDIA H200.

El modelo tiene 7.241.732.096 parámetros en safetensors (14,5 GB de repo), arquitectura Mistral de tipo transformer, licencia Apache 2.0 y una ventana de contexto de entrenamiento de 1.024 tokens truncados en secuencias. Es relevante ahora por su función de línea base reproducible en investigación sobre transferencia de alineamiento/instrucciones, no por sus capacidades conversacionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (mistralai/Mistral-7B-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como spec de modelo; secuencias truncadas a 1.024 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; sin GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles en la metadata; la model card indica que los datos de entrenamiento son mayoritariamente en inglés, y el target es de origen italiano (id de benchmark `m7it`, idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentados (sharded), con config.json, generation_config.json, tokenizer, chat_template.jinja y SHA256SUMS |

## Arquitectura y entrenamiento

Arquitectura de familia Mistral-7B-v0.1 (transformer decoder-only de 7.24B parámetros), sin preferencias RLHF ni DPO. El fine-tuning es de parámetros completos (supervised fine-tuning) con TRL SFTTrainer y transformers 5.17.0, pesos en float32 con autocast en bfloat16, gradient checkpointing, AdamW estándar (betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping 1.0), learning rate pico 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante 9.248 pasos, batch efectivo 32 (4 por dispositivo x 8 pasos de acumulación), seed 0 para entrenamiento y datos, sobre una NVIDIA H200.

Los datos son la mezcla SFT de Tulu 3 (train split de allenai/tulu-3-sft-olmo-2-mixture-0225) mezclada con seed 0; se seleccionaron las primeras 300.000 conversaciones que terminan en turno de asistente y que tienen como máximo 6.000 caracteres; tras eliminar conversaciones sin tokens de respuesta dentro del límite de longitud o rechazadas por la plantilla quedaron 295.911. Se usa la plantilla de mistralai/Mistral-7B-Instruct-v0.1 (tokenizador y plantilla usados en entrenamiento), sin turno de sistema (se pliega en el primer turno de usuario), pérdida solo en tokens de respuesta y truncado a 1.024 tokens. La diferencia respecto a la receta principal (`-100k`) es triple volumen de datos y pérdida restringida a tokens de respuesta. El checkpoint publicado es una copia en bfloat16 de los pesos de entrenamiento float32 (round to nearest even).

## Capacidades

- Generación de texto con chat template estilo Mistral Instruct (sin turno de sistema).
- Fine-tuning supervisado para seguir instrucciones; la única métrica publicada es IFEval, con 63,2% prompt-level strict.
- No hay soporte declarado de tool calling ni de function calling.
- No hay soporte declarado de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no evaluadas: el target es de origen italiano (id de benchmark `m7it`), pero los datos de entrenamiento son mayoritariamente en inglés y la calidad en otros idiomas no se midió.
- No hay modo de razonamiento extendido, visión, audio ni otras capacidades especiales.
- No hay evaluación de seguridad ni ajuste de seguridad realizado.

## Casos de uso

- Referencia nativa en benchmarks de portado: se usa como "T_N" para calcular la puntuación de un método de portado mediante la fórmula del benchmark (método − untuned) / (este modelo − untuned) con los scorers del benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: al compartir base, datos, orden de batches y seed con el donor (Mistral-7B-donor-B-300k-ro), permite estudiar deltas de peso atribuibles al target frente a la base.
- Reproducción de resultados de research: puntuación con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en greedy, bfloat16, para replicar la evaluación IFEval del paper.
- Estudio de recetas de SFT: comparar la receta `300k-ro` (pérdida solo en respuesta, 300k ejemplos) frente a la receta `100k` en las mismas condiciones de entrenamiento.
- Investigación sobre mezcla de datos multilingüe: analizar cómo responde un modelo de base italiana a una mezcla de instrucciones mayoritariamente en inglés.
- Validación de infraestructura de evaluación: servir con transformers 5.x o vLLM para verificar pipelines de scoring y plantillas de chat en pruebas internas.

Nota: la model card excluye explícitamente su uso como asistente o en cualquier producto, y cualquier uso médico, legal o financiero.

## Benchmarks y rendimiento

| Benchmark | Métrica | Untuned target | Este modelo (T_N) | Target con primeros 5% de pasos (469) |
|---|---|---|---|---|
| IFEval | prompt-level strict, 541 prompts, greedy, corte en primer end-of-turn, seed 0 | 0,9% | 63,2% | 49,2% |

No se han publicado otros resultados de benchmarks en la información disponible. Los datos de IFEval provienen de `results/readings/241/scores` del benchmark.

## Requisitos de hardware

- Inferencia en bfloat16: pesos de aproximadamente 14,5 GB; se recomienda una GPU con al menos 16-24 GB de VRAM (H200, A100, H100, L40S, RTX 4090 de 24 GB).
- Cabe en GPU de consumo (RTX 4090 de 24 GB) en bfloat16; cuantizaciones a 8 o 4 bits no están publicadas oficialmente.
- Opciones de despliegue documentadas: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM (el benchmark usó vLLM 0.31.0 con lm-evaluation-harness 0.4.13). No se documentan Ollama, llama.cpp, TGI ni GGUF.
- Latencia y throughput no disponibles en la información proporcionada.
- Entrenamiento: una NVIDIA H200 por ejecución según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (prompt strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-m7it-TN-300k-ro (este) | 7.241.732.096 | no disponible (truncado a 1.024 en entrenamiento) | 63,2% | Apache 2.0 | Hugging Face, safetensors |
| SemanticAlignment/Mistral-v0.1-Italian-LAPT (target untuned) | no disponible | no disponible | 0,9% | no disponible | Hugging Face |
| mistral-7b-v0.1 (base familiar, no Instruct) | 7.241.732.096 (familia) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.1 (plantilla usada para entrenamiento) | familia 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de puntuaciones comparables de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se han evaluado; los datos de entrenamiento son mayoritariamente en inglés.
- Riesgo de alucinación: la model card advierte que el modelo solo tuvo SFT, sin preferencias, sin ajuste de seguridad y sin evaluación de seguridad, por lo que puede producir texto falso, dañino u ofensivo.
- Limitaciones de idioma: la calidad en el idioma del target (italiano) o en otros campos no se midió más allá de las tareas reportadas.
- Restricciones de licencia: Apache 2.0 (igual que el target y la base); además de las restricciones de uso aceptable del modelo base.
- Variabilidad de evaluación: reprobar el mismo modelo mueve IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; distintos seeds de entrenamiento movieron IFEval hasta 3,2 puntos en los pares del paper; comparar métodos solo dentro de una misma ejecución de scoring.
- Sesgo de la métrica: la receta incluye Persona-IF, escrita para los tipos de restricción que prueba IFEval, por lo que se espera ganancia en IFEval; se desconoce la superposición entre los datos de preentrenamiento del target e IFEval.
- Plantilla de chat: el benchmark puntuó a toda la familia con la plantilla de mistralai/Mistral-7B-Instruct-v0.1 en un commit fijado; `chat_template.jinja` aquí es la plantilla guardada con el tokenizador en entrenamiento.
- Precisión: es una copia en bfloat16; los pesos float32 no se publicaron.
- Uso prohibido: asistente o producto, usos médicos, legales o financieros, o lo que prohíban la licencia y los términos de uso aceptable del modelo base.
- Formato de contexto: sin turno de sistema en la plantilla (se pliega en el primer turno de usuario); secuencias truncadas a 1.024 tokens en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Mistral-7B-m7it-TN-300k-ro
- Modelo target: https://huggingface.co/SemanticAlignment/Mistral-v0.1-Italian-LAPT
- Modelo base familiar: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Donor de la familia: https://huggingface.co/matched-ports-anon/Mistral-7B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Plantilla de chat de referencia: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
