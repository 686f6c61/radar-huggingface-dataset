# kyr0/slovalibre

## Resumen

SlovaLibre es un repositorio de copia de seguridad (backup) publicado por el usuario kyr0 en Hugging Face que empaqueta todos los modelos cargados por la aplicación SlovaLibre, una app web que enseña ruso, alemán e inglés directamente en el navegador. No es un modelo entrenado por el autor, sino un agregado de modelos de terceros (chat, reconocimiento de voz, síntesis de voz, traducción, detección de voz y clasificación de idioma) que la aplicación necesita para funcionar sin depender de servicios externos.

El componente de mayor tamaño en parámetros es el modelo de chat `LiquidAI/LFM2.5-350M-GGUF` (~354,5 millones de parámetros en pesos, 219,3 MB en formato GGUF), acompañado por kernels WebGPU para ejecutarlo en la GPU del navegador. El resto del repositorio son modelos pequeños de ASR (TinyASR), TTS (Kartoffel-TinyVoca-Nano, kitten-tts-2-nano, tiny-vanya), traducción (firefox-translations), VAD (silero), detección de idioma (fastText) y avatares 3D empaquetados.

Su relevancia radica en ser un ejemplo de distribución reproducible de un stack completo de IA en el navegador para aprendizaje de idiomas, con verificaciones de integridad mediante `SHA256SUMS` y conservando las licencias originales de cada subcarpeta. El repositorio ocupa aproximadamente 0,5 GB en total y soporta ruso, alemán e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado de multiples modelos (transformer para chat, encoder-decoder para traduccion/ASR, modelos de sintesis neuronal para TTS, fastText para deteccion de idioma); arquitectura concreta de cada componente no disponible en la informacion proporcionada |
| Parametros totales | 354.483.968 (suma de pesos completos reportada por los metadatos del Hub; el desglose por submodelo no esta disponible) |
| Parametros activos | No aplica (no es un modelo MoE unico; es un conjunto de modelos independientes) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (chat), ONNX, safetensors; niveles concretos de cuantizacion (Q4, Q8, etc.) no disponibles |
| Idiomas soportados | Ruso (ru), aleman (de), ingles (en) |
| Licencia | `other` / `see-each-folder` (cada submodelo conserva su licencia original: LFM Open License 1.0, CC BY-SA 3.0, MIT, Apache-2.0, CC BY 4.0, MPL-2.0, Dialogs OpenRAIL, CC0 1.0, entre otras) |
| Formato de pesos | Safetensors, GGUF, ONNX, con kernels WebGPU para ejecucion en navegador |

## Arquitectura y entrenamiento

SlovaLibre no entrena modelos propios: es un backup byte a byte de los archivos que usa la aplicación homonima. El repositorio agrupa en carpetas separadas cada origen con su version concreta (identificada por commit) y su licencia, de modo que los archivos se pueden sustituir por los originales simplemente cambiando el prefijo de la URL (`https://huggingface.co/<origin>/resolve/<version>/<file>` frente a `https://huggingface.co/kyr0/slovalibre/resolve/main/<origin>/<file>`).

Componentes principales segun la model card: `LiquidAI/LFM2.5-350M-GGUF` (chat, LFM Open License 1.0), `spaces/webml-community/lfm2-webgpu-kernels` (aceleracion WebGPU), `kyr0/fastText-pq-dno` (deteccion de idioma, CC BY-SA 3.0), `Narsil/silero` (deteccion de actividad de voz, MIT), `TelegramMessenger/TinyASR` (reconocimiento de voz multilingue, Apache-2.0), `SebastianBodza/Kartoffel-TinyVoca-Nano` (voces en aleman, CC BY 4.0 y Apache-2.0), `midudev/firefox-translations` (traduccion, MPL-2.0), `KittenML/kitten-tts-2-nano` (voces en ingles, Apache-2.0), `dewan-sl/kitten-tts-2-text` (pronunciacion para ingles y ruso, multiples licencias), `region23/tiny-vanya` (voces en ruso, Dialogs OpenRAIL para voces y diccionario de acentos, Apache-2.0 para el codigo) y `avatars` (seis tutores 3D empaquetados con Brotli, CC0 1.0).

No se dispone de informacion sobre los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) de los submodelos, salvo lo que cada model card original refleje fuera de este repositorio. Tampoco se documentan innovaciones tecnicas propias del backup mas alla de la inclusion de kernels WebGPU para ejecucion en el navegador.

## Capacidades

- Generacion de texto conversacional en el chat de la aplicacion (via LFM2.5-350M).
- Reconocimiento automatico de voz (ASR) en ruso, aleman e ingles con TinyASR.
- Deteccion de actividad de voz (VAD) con silero.
- Sintesis de voz (TTS): voces en aleman (Kartoffel-TinyVoca-Nano), ingles (kitten-tts-2-nano) y ruso (tiny-vanya).
- Reglas de pronunciacion (kitten-tts-2-text) para voces en ingles y ruso, y diccionario de acentos en ruso.
- Traduccion de texto (firefox-translations), orientada al chat en ruso.
- Clasificacion de idioma de texto (fastText).
- Ejecucion en el navegador mediante WebGPU (kernels lfm2-webgpu-kernels) y formatos ONNX/GGUF.
- Avatares 3D de tutores empaquetados con Brotli.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: restringidas a ru, de, en.
- Verificacion de integridad con `shasum -a 256 -c SHA256SUMS`.

## Casos de uso

- Aplicacion educativa de idiomas en el navegador: es el uso principal documentado; SlovaLibre integra chat, reconocimiento y sintesis de voz junto con avatares 3D para tutorizar aprendizaje de ruso, aleman e ingles sin backend.
- Chat conversacional offline en el cliente: el modelo LFM2.5-350M en GGUF con kernels WebGPU permite respuestas de texto sin servidor, util en entornos sin conectividad o con privacidad estricta.
- Practica de pronunciacion: combinando TinyASR (entrada de voz en ru/de/en) con Kartoffel-TinyVoca-Nano, kitten-tts-2-nano y tiny-vanya (salida de voz) se puede construir un bucle de escucha-respuesta para ejercitar pronunciacion.
- Traduccion asistida en la conversacion: firefox-translations traduce turnos de chat, util para usuarios que practican ruso y necesitan apoyo puntual en ingles o aleman.
- Reconocimiento de expresiones habladas con segmentacion por VAD: silero detecta cuando el usuario habla para activar el ASR solo en segmentos con voz, ahorrando computo en el navegador.
- Clasificacion automatica del idioma del estudiante: fastText identifica si un texto esta en ru, de o en y permite adaptar la interfaz y las respuestas del tutor.
- Replica reproducible de un entorno de IA en el navegador: con `SHA256SUMS` y las versiones congeladas por commit, un desarrollador puede reconstruir exactamente el stack de modelos de la app para auditoria o despliegue propio en un espejo.
- Formacion de desarrolladores frontend que quieran integrar modelos ligeros con WebGPU: el repositorio sirve como referencia de que modelos y formatos concretos se combinan en una app real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete en disco ocupa ~0,5 GB; el componente mayor (LFM2.5-350M en GGUF) pesa ~219 MB, por lo que cabe en cualquier GPU moderna de escritorio o portatil, e incluso en equipos integrados con WebGPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU con soporte WebGPU es suficiente para el componente de chat, y el resto de modelos (ASR, TTS, VAD, traduccion) son pequenos (decenas o centenas de MB) y se ejecutan en CPU o GPU.
- Cabe en consumer GPU: si, ampliamente, incluidas GPUs integradas; no requiere A100/H100 ni una RTX 4090.
- Opciones de despliegue: ejecucion en navegador via WebGPU/ONNX/GGUF (caso de uso disenado); en servidor puede servirse con llama.cpp u Ollama para el componente GGUF, y con runtimes ONNX (onnxruntime, transformers.js) para ASR y traduccion. vLLM y TGI no estan documentados para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlovaLibre (kyr0/slovalibre) | 354.483.968 (suma de pesos) | No disponible | No disponible | see-each-folder (mixta por subcarpeta) | Hugging Face, 0 descargas y 0 likes en el momento de la ficha |
| LiquidAI/LFM2.5-350M-GGUF | ~350M (componente de chat incluido) | No disponible | No disponible | LFM Open License 1.0 | Publico en Hugging Face |
| KittenML/kitten-tts-2-nano | No disponible | No aplica (TTS) | No disponible | Apache-2.0 | Publico en Hugging Face |
| TelegramMessenger/TinyASR | No disponible | No aplica (ASR) | No disponible | Apache-2.0 | Publico en Hugging Face |

Nota: SlovaLibre no es homologo a un modelo individual; las alternativas comparables son los componentes originales que empaqueta o frameworks web de IA en el navegador como Transformers.js y WebML.

## Limitaciones y advertencias

- No es un modelo propio ni entrenado por el autor: los pesos provienen de terceros y se redistribuyen sin modificaciones, por lo que cualquier problema de calidad o sesgo debe atribuirse a los modelos originales.
- Licencias heterogeneas por subcarpeta (`see-each-folder`): mezcla LFM Open License 1.0, MPL-2.0, CC BY-SA 3.0, CC BY 4.0, Dialogs OpenRAIL, MIT, Apache-2.0, GPL-3.0-or-later y CC0 1.0. Antes de uso comercial hay que revisar cada carpeta y, en su caso, acudir al modelo original.
- Riesgo de alucinacion del componente de chat: un modelo de ~350M parametros tiene menor fiabilidad factual que modelos grandes; no es adecuado para tareas de alta precision sin verificacion humana.
- No se ha documentado la ventana de contexto maxima; limitaciones de longitud de contexto no disponibles.
- Idiomas: solo ruso, aleman e ingles. No hay soporte documentado de castellano ni de otros idiomas.
- Rendimiento en navegador dependiente de WebGPU: en equipos sin esta API el componente de chat puede degradarse o no ejecutarse.
- La clasificacion de idioma (fastText) y el VAD son modelos pequenos (decenas o centenas de KB/MB) con precision limitada en condiciones ruidosas o textos muy cortos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El repositorio tenia 0 descargas y 0 likes en el momento de redactar la ficha, lo que indica baja adopcion publica por el momento.
- Verificar siempre con `shasum -a 256 -c SHA256SUMS` antes de desplegar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kyr0/slovalibre
- Aplicacion SlovaLibre (GitHub): https://github.com/kyr0/SlovaLibre
- LiquidAI/LFM2.5-350M-GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- Kernels WebGPU para LFM2: https://huggingface.co/spaces/webml-community/lfm2-webgpu-kernels
- kyr0/fastText-pq-dno: https://huggingface.co/kyr0/fastText-pq-dno
- Narsil/silero: https://huggingface.co/Narsil/silero
- silero-vad (GitHub): https://github.com/snakers4/silero-vad
- TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- SebastianBodza/Kartoffel-TinyVoca-Nano: https://huggingface.co/SebastianBodza/Kartoffel-TinyVoca-Nano
- midudev/firefox-translations: https://huggingface.co/midudev/firefox-translations
- KittenML/kitten-tts-2-nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- dewan-sl/kitten-tts-2-text: https://huggingface.co/dewan-sl/kitten-tts-2-text
- region23/tiny-vanya: https://huggingface.co/region23/tiny-vanya
