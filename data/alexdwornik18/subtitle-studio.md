# alexdwornik18/Subtitle-Studio

## Resumen

Subtitle Studio es una aplicación de escritorio para Windows que genera subtítulos automáticos y animados estilo karaoke a partir de vídeo, de forma completamente local y sin conexión. El autor, alexdwornik18, la distribuye como software gratuito (freeware) y utiliza como motor de reconocimiento de voz el modelo Whisper Large V3 a través de faster-whisper (CTranslate2), una implementación optimizada para CPU.

El problema que resuelve es el flujo de trabajo de subtitulado manual: la herramienta detecta la voz, sincroniza palabra por palabra los subtítulos (etiquetas `\k` de ASS), ofrece un editor integrado con presets para formatos 9:16 (Shorts, Reels) y 16:9 (YouTube), y exporta vídeo con subtítulos incrustados mediante FFmpeg o ficheros `.ass`, `.srt`, `.vtt` y `.txt`.

Es relevante porque demuestra el despliegue de un modelo de reconocimiento de voz de 1,5 mil millones de parámetros en un entorno de escritorio sin GPU, con inferencia 100 % privada. El repositorio de Hugging Face (1,8 GB) actúa como punto de distribución del paquete ejecutable y no como publicación de pesos de un modelo nuevo: los pesos reales son los de `Systran/faster-whisper-large-v3`, descargados en el primer arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: envuelve Whisper Large V3 (transformer encoder-decoder) mediante faster-whisper / CTranslate2 |
| Parametros totales | No disponible en la informacion proporcionada (Whisper Large V3 tiene 1,55 mil millones segun OpenAI; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento en Whisper; no indicado en la model card) |
| Tipos de cuantizacion | No disponible; la aplicacion usa el modelo en CPU con int8 por defecto de faster-whisper (no confirmado explicitamente en la model card) |
| Idiomas soportados | Ingles (tag `en` en Hugging Face y en la model card). Whisper Large V3 subyacente es multilingue, pero la aplicacion no declara idiomas adicionales |
| Licencia | `other` / `freeware-commercial-output`: el software es propietario con uso final gratuito; el contenido generado (videos y subtitulos) es del usuario y puede monetizarse |
| Formato de pesos | El repositorio contiene un ZIP de la aplicacion (1,8 GB); los pesos de Whisper se descargan aparte en formato CTranslate2 (`model.bin`, `config.json`, `tokenizer.json`, `vocabulary.json` segun el repositorio de Systran) |

## Arquitectura y entrenamiento

Subtitle Studio no entrena ni publica un modelo nuevo. Es una aplicacion de escritorio empaquetada (ZIP con runtime de Python embebido, FFmpeg, FFprobe y la interfaz web que se abre en el navegador) que en tiempo de ejecucion carga `Systran/faster-whisper-large-v3`. Whisper es un transformer secuencia-a-secuencia con encoder de audio y decoder de texto, y faster-whisper lo reimplementa sobre CTranslate2 para reducir memoria y aumentar el rendimiento en CPU.

La model card no detalla datos de entrenamiento, composicion del dataset ni si hubo ajuste fino o alineamiento por RLHF/DPO, ya que todo eso corresponde al modelo base de OpenAI. La innovacion tecnica principal de la aplicacion es el postprocesado: generacion de temporizacion a nivel de palabra para las etiquetas `\k` de karaoke, insercion de precuentas visuales sincronizadas con el BPM de la pista, y renderizado de subtitulos incrustados en MP4 mediante FFmpeg. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico de voz en ingles sobre audio de video, ejecutado en CPU.
- Generacion de subtitulos con sincronizacion palabra por palabra (efecto karaoke, etiquetas `\k` de ASS) y colores de resaltado configurables.
- Presets de maquetacion para formato vertical 9:16 (Shorts, Reels) y horizontal 16:9 (YouTube).
- Editor de estudio integrado: edicion de frases, ajuste de tiempos, insercion de precuentas visuales sincronizadas con BPM y previsualizacion en vivo.
- Exportacion a `.ass`, `.srt`, `.vtt` y `.txt`, ademas de incrustado de subtitulos en MP4 con FFmpeg.
- Ejecucion 100 % local y sin conexion: no hay subida a la nube ni limites de uso.
- No se declaran capacidades de vision, tool calling, agentes, matematicas o generacion de texto libre; la aplicacion no es un LLM de proposito general.

## Casos de uso

- Creacion de subtitulos para YouTube en ingles: el flujo completo va de la transcripcion a la exportacion `.srt` o `.ass`, con el preset 16:9 ya ajustado, y aprovecha que el proceso es local para no depender de cuotas de API.
- Subtitulos de tipo karaoke para Shorts y Reels: las etiquetas `\k` con temporizacion por palabra y los colores configurables producen el resaltado sincronizado que se usa en contenido corto.
- Incrustado de subtitulos en MP4: la exportacion con FFmpeg permite entregar un fichero listo para publicar sin abrir un editor de video externo.
- Edicion fina de transcripciones: el editor integrado permite corregir frases y tiempos antes de exportar, lo que evita rehacer la transcripcion completa cuando hay errores puntuales.
- Sincronizacion con musica y precuentas: la insercion de precuentas visuales ligadas al BPM resulta util en contenido musical o de baile, donde el texto debe aparecer antes del golpe de ritmo.
- Flujos con requisitos de privacidad: al no subir video ni audio, es apto para material confidencial (contenido interno, entrevistas bajo NDA) siempre que se cuente con un equipo Windows que cumpla los requisitos.
- Generacion de transcripciones en bruto: la exportacion a `.txt` sirve para obtener texto plano de un video (notas de reunion, borradores de articulos) sin pasar por un servicio de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU: al menos 8 P-cores a 2,0 GHz o superior.
- RAM: 16 GB o mas.
- GPU: no requerida; la aplicacion usa solo CPU y RAM (sin aceleracion CUDA).
- Almacenamiento: 1,8 GB para el paquete ZIP; aproximadamente 3 GB adicionales en la primera ejecucion para descargar `Systran/faster-whisper-large-v3` (o la descarga manual equivalente).
- Despliegue: aplicacion Windows con runtime de Python embebido y interfaz en el navegador; no se admite vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Herramienta | Motor | Ejecucion | Precio | Licencia | Subtitulos karaoke |
|---|---|---|---|---|---|
| Subtitle Studio | Whisper Large V3 via faster-whisper (CPU) | Local, Windows | Gratis | Software propietario freeware; salida comercial permitida | Si (nivel de palabra, `\k`) |
| WhisperX | Whisper + alineamiento forzado | Local, Linux/Windows/macOS | Gratis | MIT (componentes) | Parcial (requiere postproceso) |
| faster-whisper (Systran) | Whisper Large V3 (CTranslate2) | Local, multiplataforma | Gratis | MIT | No; solo transcripcion |
| CapCut / apps de subtitulos en la nube | Modelos propios | Nube | Freemium | Propietaria | Si, con subida de contenido |

La comparativa se limita a herramientas de subtitulado porque el repositorio no contiene pesos de un modelo propio; no se dispone de datos de rendimiento para comparar en terminos de WER o latencia.

## Limitaciones y advertencias

- El repositorio no publica un modelo entrenado por el autor: contiene un ejecutable de 1,8 GB. No debe tratarse como un checkpoint para cargar directamente en pipelines de Python.
- La model card declara solo ingles (`language: en` en Hugging Face); no se confirma soporte de otros idiomas en la aplicacion aunque Whisper Large V3 sea multilingue.
- Riesgo de alucinacion y de transcripcion erronea en audio con ruido, multiples hablantes o acentos marcados; la model card no incluye tasas de error (WER) medidas.
- La licencia del software es propietaria: se prohibe redistribuir, revender o aplicar ingenieria inversa sin permiso escrito del autor, aunque los videos y subtitulos generados son del usuario y pueden monetizarse.
- La licencia no es una licencia de pesos abierta; si se necesita reutilizar el modelo, la referencia correcta son los pesos de OpenAI Whisper Large V3 (MIT) y faster-whisper/CTranslate2 (MIT).
- Dependencias con licencias distintas: FFmpeg/FFprobe bajo GPLv3, lo que puede afectar a la redistribucion del paquete completo.
- Requisito de Windows y de 16 GB de RAM; no hay version documentada para Linux, macOS ni despliegue en servidor.
- La primera ejecucion descarga unos 3 GB de pesos: en entornos sin red o con proxy corporativo el arranque fallara salvo que se coloquen manualmente en `models/large-v3`.
- La model card incluye enlaces de donacion y el proyecto indica soporte mediante "Buy Me a Coffee"; no implican soporte tecnico garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/alexdwornik18/Subtitle-Studio
- Descarga del paquete Windows: https://huggingface.co/alexdwornik18/Subtitle-Studio/resolve/main/Subtitle_Studio_By_Alex_Dwornik_v1.zip
- Licencia del software: https://huggingface.co/alexdwornik18/Subtitle-Studio/blob/main/LICENSE.txt
- Modelo base utilizado: https://huggingface.co/Systran/faster-whisper-large-v3
- Donaciones: https://buymeacoffee.com/alexdwornis
