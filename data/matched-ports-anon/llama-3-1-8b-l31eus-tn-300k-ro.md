# matched-ports-anon/Llama-3.1-8B-l31eus-TN-300k-ro

## Resumen

Llama-3.1-8B-l31eus-TN-300k-ro es un checkpoint de referencia publicado por el usuario anónimo `matched-ports-anon` como parte del benchmark del artículo «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models» (en revisión anónima). El modelo parte de `orai-nlp/Llama-eus-8B` (una adaptación al euskera de Llama 3.1 8B) y aplica la receta de ajuste supervisado más exigente del benchmark: 300 000 ejemplos de la mezcla Tulu 3 SFT, con pérdida calculada únicamente sobre los tokens de respuesta. Su propósito es servir de referencia nativa («T_N») para medir y comparar métodos de portado de instrucciones entre modelos emparentados, no como producto conversacional.

El modelo tiene 8 030 261 248 parámetros en pesos completos, se distribuye como safetensors fragmentados en bfloat16 (copia redondeada de los pesos de entrenamiento en float32) y ocupa 16,1 GB en el repositorio del Hub. La arquitectura es la de Llama 3.1 8B (transformer denso con RoPE y GQA), heredada del modelo base y de la familia `NousResearch/Meta-Llama-3.1-8B`. Su relevancia es metodológica: permite reproducir las puntuaciones de referencia del benchmark y analizar diferencias de pesos entre ejecuciones emparejadas con la misma receta, mismo orden de lotes y misma semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Llama 3.1 (RoPE, GQA); arquitectura de pesos inferida del modelo base, no detallada en la model card |
| Parametros totales | 8 030 261 248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; el entrenamiento truncó las secuencias a 1 024 tokens |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en bfloat16; no se listan cuantizaciones GGUF ni GPTQ/AWQ) |
| Idiomas soportados | No declarados en los metadatos del Hub; el modelo base pertenece a la familia Llama 3.1 y el target es `l31eus` (euskera), pero la model card advierte que los datos de entrenamiento son mayoritariamente en inglés |
| Licencia | Llama 3.1 Community License (con su Acceptable Use Policy) |
| Formato de pesos | Safetensors fragmentados (bfloat16) + `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `orai-nlp/Llama-eus-8B` (commit `406ceacbfaad54276dec6721f886a14d55191420`), que a su vez deriva de `NousResearch/Meta-Llama-3.1-8B` (commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`). Se entrenó con TRL `SFTTrainer` (transformers 5.17.0) en una única NVIDIA H200, con pesos en float32 y autocast en bfloat16, gradient checkpointing y una época completa (9 301 pasos de optimizador). El lote efectivo fue de 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con valores por defecto (betas 0,9/0,999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1,0), learning rate pico de 5e-6, 10 pasos de warmup y decaimiento lineal a cero durante toda la ejecución. La semilla de entrenamiento y la de datos fueron 0.

Los datos provienen de la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), barajada con semilla 0. Se tomaron las primeras 300 000 conversaciones que terminan en turno de asistente y tienen como máximo 6 000 caracteres; tras descartar las que no dejaban tokens de respuesta dentro del límite de longitud, quedaron 297 625 ejemplos. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct`, con pérdida únicamente sobre los tokens de respuesta y truncado a 1 024 tokens. No hubo optimización de preferencias (RLHF/DPO) ni ajuste de seguridad. La diferencia respecto a la receta principal del benchmark (repositorios terminados en `-100k`) es triple: tres veces más datos, pérdida solo en tokens de respuesta y el resultado es la referencia «más fuerte» (T_N). El modelo se compara internamente con el «donor» de la familia, `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro`, entrenado con la misma receta y semilla 0 sobre el base de la familia.

## Capacidades

- Generación de texto autoregresiva con plantilla de chat; el modelo incluye `chat_template.jinja` guardada con el tokenizer en el momento del entrenamiento.
- Razonamiento e instrucciones restringidas: el entrenamiento incluye datos de tipo Persona-IF, diseñados para los tipos de restricción que evalúa IFEval.
- Capacidad multilingüe no garantizada: el target es de euskera, pero los datos de ajuste son mayoritariamente en inglés y la model card indica que la calidad en el idioma o dominio del target no se midió.
- No se documenta soporte de tool calling, function calling, uso de agentes, modo de razonamiento explícito con etiquetas think, visión ni audio.
- No es un modelo conversacional de producto: la model card lo declara fuera de alcance como asistente.

## Casos de uso

- Reproducción de puntuaciones de referencia del benchmark: cargar el modelo con transformers 5.x o vLLM y evaluar con lm-evaluation-harness 0.4.13 en modo greedy y bfloat16 para obtener la referencia nativa T_N de la familia `l31eus` y comparar métodos de portado.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores con el donor y con los checkpoints `-100k` de la misma familia, todo con mismos lotes, orden y semilla, para aislar el efecto de la receta.
- Estudio del efecto de la pérdida en tokens de respuesta: al frente de la receta principal, permite cuantificar cuánto aporta la máscara de pérdida sobre la respuesta (la referencia «fuerte» frente a la débil).
- Evaluación de plantillas de chat: la plantilla de entrenamiento difiere de la usada en la evaluación del benchmark (`NousResearch/Meta-Llama-3.1-8B-Instruct` fijada por commit), por lo que sirve para estudiar el impacto de la plantilla en la puntuación.
- Investigación sobre transferencia de instrucciones en modelos continuamente preentrenados: como punto de comparación metodológico en estudios de portado de chat en 36 modelos de la misma familia.
- Auditoría de deriva de evaluación: sirve como control positivo en experimentos de reproducibilidad, ya que el propio paper documenta variaciones de 1,7 a 3,2 puntos en IFEval por semilla o por tipo de GPU.

## Benchmarks y rendimiento

| Benchmark | Métrica | Este modelo | Target sin ajustar | Target con 5 % de pasos (469) |
|---|---|---|---|---|
| IFEval | Prompt-level strict, 541 prompts, greedy, seed 0 | 64,3 % | 19,4 % | 50,8 % |

Nota: la definición de «share» del benchmark es (método − sin ajustar) / (este modelo − sin ajustar). No se publicaron resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en bfloat16 (8 030 M parámetros × 2 bytes, más caché KV); aproximadamente 8-9 GB en cuantizaciones de 4 bits, aunque el repo no publica cuantizaciones oficiales.
- GPU recomendadas: la referencia del benchmark se evaluó en NVIDIA H200 (entrenamiento) y el protocolo usa una GPU por trabajo; cualquier GPU con más de 16 GB puede ejecutar el modelo en bfloat16.
- Consumer GPU: cabe en GPUs de 24 GB (RTX 4090/3090) en bfloat16 y en GPUs de 8-12 GB con cuantización de 4 bits (generando cuantizaciones propias, ya que no hay GGUF publicado).
- Opciones de despliegue: transformers 5.x (el `config.json` usa `rope_parameters` y `dtype`), vLLM 0.31.0 (versión usada en el benchmark), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles de forma explícita; el protocolo del benchmark puntuó todos los modelos en modo greedy y bfloat16 en una sola GPU, con variaciones de puntuación de 1,7 a 2,2 puntos entre trabajos con la misma GPU y hasta 3,0 puntos entre tipos de GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.1-8B-l31eus-TN-300k-ro | 8,03 B | No disponible (truncado a 1 024 en entrenamiento) | Llama 3.1 Community | Este modelo; referencia fuerte T_N del benchmark |
| orai-nlp/Llama-eus-8B | 8 B (familia Llama 3.1) | No disponible | Llama 3.1 Community (heredada) | Target continuamente preentrenado en euskera; sin ajuste de instrucciones (19,4 % en IFEval) |
| Llama-3.1-8B-donor-B-300k-ro | 8 B | No disponible | Llama 3.1 Community | Donor de la familia: base entrenado con la misma receta y semilla 0 |
| Checkpoints `-100k` de la familia | 8 B | No disponible | Llama 3.1 Community | Receta principal del benchmark (100k, diferencia de tres veces los datos y máscara de pérdida) |

Los demás modelos quedan fuera de la información disponible; la comparación formal de puntuaciones se define en el README del benchmark, no en esta ficha.

## Limitaciones y advertencias

- Una sola receta y una sola semilla: el paper reporta que retrenar con otra semilla movió IFEval hasta 3,2 puntos en pares de semillas.
- Variabilidad de evaluación: rescoring del mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos con la misma GPU y hasta 3,0 puntos entre tipos de GPU; comparar métodos solo dentro de un mismo trabajo.
- Datos de entrenamiento mayoritariamente en inglés: no se midió la calidad en euskera ni en otros dominios.
- Sesgo de Persona-IF: la receta contiene datos escritos para las restricciones que evalúa IFEval, lo que anticipa ganancias en ese benchmark; se desconoce el solapamiento entre los datos de preentrenamiento del target y IFEval.
- Sin ajuste de preferencias, sin seguridad y sin evaluación de seguridad: el modelo puede producir texto falso, dañino u ofensivo.
- Fuera de alcance: uso como asistente o producto, uso médico, legal o financiero, y cualquier uso prohibido por la Llama 3.1 Community License o su Acceptable Use Policy.
- El repo publica una copia en bfloat16; no se liberan los pesos en float32 y las diferencias son las propias del redondeo a bfloat16.
- La plantilla de chat guardada en el repo (`chat_template.jinja`) es la del tokenizer en el momento del entrenamiento; la evaluación del benchmark usó la de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado, lo que introduce una discrepancia de protocolo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31eus-TN-300k-ro
- Modelo base (target): https://huggingface.co/orai-nlp/Llama-eus-8B
- Base de la familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donor de la familia: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo del benchmark: «Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models» (anónimo en revisión)
- Licencia: `LICENSE` en el repositorio; Acceptable Use Policy en `USE_POLICY.md`
