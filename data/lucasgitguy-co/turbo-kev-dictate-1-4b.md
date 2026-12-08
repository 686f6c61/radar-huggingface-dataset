# Lucasgitguy-co/Turbo-Kev-Dictate-1.4B

## Resumen

Turbo-Kev-Dictate-1.4B es un modelo multimodal de reconocimiento de voz con eliminación de disfluencias, desarrollado por el usuario independiente Lucasgitguy-co. Combina el codificador de Whisper-large-v3-turbo (congelado) con un modelo de lenguaje Qwen3.5-0.8B-Base afinado (bajo el alias Kev-0.8B), unidos mediante un proyector SwiGLU entrenado. El objetivo es recibir audio y devolver texto limpio en una sola pasada de red, eliminando muletillas, repeticiones y falsos arranques que caracterizan el habla espontánea.

La arquitectura sigue el esquema Ultravox: el encoder de audio procesa ventanas de 30 segundos en 1500 frames, que se agrupan en pilas de 8 frames y se proyectan a 187 tokens de audio por ventana de 30 segundos, inyectados en el modelo de texto como parte de la secuencia de entrada. El modelo también acepta transcripciones en texto plano y las limpia sin necesidad de audio.

A pesar del nombre comercial, el recuento real de parámetros en safetensors es de 681.021.440 (aproximadamente 0,68B), no 1,4B. La model card incluye una advertencia explícita: la puerta de calidad de la release falló en tres de cinco comprobaciones (FLEURS en test, preguntas habladas y grabaciones largas), por lo que el autor recomienda para dictado usar Whisper-turbo seguido del modo texto de este modelo en cascada, en lugar de la versión fusionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultravox: encoder Whisper-large-v3-turbo (congelado) + proyector SwiGLU + LLM Qwen3.5-0.8B-Base afinado |
| Parametros totales | 681.021.440 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en llama-server en los ejemplos de la model card) |
| Tipos de cuantizacion | GGUF Q5_K_M (texto) y q8_0 (mmproj); pesos fuente en BF16/f16 |
| Idiomas soportados | en (solo ingles; otros idiomas no soportados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (diseño Ultravox con audio_tower.*, multi_modal_projector.* y text/), GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue el diseño Ultravox. El encoder de Whisper-large-v3-turbo procesa audio en ventanas de 30 segundos generando 1500 frames; estos se agrupan en pilas de 8 frames y pasan por un proyector SwiGLU entrenado que los reduce a 187 tokens de audio por ventana. Esos tokens se insertan en la secuencia del modelo de texto Qwen3.5-0.8B-Base, que genera la transcripción limpia. El prompt de sistema y usuario sigue el patrón "<system> <user> [audio tokens] Transcribe.".

El entrenamiento se realizó sobre el dataset propio Lucasgitguy-co/turbo-kev-dictate-data, complementado con amaai-lab/DisfluencySpeech, google/fleurs y facebook/voxpopuli. El encoder de Whisper permanece congelado; solo se entrenan el proyector y el modelo de texto. El modelo base de texto es Qwen/Qwen3.5-0.8B-Base, con referencia adicional a jaredpalmer/kev-0.8b. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

La innovación principal es la fusión en una sola red de transcripción y limpieza de disfluencias, además del modo texto que permite limpiar transcripciones pegadas sin audio. El autor documenta paridad entre la implementación PyTorch y llama.cpp (tokens de prompt idénticos, mismo número de tokens de audio, coseno del proyector ≥ 0,999 en CPU).

## Capacidades

- Transcripción de voz a texto en inglés con eliminación de muletillas, repeticiones y falsos arranques.
- Modo texto: limpieza de transcripciones pegadas como mensaje de usuario, sin audio.
- Procesamiento de audio en ventanas de 30 segundos con contexto de hasta 8192 tokens.
- Integración con llama.cpp mediante llama-mtmd-cli y llama-server (API compatible con OpenAI /v1/chat/completions, con audio como input_audio).
- Conversión a GGUF mediante convert_hf_to_gguf.py (texto y proyector mmproj por separado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso de forma documentada.
- No soporta visión, audio de salida ni otros idiomas distintos del inglés.

## Casos de uso

- Dictado personal en inglés: el modelo transcribe notas de voz y elimina muletillas automáticamente, aunque la model card advierte que para dictado es más seguro usar Whisper-turbo y luego el modo texto en cascada.
- Limpieza de transcripciones existentes: se envía una transcripción ya generada como mensaje de usuario al servidor llama.cpp y se obtiene la versión limpia sin necesidad de audio.
- Preprocesado de entrevistas y podcasts: eliminación de repeticiones y falsos arranques en grabaciones de habla espontánea (el check G1 muestra un 38,21% menos de WER frente a Whisper bruto en DisfluencySpeech).
- Prototipado local en consumer hardware: al ser un modelo de 0,68B en GGUF Q5_K_M, cabe en equipos modestos y permite experimentar con pipelines de voz a texto limpio sin infraestructura cloud.
- Investigación sobre fusión multimodal: sirve como caso de estudio reproducible de arquitectura Ultravox con encoder congelado y proyector entrenado, con paridad verificada entre PyTorch y llama.cpp.
- Evaluación de calidad de ASR: el repositorio incluye checks (G1-G5) y datasets de referencia que permiten reproducir la comparación entre Whisper bruto, cascada y modelo fusionado.

## Benchmarks y rendimiento

Resultados de la model card, evaluados con llama-server sobre el modelo de texto BF16 y mmproj f16, greedy. WER en %, menor es mejor.

| Check | Whisper-turbo bruto | Cascada Whisper → Kev-texto | Turbo-Kev-Dictate (fusionado) | Regla | Resultado |
|---|---:|---:|---:|---|---|
| G1 DisfluencySpeech test (250), WER vs transcripcion limpia | 10,31 | 5,49 | 6,37 | ≥ 25% por debajo de Whisper bruto | pasa (38,21% menos) |
| G2 FLEURS en test (350), WER | 5,74 | 5,74 | 8,81 | ≤ Whisper bruto + 2,0 | falla |
| G2 LibriSpeech test-clean (300), WER | 1,85 | 2,10 | 3,42 | ≤ Whisper bruto + 2,0 | pasa |
| G3 preguntas y comandos hablados (194), % transcritos sin responder | 46,39 | – | 64,95 | ≥ 98%, ninguno 1,3x mas largo | falla |
| G5 grabaciones largas (6 × 75-81 s), WER | 11,64 | – | 30,85 | ≤ WER FLEURS + 3 | falla |

Datos adicionales: en 238 clips FLEURS de otros 24 idiomas el WER es 113,79 (no soporta otros idiomas). Un subconjunto de 30 clips puntuado directamente con PyTorch da dis 5,82, FLEURS 14,16 y prompts conservados 66,67%.

## Requisitos de hardware

- VRAM estimada: el modelo completo en BF16 ocupa aproximadamente 1,4 GB de pesos; en GGUF Q5_K_M el texto ronda los 0,5 GB y el mmproj q8_0 añade unos 0,3 GB, por lo que la inferencia completa cabe en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer sin problema; incluso en iGPU o CPU puede ejecutarse con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli, llama-server), conversión a GGUF mediante convert_hf_to_gguf.py; el subdirectorio text/ carga en transformers como modelo Qwen3.5 para modo texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Turbo-Kev-Dictate-1.4B | 0,68B | 8192 tokens | en | apache-2.0 | Fusiona ASR y limpieza; falla checks de calidad en FLEURS y audio largo |
| Whisper-large-v3-turbo | no disponible | ventanas de 30 s | multilingue | MIT (segun OpenAI) | Solo transcribe, no limpia disfluencias; mejor WER en habla leida |
| Cascada Whisper + Kev-texto | 0,68B + Whisper | 8192 tokens | en | apache-2.0 | Mejor opcion segun el autor para dictado; G1 5,49 frente a 6,37 del fusionado |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La puerta de calidad de la release falló: el modelo fusionado es peor que Whisper-turbo en habla leida limpia (FLEURS 8,81 frente a 5,74 WER) y en grabaciones largas (30,85 frente a 11,64).
- Solo transcribe el 64,95% de las preguntas dictadas en lugar de responderlas, lo que lo hace inadecuado para asistentes conversacionales por voz.
- Solo soporta inglés; en otros idiomas el WER se dispara a 113,79.
- El nombre "1.4B" no coincide con los parámetros reales (0,68B), lo que puede inducir a error en la planificación de recursos.
- Riesgo de alucinación y de alteración de contenido: en los ejemplos de la model card se observa un cambio de "he got scared" a "he gets scared", lo que indica que la limpieza puede modificar el significado.
- Licencia apache-2.0 permite uso comercial, pero la calidad demostrada desaconseja su uso en producción para dictado sin la cascada recomendada.
- El GGUF fusionado en un solo archivo no carga en llama.cpp (error "wrong number of tensors"); es necesario usar el par texto + mmproj o desempaquetar el bundle con gguf_bundle.py.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B
- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Turbo-Kev-Dictate-1.4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Lucasgitguy-co/turbo-kev-dictate-data
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Modelo base de texto: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Modelo base de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- llama.cpp: https://github.com/ggml-org/llama.cpp
