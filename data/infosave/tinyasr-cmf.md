# infosave/TinyASR-cmf

## Resumen

TinyASR-cmf es una redistribución cuantizada a int4 del modelo de reconocimiento automático del habla TinyASR de TelegramMessenger, empaquetada en un único fichero CMF para el motor de inferencia en Rust `cortiq`. El modelo transcribe voz en 75 idiomas con mayúsculas y puntuación, e incluye identificación automática de idioma frase a frase, detección de actividad de voz y 38 paquetes de idioma reunidos en un solo artefacto de 1011 MB (frente a 1360 MB en los paquetes comprimidos originales), con los mismos pesos bit a bit.

Su relevancia radica en el despliegue on-device sin Python: el autor reporta media hora de audio transcrita en 2,1 s sobre un MacBook Air M4 (unas 846 veces más rápido que tiempo real), frente a 9,0 s del runtime original en el mismo portátil, con una tasa de error media del 16,23 % sobre 94 idiomas y variantes (16,37 % del modelo original). La arquitectura base combina Zipformer y Zapformer, según las etiquetas del repositorio, y el proyecto se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (según etiquetas del repositorio); modelo base TelegramMessenger/TinyASR |
| Parametros totales | no disponible (el detector de idioma del modelo original usa 8 millones de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR, no de contexto textual) |
| Tipos de cuantizacion | int4 |
| Idiomas soportados | 75 idiomas, entre ellos af, am, ar, as, az, ba, be, bg, bn, bs, cs, da, de, el, en, es, et, fa, fi, fr, gu, he, hi, hr, hu, hy, id, is, it, ja, ka, kk, km, kn, ko, ku, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, nb, nl, nn, or, pa, pl, pt, ro, ru, si, sk, sl, sq, sr, sv, ta, te, tg, th, tk, tr, tt, uk, ur, uz, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propio del motor cortiq); un único fichero de 1011 MB para los 75 idiomas y paquetes de 32-39 MB por idioma |

## Arquitectura y entrenamiento

El modelo es una cuantización int4 de TelegramMessenger/TinyASR, un sistema de reconocimiento del habla multiidioma etiquetado por el autor con las arquitecturas Zipformer y Zapformer. El paquete CMF integra los 38 paquetes de idioma del modelo original, la red de detección de actividad de voz y el detector de idioma en un único fichero gestionado por `cortiq`, el motor de inferencia en Rust sin dependencias de Python. La identificación de idioma combina el detector original (un codificador Whisper-tiny de 8 millones de pesos) con un enrutador propio de cortiq basado en subespacios por idioma, que resuelve 73 idiomas en 55 µs sin entrenamiento adicional y comparte el mismo peso que los pesos originales bit a bit.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El autor indica que la cuantización mantiene la precisión del original: error medio del 16,23 % frente al 16,37 % sobre 94 idiomas y variantes.

## Capacidades

- Transcripción de voz a texto con mayúsculas y puntuación en 75 idiomas.
- Identificación automática del idioma por frase, sin indicar el idioma de antemano; un mismo audio puede cambiar de idioma entre fragmentos.
- Restricción opcional a un idioma concreto o a un subconjunto de idiomas (`--language ru,en,kk`).
- Detección de actividad de voz integrada en el paquete.
- Generación de subtítulos SRT y salida JSON con marcas de tiempo a nivel de palabra.
- Decodificación con haz configurable (`--beam 1` para máxima velocidad; por defecto 4 para reducir errores).
- Ejecución en CPU, CUDA, Metal y Vulkan.
- Servidor HTTP compatible con el protocolo OpenAI (`/v1/audio/transcriptions`), además de interfaz web con micrófono y grabación de vídeo.
- Soporte de múltiples formatos de audio de entrada: WAV directo; mp3, m4a, ogg y vídeo mediante `ffmpeg`.

## Casos de uso

- Transcripción de reuniones multiidioma: el modelo detecta el idioma de cada frase automáticamente, por lo que una reunión con participantes que alternan idiomas se transcribe en una sola pasada sin etiquetado previo, y puede exportarse a SRT o JSON con marcas de tiempo.
- Generación de subtítulos para vídeo: el comando `cortiq transcribe ... --out talk.srt` produce subtítulos directamente desde el vídeo (vía `ffmpeg`) en un portátil sin GPU, con latencias del orden de centésimas de tiempo real según los datos del autor.
- Aplicaciones de dictado y notas de voz on-device: al caber en un fichero de 1011 MB y ejecutarse en CPU, Metal o Vulkan, permite integrar dictado multilingüe en aplicaciones de escritorio o móviles sin depender de servicios en la nube.
- Servicio de transcripción compatible con OpenAI: `cortiq serve` expone `/v1/audio/transcriptions`, de modo que herramientas y SDK existentes que hablan el protocolo OpenAI pueden apuntar al servidor local sin cambios de código.
- Indexación y búsqueda de archivos de audio y transcripciones de archivo: el modo `--json --timestamps` facilita alinear texto y tiempos para construir bases de datos de búsqueda sobre horas de grabación procesadas a gran velocidad.
- Integración en pipelines en Rust sin Python: la biblioteca `cortiq` permite incrustar la transcripción en servidores o herramientas de línea de comandos con un único artefacto y sin entorno Python, útil en despliegues contenedorizados ligeros.
- Análisis de llamadas y atención al cliente: la detección de idioma por frase permite enrutar o clasificar conversaciones que mezclan idiomas y restringir el reconocimiento a un subconjunto de idiomas conocidos para reducir errores.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a tasa de error de transcripción y velocidad, no a benchmarks académicos estándar como MMLU o HumanEval.

| Metrica | TinyASR-cmf | TinyASR original |
|---|---|---|
| Tasa de error media (94 idiomas y variantes) | 16,23 % | 16,37 % |
| Media hora de audio en MacBook Air M4 | 2,1 s | 9,0 s |
| Dos minutos con 10 idiomas en un audio, MacBook Air M4 | 0,9 s | no disponible |
| Tamaño de los pesos | 1011 MB | 1360 MB (38 paquetes gzip) |
| Enrutador de idioma | 55 µs para 73 idiomas | no disponible |

## Requisitos de hardware

- VRAM estimada: el modelo completo en int4 ocupa 1011 MB en disco para los 75 idiomas; un paquete de un idioma concreto ocupa 32-39 MB, por lo que la huella en memoria es del orden de 1 GB para el paquete completo.
- GPU recomendadas: el autor cita CUDA (NVIDIA), Metal (Apple) y Vulkan (cualquier fabricante), además de CPU; no se indican modelos concretos de GPU.
- Cabe en GPUs de consumo: sí, con una huella de alrededor de 1 GB; el ejemplo de referencia se midió en un MacBook Air M4 sin GPU dedicada.
- Opciones de despliegue: motor `cortiq` en Rust (CLI y servidor HTTP), instalable con `cargo install cortiq-cli` (con la opción `--features cuda` para NVIDIA); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: media hora de audio en 2,1 s en un MacBook Air M4 (unas 846 veces tiempo real); dos minutos de audio con 10 idiomas en 0,9 s.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Formato/runtime | Notas |
|---|---|---|---|---|---|
| infosave/TinyASR-cmf | 1011 MB (int4, 75 idiomas) | 75 | Apache 2.0 | CMF / cortiq (Rust) | Cuantizado desde TinyASR; error 16,23 %; identificación de idioma por frase; 2,1 s por media hora de audio |
| TelegramMessenger/TinyASR | 1360 MB (38 paquetes gzip) | 75 | no disponible en la información facilitada | Runtime original | Modelo base, mismos pesos bit a bit; error 16,37 %; 9,0 s en las mismas condiciones |
| Whisper-tiny | no disponible | no disponible | no disponible | no disponible | Solo se menciona como origen del detector de idioma de 8 millones de pesos del modelo original |

No se dispone de información sobre otros motores o modelos comparables en la documentación facilitada.

## Limitaciones y advertencias

- El modelo es exclusivamente de reconocimiento del habla; no genera texto libre ni razona sobre texto.
- La tasa de error media del 16,23 % sobre 94 idiomas y variantes es elevada en términos absolutos y se mide sobre un conjunto dominado por variantes multilingües; el rendimiento por idioma individual no está desglosado en la información disponible.
- El fichero CMF solo es consumible por el motor `cortiq` (versión 0.9.81 o posterior); no se menciona exportación a GGUF u otros formatos, lo que limita su uso fuera de ese ecosistema Rust.
- Los formatos distintos de WAV requieren `ffmpeg` instalado.
- No se detallan sesgos, sesgos por acento/dialecto ni composición del dataset de entrenamiento; no se puede evaluar riesgo de alucinación en texto generado porque el modelo no genera texto aparte de la transcripción.
- Aunque la licencia es Apache 2.0, el modelo base es de TelegramMessenger y no se ha confirmado en la información disponible que las condiciones del modelo base no añadan restricciones adicionales.
- Según el autor, el enrutador de subespacios de cortiq mejora idiomas que el detector original no cubría (se menciona el kirguís pasando de 0 transcripciones); otros idiomas poco representados pueden seguir por debajo del rendimiento del resto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/TinyASR-cmf
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio CMF: https://github.com/infosave2007/cmf
- Documentación del servidor: https://github.com/infosave2007/cmf/blob/master/docs/SERVER.md
- Demo en el navegador: https://huggingface.co/spaces/infosave/tinyasr
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
- Audio de ejemplo (diez idiomas): https://huggingface.co/infosave/TinyASR-cmf/resolve/main/examples/ten-languages.mp3
