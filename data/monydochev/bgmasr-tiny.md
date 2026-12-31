# monydochev/bgmasr-tiny

## Resumen

bgmasr-tiny es un modelo de reconocimiento automatico del habla (ASR) en bulgaro desarrollado por el usuario monydochev. Se trata de un fine-tuning de TinyASR (TelegramMessenger/TinyASR), partiendo de su paquete para lenguas eslavas del sur (`bg-sr-hr-bs-sl-mk`), reentrenado exclusivamente con voz en bulgaro.

El modelo ocupa 41 MB (37 MB comprimido) en cuantizacion de 4 bits y esta disenado para ejecutarse en CPU, sin GPU y sin conexion a internet, lo que lo hace apto para despliegue en dispositivo (on-device). Proporciona mayusculas, puntuacion, marcas temporales por palabra y numeros escritos con digitos, y segun el autor es unas 75 veces mas rapido que el tiempo real en un Apple M5 Max con 4 hilos.

Su relevancia radica en ofrecer una alternativa muy ligera y de licencia Apache 2.0 para transcripcion de bulgaro en entornos con recursos limitados, con un WER de 7,79 sobre FLEURS (bg_bg) en el modelo de 4 bits sin modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura del modelo base TelegramMessenger/TinyASR); detalles internos no disponibles |
| Parametros totales | no disponible (tamano de fichero 41 MB en 4 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (fichero `bgmasr-tiny-v1-int4.tzf`) |
| Idiomas soportados | bulgaro (bg) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf` (formato del runtime TinyASR) |

## Arquitectura y entrenamiento

bgmasr-tiny hereda la arquitectura y el runtime de TinyASR, un modelo de reconocimiento de voz de TelegramMessenger. El autor parte del paquete para lenguas eslavas del sur (`bg-sr-hr-bs-sl-mk`) y realiza un fine-tuning adicional unicamente con datos de voz en bulgaro. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que no aplican habitualmente a modelos ASR.

El modelo se distribuye cuantizado a 4 bits y se ejecuta mediante el runtime de TinyASR (biblioteca en Rust con interfaz C, `libtinyasr`), acompanado de deteccion de actividad vocal mediante Silero VAD (MIT). La inferencia es completamente local y no requiere GPU ni conexion de red. El autor indica que el modelo puede procesar audio en streaming.

## Capacidades

- Transcripcion de voz a texto en bulgaro con mayusculas, puntuacion y marcas temporales por palabra.
- Escritura de numeros con digitos (por ejemplo, "20-ти век", "2 групи", "30 000").
- Ejecucion en CPU, sin GPU y sin internet, con un tamano de 41 MB en 4 bits.
- Modo streaming de audio, segun las etiquetas del modelo y la descripcion del autor.
- Deteccion de actividad vocal integrada en el flujo de ejecucion mediante Silero VAD.
- No soporta otros idiomas distintos del bulgaro.
- No dispone de tool calling, capacidades de agente, vision ni audio generativo.

## Casos de uso

- Transcripcion en dispositivo de reuniones en bulgaro: el modelo puede ejecutarse en un portatil o equipo de sobremesa sin GPU, transcribiendo audio previamente convertido a WAV mono a 16 kHz mediante `ffmpeg`.
- Subtitulado de videos en bulgaro: las marcas temporales por palabra permiten alinear el texto con el audio para generar subtitulos, aunque el autor recomienda su otro modelo `bgmasr` si se requieren ficheros SRT completos.
- Notas de voz en aplicaciones moviles o de escritorio: al ocupar 41 MB y funcionar en CPU, es viable integrarlo en aplicaciones locales que transcriban grabaciones de voz sin enviar datos a la nube.
- Procesado por lotes de grabaciones de audio en servidores sin GPU: el runtime de TinyASR y el modelo de 4 bits permiten transcribir horas de audio en CPU con bajo consumo de memoria.
- Transcripcion de audiolibros y contenido narrativo: segun los datos del autor, obtiene un WER de 2,48 en su prueba interna de audiolibros, el mejor resultado de los tres modelos comparados en esa categoria.
- Transcripcion de actas de consejos municipales: el autor reporta un WER de 11,14 en su prueba interna de consejos municipales, por debajo de los 18,46 del modelo base y de los 13,09 de bgmasr.
- Dictado y entrada de voz en aplicaciones de productividad: la salida con puntuacion, mayusculas y numeros en digitos reduce el postprocesado necesario para insertar texto en documentos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (verificacion: no verificados, `verified: false`). Las cifras corresponden al modelo de 4 bits sin modelo de lenguaje. En las pruebas comparativas del autor, los numeros escritos con palabras y con digitos se cuentan como equivalentes.

Resultados oficiales del model-index:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Automatic speech recognition | google/fleurs (bg_bg, validation + test, 1046 clips) | WER | 7,79 | No |
| Automatic speech recognition | google/fleurs (bg_bg, validation + test, 1046 clips) | CER | 2,80 | No |

Comparativa publicada por el autor en la model card (WER en %, menor es mejor):

| Test | TinyASR (antes) | bgmasr-tiny (despues) | bgmasr |
|---|---|---|---|
| Tamano | 41 MB | 41 MB | 1,2 GB |
| FLEURS | 8,68 | 7,79 | 10,36 |
| Common Voice 27 | 10,88 | 7,54 | 8,52 |
| VoxForge | 6,20 | 3,38 | 4,84 |
| YODAS (YouTube) | 22,43 | 18,88 | 20,47 |
| EuroSpeech (parlamento) | 9,52 | 10,53 | 17,35 |
| Noticias (test interno) | 6,81 | 3,93 | 5,38 |
| Audiolibros (test interno) | 4,86 | 2,48 | 2,78 |
| Consejos municipales (test interno) | 18,46 | 11,14 | 13,09 |
| Podcasts (test interno) | 9,46 | 10,40 | 10,77 |
| Texto inventado con ruido sin voz (MUSAN), % de grabaciones | 23,1 | 2,2 | 8,1 |
| Texto inventado con ruido sin voz (FSD50K), % de grabaciones | 15,7 | 1,5 | 3,1 |

Notas del autor sobre la medicion: cada test comprende hasta 5 horas de audio; se eliminaron los fragmentos cuyo texto aparece en el entrenamiento de bgmasr-tiny para los tres modelos; los tests marcados como internos (noticias, audiolibros, consejos municipales y podcasts) usan transcripciones generadas por otro modelo ASR, por lo que reflejan la diferencia entre modelos mas que el error absoluto. El WER de FLEURS de 7,79 corresponde a validation + test (1046 clips); en la pagina de bgmasr la cifra de FLEURS es 8,54 % porque alli solo se mide la particion test con otro criterio de conteo.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecutarse en CPU (41 MB en 4 bits, 37 MB comprimido).
- GPU recomendadas: no requiere GPU; el autor lo ejecuta con 4 hilos en un Apple M5 Max.
- Cabe en GPU consumer: si, aunque no es necesario; puede ejecutarse sin GPU en cualquier CPU con suficiente memoria.
- Opciones de despliegue: runtime TinyASR (biblioteca Rust con interfaz C, `libtinyasr`, compilada con `cargo rustc --release --lib --features c-api --crate-type cdylib`), script `transcribe.py` del repositorio del modelo, deteccion de voz con Silero VAD (ONNX), conversion de audio con `ffmpeg`, descarga con `hf`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 75 veces mas rapido que el tiempo real en Apple M5 Max con 4 hilos, segun el autor.

## Comparativa con modelos similares

| Modelo | Tamano | Enfoque | Idiomas | Licencia | Disponibilidad | Rendimiento relevante |
|---|---|---|---|---|---|---|
| bgmasr-tiny | 41 MB (4 bits) | ASR en dispositivo, CPU | Bulgaro | Apache 2.0 | Hugging Face | FLEURS 7,79 WER; CV27 7,54; VoxForge 3,38 (datos del autor) |
| TinyASR (TelegramMessenger/TinyASR) | 41 MB | ASR en dispositivo, CPU | Eslavo del sur (bg-sr-hr-bs-sl-mk) | Apache 2.0 | Hugging Face | FLEURS 8,68 WER; CV27 10,88; VoxForge 6,20 (datos del autor) |
| bgmasr | 1,2 GB | ASR con diarizacion y SRT | Bulgaro | no disponible en la informacion | Hugging Face | FLEURS 10,36 WER; CV27 8,52; VoxForge 4,84 (datos del autor) |

Segun el autor, el modelo base TinyASR obtiene mejor WER que bgmasr-tiny en EuroSpeech (parlamento) y en podcasts, mientras que bgmasr-tiny mejora en FLEURS, Common Voice 27, VoxForge, YODAS, noticias, audiolibros y consejos municipales, y reduce de forma notable la generacion de texto ante ruido sin voz. Para diarizacion y generacion de subtitulos SRT se recomienda bgmasr.

## Limitaciones y advertencias

- El modelo esta entrenado unicamente para bulgaro; no debe usarse con otros idiomas.
- La verificacion de los resultados de benchmark es `verified: false`: las cifras proceden del autor y no han sido validadas de forma independiente.
- Errores conocidos reportados por el autor: fracciones (por ejemplo, "29¾"), horas expresadas de forma oral ("шест и трийсет") y abreviaturas que incluyen digitos ("М 16" en lugar de "М16").
- El modelo puede equivocarse en nombres, numeros o negaciones; se recomienda revisar el texto en usos criticos.
- En parlamento y podcasts el modelo base TinyASR obtiene mejor WER; bgmasr-tiny transcribe ademas muletillas y palabras repetidas que las transcripciones de referencia pueden no incluir.
- Riesgo de alucinacion en audio con ruido: las pruebas del autor reportan texto inventado en el 2,2 % de grabaciones con MUSAN y el 1,5 % con FSD50K (frente a 23,1 % y 15,7 % del modelo base).
- Los tests internos del autor dependen de transcripciones generadas por otro modelo ASR, por lo que sus cifras son relativas.
- Licencia Apache 2.0, la misma que el modelo base; el modelo no es oficial de Telegram.
- El despliegue requiere compilar el runtime TinyASR en Rust y dispone de un formato de pesos propio (`.tzf`), no de safetensors ni GGUF, lo que limita su integracion directa en herramientas como vLLM o llama.cpp.
- El repositorio del modelo indica un tamano de 0.0 GB en Hugging Face, dato que no concuerda con los 41 MB en 4 bits descritos en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmasr-tiny
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/monydochev/bgmasr-tiny-demo
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Repositorio del runtime TinyASR: https://github.com/dkaraush/tinyasr
- Modelo hermano bgmasr: https://huggingface.co/monydochev/bgmasr
- Deteccion de actividad vocal Silero VAD: https://github.com/snakers4/silero-vad
- Rust (requisito del runtime): https://rustup.rs
