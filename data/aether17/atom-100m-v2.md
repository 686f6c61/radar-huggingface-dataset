# Aether17/Atom-100M-v2

## Resumen

Atom-100M-v2 es un modelo de lenguaje conversacional de aproximadamente 100 millones de parametros, desarrollado por Aether17, que sigue la arquitectura Llama y esta orientado a ruso e ingles. Se distribuye unicamente en formato GGUF para llama.cpp, lo que permite ejecutarlo en CPU, dispositivos moviles y hardware de muy baja capacidad. Es la version v2 de Atom-100M, obtenida mediante un proceso de ajuste fino en tres etapas sobre el modelo base v1.

El modelo resuelve el problema de disponer de un asistente conversacional ligero, con respuestas concisas, capaz de ejecutarse en entornos donde no cabe un modelo de miles de millones de parametros. Su relevancia actual radica en que demuestra que un modelo de 100M puede cubrir chat basico, aritmetica elemental y logica simple con una huella de memoria inferior a 200 MB en F16 y unos 102 MB en Q8_0.

La arquitectura es un transformer tipo Llama con 14 capas, dimension oculta de 768, 12 cabezas de atencion con GQA (4 cabezas KV), FFN SwiGLU de 2048 y una ventana de contexto de 1024 tokens. El tokenizador es SentencePiece BPE con 16.000 tokens y el formato de chat es ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only con GQA |
| Parametros totales | ~100M (100.390.656 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (GGUF v3) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF v3 (128 tensores); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only estilo Llama con 14 capas, dimension oculta de 768, 12 cabezas de atencion y 4 cabezas KV (GQA), FFN SwiGLU de 2048, RMSNorm con eps 1e-5, RoPE con theta 10000.0 y embeddings atados (`tie_word_embeddings=true`). El tokenizador es SentencePiece BPE de 16.000 tokens con tokens especiales ChatML (`im_start`, `im_end`).

El modelo base Atom-100M (v1) se preentreno con 300M tokens procedentes de `HuggingFaceFW/fineweb-edu` y Wikipedia en ruso, seguido de un SFT inicial sobre `HuggingFaceTB/smol-smoltalk`, `IlyaGusev/ru_turbo_saiga` e `IlyaGusev/ru_turbo_alpaca`. La v2 anade tres etapas secuenciales de ajuste fino: (1) etapa `brief` para respuestas concisas con smol-smoltalk (40.000 dialogos), no_robots (8.000) y ru_turbo_saiga (12.000), filtrando respuestas de asistente a 250 caracteres maximo y con 4 system prompts opcionales en ruso e ingles; (2) etapa `distill` con respuestas de profesores fuertes (OpenHermes-2.5 con GPT-4, smol-smoltalk con Qwen2.5-72B, ru_turbo_alpaca con GPT-3.5) y un 10% de replay de la etapa anterior; (3) etapa `math` con MetaMathQA (40.000), GSM8K (7.400) y LogiQA (3.000), mas datos sinteticos generados al vuelo (20.000 de aritmetica, 6.000 de secuencias, 8.000 de problemas verbales, 14.000 de logica) y un 15% de replay. El loss se calcula solo sobre tokens de asistente, con empaquetado en secuencias de 1025 tokens, AdamW, mixed precision (bf16/fp16) y exportacion a GGUF mediante `convert_hf_to_gguf.py`.

## Capacidades

- Generacion de texto conversacional en ruso e ingles con respuestas breves (1-3 frases recomendadas).
- Razonamiento aritmetico elemental: sumas, restas, multiplicaciones con descomposicion, divisiones, porcentajes y comparaciones.
- Logica basica: transitividad, silogismos, modus ponens y modus tollens.
- Resolucion de problemas matematicos cortos de estilo GSM8K y MetaMathQA.
- Formato de chat ChatML con soporte de system prompt.
- Ejecucion en CPU y dispositivos moviles mediante llama.cpp.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional embebido en aplicaciones moviles: con el fichero Q8_0 (~102 MB) y llama.cpp, el modelo cabe en memoria de un telefono y responde en ruso o ingles con latencia baja para consultas cortas.
- Chatbot de atencion al cliente para consultas frecuentes y breves: la etapa `brief` y los system prompts de concision lo hacen adecuado para respuestas de 1-3 frases en dominios acotados, siempre con un contexto de 1024 tokens.
- Tutoria de aritmetica basica: la etapa `math` con datos sinteticos de sumas, restas, porcentajes y comparaciones permite usarlo como apoyo en ejercicios escolares elementales en ruso e ingles.
- Generacion de respuestas en entornos sin GPU: al ser un GGUF de ~100M, puede desplegarse en Raspberry Pi, mini-PC o contenedores sin acelerador, con throughput aceptable para uso interactivo.
- Filtrado y clasificacion de texto corto: su ventana de 1024 tokens y su entrenamiento en respuestas concisas permiten usarlo para etiquetar o resumir fragmentos breves en pipelines de bajo coste.
- Prototipado rapido de aplicaciones LLM: sirve como modelo de referencia para validar prompts ChatML, integrar llama-cpp-python o disenar interfaces conversacionales antes de migrar a modelos mayores.
- Educacion e investigacion sobre modelos pequenos: su card documenta con detalle las tres etapas de ajuste fino, los datasets y los hiperparametros, lo que lo convierte en un caso de estudio reproducible para investigacion en modelos de 100M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~192 MB en F16 y ~102 MB en Q8_0 para los pesos; el consumo total en inferencia es ligeramente superior por el contexto y buffers de llama.cpp.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer moderna (RTX 3060, RTX 4090) o integrada puede ejecutarlo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU actual, y tambien en CPU y moviles.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp-python`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF v3. No hay pesos safetensors publicados en el repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Atom-100M-v2 | ~100M | 1024 | ru, en | MIT | GGUF |
| Atom-100M (v1) | ~100M | no disponible | ru, en | MIT | no disponible |
| SmolLM2-135M | 135M | 8192 | en (principalmente) | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B | 0.5B | 32768 | multilingue | Apache 2.0 | safetensors, GGUF |

Atom-100M-v2 se posiciona como una alternativa bilingue ruso-ingles de tamano inferior a SmolLM2-135M y Qwen2.5-0.5B, con contexto mas corto (1024 tokens frente a 8192 y 32768) pero con licencia MIT y una huella de memoria menor. La comparativa de rendimiento cuantitativo no esta disponible porque el autor no publica benchmarks.

## Limitaciones y advertencias

- Modelo muy pequeno (~100M parametros): la model card advierte explicitamente de sus limitaciones por tamano; el conocimiento factual y la coherencia en conversaciones largas son muy limitados.
- Riesgo elevado de alucinacion en preguntas factuales, especialmente fuera de los dominios de entrenamiento (chat breve, aritmetica y logica).
- Contexto de solo 1024 tokens: no admite documentos largos ni conversaciones multi-turno extensas.
- Solo ruso e ingles; no hay soporte declarado para castellano ni otros idiomas.
- Sin tool calling, function calling, agentes, vision ni modo de razonamiento extendido.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar los terminos de los datasets de entrenamiento (algunos con condiciones propias, como OpenHermes-2.5 o MetaMathQA) si se redistribuye el modelo.
- No hay pesos en safetensors en el repo; el uso queda ligado a runtimes GGUF.
- El repo tiene 168 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Aether17/Atom-100M-v2
- Modelo base: https://huggingface.co/Aether17/Atom-100M
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk, https://huggingface.co/datasets/HuggingFaceH4/no_robots, https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga, https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/lucasmccabe/logiqa
- llama.cpp: https://github.com/ggml-org/llama.cpp
