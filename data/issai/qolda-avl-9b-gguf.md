# issai/Qolda-AVL-9B-GGUF

## Resumen

Qolda-AVL-9B-GGUF es la conversión a formato GGUF de issai/Qolda-AVL-9B, un modelo multimodal de 9B parámetros (8.190.735.360 pesos según metadatos del Hub) que combina texto, visión y audio en un único pipeline image-text-to-text. Está construido sobre Qwen3-VL-8B-Thinking como backbone de lenguaje y visión, al que se añade una rama de audio basada en un encoder Whisper-large-v3-turbo afinado, con una técnica de inyección denominada DeepStack audio.

El modelo está orientado a kazajo (kk), ruso (ru) e inglés (en), con especial énfasis en el kazajo (50% del corpus de calibración de la importance matrix). Su relevancia actual radica en que ofrece capacidades audio-vision-language en un tamaño de 9B ejecutable en GPU de consumo mediante llama.cpp, algo poco común para lenguas de baja representación como el kazajo.

La conversión incluye cuantizaciones desde BF16 (16,4 GB) hasta Q4_K_M (5,0 GB), con projectores multimodales separados (vision-only para llama.cpp estándar y audio+vision para llama.cpp parcheado), además de un parche que añade la arquitectura `qwen3avl` al runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-8B-Thinking + encoder Whisper-large-v3-turbo para audio); 36 capas, hidden size 4096, M-RoPE interleaved [24,20,20], rope θ = 5M |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en los ejemplos de la model card con `-c 16384`); longitud máxima nativa no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (imatrix), Q4_K_M (imatrix); projectores en F16 |
| Idiomas soportados | Kazajo (kk), ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (subcarpetas por precisión), projectores mmproj en GGUF F16, importance matrix GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tres ramas. El backbone de lenguaje y visión es Qwen3-VL-8B-Thinking, con 36 capas, hidden size de 4096, cabeza de salida no atada (untied output head), M-RoPE interleaved con proporciones [24,20,20], rope θ = 5M y visual DeepStack de 3 capas. La rama de visión es el ViT estándar de Qwen3-VL (27 capas, taps DeepStack en las capas 8/16/24), sin cambios respecto al upstream. La rama de audio es nueva: un encoder Whisper-large-v3-turbo afinado (32 capas, 128 bins mel, embeddings posicionales aprendidos durante el fine-tune) más una cabeza de proyección personalizada (LayerNorm → Linear → GELU → Linear) hacia el espacio de embeddings del LLM.

La innovación técnica destacable es el DeepStack audio: características extraídas de las capas 8, 16 y 24 del encoder Whisper se inyectan en las tres primeras capas del LLM, replicando el mecanismo de DeepStack visual de Qwen3-VL. La conversión a GGUF reproduce exactamente el cómputo de Hugging Face, incluyendo la ejecución del encoder sobre la ventana mel completa de 30 s (con padding) emitiendo solo los tokens del prefijo válido. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en kazajo, ruso e inglés.
- Comprensión de imágenes (image QA, descripción detallada, OCR visual según el pipeline image-text-to-text).
- Procesamiento de audio: transcripción literal de voz y audio QA. El audio se procesa en ventanas de 30 s; audios más largos se dividen en ventanas consecutivas.
- Razonamiento multimodal con modo thinking heredado de Qwen3-VL-8B-Thinking (etiquetas think).
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a kk, ru, en.

## Casos de uso

- Transcripción de voz en kazajo y ruso: mediante `llama-mtmd-cli --audio speech.wav` con el projector audio+vision, el modelo transcribe literalmente el audio; útil para subtitulado, actas de reuniones o atención ciudadana en kazajo, lengua con pocos modelos ASR-LLM integrados.
- Audio QA en centros de atención telefónica: el modelo responde preguntas sobre el contenido de grabaciones de hasta 30 s por ventana, permitiendo clasificar llamadas o extraer información sin pipeline ASR separado.
- Descripción y análisis de imágenes en kazajo: con el projector vision-only funciona en llama.cpp estándar, adecuado para accesibilidad (descripción de imágenes para usuarios ciegos) o moderación de contenido en plataformas regionales.
- Servidor OpenAI-compatible multimodal: `llama-server` expone chat completions con imagen y audio, permitiendo integrar el modelo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Procesamiento documental con OCR y contexto largo: con 16.384 tokens de contexto puede procesar documentos escaneados o capturas con texto en kk/ru/en y responder preguntas sobre ellos.
- Despliegue en entornos con GPU de consumo: la cuantización Q4_K_M (5,0 GB) más el projector vision-only (1,2 GB) cabe en GPUs de 8-12 GB, habilitando prototipos locales de asistentes multimodales en kazajo sin infraestructura cloud.
- Evaluación e investigación de lenguas de baja representación: la importance matrix trilingüe (kk 50% / ru 25% / en 25%) y las cuantizaciones publicadas permiten estudiar el impacto de la cuantización en lenguas minoritarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + projector vision-only): BF16 ~16,4 GB + 1,2 GB; Q8_0 ~8,7 GB + 1,2 GB; Q6_K ~6,7 GB + 1,2 GB; Q5_K_M ~5,9 GB + 1,2 GB; Q4_K_M ~5,0 GB + 1,2 GB. Con projector audio+vision (2,6 GB) hay que sumar ~1,4 GB adicionales respecto al vision-only.
- GPU recomendadas: A100, H100 o RTX 4090 para BF16 y Q8_0 con contexto largo; RTX 3090/4080 para Q6_K y Q5_K_M; RTX 3060 12 GB o similares para Q4_K_M con vision-only.
- Cabe en GPU de consumo: sí, con Q4_K_M (recomendado mínimo por el autor) y Q5_K_M en GPUs de 8-12 GB; el projector audio+vision requiere ~1,4 GB extra.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) con `-ngl 99`; versión estándar para texto+visión, versión parcheada (checkout `ea63b4d` + `qwen3avl-support.patch`) para audio. vLLM, TGI, Ollama: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Sampling sugerido por el autor: `--temp 0.7 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qolda-AVL-9B-GGUF | 8,19B | 16.384 (usado en ejemplos) | Texto, visión, audio | kk, ru, en | Apache-2.0 | GGUF |
| Qwen3-VL-8B-Thinking | ~8B | no disponible | Texto, visión | Multilingüe (amplio) | no disponible | safetensors, GGUF |
| Whisper-large-v3-turbo | ~809M | no disponible | Audio (ASR) | Multilingüe | no disponible | safetensors, GGUF |

Qolda-AVL-9B se diferencia de Qwen3-VL-8B-Thinking por añadir la rama de audio y el enfoque trilingüe kk/ru/en con calibración específica para kazajo; frente a Whisper-large-v3-turbo, no es solo ASR sino un modelo generativo multimodal que puede razonar sobre el audio. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El audio solo funciona con llama.cpp parcheado (checkout `ea63b4d` + `qwen3avl-support.patch`); con llama.cpp estándar solo hay texto y visión. Aproximar el projector de audio (por ejemplo, eliminando DeepStack) degrada la calidad según el autor.
- El audio se procesa en ventanas de 30 s; audios más largos se dividen, lo que puede perder contexto entre ventanas.
- Idiomas soportados limitados a kazajo, ruso e inglés; el rendimiento en otras lenguas no está documentado.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Thinking y Whisper-large-v3-turbo tienen sus propias licencias que deben verificarse antes de producción.
- El repo ocupa 46,5 GB por incluir todas las precisiones; descargar solo la subcarpeta necesaria.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validación comunitaria.
- No hay información sobre soporte de tool calling, agentes ni benchmarks; no asumir estas capacidades en producción sin evaluarlas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/issai/Qolda-AVL-9B-GGUF
- Modelo base: https://huggingface.co/issai/Qolda-AVL-9B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Encoder de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- Projectores: https://huggingface.co/issai/Qolda-AVL-9B-GGUF/tree/main/mmproj
- llama.cpp: https://github.com/ggml-org/llama.cpp
