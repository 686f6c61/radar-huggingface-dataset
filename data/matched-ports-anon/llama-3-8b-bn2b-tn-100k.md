# matched-ports-anon/Llama-3-8B-bn2b-TN-100k

## Resumen

Llama-3-8B-bn2b-TN-100k es un checkpoint de referencia publicado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models". Consiste en el modelo base `BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1` (una continuación de Meta Llama 3 8B preentrenada para bengalí) tras aplicar íntegramente la receta de ajuste supervisado del benchmark con 100.000 ejemplos, dando lugar a lo que el autor denomina referencia T_N (target nativo entrenado).

Su propósito es exclusivamente metodológico: permite reproducir las puntuaciones de referencia del benchmark y comparar métodos de portado de vectores de chat frente a un modelo realmente entrenado. No es un producto conversacional ni un asistente listo para producción.

El modelo tiene 8.030.261.248 parámetros en pesos bfloat16, una arquitectura transformer derivada de Llama 3 8B con ventana de contexto nativa de 8.192 tokens (aunque el entrenamiento truncó las secuencias a 1.024 tokens) y se distribuye en formato safetensors bajo la licencia Meta Llama 3 Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3 8B) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens nativos (entrenado con truncado a 1.024 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16; cuantizaciones GGUF/AWQ no documentadas por el autor) |
| Idiomas soportados | No disponibles oficialmente; el autor advierte que los datos de entrenamiento son mayoritariamente en inglés y no se midió la calidad en bengalí más allá de las tareas del benchmark |
| Licencia | Meta Llama 3 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (sharded), config.json, generation_config.json, tokenizer, chat_template.jinja, SHA256SUMS |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3 8B (transformer decoder-only con atención de múltiples cabezas agrupadas y RoPE), heredada de la continuación preentrenada BanglaLLama-3-8b-Bangla2B. El ajuste se realizó sobre el checkpoint pinneado del modelo base (`c1459b61aa86f0418a21158baad5a0a7a4ad90d7`) y el checkpooint familia base es `NousResearch/Meta-Llama-3-8B` (`315b20096dc791d381d514deb5f8bd9c8d6d3061`).

El entrenamiento fue un ajuste supervisado full-parameter (TRL `SFTTrainer`, transformers 5.17.0) de una sola época, con 3.125 pasos de optimizador, batch efectivo de 32 (4 por dispositivo × 8 de acumulación), AdamW con betas 0,9/0,999, epsilon 1e-8, sin weight decay, gradient clipping 1.0, learning rate pico de 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Los datos fueron la mezcla Tulu 3 SFT de OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split train), barajada con seed 0, tomando las primeras 100.000 conversaciones que terminan en turno de asistente y con como máximo 6.000 caracteres. Se usó la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` y la pérdida se calculó sobre tokens de prompt y de respuesta. Los pesos finales son una copia en bfloat16 de los pesos float32 de entrenamiento, redondeados al par más cercano. El cómputo fue de unas 3,6 GPU-horas en una NVIDIA H200 por ejecución completa. No hubo optimización con preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades

- Generación de texto con ajuste supervisado de instrucciones en el formato de plantilla de Llama 3 Instruct.
- Memoria prolongada ("chat vector") portada mediante recreación de la referencia nativa; el autor advierte que este modelo es una referencia de benchmark, no una utilidad de chat.
- Cumplimiento de instrucciones con restricciones explícitas; relevante para la métrica IFEval del benchmark.
- Capacidad multilingüe no garantizada: entrenamiento mayoritariamente en inglés sobre un modelo base con continuación bengalí; no se midió la calidad en bengalí ni en otros idiomas.
- Sin capacidades de visión, audio, ni uso de herramientas documentadas.
- Sin modo de razonamiento explícito ni "thinking mode".
- Compatible con text-generation-inference y endpoints-compatible según las etiquetas del Hub.
- No soporta tool calling ni agentes por diseño (fuera del alcance declarado).

## Casos de uso

- Reproducción de las puntuaciones de referencia del benchmark: cargar el modelo y evaluar con los scorers del benchmark (lm-evaluation-harness 0.4.13, vLLM 0.31.0, decodificación greedy en bfloat16) para obtener la referencia T_N.
- Comparación de métodos de portado de vectores de chat: usar este modelo como término de referencia (modelo entrenado de verdad) frente a métodos que transfieren vectores sin reentrenar, calculando el ratio (método − no ajustado)/(T_N − no ajustado) del benchmark.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: comparar tensores entre este T_N y el donor `matched-ports-anon/Llama-3-8B-donor-B-100k` (seed 0) para estudiar cómo el preentrenamiento continuado en bengalí desplaza el efecto del ajuste.
- Estudio de la transferencia entre dos dominios de datos (thin-tuning): usar este modelo como referencia para calcular cuánto de una receta de SFT sobrevive al cambio de corpus.
- Ablaciones de metodología de evaluación: reejecutar IFEval con y sin corte en el primer token de fin de turno para medir la sensibilidad al protocolo de evaluación.
- Análisis de sensibilidad a semillas y hardware: reejecutar la inferencia en distintas GPU y comparar con la variación documentada de ±1,7–3,0 puntos en IFEval.

## Benchmarks y rendimiento

| Benchmark | Modelo no ajustado | Primera 5% (T5) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict, 541 prompts, greedy | 15,5% | 38,4% | 52,5% |

El resto de benchmarks del conjunto de evaluación del benchmark no aparece en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~16,1 GB en bfloat16 (8.030.261.248 parámetros × 2 bytes), más espacio de activaciones y KV cache; con cuantización 8-bit cabe en ~9 GB y en 4-bit en ~5 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: el propio autor indica que el entrenamiento se hizo con 1 × NVIDIA H200; para inferencia en bfloat16 se necesita al menos ~16–18 GB de VRAM, apta en RTX 4090 (24 GB), A10G (24 GB) y A/H 100.
- No cabe holgadamente en GPUs consumer con 8 o 12 GB en bfloat16; requeriría cuantización (no facilitada).
- Opciones de despliegue: transformers 5.x (usa `rope_parameters` y `dtype` en config), vLLM 0.31.0 (usado por el benchmark), text-generation-inference (etiqueta en el Hub), endpoints-compatible.
- Latencia y throughput no disponibles; el protocolo del benchmark ejecutó decodificación greedy sobre 541 prompts IFEval por ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| Llama-3-8B-bn2b-TN-100k (este) | 8.030.261.248 | 8.192 (truncado a 1.024 en entrenamiento) | Meta Llama 3 Community License | Referencia T_N del benchmark para `bn2b` |
| BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1 | 8.030.261.248 (heredado) | 8.192 | Meta Llama 3 Community License | Modelo base no ajustado (T_0) |
| matched-ports-anon/Llama-3-8B-donor-B-100k | 8.030.261.248 | 8.192 | Meta Llama 3 Community License | Donor de la familia (base ajustado con la misma receta, seed 0) |
| NousResearch/Meta-Llama-3-8B-Instruct | ~8B | 8.192 | Meta Llama 3 Community License | Referencia práctica de ajuste instruct (no es un "target" del benchmark) |

Rendimiento comparativo: en el benchmark el modelo no ajustado obtiene 15,5% en IFEval y esta referencia 52,5%; no se publican comparaciones contra Meta-Llama-3-8B-Instruct ni contra otros modelos de 8B en la información disponible.

## Limitaciones y advertencias

- Uso previsto estrictamente como referencia de benchmark; el autor declara explícitamente que está fuera de alcance usarlo como asistente ni en cualquier producto.
- Sin optimización de preferencias, sin ajuste de seguridad y sin evaluación de seguridad; puede generar contenido falso, dañino u ofensivo.
- Datos de entrenamiento mayoritariamente en inglés; no se midió la calidad en bengalí (idioma del modelo base) ni en otros idiomas más allá de las tareas del benchmark.
- Una sola receta y una sola semilla (seed 0): reentrenar con otra semilla movió IFEval hasta 3,2 puntos en los pares de semillas del artículo.
- Reevaluar el mismo modelo en otro trabajo movió IFEval entre 1,7 y 2,2 puntos en el mismo tipo de GPU y hasta 3,0 puntos entre tipos de GPU; las comparaciones deben hacerse dentro de una misma ejecución de scoring.
- La receta incluye el subconjunto Persona-IF, escrito para los tipos de restricción que prueba IFEval, por lo que cabe esperar una mejora en IFEval por construcción; se desconoce el solapamiento con el corpus de preentrenamiento del modelo base.
- Los pesos publicados son bfloat16 (copia redondeada al par más cercano de float32); los pesos float32 no se han publicado.
- Todas las evaluaciones del benchmark se hicieron con la plantilla de chat de `NousResearch/Meta-Llama-3-8B-Instruct` en un commit fijado (`chat_template_commit` en `targets.json`), no con `chat_template.jinja` guardado aquí.
- Restricciones legales: la licencia Meta Llama 3 Community License impone su Acceptable Use Policy y condiciones de atribución; el uso comercial y la redistribución deben respetarlas ("Built with Meta Llama 3").
- No hay cuantizaciones oficiales publicadas; cualquier GGUF o AWQ es de terceros.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/matched-ports-anon/Llama-3-8B-bn2b-TN-100k
- Modelo base (BanglaLLama-3-8b-Bangla2B-base-v0.0.1): https://huggingface.co/BanglaLLM/BanglaLLama-3-8b-Bangla2B-base-v0.0.1
- Donor de la familia: https://huggingface.co/matched-ports-anon/Llama-3-8B-donor-B-100k
- Familia base (NousResearch/Meta-Llama-3-8B): https://huggingface.co/NousResearch/Meta-Llama-3-8B
- Dataset de entrenamiento (Tulu 3 SFT OLMo 2 mixture 0225): https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (revisión anónima; sin enlace disponible en la información)
