# Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4

## Resumen

Audio8 TTS Preview 0.6B ONNX INT4 es la distribucion cuantizada en INT4 y empaquetada para ONNX Runtime del modelo de sintesis de voz multilingue Audio8 TTS Preview 0.6B, desarrollado por Audio8 (Edge0). Resuelve la generacion de voz natural con clonacion de voz zero-shot a partir de una grabacion de referencia de entre 0,5 y 30 segundos, sin necesidad de reentrenamiento. Su relevancia actual radica en que ofrece inferencia nativa en CPU con un consumo de memoria de aproximadamente 1 GiB tras la carga, lo que permite desplegar un sistema de TTS de calidad en portatiles y servidores sin GPU.

El modelo emplea una arquitectura DualAR (dos transformers autorregresivos: uno lento que predice tokens semanticos y otro rapido que predice los codebooks del codec acustico) con 601.159.424 parametros excluyendo el codec, una ventana de contexto de hasta 2.048 posiciones empaquetadas de texto y audio, y soporte para 11 idiomas: cantonés, chino, neerlandes, ingles, frances, aleman, italiano, japones, coreano, polaco y espanol. El codigo de inferencia, servicio HTTP y registro de voces se distribuye por separado en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (Slow AR + Fast AR sobre codec neural) |
| Parametros totales | 601.159.424 (excluyendo codec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | Weight-only INT4 en pesos de Slow AR y Fast AR; activaciones, estados ocultos y KV cache en FP16; codec en FP16; salida en FP32 |
| Idiomas soportados | yue, zh, nl, en, fr, de, it, ja, ko, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (slow_ar_int4.onnx, fast_ar_int4.onnx, codec_decoder_fp16.onnx, codec_encoder_fp16.onnx) |

## Arquitectura y entrenamiento

Audio8 TTS utiliza una arquitectura DualAR inspirada en Fish Audio S2 Pro. El Slow AR es un transformer de 24 capas con anchura 896, 14 cabezas de atencion y 2 cabezas KV que predice un token semantico por cada frame de audio. El Fast AR es un transformer de 4 capas con la misma anchura y configuracion de atencion que predice los codebooks del codec del frame condicionado por el estado oculto del Slow AR y los codebooks previos. El codec acustico opera a 44,1 kHz con 2.048 muestras por frame del modelo (aproximadamente 21,5 frames por segundo) y 10 codebooks de 4.096 entradas cada uno.

En esta distribucion, los pesos de ambos transformers se cuantizan a INT4 weight-only, mientras que activaciones, estados ocultos y KV cache permanecen en FP16. El codec (encoder y decoder) se mantiene en FP16 y la salida de onda es FP32 mono a 44,1 kHz. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz multilingue en 11 idiomas (cantonés, chino, neerlandes, ingles, frances, aleman, italiano, japones, coreano, polaco y espanol).
- Clonacion de voz zero-shot a partir de grabaciones de referencia de 0,5 a 30 segundos con transcripcion exacta.
- Registro de perfiles de voz reutilizables localmente mediante el encoder FP16 incluido en la carpeta `registration/`.
- Inferencia nativa en CPU con ONNX Runtime (`CPUExecutionProvider`), sin requerir CUDA.
- Servicio local con CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI.
- Ejecucion sin dependencias de PyTorch, Transformers ni Hugging Face Hub tras la descarga.
- Salida de audio mono a 44,1 kHz.

## Casos de uso

- Audiolibros y narracion de contenidos: el modelo puede generar voz natural a partir de texto largo en cualquiera de los 11 idiomas soportados, con una ventana de 2.048 posiciones que permite sintetizar fragmentos extensos sin fragmentar en exceso.
- Atencion al cliente con voz sintetica: el endpoint compatible con OpenAI y el streaming PCM permiten integrar el modelo en sistemas de respuesta de voz interactiva (IVR) y asistentes telefonicos que corren en servidores sin GPU.
- Clonacion de voz para accesibilidad: usuarios que han perdido el habla pueden registrar una voz de referencia de 0,5 a 30 segundos y generar mensajes personalizados con su propia voz.
- Doblaje y localizacion de contenido: el soporte de 11 idiomas y la clonacion zero-shot permiten mantener la identidad vocal del hablante original al doblar videos o podcasts a otros idiomas.
- Generacion de voz para videojuegos y prototipado: el registro de perfiles de voz reutilizables y el bajo consumo de memoria (aproximadamente 1 GiB tras la carga) facilitan la creacion de voces de personajes en equipos de desarrollo sin GPU dedicada.
- Asistentes y agentes de voz en local: la ausencia de dependencia de la nube y la ejecucion en CPU permiten desplegar asistentes de voz en portatiles o dispositivos con recursos limitados, integrados mediante el servicio HTTP local.
- Accesibilidad y lectura de pantalla: el modelo puede convertir texto de interfaces, documentos o notificaciones en audio en tiempo real en el propio dispositivo del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta mediciones de consumo de memoria: aproximadamente 1.004 MiB tras la carga y 1,1-1,2 GiB en pico de sintesis en un Apple M2 de 16 GB con cinco hilos de ONNX Runtime; aproximadamente 1,55 GiB en pico durante el registro de voz. Los archivos del modelo online ocupan unos 572 MiB y el repositorio completo unos 968 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; el modelo esta empaquetado para ONNX Runtime CPU. En GPU no se documenta requisito de VRAM.
- GPU recomendadas: no disponible; la distribucion esta orientada a CPU y no exige CUDA.
- Cabe en consumer GPU: no disponible; el uso previsto es CPU, con aproximadamente 1 GiB de memoria tras la carga.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), servicio local con CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI.
- Latencia y throughput estimados: no disponible. La model card solo indica que la configuracion probada es macOS arm64 con Python 3.11 o superior y cinco hilos de ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audio8 TTS Preview 0.6B ONNX INT4 | 601.159.424 (sin codec) | 2.048 posiciones | Apache-2.0 | Hugging Face + GitHub |
| Fish Audio S2 Pro | No disponible | No disponible | No disponible | GitHub (referencia arquitectonica) |
| Alternativas TTS multilingue | No disponible | No disponible | No disponible | No disponible |

La model card cita Fish Audio S2 Pro unicamente como inspiracion arquitectonica, sin ofrecer datos comparativos de parametros, contexto, rendimiento ni licencia. No se dispone de informacion suficiente para establecer una comparativa cuantitativa con otras alternativas.

## Limitaciones y advertencias

- Estado preview: la cobertura de idiomas es intencionalmente limitada en esta version; se recomienda usar solo los 11 idiomas listados. La cobertura multilingue amplia y los dialectos chinos estan previstos para versiones futuras.
- El repositorio contiene solo los archivos del modelo; el codigo de inferencia, el servicio de streaming y el registro de voces deben obtenerse del repositorio de GitHub del proyecto.
- La version actual esta probada en macOS arm64; el comportamiento en otras plataformas puede variar en uso de memoria y latencia.
- El registro de voz requiere una transcripcion exacta de la grabacion de referencia; errores en la transcripcion pueden degradar la calidad de la clonacion.
- El modelo base no documenta sesgos conocidos ni tasas de alucinacion, pero al ser un sistema de sintesis de voz no genera contenido semantico propio; los riesgos se centran en la fidelidad de la voz clonada y en el uso indebido de voces de terceros.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan restricciones adicionales sobre el uso de voces clonadas ni sobre el consentimiento de los hablantes de referencia.
- No se han publicado datos de entrenamiento, composicion del dataset ni proceso de alineacion, lo que limita la evaluacion de riesgos y sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6B-ONNX-INT4
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6b
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Codigo de inferencia ONNX Runtime: https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime
- Demo: https://audio8-ai.github.io/Audio8_TTS/
- Web de Edge0: https://edge0.ai/
- ONNX Runtime: https://onnxruntime.ai/
- Fish Audio S2 Pro (referencia arquitectonica): https://github.com/fishaudio/fish-speech
- Licencia: https://github.com/Audio8-AI/Audio8_TTS/blob/master/LICENSE
