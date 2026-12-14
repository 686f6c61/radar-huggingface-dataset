# jinhwan000/qwen3-tts-1.7b-base-ov

## Resumen

qwen3-tts-1.7b-base-ov es una exportación a OpenVINO IR del modelo de síntesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicada por el usuario jinhwan000. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de los pesos originales de Qwen a formato OpenVINO, dividida en varias partes (talker, text_proj, frame_head, dec_transformer, dec_back y decoder_host) para permitir un batching continuo por rondas: múltiples peticiones de síntesis comparten una misma GPU y cada una avanza un frame de 80 ms por ronda.

El modelo subyacente es un TTS de Qwen con arquitectura de tipo transformer stateful y decodificador de voz basado en codecs RVQ (residual vector quantization) de 16 codebooks, con una frecuencia de frame de 12 Hz (80 ms por frame) y salida PCM a 24 kHz. Con 1.700 millones de parámetros, está pensado para síntesis multiidioma y clonación de voz, y soporta diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.

La relevancia de esta ficha radica en que es una de las pocas exportaciones OpenVINO de un TTS de Qwen con soporte de batching continuo, validada sobre una GPU Intel Arc B580 con OpenVINO 2026.4.1. El autor advierte de que no es una exportación de optimum-intel ni de OpenVINO GenAI, sino que las partes se controlan mediante un shim en C++ (API C++ de OpenVINO) y un planificador de rondas en C#. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer stateful (talker de 28 capas) + decodificador de voz con transformer de 8 capas y codecs RVQ de 16 codebooks |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en f32; la precisión de ejecución se decide con hints del dispositivo (f16 para partes paginadas y KV cache en la Arc B580); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (.xml + .bin) + decoder_host.safetensors (tabla rvq_table [16, 2048, 512] f32); requiere además model.safetensors, config.json, tokenizer y speech_tokenizer del repo original |

## Arquitectura y entrenamiento

La arquitectura se compone de un talker (cuerpo de 28 capas más normalización final) con forma de LM stateful, un text_projection (MLP), un frame_head que incluye la cabeza de codec, el muestreo del codebook 0 (con penalización por repetición, regla EOS, top-k 50 y CDF inversa) y 15 pasos de predictor de códigos desenrollados, un dec_transformer (pre_conv plegada en una Linear sobre [x(t−2), x(t−1), x(t)] más un transformer de 8 capas stateful) y un dec_back con upsampling y bloques convolucionales que genera PCM a 24 kHz. La conversión a PagedAttention se aplica en tiempo de carga sobre talker y dec_transformer; el frame_head y la mitad trasera del decodificador se compilan una vez por bucket estático de número de peticiones.

El modelo base Qwen3-TTS-12Hz-1.7B-Base procede de Qwen; esta exportación no añade entrenamiento nuevo, sino que reorganiza los pesos para inferencia eficiente en OpenVINO. El autor documenta detalles de implementación relevantes: la activación Snake se reescribe como x + c − c·cos(2a·x) para evitar que la forma directa con Power(·, 2) se ejecute como pow genérico en GPU y ralentice casi el doble esa parte; el frame_head necesita ACTIVATIONS_SCALE_FACTOR=8 para evitar desbordamiento de f16 en los productos gate·up (que alcanzan ~170.000); y no se debe cargar dec_back desde la caché de compilación de OpenVINO en la Arc B580, porque produce PCM incorrecto en algunos buckets ≥ 16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) multiidioma en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Clonación de voz en dos modos: x-vector only (económico pero con deriva de hablante en hasta un tercio de las locuciones en las pruebas del autor) e ICL (recomendado, con transcripción de referencia y frames de codec, sin deriva en 72 de 72 locuciones y similitud de hablante de 0,990 frente a 0,98 del modo x-vector).
- Batching continuo por rondas: muchas peticiones de síntesis comparten una GPU, cada una avanzando un frame de 80 ms por ronda.
- Generación de PCM a 24 kHz a partir de códigos RVQ de 16 codebooks.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada o modo de razonamiento; el pipeline es exclusivamente text-to-speech.

## Casos de uso

- Clonación de voz para doblaje y localización: el modo ICL permite replicar la voz de un hablante con similitud de 0,990 y sin deriva en las pruebas del autor, adecuado para doblar contenido a los diez idiomas soportados manteniendo la identidad vocal.
- Audiolibros y narración automatizada: el modelo genera PCM a 24 kHz con frames de 80 ms, lo que permite narrar textos largos en varios idiomas y mantener una voz consistente mediante el estado del decodificador reutilizado por voz.
- Asistentes de voz en producción: el batching continuo por rondas permite atender muchas peticiones concurrentes en una sola GPU Intel Arc, lo que encaja en servicios de atención al cliente con síntesis en tiempo real.
- Generación de voces para vídeos y contenido educativo: la clonación ICL con transcripción de referencia permite crear voces personalizadas para cursos, tutoriales o material formativo en español, inglés, francés, alemán, etc.
- Integración en pipelines de accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad, con salida PCM de 24 kHz y soporte de diez idiomas.
- Prototipado en hardware Intel: al estar exportado a OpenVINO IR, es adecuado para desplegar TTS en GPUs Intel Arc o en CPU (f32) sin depender de CUDA, por ejemplo en estaciones de trabajo con Arc B580.
- Síntesis de voz para videojuegos y NPC: la clonación de voz y el batching permiten generar diálogos de varios personajes con voces distintas y atender varias peticiones simultáneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye mediciones cualitativas del autor (similitud de hablante de 0,990 en modo ICL frente a 0,98 en x-vector, y 0 de 72 locuciones con deriva en ICL frente a hasta un tercio en x-vector), pero no tablas de MMLU, HumanEval, GSM8K ni métricas objetivas de TTS como MOS o WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 6,9 GB y los pesos se almacenan en f32, por lo que se requiere al menos esa magnitud de memoria, con ejecución en f16 en la Arc B580.
- GPU recomendadas: Intel Arc B580 (validada por el autor con OpenVINO 2026.4.1 y driver 32.0.101.8991); no se documentan pruebas en A100, H100 ni RTX 4090, ya que la exportación es específica de OpenVINO.
- Consumer GPU: sí, cabe en una Intel Arc B580; en CPU se ejecuta en f32 (f32 no compila en la B580, que da CL_BUILD_PROGRAM_FAILURE).
- Opciones de despliegue: OpenVINO con API C++ (shim propio) y planificador de rondas en C#; no es compatible con optimum-intel ni OpenVINO GenAI; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que compilar dec_back sin caché tarda bien menos de un segundo por bucket y que la activación Snake reescrita evita que esa parte (aproximadamente el 58 % de la mitad trasera del decodificador) sea casi el doble de lenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| qwen3-tts-1.7b-base-ov | 1,7B | no disponible | 10 | Apache 2.0 | OpenVINO IR + safetensors | Exportación OpenVINO con batching continuo, validada en Intel Arc B580 |
| qwen3-tts-0.6b-base-ov | 0,6B | no disponible | no disponible | Apache 2.0 | OpenVINO IR | Misma familia, versión menor del mismo autor |
| qwen3-tts-0.6b-customvoice-ov | 0,6B | no disponible | no disponible | Apache 2.0 | OpenVINO IR | Misma familia, variante custom voice del mismo autor |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7B | no disponible | 10 | Apache 2.0 | safetensors | Modelo base original de Qwen, sin exportación OpenVINO |

## Limitaciones y advertencias

- El modo de clonación x-vector only presenta deriva de hablante en hasta un tercio de las locuciones en las pruebas del autor; se recomienda el modo ICL para producción.
- El modelo a veces emite EOS en mitad de la última sílaba, lo que corta la locución de forma abrupta (issue #55 del repositorio oficial); la implementación oficial también lo hace.
- El frame_head desborda f16 sin ACTIVATIONS_SCALE_FACTOR=8, lo que produce códigos predichos incorrectos de forma silenciosa.
- No se debe cargar dec_back desde la caché de compilación de OpenVINO en la Arc B580: algunos buckets ≥ 16 generan PCM y estado incorrectos (SNR de decodificación ~0 dB, ruido recortado); hay que compilarlo con CACHE_DIR vacío.
- El encoder de referencia para clonación ICL debe ejecutarse en fp32; en bf16 elige otros códigos en la mayoría de frames y el prompt deja de coincidir con el oficial.
- f32 no compila en la Arc B580 (CL_BUILD_PROGRAM_FAILURE); solo CPU ejecuta f32.
- La exportación no es de optimum-intel ni de OpenVINO GenAI, y requiere un shim en C++ y un planificador en C# propios, lo que limita su portabilidad a otros stacks.
- No se dispone de información sobre sesgos, riesgo de alucinación en texto o limitaciones de contexto del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinhwan000/qwen3-tts-1.7b-base-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Misma familia, 0.6B base: https://huggingface.co/jinhwan000/qwen3-tts-0.6b-base-ov
- Misma familia, 0.6B custom voice: https://huggingface.co/jinhwan000/qwen3-tts-0.6b-customvoice-ov
