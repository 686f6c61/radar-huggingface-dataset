# infosave/TinyASR-cmf

## Resumen

TinyASR-cmf es la distribución empaquetada en formato CMF del modelo de reconocimiento automático de voz TinyASR, desarrollado originalmente por TelegramMessenger e integrada por el usuario infosave para el motor de inferencia cortiq (escrito en Rust, sin dependencias de Python). El paquete reúne los 38 packs de idioma, la red de detección de actividad de voz y el detector de idioma en un único archivo de 1011 MB con pesos cuantizados a int4.

El modelo resuelve la transcripción multilingüe de voz en 75 idiomas con mayúsculas, puntuación e identificación automática del idioma frase a frase, sin necesidad de indicar el idioma de antemano. Su relevancia radica en la eficiencia: procesa media hora de audio en 2,1 segundos en un MacBook Air M4 (846× más rápido que el tiempo real), frente a los 9,0 segundos del runtime original, y ofrece soporte de aceleración por Metal, CUDA, Vulkan y CPU.

La arquitectura declarada en las etiquetas es Zipformer/Zapformer con cuantización int4, orientada a ejecución on-device. El modelo base es TelegramMessenger/TinyASR y la licencia resultante es GPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer/Zapformer (según etiquetas del modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 |
| Idiomas soportados | 75 idiomas y variantes (af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh) |
| Licencia | GPL-3.0 |
| Formato de pesos | CMF (archivo contenedor propio de cortiq); el modelo base se distribuye en packs gzipped |
| Tamaño del paquete | 1011 MB para los 75 idiomas; 32–39 MB por pack individual |
| Detector de idioma | Encoder de Whisper-tiny con 8 millones de pesos, más un router propio de cortiq (55 µs para 73 idiomas) |
| Plataformas de aceleración | Metal, CUDA, Vulkan y CPU |
| Librería | cortiq (Rust); requiere cortiq 0.9.81 o superior |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base TinyASR emplea una arquitectura de tipo Zipformer/Zapformer, optimizada para ASR de bajo coste computacional. La versión CMF conserva los pesos "a nivel de bit" respecto a los 38 packs gzipped originales, de modo que la cuantización a int4 y el empaquetado no alteran la precisión numérica del modelo base. No se detallan en la información proporcionada los datos de entrenamiento (número de tokens, composición del dataset, técnicas de RLHF/DPO ni innovaciones adicionales).

La innovación destacable de esta distribución es el router de identificación de idioma de cortiq: construye un subespacio por idioma a partir de ejemplos propios y selecciona el idioma cuyo subespacio reconstruye la frase con el menor error. Este router no requirió entrenamiento adicional y complementó al detector de Whisper-tiny del modelo original, mejorando la cobertura en idiomas de bajos recursos (kirguís de 0 a 50 aciertos de 60 clips, odia de 23 a 56, kurdo soraní de 30 a 50).

## Capacidades

- Transcripción automática de voz con mayúsculas y puntuación en 75 idiomas y variantes.
- Identificación automática del idioma frase a frase, permitiendo grabaciones que cambian de idioma (validado con una grabación de diez idiomas distintos).
- Detección de actividad de voz integrada (red VAD incluida en el paquete).
- Soporte de subtítulos (salida SRT) y marcas temporales por palabra (modo JSON).
- API compatible con el protocolo OpenAI (`/v1/audio/transcriptions`) mediante `cortiq serve`.
- Modos de decodificación con beam search configurable (`--beam 1` más rápido, `--beam 4` por defecto con menos errores).
- Lectura directa de WAV; mp3, m4a, ogg y vídeo mediante `ffmpeg`.
- Ejecución en navegador y entrada de micrófono a través del servidor local de cortiq.
- Aceleración en GPU de cualquier fabricante (CUDA, Vulkan, Metal) y en CPU.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa grabaciones largas a 846× tiempo real (media hora en 2,1 s en un MacBook Air M4), lo que permite generar actas y subtítulos en segundos sin infraestructura de GPU.
- Subtitulado de vídeo multilingüe: la salida SRT y las marcas temporales por palabra facilitan integrar el modelo en pipelines de postproducción donde el audio puede cambiar de idioma entre segmentos.
- Atención al cliente con grabaciones mixtas: la identificación de idioma frase a frase permite transcribir llamadas en las que el usuario alterna entre idiomas (por ejemplo, español y catalán, o ruso y kazajo) sin configuración previa.
- Procesamiento on-device en dispositivos de consumo: el empaquetado int4 (1011 MB para todos los idiomas, 32–39 MB por pack) y el soporte de Metal/Vulkan permiten transcribir en portátiles y equipos sin GPU dedicada.
- Integración en backend mediante API OpenAI-compatible: `cortiq serve` expone `/v1/audio/transcriptions`, de modo que aplicaciones existentes que ya consumen Whisper pueden migrar cambiando la URL del endpoint.
- Aplicaciones de accesibilidad: transcripción en tiempo real o diferida de audio del micrófono desde el navegador local, útil para subtitulado en vivo y documentación de voz.
- Archivado y búsqueda de audio: la transcripción JSON con marcas temporales permite indexar grabaciones y buscar por palabra o frase en archivos de larga duración.

## Benchmarks y rendimiento

| Métrica | TinyASR-cmf | TinyASR original |
|---|---|---|
| Tasa de error media (94 idiomas y variantes) | 16,23 % | 16,37 % |
| Tiempo sobre media hora de audio (MacBook Air M4) | 2,1 s (846× tiempo real) | 9,0 s |
| Tamaño total (75 idiomas) | 1011 MB | 1360 MB (38 packs gzipped) |
| Tiempo del router de idioma (73 idiomas) | 55 µs | no disponible |

Mejoras de identificación de idioma reportadas por el router de cortiq: kirguís de 0/60 a 50/60 clips, odia de 23 a 56, kurdo soraní de 30 a 50.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete completo ocupa 1011 MB en disco y los packs individuales 32–39 MB, lo que sugiere que la inferencia cabe en menos de 1 GB de memoria con int4.
- GPU recomendadas: no hay recomendaciones explícitas; el modelo soporta CUDA (NVIDIA), Vulkan (cualquier fabricante) y Metal (Apple), por lo que funciona en tarjetas NVIDIA, AMD, Intel y Apple Silicon.
- Cabe en GPU de consumo: sí, según el tamaño del paquete; la documentación cita un MacBook Air M4 como referencia de rendimiento (846× tiempo real).
- Opciones de despliegue: `cortiq-cli` (CLI con `cargo install cortiq-cli`, añadiendo `--features cuda` para NVIDIA), `cortiq serve` con API compatible con OpenAI y página web local, y ejecución en CPU sin GPU.
- Latencia y throughput: media hora de audio en 2,1 s en MacBook Air M4; dos minutos de audio en 0,9 s en el mismo equipo con el paquete completo y diez packs descomprimidos al vuelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| TinyASR-cmf (este modelo) | no disponible | 75 | GPL-3.0 | CMF / cortiq (Rust) | 1011 MB, int4, router de idioma integrado |
| TelegramMessenger/TinyASR | no disponible | 75 | no disponible en la información | 38 packs gzipped | Modelo base; 1360 MB, 9,0 s en MacBook Air M4 |
| Whisper (OpenAI) | no disponible en la información | no disponible en la información | no disponible en la información | no disponible | Solo se menciona su encoder Whisper-tiny (8 M pesos) como componente del detector de idioma |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft: cualquier uso comercial o integración en productos propietarios exige cumplir con las obligaciones de la GPL (distribución del código fuente derivado), lo que puede ser un impedimento para producción cerrada.
- El modelo está orientado exclusivamente a ASR; no ofrece generación de texto, razonamiento ni tool calling.
- La tasa de error media reportada es del 16,23 % sobre 94 idiomas y variantes; el rendimiento por idioma individual no se detalla en la información disponible y puede variar notablemente en idiomas de bajos recursos.
- Requiere cortiq 0.9.81 o superior; la versión 0.9.80 no abre estos archivos, lo que introduce una dependencia de versión estricta.
- El formato CMF es propietario de cortiq y no es directamente compatible con runtimes estándar (llama.cpp, vLLM, TGI); la portabilidad fuera de cortiq no está documentada.
- El paquete base no incluye conversión de formatos de audio distintos de WAV: mp3, m4a y ogg dependen de `ffmpeg`.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en audio ruidoso, acentos marcados o solapamiento de hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/TinyASR-cmf
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio CMF: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Ejemplo de audio multilingüe: https://huggingface.co/infosave/TinyASR-cmf/resolve/main/examples/ten-languages.mp3
