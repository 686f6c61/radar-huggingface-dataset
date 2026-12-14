# jinhwan000/qwen3-tts-0.6b-customvoice-ov

## Resumen

`jinhwan000/qwen3-tts-0.6b-customvoice-ov` es una exportación a OpenVINO IR del modelo de síntesis de voz `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice`, publicado por el usuario jinhwan000. El modelo original, desarrollado por el equipo Qwen, es un sistema text-to-speech de 0,6 mil millones de parámetros que genera audio a 12 Hz de tasa de frames y permite seleccionar entre un conjunto de voces predefinidas (preset speakers) en lugar de requerir un x-vector de referencia. La exportación está dividida en varias partes (`talker`, `dec_transformer`, `frame_head`, `dec_back`) para habilitar batching continuo por rondas, de forma que múltiples peticiones de síntesis comparten una misma GPU avanzando un frame de 80 ms por ronda.

La relevancia de esta ficha radica en que permite desplegar un TTS multilingüe de calidad sobre hardware Intel (validado en una Intel Arc B580 con OpenVINO 2026.4.1), con soporte para alrededor de 64 peticiones concurrentes en tiempo real. El modelo cubre diez idiomas (chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano) y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial. La validación publicada se limita a coreano y a comparaciones de paridad numérica frente a la referencia fp32, no a métricas perceptuales de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en transformer con predictor de códigos y decoder de codec; exportado a OpenVINO IR en partes (`talker`, `dec_transformer`, `frame_head`, `dec_back`) |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OpenVINO IR en f16 (validado en Arc B580); KV cache en f16; `ACTIVATIONS_SCALE_FACTOR=8` en frame head |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (XML/BIN); requiere además `model.safetensors`, `config.json`, `generation_config.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json` y `speech_tokenizer/config.json` del repositorio original |

## Arquitectura y entrenamiento

El modelo base `Qwen3-TTS-12Hz-0.6B-CustomVoice` es un sistema de síntesis de voz autorregresivo que opera a 12 Hz, es decir, genera un frame de audio cada 80 ms. La arquitectura se compone de un `talker` (hidden size 1024) que produce los códigos de habla, un predictor de códigos y un decoder (`dec_transformer` + `dec_back`) que reconstruye la forma de onda a partir de dichos códigos. En esta variante CustomVoice, la identidad del hablante se selecciona mediante un identificador de preset speaker (`talker_config.spk_id` en `config.json`), que se inyecta como una fila de embedding del codec en lugar de un x-vector. Los hablantes predefinidos son serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan.

La exportación a OpenVINO IR divide el grafo en cuatro piezas para permitir batching continuo por rondas: `talker.xml` y `dec_transformer.xml` se convierten con PagedAttention y `sliding_window` = 72, mientras que `frame_head.xml` y `dec_back.xml` usan buckets estáticos. La model card advierte de un caveat importante: `dec_back` debe compilarse sin la caché de compilación de OpenVINO, ya que cargado desde caché produce audio incorrecto en buckets ≥ 16 sobre la Arc B580. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en diez idiomas: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- Selección de voz entre nueve preset speakers identificados por nombre (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric, dylan).
- Generación de audio a 12 Hz (frames de 80 ms), con decodificación de forma de onda mediante el decoder del codec.
- Batching continuo por rondas: múltiples peticiones de síntesis comparten una GPU avanzando un frame por ronda, lo que permite atender decenas de solicitudes concurrentes.
- No se indica soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente de texto a voz.
- No se documentan capacidades de clonación de voz con referencia arbitraria en esta variante (CustomVoice usa preset speakers en lugar de x-vector).

## Casos de uso

- Atención al cliente automatizada: el modelo puede generar respuestas habladas en varios idiomas con voces consistentes (preset speakers), integrándose en un pipeline de IVR o chatbot donde el batching continuo permite atender muchas llamadas concurrentes sobre una sola GPU.
- Audiolibros y narración de contenidos: síntesis de texto largo en diez idiomas con una voz fija por personaje o sección, aprovechando la tasa de 12 Hz para generar audio de forma eficiente en hardware Intel.
- Accesibilidad y lectura de pantalla: conversión de notificaciones, artículos o mensajes en voz sintética para usuarios con discapacidad visual, desplegable en equipos con GPU Intel Arc.
- Generación de voz para asistentes y dispositivos embebidos: al ser un modelo de 0,6 B en OpenVINO IR, puede ejecutarse en plataformas Intel con aceleración por GPU o NPU, sirviendo a asistentes locales con baja dependencia de la nube.
- Doblaje y localización de contenido: producción de pistas de voz en distintos idiomas (es, fr, de, it, pt, ru, ja, ko, zh, en) para vídeos, tutoriales o material formativo, manteniendo una voz coherente por hablante preset.
- Sistemas de respuesta por voz en tiempo real: integración en pipelines de streaming donde el batching continuo por rondas permite mezclar peticiones de varios usuarios y mantener latencia controlada con decenas de solicitudes simultáneas.
- Prototipado de interfaces conversacionales: evaluación rápida de voces y flujos de diálogo en entornos de desarrollo con OpenVINO antes de migrar a un despliegue en producción.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí una validación de paridad numérica frente a la referencia fp32 oficial con cuatro casos en coreano de 249 frames en modo greedy:

| Dispositivo | Talker hidden (RMS relativo, media por caso) | Códigos greedy vs referencia (c0 · code predictor) | SNR de decodificación vs decoder oficial |
|---|---|---|---|
| Arc B580 f16 | 2,7–3,6e-3 | 99,6–100 % · 99,3–99,9 % | 43,0–55,4 dB |

En cuanto a rendimiento, la model card indica que la velocidad es cercana a `qwen3-tts-0.6b-base-ov` con prompts solo de x-vector, y que soporta aproximadamente 64 peticiones concurrentes en tiempo real sobre la Intel Arc B580. No se proporcionan cifras de latencia por petición ni throughput en frames por segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,9 GB y la validación usa f16 con KV cache en f16, por lo que el consumo debería situarse en el orden de pocos GB, pero no se publica una cifra concreta.
- GPU recomendadas: Intel Arc B580 (validada con OpenVINO 2026.4.1); al ser OpenVINO IR, está orientado a hardware Intel (GPU Arc e iGPU) y no se documenta compatibilidad con NVIDIA o AMD.
- Cabe en consumer GPU: sí, al menos en Intel Arc B580; no se confirma compatibilidad con otras GPU de consumo.
- Opciones de despliegue: runtime de OpenVINO con compilación de las cuatro partes IR (`talker`, `dec_transformer`, `frame_head`, `dec_back`), PagedAttention con `sliding_window` = 72 y buckets estáticos para `frame_head` y `dec_back`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 64 peticiones concurrentes en tiempo real sobre Arc B580; no se detallan latencias individuales.
- Caveat de despliegue: compilar `dec_back` sin la caché de compilación de OpenVINO para evitar audio incorrecto en buckets ≥ 16 en la Arc B580.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| `jinhwan000/qwen3-tts-0.6b-customvoice-ov` (este) | 0,6 B | No disponible | 10 idiomas | Apache-2.0 | OpenVINO IR, validado en Arc B580 |
| `jinhwan000/qwen3-tts-0.6b-base-ov` | 0,6 B | No disponible | No disponible en la información | Apache-2.0 (según upstream) | OpenVINO IR; requiere x-vector en el prompt |
| `jinhwan000/qwen3-tts-1.7b-base-ov` | 1,7 B | No disponible | No disponible en la información | Apache-2.0 (según upstream) | OpenVINO IR; misma receta de conversión |
| `Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice` | 0,6 B | No disponible | 10 idiomas | Apache-2.0 | Pesos originales (safetensors y tokenizer) |

La diferencia clave frente a la variante Base es que CustomVoice usa preset speakers en lugar de un x-vector de referencia, y según la model card no recorta los finales de frase en las pruebas realizadas. Frente a la variante de 1,7 B, esta de 0,6 B es más ligera y comparte la misma receta de conversión y runtime.

## Limitaciones y advertencias

- La validación publicada se limita a coreano; aunque las partes son independientes del idioma, no hay pruebas publicadas de calidad en el resto de los diez idiomas.
- No se publican métricas perceptuales (MOS, WER, similitud de hablante) ni benchmarks estándar; la única evidencia es la paridad numérica frente a la referencia fp32.
- El modelo está orientado a OpenVINO y hardware Intel; no se documenta soporte para CUDA, ROCm ni otros runtimes.
- Caveat técnico de compilación: `dec_back` cargado desde la caché de compilación de OpenVINO produce audio incorrecto en buckets ≥ 16 sobre Arc B580.
- Requiere archivos adicionales del repositorio original (`model.safetensors`, `config.json`, `generation_config.json`, `vocab.json`, `merges.txt`, `tokenizer_config.json`, `speech_tokenizer/config.json`); el IR por sí solo no es suficiente.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un TTS autorregresivo puede producir artefactos o pronunciaciones erróneas en texto fuera de dominio.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base upstream.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jinhwan000/qwen3-tts-0.6b-customvoice-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Exportación de referencia con receta de conversión: https://huggingface.co/jinhwan000/qwen3-tts-1.7b-base-ov
- Variante Base de 0,6 B: https://huggingface.co/jinhwan000/qwen3-tts-0.6b-base-ov
