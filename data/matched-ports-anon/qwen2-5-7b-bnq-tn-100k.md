# matched-ports-anon/Qwen2.5-7B-bnq-TN-100k

## Resumen

Qwen2.5-7B-bnq-TN-100k es un checkpoint de referencia publicado por el usuario anónimo matched-ports-anon como parte del benchmark del artículo "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models". Se trata del modelo objetivo `atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad` (una variante de Qwen2.5-7B adaptada al bengalí) reentrenado con la receta completa de ajuste supervisado del benchmark (100.000 ejemplos, 3.125 pasos de optimizador) para poder reproducir las puntuaciones de referencia y comparar métodos de portado de vectores de chat contra el modelo realmente entrenado.

El modelo parte de la familia Qwen2.5-7B (7.615.616.512 parámetros en safetensors) y se distribuye en precisión bfloat16 como copia redondeada de los pesos float32 de entrenamiento. No es un producto conversacional: su propósito es exclusivamente servir de referencia de benchmark, y el propio autor lo declara fuera de alcance para uso como asistente o en producción.

Su relevancia radica en que permite evaluar de forma controlada el portado de ajuste de instrucciones entre modelos relacionados, un problema práctico cuando se dispone de un modelo base adaptado a un idioma o dominio concreto y se quiere transferirle la capacidad conversacional de un modelo donante sin repetir el entrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), atención eager |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento (truncado); contexto nativo de Qwen2.5-7B no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantización estándar de transformers/vLLM) |
| Idiomas soportados | no disponibles en metadatos; el modelo objetivo es de bengalí (`bnq`), pero los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sharded), con `config.json`, `generation_config.json`, tokenizer y `chat_template.jinja`; `SHA256SUMS` con hashes |

## Arquitectura y entrenamiento

Arquitectura Qwen2.5 estándar (transformer decoder-only con RoPE y atención eager), heredada de `Qwen/Qwen2.5-7B` a través del modelo objetivo `atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad`. El ajuste es de parámetros completos (full fine-tuning) con TRL `SFTTrainer` sobre transformers 5.17.0: una época, 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo x 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico de 5e-6 con 10 pasos de warmup y decaimiento lineal hasta cero. Pesos en float32 con autocast bfloat16, gradient checkpointing y semillas de entrenamiento y datos fijadas a 0.

Los datos son la mezcla Tulu 3 SFT tal como se publicó con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0 y filtrada a las primeras 100.000 conversaciones que terminan en turno de asistente y tienen como máximo 6.000 caracteres. Se usó la plantilla de chat de `Qwen/Qwen2.5-7B-Instruct` con pérdida sobre tokens de prompt y respuesta, truncando secuencias a 1.024 tokens. El cómputo fue de aproximadamente 3,6 GPU-horas en una NVIDIA H200 por ejecución completa. No hubo optimización de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generación de texto y conversación multi-turno siguiendo la plantilla de chat de Qwen2.5-7B-Instruct.
- Seguimiento de instrucciones con restricciones verificables (IFEval prompt-level strict: 53,6% en el protocolo del benchmark).
- Razonamiento y conocimiento general heredados de Qwen2.5-7B, aunque no evaluados en esta ficha.
- Capacidad multilingüe no medida: el modelo objetivo es de bengalí, pero los datos de ajuste son mayoritariamente en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No dispone de ajuste de seguridad ni de alineación de preferencias.

## Casos de uso

- Reproducción de resultados del benchmark: cargar el checkpoint con transformers 5.x o vLLM y evaluar con los scorers del benchmark (lm-evaluation-harness 0.4.13, vLLM 0.31.0, decodificación greedy en bfloat16) para obtener las puntuaciones de referencia T_N.
- Evaluación de métodos de portado de vectores de chat: comparar la puntuación de un método de portado contra esta referencia entrenada, usando la fórmula (método - sin ajustar) / (este modelo - sin ajustar).
- Análisis de diferencias de pesos: comparar los pesos de este modelo con los del donante (`matched-ports-anon/Qwen2.5-7B-donor-B-100k`) y con el objetivo sin ajustar para estudiar cómo se distribuye el cambio durante el SFT.
- Estudio de recetas de ajuste supervisado: el checkpoint permite analizar el efecto de una receta concreta (Tulu 3 SFT, 100.000 ejemplos, 1.024 tokens de truncado) sobre un modelo preentrenado en otro idioma.
- Referencia para calibración de evaluaciones: sirve como punto de comparación para medir la variabilidad de IFEval entre ejecuciones de scoring (1,7-3,2 puntos según el autor).
- Investigación sobre ajuste de instrucciones entre modelos de la misma familia: permite estudiar la transferencia de capacidad conversacional desde un donante inglés a un objetivo adaptado al bengalí.

## Benchmarks y rendimiento

| Benchmark | Este modelo (T_N) | Objetivo sin ajustar | Primer 5% del objetivo (T5) |
|---|---|---|---|
| IFEval prompt-level strict (541 prompts, greedy, corte en primer token de fin de turno, semilla 0) | 53,6% | 21,8% | 39,9% |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para los pesos (7,6 mil millones de parámetros a 2 bytes), más overhead de activaciones y KV cache; el repositorio ocupa 15,2 GB.
- Con cuantización a 8 bits: alrededor de 8-9 GB; a 4 bits: alrededor de 5-6 GB (estimación estándar, no confirmada por el autor).
- GPU recomendadas: el autor entrenó en una NVIDIA H200; para inferencia cabe en GPUs consumer de gama alta como RTX 4090 (24 GB) en bfloat16, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers 5.x (el config usa `rope_parameters` y `dtype`) y vLLM; el benchmark usó vLLM 0.31.0 y lm-evaluation-harness 0.4.13.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IFEval (protocolo del benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-bnq-TN-100k (este modelo) | 7,6 B | 1.024 en entrenamiento | 53,6% | Apache 2.0 | Hugging Face |
| atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad (objetivo sin ajustar) | 7,6 B | no disponible | 21,8% | no disponible en esta ficha | Hugging Face |
| matched-ports-anon/Qwen2.5-7B-donor-B-100k (donante, base entrenado con la misma receta) | 7,6 B | no disponible | no disponible | Apache 2.0 (según el autor) | Hugging Face |

## Limitaciones y advertencias

- Uso previsto exclusivamente como referencia de benchmark; el autor lo declara fuera de alcance como asistente o en cualquier producto, así como para usos médicos, legales o financieros.
- Una sola receta y una sola semilla de entrenamiento: en los pares de semillas del artículo, reentrenar movió IFEval hasta 3,2 puntos.
- El scoring repetido del mismo modelo en otro job movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos; solo deben compararse métodos dentro de un mismo job de scoring.
- La receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que se espera una ganancia en IFEval; se desconoce el solapamiento entre los datos de preentrenamiento del objetivo e IFEval.
- Los datos de entrenamiento son mayoritariamente en inglés; no se midió la calidad en el idioma del objetivo (bengalí) ni en su campo más allá de las tareas reportadas.
- Solo SFT: sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Los pesos publicados son una copia en bfloat16; los pesos float32 no se han publicado y las diferencias están al nivel del redondeo bfloat16.
- La plantilla de chat del benchmark se fijó a un commit concreto de `Qwen/Qwen2.5-7B-Instruct`, distinta del `chat_template.jinja` guardado aquí con el tokenizer en el momento del entrenamiento.
- Los términos de la mezcla Tulu 3 SFT (ODC-BY en partes, sin licencia única declarada y con subconjuntos generados por modelos de terceros) deben revisarse antes de cualquier uso más allá de la investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-bnq-TN-100k
- Modelo objetivo: https://huggingface.co/atsuki-yamaguchi/Qwen2.5-7B-bn-lapt-madlad
- Base de la familia: https://huggingface.co/Qwen/Qwen2.5-7B
- Donante: https://huggingface.co/matched-ports-anon/Qwen2.5-7B-donor-B-100k
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Repositorio del benchmark: no disponible en la información proporcionada
- Artículo: "Matched Native References for Evaluating Chat-Vector Ports: A Benchmark of 36 Continually Pretrained Models" (anónimo, en revisión)
