# giddynaya/Chopstick-v1

## Resumen

Chopstick v1 es un sistema de conversión de voz a voz (speech-to-speech) en tiempo real para inglés, publicado por el usuario giddynaya en Hugging Face. No es una red neuronal única, sino una cascada de tres modelos empaquetada bajo una interfaz común `from_pretrained` / `generate` / `stream`: reconocimiento de voz con Moonshine Tiny (cuantizado a 8 bits en formato `.ort`), razonamiento con Liquid AI LFM2.5 1.2B Instruct (GGUF `Q4_K_M`) y síntesis de voz con Gradium Phonon 31m (GGUF `q8`, 42 voces en inglés). El conjunto pesa 852 MB y está diseñado para ejecutarse en dispositivo, incluyendo móviles y navegador.

El modelo resuelve el problema de construir un asistente de voz conversacional de baja latencia sin depender de la nube: acepta audio mono a cualquier frecuencia de muestreo (16 kHz preferido), detecta el fin de turno de forma adaptativa y basada en reglas, genera una respuesta razonada y la sintetiza en audio mono a 24 kHz. Soporta streaming bidireccional con interrupción por parte del usuario y emite eventos (`speech_start`, `partial`, `text`, `audio`, `interrupted`, `done`).

Su relevancia actual radica en que demuestra que una cascada completa ASR + LLM + TTS puede caber en menos de 1 GB con cuantización agresiva y ofrecer latencia de primera respuesta de audio de 560–830 ms en un Apple M1 Max, con despliegue en Python, iOS, Android y navegador vía WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de tres modelos: Moonshine Tiny (ASR, streaming, 8-bit `.ort`), LFM2.5 1.2B Instruct (LLM de razonamiento, GGUF `Q4_K_M`) y Gradium Phonon 31m (TTS, GGUF `q8`) |
| Parametros totales | 1.170.340.608 (metadatos del Hub; suma de los tres componentes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ASR `.ort`), `Q4_K_M` (LLM GGUF), `q8` (TTS GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | `other` / `mixed-see-notice` (ver NOTICE en el repositorio) |
| Formato de pesos | GGUF (LLM y TTS), `.ort` (ASR); repo de 1,8 GB |

Desglose de componentes según la model card:

| Etapa | Red | Formato | Tamano |
|---|---|---|---|
| Voz a texto y actividad de voz | Moonshine Tiny (streaming) | `.ort` cuantizado a 8 bits | 45 MB |
| Deteccion de turno | Adaptativa, basada en reglas sobre la salida de Moonshine | sin pesos | 0 |
| Razonamiento | Liquid AI LFM2.5 1.2B Instruct | GGUF `Q4_K_M` | 731 MB |
| Texto a voz | Gradium Phonon 31m, 42 voces en inglés | GGUF `q8` | 75 MB |

Total: 852 MB. Entrada: audio mono a cualquier frecuencia (16 kHz preferido). Salida: audio mono a 24 kHz.

## Arquitectura y entrenamiento

Chopstick v1 es explícitamente una cascada empaquetada como un solo modelo, no una red neuronal única. La primera etapa es Moonshine Tiny en modo streaming, que transcribe voz a texto y detecta actividad de voz; la detección de fin de turno es adaptativa y basada en reglas sobre la salida de Moonshine, sin pesos propios. La etapa de razonamiento emplea Liquid AI LFM2.5 1.2B Instruct, un modelo de 1.200 millones de parámetros cuantizado a `Q4_K_M` en GGUF. La etapa final es Gradium Phonon 31m, un modelo TTS de 31 millones de parámetros cuantizado a `q8` que incluye 42 voces en inglés (15 americanas, 15 británicas y 12 personajes), con Reuben como voz por defecto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable es la integración de las tres etapas tras una interfaz única con streaming de extremo a extremo: `generate_stream` emite audio por fragmentos mientras se sintetiza, y `stream` implementa modo full-duplex en el que el modelo decide cuándo termina el turno del hablante, empieza a responder mientras piensa y se detiene si es interrumpido. La configuración es ajustable por sección (`llm__n_gpu_layers`, `llm__system_prompt`, `tts__speed`, `tts__voice`, `turn__hold_complete`), lo que permite forzar ejecución solo en CPU o cambiar la voz en mitad de una conversación.

## Capacidades

- Conversión de voz a voz en inglés: entrada de audio mono a cualquier frecuencia de muestreo (16 kHz preferido) y salida de audio mono a 24 kHz.
- Reconocimiento de voz en streaming con transcripción parcial en vivo (evento `partial`).
- Detección adaptativa de fin de turno basada en reglas sobre la salida del ASR.
- Razonamiento intermedio antes de responder mediante LFM2.5 1.2B Instruct.
- Síntesis de voz con 42 voces en inglés (15 americanas, 15 británicas, 12 personajes), con cambio de voz en mitad de conversación (`stream.voice = "Maeve"`).
- Modo full-duplex con interrupción: el modelo deja de hablar si el usuario le interrumpe (evento `interrupted`).
- Streaming de audio por fragmentos mientras se sintetiza la respuesta.
- Gestión de historial conversacional multi-turno (`history=out.history`).
- Configuración por secciones en `config.json` con sobrescritura en tiempo de carga (`seccion__campo`).
- Ejecución en dispositivo: Python, iOS, Android y navegador (WebGPU, experimental).
- No se menciona soporte de tool calling, function calling, visión, audio de entrada directa (sin ASR) ni otros idiomas distintos del inglés en la versión v1.

## Casos de uso

- Asistente de voz en móvil sin conexión: el pipeline completo (852 MB) cabe en un teléfono y procesa audio localmente sin enviar datos a un servidor, adecuado para aplicaciones de privacidad o entornos sin conectividad.
- Atención al cliente automatizada por voz: la detección de turno adaptativa y el modo full-duplex permiten conversaciones multi-turno naturales con interrupciones, con latencia de primera respuesta de audio de 560–830 ms en Apple M1 Max.
- Demo interactiva en navegador: el Space de Chopstick v1 ejecuta el pipeline completo en una pestaña con WebGPU (descarga inicial de 850 MB), útil para prototipos y validación sin instalación local.
- Aplicaciones de accesibilidad: conversión de voz a voz en tiempo real para usuarios con discapacidad visual o motriz, con 42 voces seleccionables para personalizar la experiencia.
- Integración en pipelines de voz para robótica o domótica: la interfaz `stream()` con eventos (`speech_start`, `partial`, `text`, `audio`, `done`) facilita conectar el modelo a un bucle de control que reaccione a la transcripción y a la respuesta hablada.
- Evaluación de cascadas ASR + LLM + TTS cuantizadas: el repositorio sirve como referencia reproducible para medir latencia, throughput y calidad de cada etapa por separado, ya que cada componente es sustituible y configurable.
- Prototipado de asistentes de voz con personalidad: el system prompt configurable (`llm__system_prompt`) y las 42 voces permiten definir roles concretos (por ejemplo, asistente de cocina que responde en una o dos frases habladas) sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta latencias de primera respuesta de audio en Apple M1 Max: 560–830 ms para Chopstick v1 y aproximadamente 840 ms para Chopstick v1 Large.

| Metrica | Chopstick v1 | Chopstick v1 Large |
|---|---|---|
| Primera respuesta de audio (Apple M1 Max) | 560–830 ms | ~840 ms |
| Tamano | 852 MB | 1,4 GB |
| Plataformas | Python, iOS, Android, navegador | Python en ordenador |
| Idiomas | inglés | inglés conversacional; reconocimiento, traducción y voz propia en 19 idiomas |
| Funciones extra | no disponible | tool calling, preguntas sobre una grabación, razonamiento previo a la respuesta |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso total cuantizado es de 852 MB (ASR 45 MB, LLM 731 MB, TTS 75 MB), por lo que la huella de memoria es inferior a 1 GB más las activaciones y buffers de audio.
- GPU recomendadas: no se especifican en la información disponible. La model card cita Apple M1 Max como referencia de latencia y menciona ejecución en móviles y en navegador con WebGPU.
- Cabe en GPU de consumo: sí, dado que el modelo completo pesa 852 MB y la etapa LLM puede ejecutarse solo en CPU con `llm__n_gpu_layers=0`.
- Opciones de despliegue: Python vía `pip install git+https://github.com/GiddyNaya/chopstick`; iOS y Android según la model card; navegador con WebGPU (Chrome o Edge en ordenador, demo experimental); el LLM y el TTS usan GGUF, compatible con backends tipo llama.cpp, aunque no se detallan en la información disponible.
- Latencia y throughput estimados: primera respuesta de audio de 560–830 ms en Apple M1 Max. No se reportan cifras de throughput (tokens/s o audio generado por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopstick v1 | 1.170.340.608 (cascada de 3 componentes) | no disponible | 560–830 ms primera respuesta de audio en M1 Max | `other` / `mixed-see-notice` | Hugging Face (`giddynaya/Chopstick-v1`), GitHub, Space |
| Chopstick v1 Large | no disponible (repo de 1,4 GB) | no disponible | ~840 ms primera respuesta de audio en M1 Max | no disponible | Hugging Face (`giddynaya/Chopstick-v1-Large`), GitHub |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | no disponible | no disponible | no disponible | Hugging Face (modelo base del LLM) |
| Gradium Phonon 31m | 31M | no disponible | no disponible | no disponible | Hugging Face (modelo base del TTS) |

No se dispone de datos de benchmarks ni de otros modelos comparables de speech-to-speech en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés en la versión v1; no hay reconocimiento ni síntesis en otros idiomas.
- Licencia `other` con nombre `mixed-see-notice`: es necesario revisar el archivo NOTICE del repositorio antes de cualquier uso comercial, ya que combina componentes con licencias potencialmente distintas (LFM2.5, Moonshine, Phonon).
- La detección de fin de turno es basada en reglas sobre la salida del ASR, no un modelo aprendido; puede fallar en entornos ruidosos o con hablantes que hacen pausas largas (ajustable con `turn__hold_complete`).
- La demo en navegador es experimental y, según la model card, se comporta de forma algo distinta al modelo descrito; requiere Chrome o Edge en ordenador y una descarga inicial de 850 MB.
- No se han publicado benchmarks de calidad (WER, MOS, precisión del LLM) en la información disponible, por lo que no es posible evaluar objetivamente la calidad de transcripción, razonamiento o síntesis.
- Riesgo de alucinación heredado del LLM de razonamiento LFM2.5 1.2B Instruct; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos del sistema en la información disponible.
- La latencia reportada (560–830 ms) corresponde a Apple M1 Max; en móviles o hardware de gama baja el rendimiento puede degradarse y no se ofrecen cifras.
- El repositorio ocupa 1,8 GB aunque el pipeline en ejecución pesa 852 MB; conviene tener en cuenta el espacio en disco para la descarga inicial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giddynaya/Chopstick-v1
- Aviso de licencia (NOTICE): https://huggingface.co/giddynaya/Chopstick-v1/blob/main/NOTICE
- Codigo en GitHub: https://github.com/GiddyNaya/chopstick
- Chopstick v1 Large (modelo): https://huggingface.co/giddynaya/Chopstick-v1-Large
- Chopstick v1 Large (codigo): https://github.com/GiddyNaya/chopstick-large
- Demo en navegador (Space): https://huggingface.co/spaces/giddynaya/Chopstick-v1
- Modelo base del LLM: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base del TTS: https://huggingface.co/gradium/phonon-31m-en
