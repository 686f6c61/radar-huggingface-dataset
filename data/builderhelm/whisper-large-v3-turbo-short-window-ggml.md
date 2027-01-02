# BuilderHelm/Whisper-Large-V3-Turbo-Short-Window-GGML

## Resumen

Whisper Large V3 Turbo Short Window GGML es una version cuantizada en formato GGML de `MahmoudAshraf/acft-whisper-large-v3-turbo`, una adaptacion del modelo Whisper Large V3 Turbo de OpenAI afinada con el metodo ACFT (Audio Context Fine-Tuning) de FUTO. El problema que resuelve es concreto: Whisper procesa siempre ventanas de 30 segundos de audio aunque la grabacion dure tres, lo que penaliza la latencia en dictado y transcripcion de clips cortos; whisper.cpp permite reducir la ventana, pero el modelo original tiende a repetirse en esas condiciones. El fine-tune corrige ese comportamiento para ventanas cortas.

La conversio a GGML la ha realizado BuilderHelm AI (sin entrenamiento propio) en un unico fichero Q5_0 de 574.041.195 bytes (0,6 GB en el repositorio), orientado a inferencia on-device en Apple Silicon con Metal. La relevancia practica esta en la velocidad: con ventanas cortas se miden aceleraciones de 3,0x en frases de FLEURS y hasta 6,8x en locuciones de 1-2 segundos, con una degradacion de WER pequena en la mayoria de muestras.

Se trata de un modelo de reconocimiento automatico del habla (ASR), no de un LLM generativo de texto: su salida es transcripcion, no razonamiento ni codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder): 32 capas de encoder, 4 capas de decoder |
| Parametros totales | Aproximadamente 809 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por defecto; configurable a 5, 10, 15 o 20 s mediante `audio_ctx` (`-ac`: 250, 500, 750, 1000) |
| Tipos de cuantizacion | Q5_0 (unico fichero publicado) |
| Idiomas soportados | en, de, es, ja, pl, hi (listados); probados en muestras: ingles, hindi, hinglish, aleman, espanol, japones y polaco |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (`.bin`) para whisper.cpp; 574.041.195 bytes, SHA-256 `5d33896f317735f78f9727bb65392fa83caf215ed3de28dd81a0f9d072536829` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura clasica de Whisper: un encoder Transformer de 32 capas que procesa el espectrograma MEL del audio y un decoder de 4 capas que genera los tokens de transcripcion de forma autorregresiva. La variante "Turbo" de Whisper Large V3 reduce el decoder a 4 capas, lo que explica el tamano total de unos 809 M de parametros frente a los 1.550 M de Large V3 estandar. La adaptacion ACFT actua sobre el entrenamiento para que el modelo sea robusto cuando `audio_ctx` se reduce por debajo de los 30 segundos originales.

El fine-tune lo realizo Mahmoud Ashraf usando el metodo ACFT de FUTO (repositorio `futo-org/whisper-acft`). El dataset de referencia citado en la model card es `google/fleurs`, empleado para las evaluaciones; no se especifica el volumen de tokens de audio ni la composicion completa del corpus de entrenamiento. BuilderHelm AI no realizo entrenamiento: unicamente convirtio los pesos a GGML y ejecuto pruebas de velocidad y precision. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto multilingue en los idiomas listados (en, de, es, ja, pl, hi).
- Inferencia on-device mediante whisper.cpp, con backend Metal para Apple Silicon.
- Ventana de audio configurable (`audio_ctx`) para reducir coste computacional en grabaciones cortas.
- Decodificacion greedy en las pruebas publicadas.
- Compatibilidad con ficheros WAV como entrada en la CLI (`whisper-cli -f recording.wav`).
- Deteccion y procesamiento de audio con ruido (evaluado a 5 dB y 0 dB SNR).
- No dispone de tool calling, function calling, agentes, vision ni modo "thinking".

## Casos de uso

- Dictado en aplicaciones de escritorio: con ventanas de 5-10 s (`audio_ctx` 250-500) la latencia baja a 66-163 ms medianos en Apple M5, lo que hace viable la transcripcion casi en tiempo real de frases dictadas en la propia aplicacion (caso ZenVoice, el producto de BuilderHelm).
- Notas de voz cortas en moviles o portatiles: clips de 1-2 s alcanzan 66 ms medianos frente a 446 ms con ventana completa (6,8x), adecuado para mensajeria y comandos de voz.
- Subtitulado de clips breves en redes sociales: grabaciones de hasta unos 15-19 s con ventana ajustada reducen el tiempo de proceso a una fraccion del de Whisper estandar sin requerir GPU de datacenter.
- Transcripcion en local con privacidad: el fichero unico de 574 MB corre en Apple Silicon sin depender de servicios en la nube, apto para entornos con datos sensibles.
- Procesamiento por lotes de audios cortos en pipelines de audio en macOS: al ser un unico `.bin` Q5_0, el despliegue se limita a whisper.cpp y no exige frameworks pesados.
- Busqueda y indexacion de contenido hablado en archivos de audio divididos en segmentos: cada segmento se transcribe con la ventana minima y se almacena; el modelo admite varios idiomas con calidad medida en FLEURS.
- Transcripcion de voz con ruido moderado: a 5 dB el WER medido (6,0 %) es ligeramente mejor que el original con ventana completa (6,4 %), por lo que sirve para grabaciones de calidad media en ingles.

## Benchmarks y rendimiento

Precision (WER, menor es mejor; texto en minusculas y sin puntuacion, sin normalizar numeros ni variantes de deletreo):

| Prueba | Clips | Original, ventana completa | Este modelo, ventana corta |
|---|---:|---:|---:|
| Ingles (FLEURS) | 76 | 4,8 % | 5,0 % |
| Ingles con ruido a 5 dB | 30 | 6,4 % | 6,0 % |
| Ingles con ruido a 0 dB | 30 | 16,5 % | 18,7 % |
| Hindi (FLEURS) | 30 | 32,5 % | 33,5 % |
| Hinglish (MUCS) | 30 | 41,0 % | 39,5 % |
| Frases cortas 1-2 s (voces sinteticas) | 24 | 0,0 % | 0,0 % |

Otros idiomas (FLEURS, 20 clips cada uno):

| Idioma | Original, ventana completa | Este modelo, ventana corta |
|---|---:|---:|
| Aleman | 3,9 % | 3,5 % |
| Espanol | 2,8 % | 2,8 % |
| Japones (CER) | 4,0 % | 4,1 % |
| Polaco | 8,2 % | 9,2 % |

Velocidad (mediana de tiempo por grabacion, Apple M5 de 24 GB, macOS 27.4, whisper.cpp v1.9.1 con Metal, decodificacion greedy, modelo ya cargado, otro proceso activo durante las mediciones):

| Grabaciones | Clips | Ventana completa 30 s | Ventana corta | Aceleracion |
|---|---:|---:|---:|---:|
| Frases en ingles (FLEURS) | 38 | 488 ms | 163 ms | 3,0x |
| Frases cortas 1-2 s (voces sinteticas) | 12 | 446 ms | 66 ms | 6,8x |

El autor del fine-tune declara 15,605 % de WER en Earnings22 con ventanas cortas, frente a 15,373 % del original con ventana completa y 62,921 % del original con ventana corta. BuilderHelm no ha reproducido esas cifras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero Q5_0 ocupa 574 MB en disco, por lo que la carga en memoria rondara ese orden mas las estructuras de whisper.cpp.
- GPU recomendadas: no se han publicado pruebas fuera de Apple Silicon; la model card cita explicitamente Apple M5 con 24 GB y backend Metal.
- Cabe en GPU de consumo: si, al menos en Apple Silicon con Metal; no hay datos publicados para GPUs NVIDIA o AMD.
- Opciones de despliegue: whisper.cpp (libreria declarada, `whisper-cli`, `whisper_full_params.audio_ctx`). No se mencionan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 163 ms medianos por grabacion de frase FLEURS en ingles y 66 ms en frases de 1-2 s, en M5 con Metal; el resto de plataformas no ha sido medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER ingles (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACFT Short Window Q5_0 GGML) | ca. 809 M | 5-30 s configurable | 5,0 % (ventana corta) | Apache 2.0 | Fichero GGML unico en Hugging Face |
| Whisper Large V3 Turbo original (`ggml-large-v3-turbo-q5_0.bin`) | ca. 809 M | 30 s fijado | 4,8 % (ventana completa) | Apache 2.0 | Disponible en whisper.cpp y Hugging Face |
| MahmoudAshraf/acft-whisper-large-v3-turbo | ca. 809 M | ventanas cortas | 15,605 % WER en Earnings22 (segun autor) | no disponible en la informacion | Pesos fuente en Hugging Face |
| Whisper Large V3 original | ca. 1.550 M | 30 s fijado | no disponible en estas pruebas | Apache 2.0 | Disponible en OpenAI y whisper.cpp |

## Limitaciones y advertencias

- Con la configuracion por defecto (ventana de 30 s) este modelo ofrece la misma velocidad que el original: la aceleracion exige fijar `audio_ctx` o `-ac`.
- Nunca debe usarse una ventana mas corta que la grabacion: se pueden perder palabras. Para audios de mas de unos 19 segundos conviene dejar el valor por defecto.
- Conviene mantener un plan de respaldo: si la transcripcion se repite, repetir con `audio_ctx = 0`. Esto ocurrio en 2 de 220 grabaciones con transcripcion de referencia.
- En ruido muy fuerte (0 dB SNR) en ingles el WER empeora (18,7 % frente a 16,5 %), y en polaco (9,2 % frente a 8,2 %) e hindi (33,5 % frente a 32,5 %) tambien hay degradacion leve en las muestras.
- Los idiomas fuera de los listados no han sido probados.
- Como cualquier modelo Whisper, puede generar palabras que no se han pronunciado, especialmente con silencio, musica o conversacion de fondo.
- No se ha probado la precision de traduccion ni de marcas de tiempo.
- Las muestras por idioma son pequenas (20-30 clips): diferencias de uno o dos puntos no son estadisticamente fiables.
- Las mediciones de velocidad provienen de un unico equipo (M5) con otro proceso en ejecucion; no hay datos de otras plataformas.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones estandares de atribucion y aviso; la model card no menciona restricciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BuilderHelm/Whisper-Large-V3-Turbo-Short-Window-GGML
- Modelo base (fine-tune ACFT): https://huggingface.co/MahmoudAshraf/acft-whisper-large-v3-turbo
- Metodo ACFT de FUTO: https://github.com/futo-org/whisper-acft
- Pagina del producto ZenVoice: https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Perfil de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs
