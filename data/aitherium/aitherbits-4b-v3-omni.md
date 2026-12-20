# Aitherium/AitherBits-4B-v3-Omni

## Resumen

AitherBits-4B-v3-Omni es un checkpoint multimodal nativo de 4B parámetros publicado por Aitherium, derivado y cuantizado de Qwen/Qwen3.5-4B. Combina una base densa cuantizada en formato PTQ2_A32 con rotación Hadamard-128 (1,40 GiB), un proyector de audio basado en Whisper Base (26,0 MiB más 79,2 MiB del encoder), un LoRA conjunto de audio y visión (58,2 MiB) y un proyector de visión Q8_0 (349,9 MiB), para un total de 1,91 GiB. El objetivo declarado es ofrecer voz, visión y texto nativos en un único paquete que quepa en GPU de portátil o móvil de 4-6 GB.

Su relevancia radica en la compresión agresiva: el modelo base ocupa 1,40 GiB con pesos ternarios y rotación Hadamard, lo que permite inferencia local sin depender de servicios de STT/TTS externos. El pipeline declarado es audio-text-to-text y el idioma soportado es únicamente inglés.

La contrapartida es que el formato PTQ2_A32 (tipo GGUF 145) y los ficheros `.audioproj.gguf` requieren el runtime propietario awzeal-core (awzeal-d); llama.cpp estándar no puede decodificarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-4B) con proyector de visión y graft de audio Whisper Base |
| Parametros totales | 4.205.751.296 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (configuración de ejemplo en awzeal-d; no se indica máximo oficial) |
| Tipos de cuantizacion | PTQ2_A32 ternario con rotación Hadamard-128 (base), Q8_0 (proyector de visión y encoder Whisper), LoRA en GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | orrl-1.0 (campo `license: other`, `license_name: orrl-1.0`); la model card menciona Apache-2.0 como licencia del modelo base Qwen/Qwen3.5-4B |
| Formato de pesos | GGUF (múltiples ficheros: base, audioproj, LoRA, mmproj, whisper) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros, y aplica una cuantización post-entrenamiento ternaria denominada PTQ2_A32 con rotación Hadamard de bloque 128. Según la model card, la base densa ocupa 1.502.550.848 bytes (1,40 GiB) con cero bytes de Per-Layer Embedding. Sobre esa base se añaden tres componentes: un proyector de audio que conecta un encoder Whisper Base (83.019.616 bytes, Q8_0) con el modelo de 4B (27.298.784 bytes), un LoRA conjunto de audio y visión con escala 1.0 (60.976.320 bytes) y un proyector de visión Q8_0 (366.894.624 bytes).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta el procedimiento de entrenamiento del LoRA omni ni del proyector de audio. La innovación técnica destacable es la combinación de cuantización ternaria con rotación Hadamard para reducir el peso de la base a 1,40 GiB manteniendo, según las mediciones del autor, 84,38 tok/s de decodificación en una RTX 5070 Laptop de 12 GiB.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Comprensión de audio nativa mediante el encoder Whisper Base y el proyector de audio, sin ronda externa de STT.
- Comprensión de imágenes mediante el proyector de visión Q8_0.
- Entrada multimodal combinada: texto, `data:image/...;base64,...` e `input_audio` en peticiones compatibles con OpenAI `/v1/chat/completions`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Síntesis de voz (TTS): no disponible; el modelo cubre comprensión de audio, no generación.

## Casos de uso

- Asistente de voz en dispositivo móvil: el bundle completo de 1,91 GiB cabe en GPU de móvil o portátil de 4-6 GB, permitiendo dictado y consultas por voz con comprensión de audio local y sin conexión a la nube.
- Análisis de imágenes en el borde: con el proyector de visión Q8_0 (349,9 MiB) el modelo puede describir o responder preguntas sobre capturas y fotos en un portátil con GPU consumer, evitando enviar imágenes a servicios externos.
- Transcripción y resumen de reuniones locales: el encoder Whisper Base integrado transcribe audio y el modelo de 4B resume o responde preguntas sobre el contenido en una sola pasada, sin pipeline STT separado.
- Atención al cliente en inglés con entrada de voz: gracias al contexto de 8.192 tokens y a la entrada de audio nativa, puede gestionar conversaciones multi-turno donde el usuario habla y el modelo responde en texto.
- Prototipado de aplicaciones omni en local: el servidor awzeal-d expone una API compatible con OpenAI en `127.0.0.1:10000`, lo que permite sustituir llamadas a la nube por inferencia local durante el desarrollo.
- Evaluación de cuantización ternaria en investigación: el formato PTQ2_A32 con rotación Hadamard-128 y las mediciones publicadas (84,38 tok/s en RTX 5070 Laptop, TTFT de 180,7 ms) sirven como referencia para estudiar el impacto de la cuantización ternaria en modelos multimodales de 4B.
- Despliegue en flotas de dispositivos: el autor propone agrupar móviles y PC en un endpoint local compartido (aitherium.com/pool), escenario aplicable a entornos con hardware heterogéneo y requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas publicadas son de rendimiento en inferencia, medidas por el autor en una NVIDIA GeForce RTX 5070 Laptop GPU de 12 GiB con awzeal-d, KV en fp16 y contexto de 8.192:

| Metrica | Valor medido |
|---|---|
| Decodificación batch=1 (greedy, temp=0.0) | 84,38 tok/s (pico 93,62 tok/s) |
| Time-To-First-Token (sin caché) | 180,7 ms |
| Media en producción de 13 horas (212 peticiones, 392.429 tokens) | 47,01 tok/s decodificación; 469,97 tok/s prefill |
| VRAM de pesos base | 1,399 GiB |
| VRAM del proyector de visión | 345,4 MiB |
| VRAM del graft de audio (AudioProj + Whisper Base) | 116,3 MiB |
| VRAM total residente omni | 1,85 GiB |

## Requisitos de hardware

- VRAM estimada: 1,85 GiB de pesos residentes para el bundle omni completo según medición del autor; el repositorio ocupa 2,0 GB en disco.
- GPU recomendadas: el autor reporta mediciones en RTX 5070 Laptop (12 GiB); por tamaño, el bundle cabe en cualquier GPU con 3-4 GB libres de VRAM.
- GPU consumer: sí, cabe en portátiles y móviles con 4-6 GB de VRAM según la model card; no se han publicado mediciones en RTX 4090, A100 o H100.
- Opciones de despliegue: awzeal-d de Aitherium/awzeal-core, con API compatible con OpenAI. llama.cpp estándar no soporta el tipo GGUF 145 (PTQ2_A32) ni los ficheros `.audioproj.gguf`. No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: TTFT de 180,7 ms sin caché y 84,38 tok/s de decodificación en RTX 5070 Laptop; 47,01 tok/s de decodificación y 469,97 tok/s de prefill como media en producción.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo que permitan una comparación de rendimiento con alternativas. La comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| AitherBits-4B-v3-Omni | 4,2B (base 1,40 GiB) | 8.192 (ejemplo) | orrl-1.0 (base Apache-2.0) | awzeal-d | Texto, visión y audio nativos; inglés |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache-2.0 | llama.cpp y otros estándar | Modelo base sin cuantización ternaria ni audio/visión |
| AitherBits-4B-v2-PTQ1_0 | No disponible | No disponible | No disponible | CPU/WebGPU/WASM | Variante PTQ1_0 citada por el autor para CPU y WebGPU |
| AitherZeal-35B-v2.1-PTQ1_0-MoTE | 35B (MoE) | 1M (según el autor) | No disponible | awzeal | Tier superior para código y contexto largo |

## Limitaciones y advertencias

- Idiomas: solo inglés; no hay soporte multilingüe declarado.
- Dependencia de runtime: el formato PTQ2_A32 y los ficheros `.audioproj.gguf` solo se decodifican con awzeal-core; llama.cpp y otros motores estándar no son compatibles, lo que limita la portabilidad.
- Licencia: el campo de licencia es `orrl-1.0` con `license: other`, mientras que la model card menciona Apache-2.0 como licencia del modelo base. Es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación: no hay evaluaciones publicadas de calidad; el impacto de la cuantización ternaria PTQ2_A32 sobre la fidelidad de las respuestas no está medido.
- Capacidades no verificadas: no se documentan tool calling, agentes, modo de razonamiento ni TTS; no deben asumirse en producción.
- Métricas de rendimiento: proceden del propio autor y de una única configuración de hardware (RTX 5070 Laptop); no hay verificación independiente.
- Contexto: la ventana de 8.192 tokens aparece solo en el ejemplo de lanzamiento; no se especifica el máximo oficial del modelo.
- Madurez del ecosistema: el repositorio tiene 0 likes y 1.789 descargas en el momento de la consulta; la documentación de entrenamiento y evaluación es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherBits-4B-v3-Omni
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor de inferencia awzeal-core: https://github.com/Aitherium/awzeal-core
- Familia de modelos Aitherium: https://huggingface.co/Aitherium
- Variante PTQ1_0 para CPU/WebGPU: https://huggingface.co/Aitherium/AitherBits-4B-v2-PTQ1_0
- Variante 35B MoE: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Proyector de audio Whisper Small: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Pool de dispositivos: https://aitherium.com/pool
- Aither Model Forge: https://app.aitherium.com/forge/models
