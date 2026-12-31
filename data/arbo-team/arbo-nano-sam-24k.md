# arbo-team/arbo-nano-sam-24k

## Resumen

Arbo Nano Sam 24k (versión `v3.3.0`, nombre interno `arbo-nano-sam-24k`) es una familia de modelos de síntesis de voz (text-to-speech) nativos a 24 kHz en mono, bilingües indonesio-inglés, desarrollada por el equipo ARBO (`arbo-team`). Su objetivo es ofrecer TTS de calidad razonable directamente en navegador y CPU, sin backend, sin dependencia de `espeak-ng` y con un peso total inferior a 3 MB comprimido con Brotli. Se distribuye en tres niveles de capacidad: Plus, Nano (por defecto) y Tiny.

La clave técnica es la arquitectura `ParadeeE2E`, un grafo único que elimina el espectrograma `log_mel` intermedio de 80 dimensiones y el cuello de botella `mel_adapter` de versiones anteriores, de forma que el latente acústico `z` pasa directamente a un puente `Conv1d` a 80 fps y a `SourceFilterHead2` dentro de un único fichero `.onnx` o `.pdn` v1. La versión `v3.3.0` incorpora cuantización fraccional empaquetada dentro del contenedor `ARBOPDN1` sin romper el formato, con reducciones de entre el 34,2 % y el 43,6 % en tamaño Brotli 11.

Es relevante porque demuestra que un TTS neuronal puede caber en el presupuesto de una aplicación web (payload en frío de 0,74 MB a 2,79 MB) y ejecutarse en WASM con velocidades de entre 58x y 165x tiempo real y latencias de primer audio de 7,2 a 35,8 ms en locuciones cortas. Los modelos están bajo licencia Apache 2.0 y el stack de frontend Python/JS del repositorio asociado es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ParadeeE2E` (grafo único, sin `log_mel` intermedio; puente `Conv1d` a 80 fps + `SourceFilterHead2`) |
| Parametros totales | Plus: 4.636.518 (4,64 M); Nano: 2.263.734 (2,26 M); Tiny: 882.678 (0,88 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `int8` (`q8`) en ONNX; cuantizacion fraccional `q45`/`q5`/`q55` acústico, `q6` head, `q7` output y `f16` en normas (Plus y Tiny) en `.pdn` v1 |
| Idiomas soportados | Indonesio (`id`) e inglés (`en`) |
| Licencia | Apache 2.0 (modelos); frontend Python/JS asociado MIT |
| Formato de pesos | ONNX (`int8`) y `.pdn` v1 (contenedor `ARBOPDN1`); tabla de símbolos compartida en `tokenizer.json` |

## Arquitectura y entrenamiento

`ParadeeE2E` sustituye el esquema en dos etapas (texto → `log_mel` de 80 dimensiones → vocoder) por un grafo único en el que el latente acústico `z` alimenta directamente un puente `Conv1d` a 80 fps y la cabeza `SourceFilterHead2`. Se elimina así el `mel_adapter` con stride 2 de versiones anteriores. Todo el modelo se exporta a un único `.onnx` o `.pdn` v1, lo que simplifica el despliegue en WASM y en CPU sin orquestación de etapas.

En `v3.3.0` los ficheros `.pdn` v1 empaquetan alfabetos de cuantización fraccional (`q45`/`q5`/`q55` para la parte acústica, `q6` para la cabeza, `q7` para la salida y `f16` en las normas en Plus y Tiny) dentro del contenedor `ARBOPDN1` existente, sin cambio de formato. Tres perfiles: Plus (`2A Wave 3 s5k_utmos`), Nano (`2B E2E s8k`, por defecto) y Tiny (`2C E2E s6k`). El stack de inferencia asociado, `arbo_wasm` v3.3.0, añade SIMD `i16`, convolución de Dirichlet en O(1), FFT de dos reales y streaming por tramas (`arbo_stream_*`). La tarjeta del modelo no detalla composición del dataset de entrenamiento, número de tokens, ni si se usaron RLHF o DPO: no disponible.

## Capacidades

- Síntesis de voz neuronal a 24 kHz en mono, bilingüe indonesio e inglés.
- Funcionamiento sin `espeak-ng`: el G2P se resuelve con `arbo-g2p` (JavaScript, MIT), con paridad verificada de 1.080/1.080 casos.
- Expansión de siglas indonesias (`NIB`, `KUR`, `PIRT`, `BPOM`, `SNI`) y protección de palabras indonesias como `modal` y `model` frente a la promoción fonética del inglés.
- Streaming por tramas mediante `arbo_stream_*`, con latencia de primer audio (TTFA) de 7,2 a 35,8 ms en entradas cortas y de 13,0 a 82,4 ms en entradas largas.
- Decodificación rápida en CPU y en navegador: 58,84x a 164,88x tiempo real según el nivel.
- Tres niveles de calidad/rendimiento seleccionables (Plus, Nano, Tiny) con presupuestos de memoria pico distintos (7,5 MiB para Tiny, 13,4 MiB para Nano, 20,3 MiB para Plus).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura en web sin backend: integrar `arbo_wasm` y `arbo-g2p` con el modelo Nano (1,50 MB en `.pdn` con Brotli 11) para leer artículos o avisos en el navegador, con un payload total en frío de 1,60 MB y 20,5 ms de TTFA.
- Asistentes de voz en aplicaciones móviles ligeras: el nivel Tiny (0,64 MB en `.pdn`, 7,5 MiB de memoria pico y 164,88x tiempo real) permite síntesis local en dispositivos con restricciones de memoria.
- Atención al cliente en indonesio en entornos sin GPU: el modelo cubre `id` e `en` con velocidad de 58x–165x tiempo real en CPU de un hilo, suficiente para generar respuestas por turnos.
- Generación de avisos y notificaciones dinámicas: se puede sintetizar texto corto bajo demanda en el cliente con un TTFA de 7,2–35,8 ms, lo que hace viable la retroalimentación inmediata en interfaces.
- Prototipado de gadgets de voz offline: al no requerir `espeak-ng` ni backend, un pipeline WASM embebido permite compilar demos en páginas estáticas como la demo en `arbo-team.github.io/arbotts-demo`.
- Aplicaciones de accesibilidad en páginas públicas: la licencia Apache 2.0 de los modelos y MIT del frontend permiten redistribución en productos comerciales sin restricciones de tipo copyleft, lo que facilita la integración en portales gubernamentales o educativos en Indonesia.
- Evaluación de calidad de TTS en entornos de bajo presupuesto: el banco público `ARBO-TTS-Bench-ID` (120 locuciones) y el uso de `utmos22_strong` y `faster-whisper large-v3-turbo` permiten reproducir las métricas publicadas.

## Benchmarks y rendimiento

Evaluación sobre `ARBO-TTS-Bench-ID` (120 locuciones, mediante `faster-whisper large-v3-turbo` y SpeechMOS `utmos22_strong`, los 120/120 sin anomalías DSP):

| Nivel | Ruta de evaluación | UTMOS | WER | CER |
|---|---|---|---|---|
| Plus (`s5k_utmos`) | `.pdn` v1 `q45_ac_q6_head_q7out_f16n` (simulación `.pdn` en PyTorch) | 3,202 | 4,34 % | 0,81 % |
| Nano (por defecto) | `.pdn` v1 `q5_ac_q6_head_q7out` | 2,783 (`.pdn` sim) / 2,774 (ORT `q8`) | No disponible | No disponible |
| Tiny | `.pdn` v1 `q55_ac_q6_head_q7out_f16n` | 2,594 (`.pdn` sim) / 2,610 (ORT `q8`) | No disponible | No disponible |

Rendimiento de streaming y despliegue:

| Nivel | Modelo `.pdn` (br11) | WASM + G2P (br11) | Payload en frío (br11) | TTFA corto / largo | Memoria pico en streaming | Velocidad WASM |
|---|---|---|---|---|---|---|
| Plus | 2,69 MB | 99.545 B | 2,79 MB | 35,8 ms / 82,4 ms | 20,3 MiB | 58,84x RT (relaxed) |
| Nano | 1,50 MB | 99.545 B | 1,60 MB | 20,5 ms / 49,6 ms | 13,4 MiB | 80,05x RT (relaxed) |
| Tiny | 0,64 MB | 99.545 B | 0,74 MB | 7,2 ms / 13,0 ms | 7,5 MiB | 164,88x RT (relaxed) |

La información proporcionada no incluye el detalle completo de la comparación CPU 1 hilo (ORT) más allá del UTMOS y del WER de la fila Plus; el resto de huecos se marcan como no disponibles.

## Requisitos de hardware

- Ningún requisito de GPU: los tres niveles están diseñados para CPU (ORT a un hilo de CPU y WASM con SIMD `i16`/`relaxed`).
- Presupuesto de memoria en streaming: 7,5 MiB (Tiny), 13,4 MiB (Nano) y 20,3 MiB (Plus).
- Payload en disco y en red (con Brotli 11): 0,64 MB (Tiny), 1,50 MB (Nano) y 2,69 MB (Plus), más 99.545 B de WASM + G2P; el modelo ONNX `int8` correspondiente pesa 1,21 MB, 2,72 MB y 5,26 MB.
- Opciones de despliegue: `arbo_wasm` v3.3.0 (`arbo_wasm_relaxed.wasm` o `arbo_wasm_simd128.wasm`, 70,0 kB en br11) sobre navegador o cualquier entorno WASM; ONNX Runtime para CPU con ficheros `arbo_nano_sam_*_int8.onnx`; y los ficheros `.pdn` v1 con el cargador del proyecto.
- Velocidad y latencia medidas: 164,88x RT (Tiny), 80,05x RT (Nano) y 58,84x RT (Plus) en WASM `relaxed`, con TTFA corto de 7,2 a 35,8 ms.
- No se documentan requisitos de A100, H100 ni RTX para la inferencia prevista; el proyecto no publica una versión para GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Disponibilidad | Notas frente a Arbo Nano Sam |
|---|---|---|---|---|---|---|
| Arbo Nano Sam 24k (Plus / Nano / Tiny) | TTS neuronal `ParadeeE2E`, 24 kHz | 4,64 M / 2,26 M / 0,88 M | id, en | Apache 2.0 | Hugging Face + demo WASM | Grafo único, sin `espeak-ng`, ejecución en navegador |
| Modelos TTS open source en español o multilingües de gran tamaño (p. ej. Piper, Coqui XTTS, Kokoro) | TTS neuronal | No disponible | No disponible | No disponible | No disponible | No se han encontrado en la información proporcionada datos comparables verificados |
| TTS comerciales vía API (Google, Azure, Amazon Polly) | Servicio gestionado | No aplica | Multilingüe | Propietaria | API en la nube | Requieren backend y coste por uso; no ejecutan en cliente |
| TTS WASM de código abierto en otros idiomas | TTS neuronal en navegador | No disponible | No disponible | No disponible | No disponible | No se documentan alternativas equivalentes con datos verificados |

No se han proporcionado datos suficientes para comparar Arbo Nano Sam con modelos de la misma categoría en parámetros, contexto y rendimiento más allá de las notas cualitativas anteriores.

## Limitaciones y advertencias

- Cobertura idiomática restringida a indonesio e inglés (`id`, `en`); no se documenta soporte de otros idiomas ni mezcla code-switching dentro de una misma frase.
- Calidad subjetiva limitada en los niveles Nano y Tiny: UTMOS de 2,6 a 2,8 frente a 3,2 en Plus, lo que puede resultar perceptible en contextos de locución profesional.
- La WER publicada solo aparece para Plus (4,34 %); no hay datos de error de palabra para Nano y Tiny en la información disponible.
- El filtro G2P es limitado a las reglas de `arbo-g2p`; la expansión de siglas documentada se reduce a `NIB`, `KUR`, `PIRT`, `BPOM` y `SNI`, con protección de `modal` y `model`, por lo que palabras prestadas o nombres propios pueden pronunciarse de forma inesperada.
- La dependencia de cuantización `int8` y cuantizaciones fraccionales (`q45`/`q5`/`q55`) puede degradar ligeramente la calidad frente a modelos en `f16`/`fp32`; los propios datos muestran diferencias de UTMOS entre simulación `.pdn` y ORT `q8`.
- El modelo está pensado para ejecución en CPU/WASM con presupuestos de memoria reducidos; usos de muy largo alcance, gestión de diálogo multi-turno o clonación de voz no se documentan.
- Aunque las licencias del modelo (Apache 2.0) y del frontend (MIT) permiten uso comercial, la procedencia de los datos de entrenamiento no está detallada en la información disponible, por lo que no se puede auditar la composición del dataset ni posibles restricciones heredadas.
- No se ha publicado información sobre sesgos, tasas de alucinación del texto sintetizado ni comportamiento en entornos ruidosos.

## Enlaces

- Hugging Face: https://huggingface.co/arbo-team/arbo-nano-sam-24k
- Repositorio del proyecto: https://github.com/ARBO-TEAM/arboTTS
- Demo en navegador: https://arbo-team.github.io/arbotts-demo/
- Benchmark ARBO-TTS-Bench-ID: https://github.com/ARBO-TEAM/arbo-tts-bench-id
