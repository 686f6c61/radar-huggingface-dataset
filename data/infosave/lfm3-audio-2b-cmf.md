# infosave/LFM3-Audio-2B-cmf

## Resumen

LFM3-Audio-2B es un modelo de voz de 2.000 millones de parametros desarrollado por Liquid AI, construido sobre la familia LFM3. Combina un codificador de audio causal a 16 kHz con el modelo de texto LFM3-1.7B, y es capaz de responder tanto en texto como en voz a 24 kHz mediante un decodificador de profundidad y el tokenizador LiquidCodec (12 codigos por cada 80 ms de audio). Cubre reconocimiento de voz (ASR), sintesis de voz (TTS), conversacion por voz y comprension de audio.

La ficha que nos ocupa, `infosave/LFM3-Audio-2B-cmf`, es la version cuantizada del checkpoint oficial empaquetada en archivos CMF unicos por el proyecto cortiq. Se ofrecen dos variantes: `q8_2f` (2,45 GB, recomendada por defecto) y `q4tp` (1,62 GB, la de menor huella de memoria), con el codificador de audio, el decodificador de profundidad y el codec en 16 bits en ambos casos. Su relevancia actual radica en que permite ejecutar un modelo de voz completo sin Python ni framework de ML, mediante un motor de inferencia en Rust que soporta Vulkan, DX12, CUDA, Metal y CPU.

El modelo esta disponible bajo licencia LFM1.0 (etiquetada como "other" en Hugging Face) y soporta 19 idiomas, entre ellos el espanol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio causal (16 kHz) + modelo de texto LFM3-1.7B + decodificador de profundidad + codec LiquidCodec |
| Parametros totales | 2B (modelo base); el checkpoint cuantizado pesa 2,45 GB (q8_2f) o 1,62 GB (q4tp) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (`q8_2f`) y 4 bits (`q4tp`) para el modelo de lenguaje; codificador de audio, decodificador de profundidad y codec en 16 bits |
| Idiomas soportados | en, ar, da, de, el, fi, fr, he, it, ja, ko, nl, pl, pt, es, sv, tr, zh (19 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | CMF (archivo unico con el codec incluido); libreria `cortiq` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tres etapas: un codificador de audio causal que procesa audio a 16 kHz y alimenta al modelo de texto LFM3-1.7B; este genera respuestas en texto o en habla a 24 kHz a traves de un decodificador de profundidad y el tokenizador LiquidCodec, que produce 12 codigos por cada 80 ms de audio. Cada frame de habla corresponde a un paso del modelo de lenguaje (en GPU) mas tres pasadas del decodificador de profundidad (en CPU, 16-23 ms por frame), y el codec decodifica los frames al final (0,1 s en Apple M4 y 0,6 s en la CPU del host de una A40 para 7 s de habla).

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion CMF de infosave mantiene el codificador de audio, el decodificador de profundidad y el codec en 16 bits, cuantizando solo el modelo de lenguaje. Segun la model card, las caracteristicas log-mel, las filas del codificador (coseno 1.000000 en todas las filas) y las filas entregadas al modelo de lenguaje (diferencia maxima 4e-6) coinciden con el checkpoint bf16 ejecutado en float32 por Transformers; en salida de voz, una conversion a f16 reproduce exactamente los frames de Transformers (42 de 42 frames, todos los codigos), mientras que los archivos cuantizados toman otros codigos greedy tras los primeros frames (empate cercano sobre 2.017 codigos) y su habla se transcribe de vuelta a la frase de entrada palabra por palabra.

## Capacidades

- Reconocimiento de voz (ASR) en 19 idiomas, con tarea configurable via prompt de sistema (por ejemplo, "Perform ASR in English.").
- Sintesis de voz (TTS) a 24 kHz en 19 idiomas, con voz femenina o masculina seleccionable.
- Conversacion por voz con respuestas intercaladas de texto y audio (`--speech-mode mixed`).
- Comprension de audio: responder preguntas sobre una grabacion (por ejemplo, "What can be heard in this clip?").
- Generacion de texto y decodificacion de texto a alta velocidad (hasta 279-289 tok/s en CUDA con `q4tp`).
- Modo de razonamiento desactivable con `--no-think` (etiquetas think).
- Servidor compatible con la API de OpenAI (`cortiq serve`).
- Muestreo de voz configurable: temperatura 1.0, top-k 128, penalizacion de repeticion 1.1 sobre 4096 frames, o modo `--greedy`.
- Entrada de audio mediante WAV, data URL o URL HTTP(S), con remuestreo a 16 kHz mono.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo realiza ASR multilingue sobre clips de audio y devuelve texto; en una RTX A5000 con CUDA transcribe un clip corto en ingles con primer token en 1,0 s y 198 tok/s, lo que permite procesar grabaciones casi en tiempo real.
- Asistentes de voz en tiempo real: con `--speech-mode mixed` genera respuestas intercaladas de texto y habla, adecuado para agentes conversacionales que necesitan contestar hablando y mostrando texto a la vez.
- Sintesis de voz para accesibilidad y audiolibros: TTS a 24 kHz en 19 idiomas con seleccion de voz femenina o masculina; 7 s de habla se generan en 5,6 s en una A40 (Vulkan) y en 3,2 s en un Apple M4 (Metal).
- Analisis de contenido audiovisual: responder preguntas sobre grabaciones (por ejemplo, identificar sonidos en un clip), util para moderacion, etiquetado o busqueda semantica de audio.
- Localizacion de producto en espanol y otros 18 idiomas: ASR y TTS nativos en espanol permiten construir interfaces de voz localizadas sin modelos adicionales.
- Despliegue en equipos sin Python ni framework de ML: el motor `cortiq` en Rust con archivos CMF unicos permite ejecutar el modelo en CPU, GPU NVIDIA (CUDA o Vulkan/DX12), AMD e Intel (Vulkan/DX12) y Apple silicon (Metal), util en entornos embebidos o de escritorio.
- Servicio de voz compatible con OpenAI: `cortiq serve` expone un endpoint `/v1/chat/completions` para integrar el modelo en aplicaciones existentes que ya hablan el protocolo de OpenAI.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son de rendimiento de inferencia con `cortiq`:

| Tarea | NVIDIA A40 (Vulkan, q4tp) | Apple M4 (Metal, q4tp) |
|---|---:|---:|
| Sintesis de voz, 7,0 s de habla | 5,6 s | 3,2 s |
| Decodificacion de texto (`cortiq bench --core`) | 204 tok/s (`q8_2f`: 172) | 79 tok/s |
| Transcripcion de un clip de 4,4 s, carga incluida | — | 1,5 s |

| Tarea | RTX A5000 (CUDA, q4tp) | RTX A5000 (Vulkan, q4tp) |
|---|---:|---:|
| Decodificacion de texto (`cortiq bench`) | 279-289 tok/s | 159-223 tok/s |
| Prompt de 4096 tokens | 13.133 tok/s, primer token 0,31 s | 324 tok/s, 15,1 s |
| Transcripcion de un clip corto en ingles: primer token, decodificacion | 1,0 s, 198 tok/s | 4,2 s, 169 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,45 GB para `q8_2f` y 1,62 GB para `q4tp`, mas el overhead del runtime y del codec.
- GPU recomendadas: NVIDIA A40 y RTX A5000 (24 GB) con resultados medidos; NVIDIA mediante CUDA (build feature `--features cuda`, driver NVIDIA y librerias CUDA 12.x) o Vulkan/DX12; AMD e Intel mediante Vulkan/DX12; Apple silicon mediante Metal; CPU como alternativa.
- Cabe en GPU de consumo: si, con `q4tp` (1,62 GB) o `q8_2f` (2,45 GB) el modelo entra en GPUs de consumo con al menos 4 GB de VRAM, aunque no se publican mediciones especificas en tarjetas de consumo.
- Opciones de despliegue: `cortiq` (CLI y servidor compatible con OpenAI), instalable con `cargo install cortiq-cli`; binarios precompilados para Linux, macOS y Windows en la pagina de releases del proyecto. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 279-289 tok/s de decodificacion de texto en CUDA (RTX A5000), 204 tok/s en Vulkan (A40) y 79 tok/s en Metal (M4); cada frame de habla requiere un paso del modelo de lenguaje en GPU mas tres pasadas del decodificador de profundidad en CPU (16-23 ms por frame); el codec decodifica al final (0,1 s en M4, 0,6 s en la CPU del host de la A40 para 7 s de habla).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, se compara con el checkpoint oficial del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infosave/LFM3-Audio-2B-cmf (esta ficha) | 2B (cuantizado a 8 o 4 bits) | no disponible | CMF (cortiq) | lfm1.0 | Hugging Face, 410 descargas |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | no disponible (bf16 en Transformers) | lfm1.0 | Hugging Face (modelo base) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se documenta; en tareas de ASR y comprension de audio conviene validar las transcripciones en dominios ruidosos o especializados.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte de 19 idiomas cubre ASR y TTS, pero no se detalla el rendimiento por idioma.
- Restricciones de licencia: licencia LFM1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial, ya que no se detallan sus terminos en la informacion disponible.
- Caveats para produccion: el modelo requiere el motor `cortiq` (version 0.8.50 o posterior; 0.8.97 para los datos de CUDA) y no es compatible con los runners habituales como vLLM, llama.cpp u Ollama; en salida de voz, los archivos cuantizados difieren del checkpoint bf16 en los codigos greedy tras los primeros frames (empate cercano sobre 2.017 codigos), aunque el habla resultante se transcribe de vuelta a la frase de entrada palabra por palabra; el decodificador de profundidad se ejecuta en CPU (16-23 ms por frame), lo que limita la latencia de sintesis; el numero de descargas (410) y likes (2) es bajo, por lo que el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/infosave/LFM3-Audio-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Perfil del autor: https://huggingface.co/infosave
