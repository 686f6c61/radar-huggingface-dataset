# CodingPifg/EliasAIv4

## Resumen

EliasAI v4 (publicado en Hugging Face como `CodingPifg/EliasAIv4`) es un ajuste fino (fine-tune) del modelo Qwen2.5-7B de Alibaba, desarrollado por Elias Rickert (ETME TECH) y distribuido por el usuario CodingPifg. Su objetivo no es el razonamiento general ni la programación, sino la conversación en alemán con una personalidad definida: un asistente masculino que razona primero en alemán dentro de etiquetas think y luego responde en texto natural de 3 a 6 frases, evitando el tono neutro habitual de los asistentes y los consejos no solicitados.

El modelo parte de la arquitectura transformer densa de Qwen2.5-7B, con 7.615.616.512 parámetros reales (verificados en safetensors) y una ventana de contexto nativa de 32.768 tokens en el modelo base, aunque el autor recomienda y entrena con `MAX_SEQ_LENGTH=2048`. Se ha entrenado mediante QLoRA de 4 bits sobre aproximadamente 24.000 diálogos alemanes curados, con técnicas específicas de ponderación de pérdida y ruido NEFTune.

Su relevancia es acotada y muy específica: es un ejemplo de fine-tune conversacional de bajo coste (una sola RTX 4070 de 12 GB) orientado a un nicho —conversación empática en alemán— con una licencia Apache 2.0 permisiva y pesos disponibles tanto en safetensors como en GGUF Q8_0. No compite en benchmarks generales y el propio autor advierte que el modelo no sabe matemáticas ni está pensado para conocimiento factual o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), fine-tune de Qwen/Qwen2.5-7B |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenado y recomendado con 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 publicada; QLoRA NF4 usada en entrenamiento; otras cuantizaciones no disponibles |
| Idiomas soportados | Aleman (de); el modelo base soporta mas idiomas, pero el fine-tune esta orientado solo a aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, modelo fusionado) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del transformer denso Qwen2.5-7B, que emplea atención con RoPE, normalización RMSNorm y las proyecciones estándar de Qwen2. El ajuste se realizó con QLoRA de 4 bits (NF4, cómputo en BFloat16, optimizador `paged_adamw_8bit`), con rango `r=32`, `lora_alpha=64` y `lora_dropout=0.05` aplicados a las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. Tras el entrenamiento, los adaptadores se fusionaron en un checkpoint en bfloat16.

El corpus de entrenamiento consta de aproximadamente 24.000 diálogos alemanes curados, de uno y varios turnos, cubriendo conversación cotidiana, small talk, subtexto emocional con emoticonos, charla técnica e identidad del asistente. Se aplicaron tres innovaciones destacables: ruido de embeddings NEFTune con `alpha=5.0`; ponderación diferencial de pérdida (contenido dentro de las etiquetas think a 0,70x, respuesta a 1,40x, etiquetas y token de fin de turno a 2,20x); y una calibración convexa de la cabeza EOS para el token `<|im_end|>` (ID 151645), ya integrada en el modelo fusionado y en el GGUF. El entrenamiento se ejecutó en una NVIDIA RTX 4070 de 12 GB, con longitud de secuencia 2.048, batch efectivo de 16, tasa de aprendizaje 1e-4 con decaimiento coseno y una sola época.

## Capacidades

- Generación de texto conversacional en alemán con personalidad definida (asistente masculino, tono cercano).
- Razonamiento previo en alemán dentro de etiquetas think antes de responder, útil para interpretar contexto emocional y emoticonos.
- Interpretación de subtexto conversacional y emoticonos (por ejemplo `:(((`, `:/`).
- Conversaciones de uno y varios turnos con formato ChatML.
- Identidad de personaje consistente mediante system prompt.
- No soporta de forma fiable matemáticas, conocimiento factual, programación ni cálculo, según el propio autor.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Acompañamiento conversacional en alemán: el modelo mantiene diálogos multi-turno con tono empático y sin consejos no solicitados, adecuado para aplicaciones de bienestar o chat de companionship donde se busca una voz con personalidad.
- Personaje virtual con identidad fija: gracias al system prompt de identidad y a la calibración del token de fin de turno, se puede desplegar como personaje consistente en una app de rol o entretenimiento.
- Práctica de conversación en alemán: útil como interlocutor para estudiantes que quieran practicar registro coloquial y expresiones emocionales, con respuestas de 3 a 6 frases.
- Prototipado rápido de chatbots en local: al publicarse en GGUF Q8_0 y caber en una GPU de consumo, permite iterar en un portátil o estación con GPU sin infraestructura en la nube.
- Investigación sobre fine-tuning de bajo coste: sirve como referencia reproducible de QLoRA con NEFTune y ponderación diferencial de pérdida sobre Qwen2.5-7B en una sola RTX 4070.
- Filtrado o clasificación de subtexto emocional: el paso de razonamiento en etiquetas think puede aprovecharse para extraer interpretaciones del estado anímico del usuario antes de generar la respuesta.
- Base para nuevos fine-tunes conversacionales en alemán: al estar bajo Apache 2.0 y en safetensors, se puede reentrenar o fusionar con otros adaptadores sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 15-16 GB para los 7.615 millones de parámetros más overhead de activaciones y caché KV.
- VRAM estimada en GGUF Q8_0: aproximadamente 8-9 GB, lo que permite ejecución en GPUs de consumo de gama alta.
- VRAM estimada en Q4_K_M (no publicada, pero viable por el modelo base): en torno a 4,5-5 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 o superiores para bfloat16; RTX 4070 (12 GB) suficiente para Q8_0, la misma GPU usada en el entrenamiento.
- Cabe en GPU de consumo: sí, en Q8_0 con 12 GB o más; en cuantizaciones de 4 bits en GPUs de 8 GB.
- Opciones de despliegue: `llama-server` de llama.cpp (comando documentado con `-ngl 99`, `-c 4096` y `--reasoning-format deepseek`), LM Studio, Ollama, y transformers con text-generation-inference (el repo incluye la etiqueta `endpoints_compatible`).
- Parámetros de inferencia recomendados: temperatura 0,55, top-p 0,90, top-k 40, repeat penalty 1,06, formato ChatML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EliasAI v4 | 7,6 B | 32.768 (entrenado a 2.048) | Conversacion en aleman con personalidad | Apache 2.0 | safetensors + GGUF Q8_0 en HF |
| Qwen2.5-7B (base) | 7,6 B | 32.768 | Modelo generalista multilingue | Apache 2.0 | safetensors + GGUF en HF |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Instrucciones y chat general | Apache 2.0 | safetensors + GGUF en HF |
| Llama 3.1 8B Instruct | 8,0 B | 128.000 | Instrucciones multilingue | Llama 3.1 Community | safetensors + GGUF en HF |

Frente a su modelo base y a las variantes Instruct, EliasAI v4 sacrifica capacidades generales (matemáticas, código, conocimiento factual) a cambio de una personalidad conversacional muy definida en alemán y una latencia menor al usar secuencias de 2.048 tokens. Frente a Llama 3.1 8B Instruct, ofrece una ventana de contexto mucho menor y un alcance idiomático más estrecho, pero una licencia Apache 2.0 sin restricciones de uso comercial y un tamaño ligeramente inferior.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no sabe matemáticas y no está pensado para conocimiento factual, programación ni cálculos.
- Riesgo alto de alucinación en cualquier consulta factual: el entrenamiento se centró en conversación, no en veracidad.
- Sesgos: la personalidad está fijada como masculina y con un estilo concreto; puede reproducir sesgos de género o de tono presentes en los 24.000 diálogos de entrenamiento.
- Limitación idiomática: solo se ha entrenado y evaluado en alemán; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Limitación de contexto práctico: aunque el modelo base soporta 32.768 tokens, el fine-tune se entrenó con 2.048 y el autor recomienda `-c 4096`; usar contextos mayores puede degradar la coherencia.
- El formato de razonamiento requiere `--reasoning-format deepseek` en llama.cpp para separar correctamente el contenido de las etiquetas think de la respuesta final.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-7B, también Apache 2.0.
- Madurez del proyecto: 429 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados ni validación externa, no se recomienda para producción crítica sin evaluación propia.
- El repositorio ocupa 28 GB, lo que incluye tanto el checkpoint bfloat16 como el GGUF; conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CodingPifg/EliasAIv4
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Referencia GGUF citada en la model card: https://huggingface.co/ETME-TECH/EliasAIv1
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
