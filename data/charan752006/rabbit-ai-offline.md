# charan752006/Rabbit-AI-offline

## Resumen

Rabbit AI offline es un paquete de aplicacion Android (APK) que integra varios modelos de IA ejecutados en el propio dispositivo, sin conexion a internet, sin cuentas y sin claves de API. Lo publica el usuario de Hugging Face charan752006 y agrupa en una unica distribucion de 1,79 GiB un modelo de chat (Qwen2.5 1.5B Instruct en cuantizacion Q4_K_M), un modelo de generacion de imagenes (SDXS-512 DreamShaper, Stable Diffusion 1.5 destilado a un paso, en q4_0), reconocimiento de voz (Whisper Tiny int8), sintesis de voz (Piper en_US lessac medium) y un modelo de embeddings para memoria de conversacion (all-MiniLM-L6-v2).

El proyecto no es un modelo unico entrenado por el autor, sino una integracion de modelos existentes empaquetados para ejecucion local en telefonos ARM64 con Android 8 o superior. La relevancia radica en que demuestra un caso de uso completo de IA generativa multimodal (texto, imagen y voz) totalmente offline en hardware movil de gama media, con un tamano total inferior a 2 GiB.

La ficha se centra en el componente principal de chat, Qwen2.5 1.5B Instruct, y documenta el resto de componentes del paquete. La version publicada es una pre-release probada solo en escritorio, no en un telefono fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete multimodal: transformer decoder-only (Qwen2.5 1.5B Instruct) + UNet destilado (SDXS-512 DreamShaper) + encoder-decoder (Whisper Tiny) + TTS (Piper) + encoder de oraciones (all-MiniLM-L6-v2) |
| Parametros totales | 1,5B (modelo de chat Qwen2.5 1.5B Instruct); el resto de componentes no declara parametros en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (chat), q4_0 (imagen), int8 (Whisper) |
| Idiomas soportados | Ingles (el reconocimiento de voz funciona mejor en ingles); el resto no disponible |
| Licencia | Mixta: Qwen2.5 Apache-2.0; SDXS CreativeML OpenRAIL++-M; Whisper MIT; Piper MIT (datos de voz Lessac Blizzard 2013); espeak-ng GPL-3.0; MiniLM Apache-2.0 |
| Formato de pesos | Empaquetados dentro de un APK Android (arm64); modelos subyacentes en formatos compatibles con llama.cpp, stable-diffusion.cpp y ejecucion on-device |

## Arquitectura y entrenamiento

El paquete combina cinco componentes de inferencia local. El motor de chat es Qwen2.5 1.5B Instruct, un transformer decoder-only cuantizado a Q4_K_M (1,1 GB) y ejecutado mediante llama.cpp. La generacion de imagenes usa SDXS-512 DreamShaper, una version destilada de Stable Diffusion 1.5 a un solo paso de difusion (frente a los aproximadamente 20 pasos del modelo original), cuantizada a q4_0 (576 MB) y ejecutada con stable-diffusion.cpp. El reconocimiento de voz emplea Whisper Tiny en int8 (61 MB), la sintesis de voz usa Piper en_US lessac medium (67 MB) y la memoria de conversaciones largas se apoya en all-MiniLM-L6-v2 (21 MB) para embeddings.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si los modelos subyacentes recibieron RLHF o DPO; esos datos corresponden a los modelos originales (Qwen2.5, SDXS, Whisper, Piper) y no se detallan en la model card. La innovacion tecnica destacable es el empaquetado: los modelos se desempaquetan una sola vez desde el APK al almacenamiento de la aplicacion, y el usuario puede descargar modelos adicionales (Qwen2.5 0.5B, Llama 3.2 1B, DeepSeek R1 Distill 1.5B, Gemma 3 4B texto) con descargas reanudables y verificacion SHA-256.

## Capacidades

- Generacion de texto y chat multi-turno con modelos on-device seleccionables (Qwen2.5 1.5B por defecto).
- Generacion de imagenes texto-a-imagen a 512x512 mediante SDXS-512 DreamShaper en un solo paso de difusion.
- Reconocimiento de voz (speech-to-text) con Whisper Tiny, con mejor rendimiento en ingles.
- Sintesis de voz (text-to-speech) con Piper para leer las respuestas en voz alta.
- Memoria de conversaciones largas mediante embeddings de all-MiniLM-L6-v2.
- Funcionamiento completamente offline: sin internet, sin cuenta y sin clave de API.
- Descarga dentro de la aplicacion de modelos alternativos de chat (Qwen2.5 0.5B, Llama 3.2 1B, DeepSeek R1 Distill 1.5B, Gemma 3 4B texto).
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente personal sin conexion: el usuario mantiene conversaciones multi-turno con Qwen2.5 1.5B en el telefono, util en zonas sin cobertura o para preservar la privacidad de los datos al no salir del dispositivo.
- Generacion de imagenes en movilidad: a partir de una descripcion textual se generan imagenes de 512x512 con SDXS en un solo paso, adecuado para prototipado rapido o ilustraciones sin conexion.
- Dictado y transcripcion de voz: Whisper Tiny convierte voz en texto en el propio telefono, aplicable a notas de voz, actas breves o accesibilidad.
- Lectura en voz alta de respuestas: Piper sintetiza las respuestas del chat, util para conduccion, personas con discapacidad visual o consumo de contenido manos libres.
- Memoria de conversaciones largas: all-MiniLM-L6-v2 genera embeddings para recuperar contexto de interacciones previas sin almacenar datos en la nube.
- Evaluacion de modelos on-device: el selector de modelos permite comparar Qwen2.5 0.5B, Llama 3.2 1B, DeepSeek R1 Distill 1.5B y Gemma 3 4B en el mismo dispositivo, util para investigadores que estudian el rendimiento de LLM en movil.
- Aplicaciones de campo o entornos aislados: escenarios sin red (zonas rurales, instalaciones industriales, aviacion) donde se necesita IA generativa local con garantia de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es que SDXS-512 DreamShaper tardo 7 segundos por imagen de 512x512 en una CPU de escritorio, y que se espera un rendimiento mas lento en un telefono.

## Requisitos de hardware

- VRAM/RAM estimada: generacion de imagenes requiere 4 GB o mas de RAM y CPU ARMv8.2 (la mayoria de telefonos desde 2018); el chat funciona mejor en telefonos de 6 GB o mas.
- GPU recomendadas: no aplica; la inferencia se ejecuta en CPU del telefono ARM64.
- Compatibilidad consumer: disenado para telefonos Android 8+ de 64 bits (arm64); no requiere GPU dedicada.
- Almacenamiento: aproximadamente 2 GB libres adicionales al APK (1,79 GiB) para desempaquetar los modelos una sola vez.
- Opciones de despliegue: APK Android con motores llama.cpp y stable-diffusion.cpp integrados; no se documentan opciones de despliegue en servidor (vLLM, TGI, Ollama) para este paquete concreto.
- Latencia y throughput: 7 s por imagen de 512x512 en CPU de escritorio para SDXS; latencia de chat y voz no disponible.

## Comparativa con modelos similares

| Aspecto | Rabbit AI offline (Qwen2.5 1.5B) | Llama 3.2 1B | Gemma 3 4B texto | DeepSeek R1 Distill 1.5B |
|---|---|---|---|---|
| Parametros | 1,5B | 1B | 4B | 1,5B |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 (Qwen2.5) | Licencia Llama | Licencia Gemma | MIT (base) |
| Disponibilidad | Incluido en el APK; descargable como alternativa | Descargable dentro de la app | Descargable dentro de la app | Descargable dentro de la app |
| Enfoque | Chat generalista | Chat ligero | Chat multimodal (solo texto en esta app) | Razonamiento |

La comparativa se limita a los modelos de chat que el propio paquete ofrece como alternativas; no se dispone de datos de benchmarks para comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Pre-release: probado solo en escritorio (pruebas de motor, generacion de imagenes, embeddings y 34 pruebas de Flutter); no se ha probado en un telefono fisico.
- Reconocimiento de voz optimizado para ingles; otros idiomas no estan garantizados.
- La generacion de imagenes es lenta en telefono y requiere hardware ARMv8.2 con 4 GB o mas de RAM.
- Licencias mixtas: CreativeML OpenRAIL++-M para SDXS impone restricciones de uso; espeak-ng es GPL-3.0; los datos de voz Piper usan la licencia Lessac Blizzard 2013. Es necesario revisar cada licencia antes de uso comercial.
- Riesgo de alucinacion propio de un modelo de 1,5B cuantizado a Q4_K_M; no se han publicado evaluaciones de calidad.
- Contexto maximo no documentado; la memoria de conversacion depende de embeddings, no de una ventana extendida.
- Descargas de modelos adicionales verificadas con SHA-256, pero el APK base no se ha validado en dispositivo real.
- Sin soporte documentado de tool calling, agentes o multi-step reasoning.

## Enlaces

- Hugging Face: https://huggingface.co/charan752006/Rabbit-AI-offline
- Codigo fuente: https://github.com/charanbalaji2005/Rabbit-AI (rama `feature/offline-model`)
- Documentacion citada en la model card: `docs/OFFLINE_AI.md` y `assets/models/*LICENSES.txt` (dentro del repositorio)
