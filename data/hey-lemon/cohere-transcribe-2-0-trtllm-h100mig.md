# hey-lemon/cohere-transcribe-2.0-trtllm-h100mig

## Resumen

Cohere Transcribe 2.0 (TensorRT-LLM H100 MIG 40 GB) es un paquete de motores precompilados de TensorRT y TensorRT-LLM para el modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0, publicado por el usuario hey-lemon. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo base de CohereLabs, empaquetada como dos motores (encoder y decoder) que se sirven mediante el ejecutor C++ de TensorRT-LLM con batching en vuelo. El objetivo es reducir la latencia y aumentar el throughput en inferencia de produccion sobre GPU H100 con particionado MIG.

El modelo subyacente es un encoder-decoder de tipo conformer para transcripcion de voz, con un decoder de 8 capas y 1024 dimensiones ocultas, vocabulario de 16384 tokens y soporte para 14 idiomas. Los pesos no estan cuantizados: el encoder computa en fp32 y el decoder en bf16. El paquete ocupa 8,4 GB e incluye los motores, el tokenizer original sin modificar y un script de lanzamiento (`transcribe.py`).

La relevancia de esta publicacion es practica: demuestra que servir el modelo con TensorRT-LLM reduce el tiempo de servidor entre 2 y 2,7 veces frente a vLLM sobre el mismo hardware, manteniendo la latencia plana desde 1 hasta 64 sesiones concurrentes. Es una referencia util para equipos que despliegan ASR en produccion y necesitan estimaciones reales de latencia sobre H100 MIG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder; encoder conformer con bridge de proyeccion (1280 a 1024) y decoder transformer de 8 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Maximo 35 s de audio por segmento (3501 frames); decoder limitado a 512 tokens totales y 16 tokens de prompt |
| Tipos de cuantizacion | Sin cuantizacion: encoder en fp32, decoder en bf16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (`.engine`) para encoder y decoder, mas `tokenizer.json` y scripts de lanzamiento |

## Arquitectura y entrenamiento

El encoder es un conformer exportado de PyTorch a ONNX y compilado como motor TensorRT de tipado estricto. Recibe `input_features` de forma [T, 128] en bf16 (frames log-mel de un segmento), `input_lengths` y `position_ids`, y produce `encoder_output` de forma [M, 1024] en bf16, donde M = ceil(T/8) tras tres convoluciones de stride 2. La salida ya incluye la proyeccion `encoder_bridge` del decoder (1280 a 1024). El encoder procesa un solo segmento por llamada, sin padding ni mascaras, y el batching se realiza en el decoder.

El decoder es una subclase de `DecoderModel` de TensorRT-LLM en bf16: 8 capas, hidden 1024, RoPE estilo GPT-NeoX con theta 10000, QK-norm (RMSNorm) en self-attention y cross-attention, MLP SiLU con compuerta de 3072, embeddings atados y vocabulario de 16384. Los 8 cabezas de query y 4 de KV originales (tamano 128) se almacenan como 16 de query y 8 de KV duplicando cabezas de query, repitiendo las de KV en self-attention y duplicando y dividiendo por la mitad las columnas de la proyeccion de salida; la matematica es identica y sirve para sortear que la cross-attention multi-cabeza de TensorRT-LLM no soporta QK-norm. El decoder admite batch maximo de 64, 16 tokens de prompt, 512 tokens totales, cache KV paginada y logits en fp32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La innovacion tecnica destacable de este paquete es el uso de batching en vuelo en el ejecutor C++ de TensorRT-LLM y la separacion encoder/decoder en motores independientes con cross-attention.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de voz a texto) sobre audio de 16 kHz mono.
- Deteccion automatica de idioma si se omite el codigo de idioma, o seleccion explicita entre 14 idiomas.
- Dos modos de salida: `clean` (por defecto) y `verbatim`.
- Salida en texto plano o en JSON (`--json`).
- Batching en vuelo en el decoder para procesar multiples peticiones concurrentes.
- Soporte de transcripcion por lotes de multiples ficheros en una sola llamada.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion por lotes de reuniones y entrevistas: el script `transcribe.py` encola todos los ficheros de audio a la vez y los decodifica con batching en vuelo, lo que resulta adecuado para procesar archivos de hasta 35 s por segmento tras dividir grabaciones largas con ffmpeg.
- Subtitulado y transcripcion en tiempo real: con latencia p50 de 317 ms y p95 de 317 ms a una sesion, y valores planos hasta 64 sesiones concurrentes, el modelo sirve para alimentar interfaces de subtitulado en directo sobre websocket.
- Atencion al cliente con transcripcion de llamadas: el soporte de 14 idiomas y la deteccion automatica permiten transcribir conversaciones multilingues sin configurar el idioma por sesion.
- Generacion de actas y resumenes a partir de audio: la salida JSON facilita el postprocesado y la integracion en pipelines que alimentan modelos de resumen.
- Moderacion y analisis de contenido audiovisual: el modo `verbatim` conserva las palabras exactas, util para auditoria y cumplimiento, mientras que `clean` produce texto mas legible.
- Investigacion en ASR: el paquete sirve como referencia reproducible de despliegue con TensorRT-LLM sobre H100 MIG, con numeros comparativos frente a vLLM.
- Servicio interno de transcripcion en produccion: mantener un `Transcriber` por GPU y encolar peticiones permite atender multiples clientes con un solo hilo llamando a `executor.await_responses()`.

## Benchmarks y rendimiento

Los datos publicados comparan TensorRT-LLM con vLLM sobre una H100 MIG 3g.40gb, con sesiones websocket que envian locuciones reales de 0,3 a 15 s a ritmo de tiempo real. La latencia se mide desde el final de la locucion hasta la llegada de la transcripcion al cliente e incluye unos 240 ms de red.

| Sesiones concurrentes | vLLM p50 / p95 | TensorRT-LLM p50 / p95 | Tiempo de servidor p50, vLLM a TensorRT-LLM |
|---|---|---|---|
| 1 | 389 / 407 ms | 317 / 317 ms | 143 a 70 ms |
| 10 | 393 / 453 ms | 316 / 357 ms | 153 a 74 ms |
| 32 | 432 / 559 ms | 312 / 362 ms | 187 a 73 ms |
| 64 | 468 / 1038 ms | 320 / 376 ms | 212 a 78 ms |

El tiempo de servidor es entre 2 y 2,7 veces menor y la latencia se mantiene plana de 1 a 64 sesiones concurrentes. No se han publicado resultados de benchmarks de calidad de transcripcion (WER, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA H100 MIG 3g.40gb, con el nombre exacto indicado en `build_info.json`. Los motores TensorRT solo funcionan en el tipo de GPU y la version de TensorRT con los que se compilaron.
- Runtime: contenedor `nvcr.io/nvidia/tensorrt-llm/release:1.3.0rc20` (TensorRT-LLM 1.3.0rc20, TensorRT 10.15).
- VRAM estimada: no disponible de forma explicita; el paquete ocupa 8,4 GB en disco y esta pensado para una particion MIG de 40 GB.
- No cabe en GPU de consumo: los motores estan compilados para H100 MIG y cualquier discrepancia de GPU o version obliga a recompilar.
- Despliegue: ejecutor C++ de TensorRT-LLM con `transcribe.py`; no se mencionan opciones con vLLM, llama.cpp, Ollama ni TGI para estos motores.
- Latencia: p50 de 317 ms y p95 de 317 ms con una sesion; p50 de 320 ms y p95 de 376 ms con 64 sesiones, incluyendo unos 240 ms de red.
- Throughput: no se publica una cifra de transcripciones por segundo; los datos disponibles son de latencia por sesion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 TensorRT-LLM (este paquete) | no disponible | 35 s de audio por segmento | p50 317 ms a 1 sesion; p50 320 ms a 64 sesiones | Apache 2.0 | Hugging Face, motores solo para H100 MIG |
| Cohere Transcribe 2.0 base (CohereLabs) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| vLLM con plugin bf16 del modelo base | no disponible | no disponible | p50 389 ms a 1 sesion; p50 468 ms a 64 sesiones | Apache 2.0 | Despliegue generico con vLLM |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los motores TensorRT solo son validos para la GPU H100 MIG 3g.40gb y la version de TensorRT-LLM 1.3.0rc20 con la que se compilaron; cualquier cambio exige recompilar.
- El audio debe ser de 16 kHz mono y de 35 s como maximo por fichero; las grabaciones mas largas deben convertirse y dividirse previamente.
- El encoder procesa un segmento por llamada, sin padding ni mascaras; el paralelismo depende del batching del decoder.
- El decoder esta limitado a 512 tokens totales y 16 tokens de prompt, lo que acota la longitud de transcripcion por peticion.
- No se han publicado datos de sesgos, tasas de alucinacion ni calidad de transcripcion por idioma.
- El rendimiento medido proviene de un servidor websocket propio del autor que no forma parte del repositorio; las cifras de latencia incluyen unos 240 ms de red y pueden no reproducirse en otros entornos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base CohereLabs/cohere-transcribe-2.0 y la revision concreta indicada en `build_info.json`.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que no hay validacion comunitaria amplia.

## Enlaces

- Repositorio del paquete: https://huggingface.co/hey-lemon/cohere-transcribe-2.0-trtllm-h100mig
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Contenedor de TensorRT-LLM: nvcr.io/nvidia/tensorrt-llm/release:1.3.0rc20
- Script de lanzamiento incluido en el repositorio: `transcribe.py`
