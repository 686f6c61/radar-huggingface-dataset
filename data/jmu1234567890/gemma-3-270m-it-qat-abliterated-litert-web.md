# jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web

## Resumen

`jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web` es una conversión al formato `.task` de MediaPipe LLM Inference de un Gemma 3 270M instruction-tuned con QAT (quantization-aware training) y posteriormente "abliterado" (eliminación de la dirección de rechazo en los pesos). El modelo original lo desarrolla Google DeepMind; la cadena de derivación pasa por el checkpoint QAT sin cuantizar de Unsloth y por la versión abliterada de Chris Swanson generada con Heretic v1.0.1.

El objetivo de este artefacto es ejecutar el modelo íntegramente en el navegador mediante WebGPU y la librería `@mediapipe/tasks-genai`, sin servidor ni backend. Para ello se cuantiza a `dynamic_int8` (q8) y se empaqueta con tokenizador SentencePiece y metadatos de plantilla de chat de Gemma 3 en un único fichero de 276,24 MiB. Es relevante porque demuestra que un modelo de 270M parámetros con 4096 tokens de contexto puede correr en cliente con latencias de cientos de milisegundos, aunque con las limitaciones propias de su tamaño y de la modificación de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), con RMSNorm y atención estándar; pesos cuantizados en `dynamic_int8` |
| Parametros totales | 270 millones (270M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (`kv_cache_max_len=4096`, KV cache transpuesta, `mask_as_input=True`) |
| Tipos de cuantizacion | `dynamic_int8` (q8): pesos INT8 de rango dinámico, activaciones FP32/FP16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `.task` (MediaPipe LLM Inference / LiteRT), 289.654.876 bytes (276,24 MiB), SHA-256 `33c72b7138922b50c7764a87f875fa29c3ccf445b9252151a9387e3508b3f4a` |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 270M en su variante instruction-tuned con QAT, entrenada por Google DeepMind en `bfloat16`. Sobre ese checkpoint, Unsloth publica una versión QAT sin cuantizar y Chris Swanson aplica una ablación de la dirección de rechazo con Heretic v1.0.1, dando lugar al checkpoint abliterado del que deriva este artefacto. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La conversión a `.task` se realizó con `litert-torch` 0.12.0 y el empaquetado de MediaPipe con firmas `prefill_128`, `prefill_512` y `decode`, tokenizador SentencePiece con vocabulario de 262.144 entradas y metadatos `LlmParameters` con `start_token="<bos>"`, `stop_tokens=["<eos>", "<end_of_turn>"]` y plantilla de chat de Gemma 3. Un detalle técnico destacable es el reescalado invariante de la corriente residual: el checkpoint original en `bfloat16` alcanza un pico de ~97.700 en la capa 14, por encima del máximo de `float16` (65.504), lo que provoca `NaN` bajo WebGPU con precisión F16. La conversión aplica un factor `s = 1/32 = 0,03125` sobre `embedding_scale` y sobre las escalas `(1 + w)` de `post_attention_layernorm` y `post_feedforward_layernorm` de cada capa; como las `input_layernorm`, `pre_feedforward_layernorm` y `final_norm` son invariantes a escala, los logits se preservan (diferencia media absoluta de 1,4e-4 frente a FP32 sin reescalar) y el pico de activaciones baja a ~3.053, permitiendo ejecución limpia con `forceF32: false`.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas exactos no disponibles).
- Modo instructivo con plantilla de chat Gemma 3 basada en `<start_of_turn>` y `<end_of_turn>`.
- Contexto de hasta 4096 tokens, con firmas de prefill optimizadas para 128 y 512 tokens.
- Ejecución en navegador con WebGPU mediante `@mediapipe/tasks-genai` (versión verificada 0.10.30).
- Comportamiento "abliterado": se ha reducido la tendencia del modelo a rechazar peticiones.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes embebidos en aplicaciones web: el modelo puede cargarse en el cliente con WebGPU y generar respuestas sin enviar datos a un servidor, lo que resulta adecuado para demos, prototipos y aplicaciones con requisitos de privacidad.
- Autocompletado y redacción breve en formularios: con 4096 tokens de contexto y latencias de ~200 ms para respuestas cortas, encaja en sugerencias de texto, resúmenes de una frase y reescritura.
- Juguetes educativos y demos de IA en el navegador: permite ilustrar conceptos de inferencia local, cuantización y WebGPU sin infraestructura.
- Clasificación y etiquetado ligero de texto: prompts cortos con instrucciones cerradas para categorizar tickets, correos o comentarios en el propio cliente.
- Generación de texto creativo breve (haikus, eslóganes, descripciones): el propio autor verifica la generación de un haiku coherente en 217 ms.
- Recuperación y respuesta sobre contexto corto: el autor verifica una tarea de retrieval de 355 tokens con la firma `prefill_512`, útil para responder preguntas sobre un documento pequeño incrustado en el prompt.
- Filtrado y moderación de contenido en cliente: al estar abliterado, no es adecuado como moderador; en cambio, puede usarse para generar variaciones de texto en pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta verificaciones cualitativas y de latencia en Chrome headless con WebGPU sobre Apple Silicon (Metal-3):

| Prueba | Resultado |
|---|---|
| Carga del modelo (maxTokens 512, forceF32 false) | ~2,7 s |
| Generación de haiku (maxTokens 4096, topK 1, temperature 0) | 217 ms, salida coherente |
| Retrieval de 355 tokens (firma `prefill_512`) | 159 ms, recuperación correcta del dato |

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 276,24 MiB en disco; en ejecución con KV cache de 4096 tokens y activaciones FP16, el consumo de memoria del navegador será del orden de varios cientos de MiB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: no hay datos específicos; la verificación se hizo en Apple Silicon con Metal-3 y WebGPU.
- Compatibilidad con GPU de consumo: al ser un modelo de 270M en q8, cabe en cualquier GPU de consumo moderna con WebGPU; no se documentan pruebas en RTX 4090, A100 ni H100.
- Opciones de despliegue: `@mediapipe/tasks-genai` en navegador (WebGPU) y `ai-edge-litert` en CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.task`.
- Latencia y throughput: 217 ms para un haiku y 159 ms para un retrieval de 355 tokens en el entorno verificado; no se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web` | 270M | 4096 | `.task` (MediaPipe/LiteRT), q8 | Gemma Terms of Use | Abliterado, ejecutable en navegador con WebGPU |
| `chrisswanson/gemma-3-270m-it-qat-abliterated` | 270M | no disponible | safetensors (checkpoint original) | Gemma Terms of Use | Checkpoint abliterado sin conversión a `.task` |
| `google/gemma-3-270m-it-qat-q4_0-unquantized` | 270M | no disponible | safetensors | Gemma Terms of Use | Base oficial de Google, sin abliterar |
| `unsloth/gemma-3-270m-it-qat` | 270M | no disponible | safetensors | Gemma Terms of Use | Espejo QAT sin cuantizar de Unsloth |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Alineamiento alterado: la ablación elimina la dirección de rechazo, por lo que el modelo puede producir contenido que el Gemma original rechazaría; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Tamaño muy reducido (270M): capacidad limitada de razonamiento, matemáticas y conocimiento factual; alta probabilidad de alucinación en preguntas abiertas.
- Contexto máximo de 4096 tokens; no se documenta comportamiento más allá de ese límite.
- Idiomas soportados no especificados en la información proporcionada.
- Licencia Gemma Terms of Use: restricciones de uso comercial y política de usos prohibidos de Google; es obligatorio cumplir ambas.
- La plantilla de chat debe aplicarse manualmente en `@mediapipe/tasks-genai` en web (0.10.30), ya que `MakeSessionForPredict` limpia las plantillas de sesión.
- El formato `.task` está orientado a MediaPipe/LiteRT; no es directamente cargable en vLLM, llama.cpp u otros motores habituales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- La verificación se limita a Chrome headless con WebGPU en Apple Silicon; el comportamiento en otras GPU o navegadores no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web
- Modelo base abliterado: https://huggingface.co/chrisswanson/gemma-3-270m-it-qat-abliterated
- Espejo QAT de Unsloth: https://huggingface.co/unsloth/gemma-3-270m-it-qat
- Checkpoint oficial de Google: https://huggingface.co/google/gemma-3-270m-it-qat-q4_0-unquantized
- Paper de Gemma 3: https://arxiv.org/abs/2503.19786
- Heretic: https://github.com/p-e-w/heretic
- litert-torch: https://github.com/google-ai-edge/litert-torch
- `@mediapipe/tasks-genai`: https://www.npmjs.com/package/@mediapipe/tasks-genai
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Demo web de Gemma 3: https://github.com/tylermullen/Gemma3
