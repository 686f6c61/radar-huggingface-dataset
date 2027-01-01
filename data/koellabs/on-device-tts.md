# KoelLabs/on-device-tts

## Resumen

Koel On-Device Speak 01 es un sistema de texto-a-voz (TTS) disenado para ejecutarse integramente en el dispositivo del usuario, sin depender de servidores externos. Lo desarrolla KoelLabs y se distribuye a traves de Hugging Face bajo el identificador `KoelLabs/on-device-tts`. Es un fine-tuning del modelo base `sahilmahendrakar/Paradee-8M-v1.3`, un modelo de audio de aproximadamente 8 millones de parametros, lo que permite obtener un paquete de inferencia muy reducido (17,06 MB en navegador con WASM comprimido; entre 18,90 y 20,58 MB en ejecutables nativos que incluyen el modelo, las voces y el runtime).

El modelo resuelve la sintesis de voz multilingue (ingles, castellano, frances e hindi) con control fino de la pronunciacion: permite dirigir fonemas concretos mediante transcripciones IPA, gestionar el estres vocal, la entonacion, pausas, inspiraciones y parametros expresivos (sorpresa, calidez, velocidad). Incluye ocho voces en cinco variantes de idioma y soporta streaming de audio a partir de fragmentos de texto que llegan de forma incremental, algo relevante para aplicaciones de lectura, tutoria de idiomas y asistentes en tiempo real.

Su relevancia actual radica en que combina un modelo acustico pequeno con un runtime Rust compilado a WebAssembly SIMD, de modo que funciona sin conexion en navegador, macOS, Linux y Windows, con latencias muy bajas (38 ms hasta el primer audio en streaming en un Apple M4 Max ejecutando el binario Rust, 181 ms en Chrome). Se publica bajo licencia Apache 2.0, lo que facilita su integracion comercial y su inspeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz basado en Paradee-8M-v1.3 (arquitectura detallada no disponible); runtime en Rust con compilacion a WebAssembly SIMD |
| Parametros totales | Aproximadamente 8M en el modelo base acustico; pesos acusticos de 12,6 MB segun la evaluacion publicada |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa segmentos de texto y fragmentos en streaming con retencion de palabras incompletas) |
| Tipos de cuantizacion | No disponible; el paquete `model.bin` incluye pesos a la precision usada en las pruebas |
| Idiomas soportados | Ingles (en-US, en-GB), castellano (es), frances (fr), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.bin` (formato propio del runtime); ejecutables nativos por plataforma y paquete WebAssembly (WASM SIMD, con variante comprimida) |

## Arquitectura y entrenamiento

El modelo deriva de `sahilmahendrakar/Paradee-8M-v1.3`, un modelo base de unos 8 millones de parametros orientado a sintesis de voz. KoelLabs lo ha fine-tuneado y lo ha empaquetado junto a un runtime escrito en Rust, compilado de forma nativa (macOS arm64, Linux x86-64, Windows x86-64) y a WebAssembly SIMD para navegador. La inferencia se organiza en bloques de audio PCM Float32 mono a 24 kHz, con soporte de streaming: el motor mantiene palabras incompletas en la cola y espera a un limite de frase o a suficiente contexto antes de sintetizar, y las cues dirigidas pueden forzar el vaciado del texto previo.

El control de la pronunciacion se realiza a nivel de palabra y de fonema: se aceptan transcripciones IPA por indice de palabra, marcas de estres vocal (por ejemplo `mild`), y contornos de entonacion (`pitchSt`). Ademas, el modelo expone parametros de entrega por segmento comico: `conversation`, `surprise`, `warmth`, `speed`, pausas (`pauseMs`), inspiraciones (`inhaleMs`) y `breath`. Los idiomas y las voces se fijan por peticion y se seleccionan mutuamente. No se han publicado detalles sobre el corpus de entrenamiento, el numero de tokens de audio, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles (en-US, en-GB), castellano, frances e hindi con ocho voces (`af_heart`, `am_puck`, `bf_isabella`, `bm_fable`, `em_alex`, `ff_siwis`, `hf_alpha`, `hm_omega`).
- Control directo de la pronunciacion: insercion de transcripciones IPA por indice de palabra, marcas de estres vocal y contornos de tono.
- Controles expresivos por segmento (`surprise`, `warmth`, `conversation`) y control de velocidad, pausas, inspiraciones y respiracion.
- Streaming incremental desde texto en llegada: el modulo `s.stream()` retiene fragmentos incompletos y emite bloques PCM reutilizables.
- Generacion de audio por bloques (`s.chunks()`) para guiones preparados y cues dirigidas que vacian el texto previo.
- Salida de audio PCM Float32 mono a 24 kHz en navegador; en CLI, salida a WAV o PCM little-endian con `--stream` (lineas UTF-8) y `--cues` (JSON por linea), y prefijado de muestras con `--framed`.
- Ejecucion sin conexion tras descargar el paquete de 17,06 MB en navegador; motores reutilizables con gestion manual de memoria (`s.free()`).
- No dispone de capacidades de tool calling, razonamiento multimodal ni vision: es un sistema orientado unicamente a la generacion de voz.

## Casos de uso

- Lectura asistida de documentos y libros: un lector puede sintetizar un parrafo de texto y delegar la entonacion al modelo, o marcar palabras concretas para corregir su pronunciacion; la ejecucion en dispositivo permite leer sin conexion y sin enviar contenido privado a terceros.
- Tutoria de idiomas con contraste de pronunciacion: el control por IPA y por estres vowel permite a un tutor reproducir variantes contrastadas (`ɹid` frente a `ɹɛd`) sin enviar el texto del aprendiz a un servidor; el ejemplo `I read the books you read` hace exactamente esto a nivel de palabra.
- Aplicaciones web de lectura en voz alta: con los archivos `web/` y `model.bin` servidos por un servidor local, el navegador ejecuta la sintesis en un worker (`web/voice.js`) y programa los bloques con Web Audio, de modo que el usuario no instala nada y puede usar la voz sin red.
- Asistentes y chatbots con streaming de voz: el controlador `s.stream` encola fragmentos segun llegan, con `queuedMs` para reportar el audio ya en cola, y se integra en interfaces conversacionales que necesitan bajar la latencia percibida sin esperar al fin del mensaje del modelo de texto.
- Kiosco o aplicacion de accesibilidad en escritorio: los ejecutables nativos de macOS (18,90 MB), Linux x86-64 (20,58 MB) y Windows x86-64 (20,46 MB) incluyen modelo, voces y runtime, lo que simplifica el despliegue en entornos sin permisos de administrador o con conectividad restringida.
- Generacion por lotes de narraciones y guiones: la interfaz CLI acepta `--json FILE` para generar un WAV y `--describe FILE` para inspeccionar el plan de pronunciacion, util para producir versiones revisables antes de la sintesis final en publicacion de contenido.

## Benchmarks y rendimiento

| Metrica | Resultado | Comparacion |
|---|---|---|
| TTSDS2 (excluyendo identidad del hablante) | 90,93 | Tercero de 14 |
| Control de pronunciacion en ingles | 95,83 % | Primero de 31 |
| Tiempo hasta el primer audio (streaming en caliente, Rust, Apple M4 Max) | 38 ms | 53,0x tiempo real |
| Tiempo hasta el primer audio (streaming en caliente, Chrome, Apple M4 Max) | 181 ms | 11,3x tiempo real |
| Peso acustico | 12,6 MB | Frente a 17,06 MB (navegador comprimido) y 18,90-20,58 MB (ejecutables) |

Los resultados de calidad y de pronunciacion proceden de los ficheros `evaluation/quality.csv` y `evaluation/pronunciation.csv` citados en la model card. El resto de benchmarks habituales (MMLU, HumanEval, GSM8K) no aplica a un sistema TTS y no se han publicado.

## Requisitos de hardware

- Inferencia en CPU: el runtime Rust nativo no requiere GPU; los ejecutables pesan entre 18,90 y 20,58 MB y funcionan en macOS arm64, Linux x86-64 y Windows x86-64.
- Navegador: requiere WebAssembly SIMD; el paquete `web/` con `model.bin` ocupa 18,85 MB y 17,06 MB en la variante comprimida.
- VRAM: no disponible; el sistema es CPU-first y no documenta uso de GPU ni VRAM.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: no aplica (inferencia en CPU y WASM).
- Despliegue: binarios precompilados descritos en la model card, compilacion a partir del codigo fuente indicada en `BUILD.md`, y despliegue web estatico sirviendo `web/` junto a `model.bin`; el ejemplo usa `python3 -m http.server 8000 --bind 127.0.0.1`.
- Latencia y throughput: 38 ms hasta primer audio y 53,0x tiempo real en Rust sobre Apple M4 Max; 181 ms y 11,3x en Chrome. No se han publicado cifras para otras plataformas.
- Advertencia de distribucion: el ejecutable de macOS esta firmado ad hoc y no cuenta con notarizacion de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koel On-Device Speak 01 | ~8M (base Paradee-8M-v1.3), 12,6 MB acusticos | No disponible | TTSDS2 90,93; control de pronunciacion 95,83 % | Apache 2.0 | Hugging Face, binarios macOS/Linux/Windows y WASM |
| `sahilmahendrakar/Paradee-8M-v1.3` (modelo base) | ~8M | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face |
| Otras alternativas TTS del ranking de la model card (14 sistemas en TTSDS2, 31 en control de pronunciacion) | No disponible | No disponible | Koel se situa tercero de 14 y primero de 31 | No disponible | No disponible |

No se han proporcionado datos detallados de los modelos comparados; la model card solo indica las posiciones relativas de Koel en los dos rankings citados.

## Limitaciones y advertencias

- Al ser un fine-tuning de un modelo de unos 8 millones de parametros, la calidad y la expresividad estan acotadas por un modelo de tamano muy reducido; no se han publicado evaluaciones fuera de los dos rankings citados.
- No hay informacion publica sobre el corpus de entrenamiento ni sobre sesgos linguisticos o de hablante; cabe esperar sesgos derivados de los datos del modelo base.
- Riesgo de alucinacion fonetica: el control por IPA depende de la correccion de la transcripcion introducida; errores en `index`, `ipa` o `pitchSt` producen una pronunciacion incorrecta sin aviso explicito documentado.
- Cobertura linguistica limitada a ingles, castellano, frances e hindi; no se documentan variantes regionales adicionales.
- Las voces y el idioma quedan fijados por peticion; no se describe el cambio de idioma dentro de una misma utterance.
- El paquete `model.bin` se distribuye con la precision usada en las pruebas y no se documentan opciones de cuantizacion alternativas; el consumo de memoria y los tiempos de carga en dispositivos moviles no estan medidos.
- El ejecutable de macOS no tiene notarizacion de Apple y esta firmado ad hoc, lo que puede impedir su ejecucion directa en configuraciones de seguridad restrictivas.
- Para uso web es necesario servir `web/` y `model.bin` desde el mismo directorio y soportar WebAssembly SIMD; no se documenta compatibilidad con navegadores sin el.
- La licencia Apache 2.0 permite uso comercial y modificaciones, pero exige conservar avisos y declarar los cambios; conviene revisar tambien la documentacion de `BUILD.md` para compilaciones desde fuente.

## Enlaces

- Hugging Face: https://huggingface.co/KoelLabs/on-device-tts
- Demo en navegador: https://koellabs.com/demo/speak
- Pesos: https://huggingface.co/KoelLabs/on-device-tts/resolve/main/model.bin
- Ejecutable macOS arm64: https://huggingface.co/KoelLabs/on-device-tts/resolve/main/bin/koel-macos-arm64
- Ejecutable Linux x86-64: https://huggingface.co/KoelLabs/on-device-tts/resolve/main/bin/koel-linux-x64
- Ejecutable Windows x86-64: https://huggingface.co/KoelLabs/on-device-tts/resolve/main/bin/koel-windows-x64.exe
- Archivos web: https://huggingface.co/KoelLabs/on-device-tts/tree/main/web
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
