# Harsha001/TinyASR-ROCmFPX-God-Speed

## Resumen

TinyASR-ROCmFPX-God-Speed es un paquete de reconocimiento automatico del habla (ASR) en tiempo real derivado de TinyASR de TelegramMessenger, distribuido por el usuario Harsha001. No es un modelo entrenado desde cero, sino una cuantizacion y un motor de inferencia propios (binarios de Windows sin Python) que ejecutan el modelo base en FP16 sobre GPU mediante DirectML/DirectX 12, con soporte declarado para GPUs AMD Radeon y Ryzen AI Strix Halo.

El paquete resuelve la transcripcion local de baja latencia: en modo en directo muestra cada palabra unos 0,20 s despues de que empieza a pronunciarse y sostiene unas 14 actualizaciones por segundo en un portatil con Radeon 8060S. En modo fichero alcanza velocidades de entre 510x y 1080x el tiempo real segun el idioma, con un consumo de memoria de aproximadamente 440 MB.

Es relevante ahora porque ofrece una alternativa ejecutable fuera de la nube, sin Python y con integracion en Lemonade, orientada a equipos con hardware AMD, un nicho poco cubierto por los motores ASR habituales basados en CUDA. El repositorio ocupa 0,9 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base TinyASR de TelegramMessenger; inferencia sobre DirectML/DirectX 12) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (segmentacion de audio en piezas de hasta 16 s) |
| Tipos de cuantizacion | Modelo base con relacion quantized; el motor propio ejecuta en FP16 en GPU y procesa hasta 32 piezas en paralelo |
| Idiomas soportados | 12: en, es, it, pt, de, fr, hi (hi-Deva), mr, ur, zh (zh-Hans, zh-Hant), ko, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros .bin propietarios del motor (tinyasr-*-gpu.bin) y carpeta windows con el ejecutable; no se listan safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base TinyASR: no se indica tipo de red, numero de capas, dimensiones ni volumen de datos de entrenamiento. El paquete distribuido se presenta como una cuantizacion o reempaquetado del modelo TelegramMessenger/TinyASR (relacion quantized) sobre un motor de inferencia propio en C++/nativo para Windows, con ejecucion del modelo en FP16 en la GPU y la busqueda de texto en CPU mientras la GPU procesa el siguiente lote.

El procedimiento de inferencia es el elemento tecnico diferencial: las grabaciones largas se cortan por los puntos de silencio en piezas de hasta 16 segundos y hasta 32 piezas se procesan simultaneamente en la GPU, reordenando despues el texto. La version por defecto corta por pausas mas finas para reducir palabras perdidas, mientras que la opcion `--fast` usa un corte mas agresivo. La model card declara tambien una version en pruebas para NPU XDNA2, no publicada. No se documentan datos de entrenamiento, tecnicas de RLHF/DPO ni innovaciones como decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en tiempo real desde microfono (`--live`) y desde el audio del sistema (`--live-computer`), orientada a videollamadas, videos o cualquier reproduccion.
- Transcripcion de ficheros con salida en `text`, `json`, `verbose_json`, `srt` y `vtt`.
- Lectura de wav, mp3, m4a, mp4 (video), flac, ogg y mkv/webm con audio Vorbis.
- Multilingue en 12 idiomas, con variantes de escritura: hindi en devanagari (`hi-Deva`) o en alfabeto latino (`hi`), chino simplificado (`zh-Hans`) y tradicional (`zh-Hant`), marathi, urdu, coreano y japones.
- Servidor HTTP con API compatible con whisper.cpp: `POST /inference` y `/v1/audio/transcriptions`.
- Integracion con Lemonade como backend de reconocimiento del habla.
- No se declaran capacidades de vision, tool calling, agentes ni razonamiento multimodal.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: con `--live-computer` el modelo escucha el audio del sistema y fija las palabras al aparecer las pausas, generando texto en el propio equipo sin enviar audio a la nube. Encaja por su latencia tipica de 0,20 s y sus ~14 actualizaciones por segundo.
- Generacion de subtitulos SRT/VTT por lotes: la salida `--format srt` y velocidades de 820x a 1080x en ingles permiten procesar una hora de audio en 3,3 a 4,4 s, adecuado para catalogos de video o archivos grabados.
- Transcripcion de audio en un sistema de atencion al cliente on premise: el servidor compatible con `/v1/audio/transcriptions` se puede integrar como sustituto directo de whisper.cpp en un backend HTTP interno, con unos 440 MB de memoria.
- Asistentes de notas locales para portatiles con GPU AMD: el ejecutable de Windows sin Python y la integracion con Lemonade facilitan la distribucion a usuarios finales y el uso en equipos Ryzen AI Strix Halo.
- Investigacion y evaluacion de ASR multilingue en mercados indios y asiaticos: soporta hindi, marathi, urdu, chino, coreano y japones con los mismos binarios, lo que simplifica comparaciones entre idiomas.
- Verificacion y accesibilidad en tiempo real: la transcripcion en directo de una conferencia o clase en el equipo local sirve como ayuda a personas con dificultades auditivas sin depender de servicios externos.
- Archivado de grabaciones legales o sanitarias con requisito de confidencialidad: al ejecutarse todo en local y admitir lotes con corte por pausas, evita el envio de audio sensible a terceros.

## Benchmarks y rendimiento

La model card no publica cifras de benchmarks estandar (MMLU, WER tipo LibriSpeech, etc.). Los datos de rendimiento disponibles son medidas propias del autor sobre un portatil con Radeon 8060S (Ryzen AI MAX+ 395):

| Medicion | Valor |
|---|---|
| Latencia hasta mostrar la palabra correcta (en directo, ingles) | tipicamente 0,20 s desde el inicio de la palabra |
| Estabilidad de la palabra mostrada | tipicamente 0,29 s desde el inicio |
| Frecuencia de actualizacion en directo | ~14 por segundo, 22 ms por actualizacion, 95 % por debajo de 44 ms |
| Consumo de memoria | ~440 MB |
| 1 hora de audio en ingles, `--fast` | 3,3 s (~1080x tiempo real) |
| 1 hora de audio en ingles, por defecto | 3,8 a 4,4 s (820x a 945x) |
| 1 hora de audio en aleman, hindi o chino | 4,1 a 4,9 s (740x a 880x) |
| 1 hora de audio en coreano o japones | 5,5 a 7,1 s (510x a 650x) |
| Clip de 6 s | 0,02 s (290x) |
| Motor INT4 de Telegram en CPU (8 min de ingles, 4 hilos) | 2,7 s (181x) |

| Errores enumerados en la model card | En directo | Como fichero |
|---|---|---|
| Aleman | 8,2 % | 10,7 % |
| Hindi (`hi-Deva`) | 9,4 % | 9,8 % |
| Japones (antes de la cuarta actualizacion) | 13,9 % | 13,3 % |
| Coreano (antes de la cuarta actualizacion) | 23,0 % | 19,8 % |

No se especifica la metrica exacta de esos porcentajes de error ni se compara con resultados de otros sistemas.

## Requisitos de hardware

- Memoria: el autor indica un consumo de aproximadamente 440 MB durante el uso; la opcion `--pieces 8` reduce el consumo al cargar una sola talla del modelo.
- GPU: cualquier GPU con DirectX 12, con pruebas exclusivamente en la Radeon 8060S (Ryzen AI MAX+ 395, Strix Halo). No hay datos de rendimiento para tarjetas NVIDIA o Intel, ni confirmacion de que funcione fuera de Windows.
- No se documenta si cabe en GPUs de consumo concretas distintas de la Radeon 8060S; los 440 MB de memoria permiten suponer que si en tarjetas discretas modestas, pero es una inferencia no confirmada.
- Sistemas operativos: binarios en la carpeta `windows`, con ejecutable `tinyasr-amd.exe`. No se mencionan builds para Linux o macOS.
- Despliegue: ejecutable nativo, servidor HTTP interno compatible con whisper.cpp (`--port 8080`), integracion con Lemonade (`whispercpp.backend=cpu`, `whispercpp.cpu_bin`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 510x a 1080x tiempo real en ficheros y actualizaciones de 20 a 30 ms en modo directo sobre la GPU probada.

## Comparativa con modelos similares

No se dispone de datos comparativos directos con otros sistemas ASR en la informacion proporcionada. La unica referencia comparativa de la propia model card es interna, con el motor INT4 de TinyASR en CPU de Telegram (181x tiempo real en 8 minutos de ingles con 4 hilos, frente a las cifras de centenares de veces el tiempo real del motor GPU). Para otros modelos como Whisper o wav2vec no hay numeros en la informacion disponible.

## Limitaciones y advertencias

- El modo en directo puede perder parte de una frase ocasionalmente; el propio autor recomienda usarlo grabado cuando cada palabra importa.
- Aproximadamente una palabra de cada diez se corrige mas de dos segundos despues en modo directo, segun las mediciones del autor.
- La opcion `--fast` pierde mas palabras, especialmente en hindi, coreano y japones.
- Tasas de error declaradas considerablemente mas altas en coreano (hasta el 23,0 % en directo) y japones (13,9 %) que en aleman (8,2 %) o hindi (9,4 %).
- No hay informacion sobre sesgos linguisticos, de edad, genero o acento; el autor solo documenta pruebas con su propia voz y grabaciones de LibriSpeech para medir latencia.
- Las mediciones se han hecho en un unico equipo (Radeon 8060S) y bajo Windows; el rendimiento en otro hardware AMD o en sistemas no Windows no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente sin validacion externa de la comunidad.
- Licencia Apache 2.0 en el paquete, pero sin detalle sobre los terminos de los binarios propios del autor ni sobre la licencia del modelo base mas alla de la relacion declarada.
- Se anuncia una version para NPU XDNA2 como trabajo en curso, no disponible en este artefacto.
- La afirmacion de la model card sobre superioridad frente a OpenAI Whisper es una opinion del autor sin datos empiricos que la respalden en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/TinyASR-ROCmFPX-God-Speed
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Lemonade: https://lemonade-server.ai
