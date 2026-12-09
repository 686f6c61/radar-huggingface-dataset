# Lucasgitguy-co/Music-M.rs

## Resumen

Music-M.rs es una conversión de pesos del modelo Magenta RealTime 3 de Google (2.300 millones de parámetros) para el motor Music-M.rs, una reimplementación en Rust que permite ejecutar el modelo de generación musical en tiempo real sobre GPU de portátil y en el navegador mediante WebGPU. El autor del repositorio es Lucasgitguy-co y el modelo base es `google/magenta-realtime-3`, del que se ha realizado una cuantización (relación declarada: quantized), sin ningún reentrenamiento ni ajuste fino.

El modelo resuelve un problema concreto: la generación de audio musical condicionada por estilo (texto o audio) y, opcionalmente, por una pista de acompañamiento, emitiendo audio estéreo a 48 kHz en flujos de 40 ms. La relevancia actual reside en que consigue inferencia en tiempo real (RTF 0,87) con la cuantización de 4 bits en un MacBook Air M4, y una versión WebGPU en Chromium a unos 62 ms por frame, lo que abre el despliegue en navegador sin servidor.

El repositorio pesa 9,6 GB e incluye cuatro carpetas de pesos del transformer (q4, q8, f16), el códec SpectroStream y los ficheros de MusicCoCa de Google sin modificar. La licencia es CC BY 4.0, heredada del modelo base, con los términos de uso adicionales de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de generación musical (Magenta RealTime 3) con códec SpectroStream y condicionamiento MusicCoCa |
| Parametros totales | 2.300 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, int8 (bloques de 32 con escala f16), 4 bits (bloques de 32 con escala f16; depth decoder y embeddings en 8 bits), float32 en escalas de norma, sesgos, logits de attention sink y tablas de condicionamiento |
| Idiomas soportados | no disponible (modelo de audio; el condicionamiento textual usa SentencePiece de MusicCoCa) |
| Licencia | CC BY 4.0 (pesos), Apache 2.0 (código base de Magenta RealTime), con términos de uso adicionales de Google |
| Formato de pesos | safetensors (transformer en f16/int8/4 bits, transposicionado a `[out][in]` y dividido en shards de 500 MB o menos); TFLite para MusicCoCa; códec SpectroStream en safetensors f16 |

## Arquitectura y entrenamiento

El modelo base es Magenta RealTime 3 de Google, un transformer autorregresivo de 2.300 millones de parámetros que genera música en streaming. La arquitectura se apoya en tres componentes: el transformer propiamente dicho, el códec neural SpectroStream (encoder y decoder con kernels en f16) que convierte entre forma de onda y tokens de audio, y MusicCoCa, el sistema de condicionamiento de Google que mapea estilos textuales o de audio a un espacio de embeddings compartido. La salida es audio estéreo a 48 kHz emitido en tramas de 40 ms.

No se ha realizado ningún entrenamiento ni ajuste fino en esta conversión. El proceso descrito por el autor consiste en leer el checkpoint `mrt3_base.safetensors` en float32 de Google, transponer cada matriz a `[out][in]`, cuantizarla y renombrar y dividir los pesos en shards. La cuantización de 4 bits emplea una receta `q4,dep=q8,embed=q8` con redondeo ponderado por la importancia de cada columna de entrada, medida con la herramienta `music-m calibrate` sobre tres ejecuciones de 50 frames (solo texto, texto más pista de entrada, y una parte). Los pesos de SpectroStream se combinaron en un único fichero con kernels f16 y los de MusicCoCa se dejaron intactos.

## Capacidades

- Generación de música a partir de un estilo descrito en texto (por ejemplo, "funky bass and drums").
- Condicionamiento por estilo de audio, además del textual, mediante los ficheros de MusicCoCa.
- Acompañamiento de una pista existente: se le pasa una canción de entrada, un rol (por ejemplo, bajo) y un prompt, y el modelo genera la parte que encaja.
- Streaming de audio estéreo a 48 kHz en tramas de 40 ms, apto para reproducción en vivo.
- Ejecución en navegador mediante WebAssembly y WebGPU con el paquete `music-m-web`.
- Modo servidor local sobre WebSocket en `127.0.0.1:7383` para integración en aplicaciones.
- No dispone de tool calling, function calling ni razonamiento multi-paso: es un modelo puramente generativo de audio.

## Casos de uso

- Composición asistida en estudio: el músico describe un estilo en texto y obtiene una base de 20 segundos con `music-m generate --prompt`, que puede iterar rápidamente gracias a la velocidad de la cuantización q4.
- Añadir una pista a una grabación existente: con `--input-audio song.wav --prompt "flute" --role bass --mix`, el modelo genera la parte solicitada y la mezcla con la original, útil para maquetas.
- Herramienta creativa en navegador: el paquete WebAssembly más WebGPU carga los shards desde el repositorio y genera música en una pestaña de Chromium, sin backend ni GPU dedicada.
- Instalaciones interactivas y arte generativo: el modo servidor por WebSocket permite que una aplicación externa envíe prompts y reciba audio en streaming en tiempo real.
- Prototipado de bandas sonoras: generar variaciones de ambiente (piano ambiental, metal, funk) para evaluar direcciones musicales antes de producir.
- Educación musical y demostraciones: mostrar en un portátil cómo un modelo condicionado por texto produce audio de 48 kHz en directo, con la latencia medida (34,9 ms por frame en q4 sobre M4).

## Benchmarks y rendimiento

El autor publica comprobaciones de fidelidad frente al código MLX de Google en float32, sobre un MacBook Air M4:

| Comprobacion | Resultado |
|---|---|
| Music-M.rs en CPU con pesos float32 de Google, 80 frames | logits con diferencia máxima de 1,7e-4; 960 de 960 tokens iguales |
| `f16/` en GPU, teacher-forced, 80 frames | 960 de 960 tokens iguales (umbral 95 %); logits dentro de 0,031 |
| `q8/` en GPU, teacher-forced, 80 frames | 930 de 960 tokens iguales (96,9 %); logits dentro de 0,69 |
| `q4/` en GPU, teacher-forced, 80 frames | 833 de 960 tokens iguales (86,8 %); logits dentro de 5,1 |
| Decoder de `spectrostream/` (kernels f16) | 69,5 dB de SNR frente a float32 de MLX (umbral 40 dB) |
| Encoder de `spectrostream/` | 969 de 972 códigos iguales |

Similitud MusicCoCa entre 10 segundos de música generada y su prompt (q4), frente al más cercano de otros dos prompts:

| Prompt | f16 | q8 | q4 | Otro prompt más cercano, q4 |
|---|---|---|---|---|
| funky bass and drums | 0,41 | 0,39 | 0,39 | 0,06 |
| ambient piano | 0,24 | 0,25 | 0,22 | 0,09 |
| heavy metal guitar | 0,21 | 0,36 | 0,30 | 0,09 |

Velocidad en el M4 (GPU de 10 núcleos), donde el umbral de tiempo real es 40 ms por frame:

| Pesos | Transformer | Extremo a extremo |
|---|---|---|
| `q4/` | 34 ms | 34,9 ms, en vivo (RTF 0,87) |
| `q8/` | 44 ms | no en vivo (RTF 1,1) |
| `f16/` | 70 ms | no en vivo (RTF 1,75) |
| `q4/` en Chromium, WebGPU más wasm | 35 ms | unos 62 ms (RTF 1,55) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB para `q4/`, 2,5 GB para `q8/` y 4,6 GB para `f16/`, más 0,1 GB del códec y 1,0 GB de MusicCoCa (los ficheros de texto de MusicCoCa son los únicos necesarios si no se usa estilo de audio).
- GPU probadas: únicamente la GPU de 10 núcleos del MacBook Air M4. El autor declara no haber probado Linux, Windows ni GPU NVIDIA, AMD o Intel.
- Cabe en GPU de consumo: sí, la cuantización q4 (1,4 GB) es apta para portátiles y equipos de gama media; f16 requiere más margen.
- Navegador: WebGPU más WebAssembly en Chromium; Safari y Firefox no están probados.
- Opciones de despliegue: binario `music-m` instalado con `cargo install --git`, modo `generate` para ficheros WAV y modo `serve` con WebSocket; paquete `music-m-web` para navegador; integración en la aplicación webia.
- Latencia y throughput: q4 a 34,9 ms por frame (RTF 0,87) en M4 nativo; q4 en Chromium a unos 62 ms por frame (RTF 1,55); q8 y f16 no alcanzan tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Music-M.rs (esta ficha) | 2.300 M | no disponible | Generación musical en streaming, texto o audio, en Rust y WebGPU | CC BY 4.0 | Hugging Face, repositorio GitHub, demo en navegador |
| google/magenta-realtime-3 | 2.300 M | no disponible | Modelo base original en float32 con código MLX | CC BY 4.0 (pesos) y Apache 2.0 (código) | Hugging Face |
| MusicGen (familia de Meta) | no disponible | no disponible | Generación musical condicionada por texto | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de generación musical en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha validado en macOS con GPU Apple M4; no hay pruebas en Linux, Windows ni GPU NVIDIA, AMD o Intel, ni en Safari o Firefox.
- La cuantización q4 no tiene umbral de aprobado declarado: con todas las matrices a 4 bits la coincidencia de tokens cayó al 62,9 %, por lo que se mantuvieron el depth decoder y los embeddings en 8 bits.
- La calibración de q4 usó un segmento de pista, prompt y parte idénticos a los del test teacher-forced, por lo que la coincidencia de tokens del 86,8 % puede ser algo optimista (el autor midió un desplazamiento de 87,1 % a 89,2 % en 20 frames).
- El condicionamiento textual depende de SentencePiece y de los ficheros TFLite de MusicCoCa; la calidad de la adherencia al prompt es moderada (similitudes MusicCoCa de 0,21 a 0,41 frente a 0,06-0,09 del prompt más cercano).
- Riesgo de alucinación en el sentido musical: el modelo puede generar audio que no corresponde al estilo solicitado, especialmente con prompts ambiguos.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero el modelo base de Google puede reflejar los sesgos de su corpus de entrenamiento musical.
- Licencia: CC BY 4.0 exige atribución; además aplican los términos de uso adicionales de Google LLC y la licencia Apache 2.0 del código de Magenta RealTime.
- No se han entrenado ni ajustado pesos: cualquier limitación del modelo base se hereda íntegramente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta revisión comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/Music-M.rs
- Modelo base: https://huggingface.co/google/magenta-realtime-3
- Repositorio del motor: https://github.com/Gitguy268/Music-M.rs
- Documentación del formato: https://github.com/Gitguy268/Music-M.rs/blob/main/docs/FORMAT.md
- Código del worker web: https://github.com/Gitguy268/Music-M.rs/blob/main/web/worker.js
- Demo en navegador: https://gitguy268.github.io/Music-M.rs/
- Aplicación webia: https://github.com/Gitguy268/webia
- Código de Magenta RealTime (licencia Apache 2.0): https://github.com/magenta/magenta-realtime/blob/main/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode
