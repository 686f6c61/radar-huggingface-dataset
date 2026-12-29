# KanlorekDUH/KanonLLM44

## Resumen
KanonLLM-44M es un modelo de lenguaje conversacional de 43,8 millones de parámetros desarrollado por KanlorekDUH, entrenado completamente desde cero con una arquitectura estilo Llama (`LlamaForCausalLM`). Incluye un tokenizador BPE byte-level propio de 16.384 tokens, un preentrenamiento de 2.000 millones de tokens y un ajuste supervisado (SFT) de 3 épocas sobre el conjunto `KanonLLM-44-SFT-v1`. El modelo resuelve tareas básicas de generación de texto en inglés: preguntas y respuestas cortas, aritmética simple, seguimiento de prompts de sistema e historias breves.

Su relevancia radica en que es un ejemplo reproducible de entrenamiento from-scratch a escala pequeña (35,40M parámetros no-embedding, 12 capas, contexto de 4096 tokens), distribuido en formatos `safetensors` (BF16) y GGUF (F16 y Q8_0), lo que permite ejecutarlo en hardware muy modesto con `llama.cpp`, LM Studio u Ollama. La licencia CC0-1.0 elimina restricciones de uso comercial, aunque el alcance funcional está deliberadamente limitado a tareas simples en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (RoPE, RMSNorm, SwiGLU, GQA, sin biases) |
| Parámetros totales | 43.786.752 (35,40M no-embedding, embeddings de entrada/salida atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | BF16 (safetensors), F16 (GGUF), Q8_0 (GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC0-1.0 |
| Formato de pesos | `safetensors` (BF16), GGUF (F16 y Q8_0) |

Detalles arquitectónicos adicionales: 12 capas, `d_model` = 512, `d_ff` = 1408 (SwiGLU), 8 cabezas de consulta y 4 cabezas KV (`head_dim` = 64), `rope_theta` = 10000.0, `RMSNorm epsilon` = 1e-5, vocabulario de 16.384 tokens (BPE byte-level), `tie_word_embeddings=true`.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer decoder-only de Llama con RoPE, RMSNorm, SwiGLU y atención con query grouping (GQA, 8 cabezas Q / 4 cabezas KV). No emplea sesgos en las capas lineales y ata los embeddings de entrada y salida, lo que reduce el recuento de parámetros a 35,40M no-embedding. El tokenizador es un BPE byte-level personalizado de 16.384 tokens con tokens especiales propios: `<|endoftext|>` (id 0, pad), `<|user|>` (id 1), `<|assistant|>` (id 2), `<|system|>` (id 3) y `<|end|>` (id 4, EOS/stop). Las conversaciones se serializan sin BOS y sin saltos de línea entre roles.

El entrenamiento consta de dos fases. El preentrenamiento (`run_b`) consumió 2.000 millones de tokens en 30.517 pasos, con una mezcla de 75 % chat y 25 % historias, Wikipedia, matemáticas y código Python; la pérdida de validación ponderada final fue 1,8578 (ppl 6,41). El ajuste supervisado (`sft_v1`, época 3) usó 212.245 conversaciones de entrenamiento y 5.451 de validación, con pérdida de entropía cruzada solo sobre turnos del asistente, 3 épocas (6.633 pasos por época). La pérdida de validación en la época 3 fue 0,2012 (ppl 1,22 sobre 47.845 objetivos supervisados). No se documenta RLHF ni DPO.

## Capacidades
- Generación de texto conversacional en inglés con plantilla de chat Jinja integrada (`chat_template.jinja`).
- Preguntas y respuestas cortas y directas, con seguimiento básico de prompts de sistema.
- Aritmética simple y tareas de identidad del asistente.
- Generación de historias breves.
- Serialización multi-turno mediante los tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`.
- Compatibilidad con `transformers`, `llama.cpp`, LM Studio, Ollama y text-generation-inference (etiqueta `endpoints_compatible`).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso
- Asistente conversacional ligero en local: el modelo puede mantener diálogos multi-turno de hasta 4096 tokens en inglés, con serialización mediante tokens especiales y plantilla Jinja, adecuado para prototipos y demos en portátiles o Raspberry Pi.
- Evaluación educativa de entrenamiento from-scratch: sirve como referencia reproducible (tokenizador propio, 2.000M tokens de preentrenamiento, SFT de 3 épocas) para estudiar el efecto del SFT sobre un modelo pequeño.
- Generación de historias cortas en inglés: la mezcla de preentrenamiento incluye un 25 % de historias, por lo que puede producir narrativas breves coherentes a escala de párrafo.
- Prácticas de aritmética simple: el conjunto de preentrenamiento incluye matemáticas, y el modelo resuelve operaciones básicas en formato pregunta-respuesta.
- Integración en pipelines de CI/CD para pruebas de inferencia: al pesar 47 MB en Q8_0 o 88 MB en F16, puede cargarse en tests automatizados con `llama.cpp` o `transformers` sin requisitos de GPU.
- Despliegue en LM Studio u Ollama para uso personal: el GGUF embebe la plantilla de chat, lo que permite servirlo con `llama-server -hf KanlorekDUH/KanonLLM:Q8_0 --jinja --ctx-size 4096`.
- Generación de código Python muy básico: el preentrenamiento incluye Python, aunque no se documenta calidad en tareas de programación complejas.

## Benchmarks y rendimiento
La model card publica una evaluación interna de 256 sondas (`auto_ok`) por checkpoint, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Checkpoint | Total | Assigned Name | Exact Match | Meaning |
|---|---:|---:|---:|---:|
| Pretrained baseline (`run_b`) | 56 / 256 | 4 / 64 | 22 / 100 | 30 / 92 |
| SFT epoch 1 | 202 / 256 | 59 / 64 | 73 / 100 | 70 / 92 |
| SFT epoch 2 | 222 / 256 | 64 / 64 | 86 / 100 | 72 / 92 |
| SFT epoch 3 (esta release) | 230 / 256 | 64 / 64 | 89 / 100 | 77 / 92 |

Pérdidas de validación: preentrenamiento 1,8578 (ppl 6,41); SFT época 3 0,2012 (ppl 1,22 sobre 47.845 objetivos supervisados). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,09 GB en BF16/F16 (88 MB de pesos) y 0,05 GB en Q8_0 (47 MB), más overhead de activaciones y contexto KV para 4096 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es ejecutable en CPU sin GPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso iGPU) y en dispositivos como Raspberry Pi.
- Opciones de despliegue: `transformers` (BF16), `llama.cpp` (`llama-server`), LM Studio, Ollama, text-generation-inference (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la categoría de modelos from-scratch de menos de 50M de parámetros con arquitectura Llama y contexto de 4096 tokens; no se han identificado alternativas concretas con datos verificables en la información disponible.

## Limitaciones y advertencias
- Modelo experimental entrenado solo con datos en inglés; no es adecuado para tareas en otros idiomas.
- No es apto para razonamiento complejo ni para escritura factual de formato largo.
- Riesgo de alucinación elevado por su escala (43,8M de parámetros) y por el limitado corpus de 2.000M tokens.
- El contexto máximo es de 4096 tokens; las conversaciones más largas se truncarán.
- La serialización de chat es estricta (sin BOS, sin saltos de línea entre roles, tokens especiales con IDs fijos 0-4); un formato incorrecto degrada la calidad.
- La licencia CC0-1.0 permite uso comercial sin restricciones, pero no hay garantías de calidad para producción.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/KanlorekDUH/KanonLLM44
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
