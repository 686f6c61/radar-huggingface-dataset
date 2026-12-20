# kiel2/kiel-3.6-Omni

## Resumen

kiel-3.6-Omni es un modelo multimodal unificado publicado por kiel2 (KielTech) y construido como un ajuste fino de deepseek-ai/Janus-Pro-7B. Combina comprension de vision, generacion de imagenes autorregresiva, razonamiento de texto y un pipeline de audio/voz (transcripcion y sintesis WAV) en un unico checkpoint consolidado de aproximadamente 7.420 millones de parametros en float16.

El modelo se presenta como proposito general, con enfasis adicional en robótica y flujos de trabajo ROS 2 Humble (espacio de trabajo `kiel_ws`, nodo `head_controller_node`). Su interes practico radica en que integra en un solo artefacto tareas que habitualmente requieren varios modelos separados: entendimiento de imagen, generacion de imagen con classifier-free guidance, generacion de texto y conversion texto-voz.

La arquitectura subyacente hereda el diseno de Janus-Pro-7B, con codificacion separada para comprension visual y generacion visual mediante tokens visuales discretos. El repositorio incluye un modulo Python propio (`kiel_3_6_omni.py`) con funciones auxiliares para texto, imagen y voz, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal unificada basada en Janus-Pro-7B (transformer con codificador de vision y decodificador de tokens visuales) |
| Parametros totales | 7.420.434.059 (~7,4 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en float16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, float16, 14,8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre `deepseek-ai/Janus-Pro-7B`, un modelo multimodal unificado que desacopla la codificacion de comprension visual y la generacion visual: usa un codificador para entender imagenes y un vocabulario de tokens visuales discretos para sintetizar imagenes de forma autorregresiva. kiel-3.6-Omni aplica un ajuste fino con pesos fusionados (merged fine-tuned weights) sobre esa base, consolidando todo en un unico `model.safetensors` de 14,8 GB.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; estos datos figuran como no disponibles. Como innovaciones tecnicas destacables, el repositorio aporta un modulo de ejecucion unificado (`kiel_3_6_omni.py`) que expone funciones especificas: `generate_omni_3_6` para texto, `generate_omni_image` para generacion de imagen con `cfg_weight` y `seed`, `transcribe_audio_if_needed` para transcripcion, `speak_reply_to_wav` y `voice_chat_kiel_3_6` para sintesis de voz WAV, y `decode_omni_tokens` para recuperacion de limites de palabra. La generacion de imagen emplea guiado sin clasificador (classifier-free guidance) con un parametro `cfg_weight` configurable.

## Capacidades

- Generacion de texto y razonamiento general, incluyendo explicaciones tecnicas y diagnosticos de ROS 2 Humble.
- Comprension de vision: analisis de imagenes junto a prompts de texto mediante marcador `<image_placeholder>`, util para inspeccion de escenas, revision de interfaces o documentos y contexto visual.
- Generacion de imagenes autorregresiva a partir de prompts de texto con tokens visuales discretos y classifier-free guidance.
- Pipeline de audio y voz: transcripcion de voz a texto (`transcribe_audio_if_needed`) y sintesis de texto a voz en WAV (`speak_reply_to_wav`, `voice_chat_kiel_3_6`).
- Soporte de flujos de robotica y ROS 2 Humble (`kiel_ws`, `head_controller_node`).
- Recuperacion de limites de palabra en la decodificacion (`decode_omni_tokens`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.

## Casos de uso

- Asistente tecnico para ROS 2 Humble: el modelo puede responder consultas sobre diagnostico de nodos, estado de `kiel_ws` y flujos de `head_controller_node`, integrándose en herramientas de soporte para desarrolladores de robotica.
- Generacion de imagenes para prototipado visual: mediante `generate_omni_image` con `cfg_weight` y semilla fija, se pueden producir renders de producto o conceptos de hardware de forma reproducible en pipelines de diseno.
- Revision visual de documentos e interfaces: el modelo analiza imagenes junto a un prompt de texto para inspeccionar capturas de UI, esquemas o componentes de hardware, aprovechando el marcador `<image_placeholder>`.
- Asistentes de voz interactivos: combinando transcripcion (`transcribe_audio_if_needed`) y sintesis WAV (`voice_chat_kiel_3_6`), se puede construir un bucle de conversacion por voz para aplicaciones de escritorio o robotica.
- Desarrollo de software y aplicaciones: la model card menciona soporte para flujos de software y desarrollo de aplicaciones, adecuado para asistencia de codigo y explicaciones tecnicas en entornos de desarrollo.
- Atencion al cliente multimodal: al aceptar texto e imagen, el modelo puede gestionar consultas donde el usuario adjunta una captura o foto del problema, con respuestas de texto o voz.
- Educacion y explicaciones visuales: generacion de imagenes ilustrativas a partir de descripciones y respuesta textual explicativa en una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 15-16 GB solo para los pesos, mas memoria para activaciones y KV cache; en la practica se recomienda al menos 24 GB para margen operativo.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, o GPUs de consumo de gama alta como RTX 4090 (24 GB) para ejecucion en float16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en float16; en GPUs con menos VRAM seria necesario cuantizar, aunque el repositorio no publica variantes cuantizadas.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` y `device_map="auto"`, o carga directa de `model.safetensors` con `safetensors.torch.load_file`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Capacidades | Disponibilidad |
|---|---|---|---|---|---|
| kiel-3.6-Omni | ~7,4 B | no disponible | MIT | Texto, vision, generacion de imagen, audio/voz, robotica ROS 2 | Hugging Face (kiel2/kiel-3.6-Omni) |
| deepseek-ai/Janus-Pro-7B | ~7 B | no disponible | MIT (modelo base) | Texto, vision, generacion de imagen | Hugging Face |
| Modelos multimodales de ~7 B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El comparador natural es el modelo base Janus-Pro-7B, del que kiel-3.6-Omni hereda arquitectura y capacidades de vision y generacion de imagen, anadiendo un pipeline de audio/voz y soporte especifico de robotica ROS 2. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente al modelo base ni frente a otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo generativo de ~7,4 B, es esperable riesgo de alucinacion en texto y en contenido visual generado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base Janus-Pro-7B.
- Requiere `trust_remote_code=True` en `transformers` para cargar configuracion y procesador, lo que implica ejecutar codigo remoto del repositorio.
- El pipeline de voz depende de dependencias opcionales (`pyttsx3`, `gTTS`, `accelerate`), lo que anade requisitos de entorno y conectividad para algunas funciones de sintesis.
- El repositorio utiliza un modulo Python propio (`kiel_3_6_omni.py`) fuera del ecosistema estandar de `transformers`; su mantenimiento y compatibilidad con versiones futuras de la libreria no estan garantizados.
- No se publican variantes cuantizadas (GGUF, AWQ, etc.), lo que limita el despliegue en hardware con menos de ~16 GB de VRAM.
- El modelo esta etiquetado como `kiel-branded` y `kieltech`, con enfasis en un ecosistema propietario de robotica; su adopcion fuera de ese contexto puede requerir adaptacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/kiel-3.6-Omni
- Modelo base: https://huggingface.co/deepseek-ai/Janus-Pro-7B
