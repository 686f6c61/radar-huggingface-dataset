# Hooshaai/qwen-2.5-0.5b-mixattention-moska-wikitext2

## Resumen

`qwen-2.5-0.5b-mixattention-moska-wikitext2` es un checkpoint derivado de Qwen/Qwen2.5-0.5B publicado por Hooshaai (Hoosha AI, autor Mohammad Taha Majlesi) dentro del proyecto NeuralOps "Attention Zoo". El modelo sustituye quirúrgicamente los bloques de atención del transformer original por el módulo `MixAttentionMoSKA` (FASA, atención dispersa sensible a frecuencia y varianza) en 18 de las 24 capas, conservando 6 capas de atención cuadrática completa como anclas en un patrón híbrido 3:1.

Tras la cirugía, el modelo se reentrena mediante destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, split de validación), recuperando la perplejidad desde 139,83 (línea base post-cirugía) hasta 25,97. Es un experimento de investigación sobre atención subcuadrática aplicada a un modelo causal pequeño (0,5B parámetros, arquitectura Qwen2 con GQA 14:2 y RoPE), no un modelo de propósito general listo para producción.

Su relevancia radica en demostrar que es posible transplantar operadores de atención alternativos en modelos preentrenados y recuperar calidad con un presupuesto de entrenamiento muy reducido (374 pasos, 180,3 segundos, pico de 17,9 GB de VRAM en FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal Qwen2 con atención híbrida `mixattention_moska` (patrón `hybrid_3_1`) |
| Parametros totales | 0,5B (heredados de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento usó `seq_len=512`) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors FP16/FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` 944,44 MB; `attention_weights.safetensors` 86,23 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B: un transformer decoder causal con `hidden_size=896`, 14 cabezas de consulta, 2 cabezas KV (GQA 7:1), `head_dim=64` y 24 capas. Sobre esa base se aplica una "cirugía" de atención mediante el adaptador `QwenAttentionAdapter`, que reemplaza 18 de las 24 capas por el módulo `MixAttentionMoSKA` (clave de registro `mixattention_moska`, clase `MixAttentionMoSKA`) y deja intactas las capas 3, 7, 11, 15, 19 y 23 como anclas cuadráticas completas. El adaptador gestiona la expansión de cabezas KV (14:2) y el contrato de proyección única `o_proj`.

`MixAttentionMoSKA` implementa FASA (atención dispersa sensible a frecuencia y varianza): en atención no causal poda K/V a los `fasa_keep_ratio` tokens de mayor importancia por varianza/L2, preservando siempre el token 0; en decodificación causal incremental con `past_key_value` desactiva la poda y ejecuta atención densa exacta. El módulo declara soporte para atención causal, bidireccional, cross-attention, GQA y operador de atención personalizado.

El reentrenamiento es una destilación de conocimiento en dos etapas: la etapa 1 (alineamiento con backbone congelado, 113 pasos, 54,2 s) omite `lm_head` y usa MSE de estados ocultos por capa más coseno con peso 0,25; la etapa 2 (destilación de representaciones multicapa, 261 pasos, 125,8 s) usa MSE más coseno con peso 0,50. Total: 374 pasos en 180,3 s con `seq_len=512`, `grad_accum=4`, `topk=64`, autocast FP16 y parámetros maestros del estudiante en FP32, con un pico de 17.902 MB de VRAM.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada de Qwen2.5-0.5B.
- Atención bidireccional y cross-attention soportadas por el módulo `MixAttentionMoSKA` (útil para variantes encoder o encoder-decoder).
- Soporte nativo de GQA (14 cabezas de consulta, 2 KV) y de RoPE (el módulo marca `supports_rope` como N/A, pero las capas ancla y el modelo base usan RoPE).
- Poda adaptativa de K/V en contextos no causales mediante `fasa_keep_ratio`, con preservación garantizada del token 0.
- Decodificación incremental con caché (`past_key_value`) mediante atención densa exacta.
- Conversacional y tool calling: no disponible de forma explícita en la información proporcionada; el tag `conversational` aparece en los metadatos, pero no hay evidencia de entrenamiento con RLHF, DPO o datos de instrucciones.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo de razonamiento extendido, visión o audio: no disponibles.

## Casos de uso

- Investigación en atención subcuadrática: banco de pruebas reproducible para medir el impacto de sustituir atención cuadrática por FASA en un modelo causal de 0,5B, con métricas de perplejidad y telemetría de destilación publicadas.
- Validación de técnicas de cirugía de atención: permite comprobar empíricamente el efecto del patrón híbrido 3:1 frente a un reemplazo completo, usando las 6 capas ancla como control interno.
- Experimentos de destilación de conocimiento: la telemetría de las dos etapas (pasos, tiempo, VRAM, deltas de perplejidad) sirve como referencia para calibrar presupuestos de recuperación tras modificar la arquitectura.
- Prototipado de decodificación especulativa o atención eficiente en entornos de laboratorio: el modelo es lo bastante pequeño para iterar rápido en una sola GPU y comparar operadores de atención.
- Evaluación comparativa de módulos del registro `ATTENTION_REGISTRY` de NeuralOps: el checkpoint actúa como referencia base frente a otros operadores del zoo con el mismo pipeline de entrenamiento.
- Docencia y formación en arquitecturas de atención: ejemplo práctico y de bajo coste computacional de cómo se modifica un transformer preentrenado y se recupera su calidad mediante destilación.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad (validación) | Salesforce/wikitext, `wikitext-2-raw-v1`, split validation | 25,97 |
| Perplejidad post-cirugía (Stage 0, línea base) | wikitext-2-raw-v1 | 139,83 |
| Delta de perplejidad tras destilación | wikitext-2-raw-v1 | -113,86 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 para los pesos (944,44 MB de `model.safetensors` más 86,23 MB de `attention_weights.safetensors`), más overhead de activaciones y caché KV; el entrenamiento reportado alcanzó un pico de 17.902 MB con autocast FP16, `seq_len=512` y `grad_accum=4`.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia; el entrenamiento de destilación requirió aproximadamente 18 GB, por lo que encaja en una RTX 4090 (24 GB) o en GPUs de datacenter como A100/H100.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: la librería declarada es `neuralops` (API `load_surgeried_model`), con carga alternativa mediante `transformers` (`AutoModelForCausalLM`) aplicando antes `apply_qwen_attention_surgery`. No hay constancia de soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (180,3 s para 374 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-mixattention-moska-wikitext2 | 0,5B | No disponible | PPL WikiText-2: 25,97 | MIT | Hugging Face (69 descargas) |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en esta ficha | No disponible en la información proporcionada | No disponible en esta ficha | Hugging Face |
| Otros operadores del NeuralOps Attention Zoo | 0,5B (misma base) | No disponible | No disponible | MIT (según repositorio NeuralOps) | Hugging Face / GitHub |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigación: entrenado únicamente sobre WikiText-2 con 374 pasos de destilación, no sobre corpus generalista ni datos de instrucciones; su calidad fuera del dominio de WikiText-2 no está caracterizada.
- Riesgo alto de alucinación y de texto incoherente en tareas abiertas: la perplejidad de 25,97 es un indicador de modelado de lenguaje, no de capacidad conversacional o de razonamiento.
- Soporte únicamente en inglés; no hay evidencia de capacidades multilingües.
- La atención dispersa FASA solo se activa en contextos no causales; en generación causal con caché se ejecuta atención densa exacta, por lo que los beneficios de eficiencia no se materializan en el caso de uso principal de decodificación autoregresiva.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de redistribuir o comercializar derivados.
- Dependencia de código externo: la carga requiere el paquete `neuralops` y el script `apply_qwen_attention_surgery`; no es un checkpoint estándar de `transformers` cargable sin aplicar la cirugía.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- La longitud de contexto efectiva no está documentada; el entrenamiento usó `seq_len=512`, lo que sugiere que el rendimiento más allá de esa ventana no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-mixattention-moska-wikitext2
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Modelo base Qwen/Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset Salesforce/wikitext: https://huggingface.co/datasets/Salesforce/wikitext
