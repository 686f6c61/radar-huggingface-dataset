# infosave/LFM3-Omni-2B-cmf

## Resumen

LFM3-Omni-2B es un modelo omni-modal de 2.200 millones de parametros desarrollado por Liquid AI sobre su arquitectura LFM3. Es capaz de procesar texto, imagenes, video y voz (audio a 16 kHz) y de responder tanto en texto como en voz sintetizada a 24 kHz, o en ambos de forma intercalada. El modelo unifica en una sola red las funciones de un reconocedor de voz (ASR), un modelo vision-lenguaje, un LLM y un sistema de sintesis de voz (TTS).

La ficha corresponde a la variante CMF publicada por infosave, una cuantizacion del checkpoint original `LiquidAI/LFM3-Omni-2B` empaquetada en ficheros unicos con el codec de voz incluido. Se distribuye en dos variantes: `q8_2f` (lenguaje a 8 bits, 2,78 GB) y `q4tp` (lenguaje a 4 bits, 1,95 GB), con codificadores de vision, audio, proyectores, decodificador de profundidad y codec en 16 bits.

Su relevancia practica radica en que se ejecuta con `cortiq`, un motor de inferencia escrito en Rust sin Python ni frameworks de ML, con soporte para GPU NVIDIA (CUDA y Vulkan/DX12), AMD e Intel (Vulkan/DX12), Apple Silicon (Metal) y CPU. Esto permite desplegar un modelo any-to-any en hardware de consumo con requisitos de memoria de 3,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 omni-modal (modelo base LiquidAI/LFM3-Omni-2B); no se detalla la topologia interna en la informacion disponible |
| Parametros totales | 2,2 B (2.200 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; se menciona un prompt de 4096 tokens en pruebas de rendimiento |
| Tipos de cuantizacion | `q8_2f` (lenguaje 8 bits, resto 16 bits) y `q4tp` (lenguaje 4 bits, resto 16 bits) |
| Idiomas soportados | 16 idiomas: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (etiquetada como "other" con `license_name: lfm1.0`) |
| Formato de pesos | CMF (ficheros unicos con codec de voz integrado) |
| Libreria de inferencia | cortiq (Rust, sin Python ni framework de ML) |
| Tamano del repositorio | 4,7 GB |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es una red omni-modal de 2,2 B de parametros sobre la familia LFM3 de Liquid AI. Segun la model card, integra en un mismo modelo las capacidades de reconocimiento de voz, vision-lenguaje, generacion de texto y sintesis de voz. La informacion disponible no detalla la topologia interna (transformer, SSM o hibrida), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La variante CMF mantiene el codificador de vision, el codificador de audio, los proyectores, el decodificador de profundidad y el codec en 16 bits, ejecutandose en float32, mientras que solo el modelo de lenguaje se cuantiza a 8 o 4 bits. El decodificador de profundidad tarda entre 16 y 27 ms por frame de voz. En la comparativa frente al checkpoint bf16 ejecutado en float32 con Transformers, la conversion f16 y `q8_2f` producen salidas identicas en descripcion de imagen, transcripcion y transcripcion de vuelta del TTS; `q4tp` mantiene el contenido pero con otras palabras en descripcion libre y otros codigos greedy tras el primer frame en TTS. El modelo no razona antes de responder.

## Capacidades

- Generacion de texto y respuesta a instrucciones en 16 idiomas.
- Comprension de imagenes (descripcion, preguntas sobre fotografias).
- Comprension de video a partir de ficheros Y4M o directorios de frames.
- Reconocimiento automatico de voz (ASR) sobre audio a 16 kHz, con peticion explicita del idioma.
- Sintesis de voz (TTS) a 24 kHz en 19 locales, con seleccion de voz femenina o masculina.
- Respuesta intercalada de texto y audio (`--speech-mode mixed`) para conversacion por voz.
- Entrada combinada de imagen, audio y texto en una misma peticion.
- Servidor compatible con OpenAI (`/v1/chat/completions`) que acepta `image_url`, `video` e `input_audio` y responde en texto.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible; la model card indica explicitamente que el modelo no razona antes de responder.

## Casos de uso

- Reconocimiento de voz en produccion: el modelo transcribe audio a 16 kHz indicando el idioma mediante un prompt de sistema ("Perform ASR in English."). En una RTX A5000 con CUDA alcanza 199 tok/s de decodificacion y 0,8 s hasta el primer token, lo que permite transcripcion casi en tiempo real de clips cortos.
- Asistentes de voz con respuesta hablada: combinando ASR, LLM y TTS en un solo modelo, una consulta hablada sobre una fotografia puede responderse en texto y en 21,5 s de voz en un Apple M4, evitando orquestar tres modelos separados.
- Descripcion y analisis de imagenes: con `--image` y un prompt de texto, describe fotografias de 640x480 en 1,7 s (incluida la carga) en M4 con `q4tp`, util para catalogacion, accesibilidad o moderacion de contenido.
- Analisis de video: la entrada `--video` admite ficheros Y4M o directorios de frames, adecuada para resumen de clips, extraccion de eventos o descripcion de escenas en pipelines de video.
- Sintesis de voz multilingue: con "Perform TTS in <idioma> using a female|male voice." genera voz a 24 kHz en 19 locales; en RTX A5000 con CUDA sintetiza unos 5 s de voz en 2,4-2,8 s, apto para audiolibros, avisos o interfaces de voz.
- Despliegue en hardware de consumo: ambos ficheros caben en cualquier GPU con 3,5 GB de memoria libre y funcionan en CPU, lo que permite prototipado local en portatiles con Apple Silicon o GPUs de gama media.
- Servicio HTTP unificado: `cortiq serve` expone una API compatible con OpenAI que acepta imagen, video y audio en un mismo mensaje, simplificando la integracion en aplicaciones existentes que ya usan ese formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones de rendimiento de inferencia con `cortiq`:

| Tarea | NVIDIA A40 (Vulkan) | Apple M4 (Metal), `q4tp` |
|---|---:|---:|
| Sintesis de voz, ~7 s de habla | 6,1 s (`q4tp`), 6,8 s (`q8_2f`) | 3,4 s |
| Descripcion de foto 640x480, carga incluida | no disponible | 1,7 s |
| Decodificacion de texto | no disponible | 79 tok/s |
| Pregunta hablada sobre foto, respuesta en texto y 21,5 s de voz | no disponible | 11,1 s |

| Tarea | RTX A5000 (CUDA) | RTX A5000 (Vulkan) |
|---|---:|---:|
| Sintesis de voz, ~5 s de habla | 2,4-2,8 s | 5,3-14,6 s |
| Transcripcion de clip corto en ingles: primer token, decodificacion | 0,8 s, 199 tok/s | 4,2 s, 61 tok/s |
| Prompt de 4096 tokens | 13.754 tok/s, primer token 0,30 s | 451 tok/s, 9,7 s |
| Decodificacion de texto (`cortiq bench`) | 249-253 tok/s | 233-265 tok/s |

## Requisitos de hardware

- VRAM estimada: ambos ficheros caben en cualquier tarjeta con 3,5 GB de memoria libre. El fichero `q8_2f` ocupa 2,78 GB y `q4tp` 1,95 GB; el repositorio completo son 4,7 GB.
- GPU recomendadas: NVIDIA A40 y RTX A5000 (24 GB) con resultados publicados; cualquier GPU NVIDIA, AMD o Intel con soporte Vulkan/DX12; NVIDIA tambien con CUDA (requiere `cargo install cortiq-cli --features cuda`, driver NVIDIA y librerias CUDA 12.x, con `CMF_GPU=cuda`).
- Apple Silicon: soporte Metal, con resultados publicados en Apple M4.
- GPU de consumo: si, cabe en tarjetas de gama media con al menos 3,5 GB libres; funciona tambien en CPU.
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI via `cortiq serve`), con binarios precompilados para Linux, macOS y Windows en la pagina de releases del proyecto CMF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79 tok/s de decodificacion de texto en M4; 249-253 tok/s en RTX A5000 con CUDA; 13.754 tok/s de prefill para 4096 tokens con CUDA. El codificador de audio, el decodificador de profundidad (16-27 ms por frame de voz) y el codec se ejecutan en float32 en CPU; el modelo de lenguaje y, desde cortiq 0.9.41, el codificador de vision se ejecutan en GPU.
- En Linux headless con Vulkan es necesario instalar `libvulkan1`, `libglvnd0`, `libegl1`, `libgl1` y `libglx0`, y configurar `XDG_RUNTIME_DIR`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La model card solo referencia el checkpoint original `LiquidAI/LFM3-Omni-2B` en bf16 ejecutado en float32 con Transformers, frente al cual las variantes CMF muestran salidas identicas (f16 y `q8_2f`) o de contenido equivalente (`q4tp`). No se indica comparativa con otros modelos omni-modales de tamano similar.

## Limitaciones y advertencias

- El modelo no razona antes de responder; no dispone de modo de razonamiento explicito.
- El servidor compatible con OpenAI no soporta salida de voz (`--speech-out`), la banda sonora de video ni reconocimiento en streaming.
- `q4tp` introduce variabilidad en la generacion: en descripcion libre de imagenes produce otras palabras y en TTS otros codigos greedy tras el primer frame, aunque el contenido se mantiene.
- La sintesis de voz requiere muestreo recomendado (temperatura 0,4, penalizacion de repeticion 1,2 sobre 64 frames); `--greedy` toma los codigos mas probables.
- El ASR y el TTS requieren indicar el idioma explicitamente en el prompt de sistema; el TTS cubre 19 locales frente a los 16 idiomas de texto.
- La licencia lfm1.0 es "other" con nombre propio; no se detallan en la informacion disponible las restricciones para uso comercial, por lo que debe revisarse el fichero LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- La longitud de contexto no se especifica; las pruebas publicadas usan prompts de hasta 4096 tokens.
- Requiere cortiq 0.8.50 o superior (y 0.9.41 o superior para ejecutar el codificador de vision en GPU).
- El decodificador de profundidad y el codec se ejecutan en CPU en float32, lo que puede limitar el throughput de voz en equipos con CPU lenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/LFM3-Omni-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
