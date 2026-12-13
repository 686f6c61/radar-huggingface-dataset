# infosave/LFM3-Omni-2B-cmf

## Resumen

LFM3-Omni-2B-cmf es una distribucion cuantizada del modelo LiquidAI/LFM3-Omni-2B, un modelo omni-modal de 2,2 mil millones de parametros desarrollado por Liquid AI sobre la arquitectura LFM3. El modelo original es capaz de leer texto, imagenes, video y voz a 16 kHz, y de responder en texto, en voz sintetizada a 24 kHz, o en ambos modos intercalados. Esta version concreta, publicada por el usuario infosave, empaqueta el modelo en archivos CMF (Cortiq Model Format) que incluyen el codec de voz integrado, y se ejecuta con cortiq, un motor de inferencia escrito en Rust sin dependencias de Python ni de frameworks de machine learning.

La relevancia de esta distribucion radica en su portabilidad: funciona sobre GPUs NVIDIA, AMD e Intel mediante Vulkan/DX12, sobre NVIDIA tambien mediante CUDA, sobre Apple Silicon mediante Metal, y sobre CPU. Al sustituir en un solo modelo a un reconocedor de voz, un modelo vision-lenguaje, un LLM y un sistema de sintesis de voz, simplifica despliegues que de otro modo requeririan cuatro pipelines separados.

El repositorio ofrece dos cuantizaciones: q8_2f (8 bits para el modelo de lenguaje, 16 bits para el resto, 2,78 GB) y q4tp (4 bits para el modelo de lenguaje, 16 bits para el resto, 1,95 GB). El modelo base no razona antes de responder, segun indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (modelo omni-modal de Liquid AI; arquitectura exacta no detallada en la informacion disponible) |
| Parametros totales | 2,2 mil millones (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_2f (8 bits LM, 16 bits resto) y q4tp (4 bits LM, 16 bits resto); el codificador de vision, codificador de audio, proyectores, decodificador de profundidad y codec se almacenan a 16 bits y se ejecutan en float32 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (17 idiomas); TTS en 19 locales |
| Licencia | lfm1.0 (licencia propia de Liquid AI, etiquetada como "other") |
| Formato de pesos | CMF (Cortiq Model Format), con codec de voz integrado; ejecutable con el motor cortiq |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LFM3-Omni-2B mas alla de su naturaleza omni-modal. El modelo integra un modelo de lenguaje, un codificador de vision, un codificador de audio, proyectores, un decodificador de profundidad y un codec de voz. En la distribucion CMF, el modelo de lenguaje y (desde cortiq 0.9.41) el codificador de vision se ejecutan en GPU, mientras que el codificador de audio, el decodificador de profundidad (16-27 ms por frame de voz) y el codec se ejecutan en float32 sobre CPU.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que el modelo no razona antes de responder, lo que sugiere una generacion directa sin cadena de pensamiento. La innovacion tecnica destacable de esta distribucion es el formato CMF con codec integrado y el motor cortiq, que permite inferencia sin Python ni frameworks de ML sobre multiples backends de GPU y CPU.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno.
- Reconocimiento automatico de voz (ASR) en varios idiomas mediante instrucciones de sistema como "Perform ASR in English".
- Sintesis de voz (TTS) en 19 locales, con seleccion de voz masculina o femenina mediante instrucciones de sistema.
- Comprension de imagenes: descripcion de fotografias y respuesta a preguntas sobre ellas.
- Comprension de video: procesamiento de frames de video (archivos Y4M o directorios de frames).
- Respuesta intercalada de texto y audio ("Respond with interleaved text and audio" con modo mixed).
- Entrada combinada de imagen y audio en una misma consulta (por ejemplo, una pregunta hablada sobre una foto).
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) que acepta partes `image_url`, `video` e `input_audio` en un mismo mensaje y responde en texto.
- Soporte multilingue en 17 idiomas.
- No dispone de modo de razonamiento previo a la respuesta.

## Casos de uso

- Atencion al cliente por voz: el modelo puede recibir audio del cliente y responder con voz sintetizada en el mismo turno, eliminando la necesidad de encadenar un ASR, un LLM y un TTS separados. El modo intercalado texto-audio permite respuestas habladas con transcripcion simultanea.
- Transcripcion de reuniones y notas de voz: mediante la instruccion de ASR, el modelo transcribe clips de audio en cualquiera de los 17 idiomas soportados, con un rendimiento medido de 199 tok/s en decodificacion sobre una RTX A5000 con CUDA.
- Accesibilidad: descripcion de imagenes en voz alta para personas con discapacidad visual, combinando la comprension visual con la sintesis de voz en una sola llamada al modelo.
- Asistentes sobre documentos visuales: respuesta a preguntas habladas sobre fotografias o frames de video, util en aplicaciones de campo donde el usuario no puede teclear.
- Generacion de audiolibros y locuciones: sintesis de voz en 19 locales con seleccion de voz masculina o femenina, adecuada para produccion de contenido narrado a partir de texto.
- Despliegue en hardware heterogeneo: gracias a los backends Vulkan, DX12, CUDA, Metal y CPU, el modelo puede ejecutarse en estaciones de trabajo con GPUs AMD o Intel, en Macs con Apple Silicon o en servidores sin GPU, con un footprint minimo de 1,95 GB en la cuantizacion q4tp.
- Prototipado rapido de pipelines omni-modales: el servidor compatible con OpenAI permite integrar el modelo en aplicaciones existentes que ya usan la API de chat completions, enviando imagen, video y audio en un mismo mensaje.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). Si incluye mediciones de rendimiento del motor cortiq:

| Tarea | NVIDIA A40 (Vulkan) | Apple M4 (Metal), q4tp | RTX A5000 (CUDA), q4tp | RTX A5000 (Vulkan), q4tp |
|---|---:|---:|---:|---:|
| Sintesis de voz, ~7 s de habla | 6,1 s (q4tp), 6,8 s (q8_2f) | 3,4 s | — | — |
| Sintesis de voz, ~5 s de habla | — | — | 2,4-2,8 s | 5,3-14,6 s |
| Descripcion de foto 640x480 (con carga) | — | 1,7 s | — | — |
| Decodificacion de texto | — | 79 tok/s | 249-253 tok/s | 233-265 tok/s |
| Transcripcion de clip corto (primer token, decodificacion) | — | — | 0,8 s, 199 tok/s | 4,2 s, 61 tok/s |
| Prompt de 4096 tokens | — | — | 13.754 tok/s, primer token 0,30 s | 451 tok/s, 9,7 s |
| Pregunta hablada sobre foto, respuesta en texto y 21,5 s de voz | — | 11,1 s | — | — |

La model card tambien reporta comparaciones de fidelidad frente al checkpoint bf16 ejecutado en float32 con Transformers (greedy): la conversion f16 y q8_2f producen resultados identicos en descripcion de imagenes y transcripciones; q4tp mantiene el mismo contenido con otras palabras. En TTS, q8_2f y q4tp difieren del original en los codigos greedy tras el primer frame, pero el habla transcrita de vuelta reproduce la frase de entrada.

## Requisitos de hardware

- VRAM estimada: ambos archivos caben en cualquier tarjeta con 3,5 GB de memoria libre. q8_2f ocupa 2,78 GB y q4tp 1,95 GB en disco.
- GPU recomendadas: NVIDIA A40, RTX A5000 (24 GB), Apple M4; cualquier GPU NVIDIA, AMD o Intel compatible con Vulkan o DX12; NVIDIA tambien con CUDA 12.x.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 3,5 GB de VRAM libre, incluidas tarjetas de gama media con Vulkan.
- Opciones de despliegue: motor cortiq (CLI y servidor compatible con OpenAI), instalable via `cargo install cortiq-cli` (con `--features cuda` para CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Backends: Vulkan y DX12 (NVIDIA, AMD, Intel), CUDA (NVIDIA), Metal (Apple Silicon) y CPU (`CMF_GPU=0`).
- Latencia y throughput: ver tabla de benchmarks. En RTX A5000 con CUDA se alcanzan 249-253 tok/s en decodificacion de texto y 13.754 tok/s en prefill de 4096 tokens; en Apple M4 con Metal, 79 tok/s de decodificacion.
- En Linux sin entorno grafico es necesario instalar `libvulkan1 libglvnd0 libegl1 libgl1 libglx0` y definir `XDG_RUNTIME_DIR=/tmp`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparacion se limita a lo que la model card indica sobre el modelo base:

| Modelo | Parametros | Modalidades | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-cmf (q8_2f / q4tp) | 2,2 B | texto, imagen, video, audio (entrada); texto y voz (salida) | no disponible | lfm1.0 | CMF (cortiq) |
| LiquidAI/LFM3-Omni-2B (base) | 2,2 B | texto, imagen, video, audio (entrada); texto y voz (salida) | no disponible | lfm1.0 | safetensors (Transformers) |
| Otros modelos omni-modales de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no razona antes de responder, segun la model card; esto limita tareas que requieran cadena de pensamiento explicita.
- No se han publicado resultados de benchmarks academicos, por lo que no es posible evaluar su calidad frente a alternativas con datos estandarizados.
- El servidor compatible con OpenAI no soporta salida de voz (`--speech-out`), la banda sonora de videos ni reconocimiento en streaming.
- El reconocimiento en vivo (streaming) no esta disponible.
- El decodificador de profundidad y el codec se ejecutan en CPU en float32, lo que puede limitar el throughput de TTS en maquinas con CPU lentas.
- La licencia lfm1.0 es una licencia propia de Liquid AI etiquetada como "other"; es necesario revisar sus terminos antes de un uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- La cuantizacion q4tp produce variaciones en la salida respecto al modelo original (otras palabras en descripciones, codigos TTS distintos tras el primer frame), aunque el contenido se mantiene.
- El repositorio tiene un numero muy bajo de descargas (86) y likes (1), lo que sugiere poca validacion por parte de la comunidad.
- Es necesario usar cortiq 0.8.50 o posterior; para CUDA se requiere el driver de NVIDIA y las librerias CUDA 12.x.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/LFM3-Omni-2B-cmf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio del motor cortiq y formato CMF: https://github.com/infosave2007/cmf
- Binarios precompilados de cortiq: https://github.com/infosave2007/cmf/releases
