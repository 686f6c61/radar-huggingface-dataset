# moonbox-dev/Qwen3-ASR-1.7B-TensorRT

## Resumen

Qwen3-ASR-1.7B-TensorRT es un paquete de motores TensorRT precompilados del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, desarrollado por Qwen (Alibaba). Lo publica el usuario moonbox-dev bajo licencia Apache 2.0. No es un modelo nuevo: es una distribucion optimizada del ASR de Qwen para GPUs NVIDIA RTX, empaquetada como motores TensorRT junto con scripts en Python que reproducen el pipeline de inferencia sin necesidad de PyTorch.

El modelo base reconoce voz en 30 idiomas y 22 dialectos chinos, con salida puntuada, sobre entrada de audio mono a 16 kHz. Esta version TensorRT incluye un encoder de audio, un modulo de embedding, un tokenizer y siete motores de decoder, ademas de utilidades numpy para caracteristicas mel y el prompt de chat. La decodificacion es greedy con cache key/value en GPU.

Su relevancia practica esta en el rendimiento y la portabilidad: los motores se construyen con compatibilidad de hardware (Ampere y posteriores, es decir, RTX 30, 40 y 50) y de version (cualquier TensorRT 10.x desde 10.13), por lo que no requieren recompilacion en cada maquina. En la prueba publicada con fp16 se obtiene un WER del 1,43 % y un CER del 1,52 %, identicos al build ONNX fp16, con un RTF de 0,058 frente a 0,078 del ONNX. El repositorio ocupa 5,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio con proyector + decoder autorregresivo con cache key/value (base Qwen3-ASR) |
| Parametros totales | 1,7 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atencion del encoder de audio: 8 segundos por chunk) |
| Tipos de cuantizacion | fp16 (unica precision publicada en este repositorio) |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Motores TensorRT (.engine) + tokenizer.json + ficheros auxiliares (.npy, .json, .py) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-ASR-1.7B: un encoder de audio que procesa ventanas de atencion de 8 segundos y proyecta las representaciones hacia el espacio del decoder, seguido de un decoder autorregresivo tipo transformer con cache key/value. En esta distribucion el grafo se ha dividido en varios motores TensorRT: `audio_encoder.engine` (722,1 MB) para el encoder y su proyector, `embed.engine` (666,7 MB) para embeddings, y siete motores de decoder (`decoder_0` a `decoder_6`, entre 372,1 y 666,7 MB cada uno). El calculo de caracteristicas mel usa `mel_filters.npy` y el prompt de chat se construye en numpy.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo RLHF o DPO; esos datos pertenecen a la model card del modelo base y no se incluyen en la informacion proporcionada. La innovacion tecnica de esta distribucion es la compilacion con compatibilidad de hardware y version: los motores funcionan en cualquier GPU Ampere o posterior con TensorRT 10.x desde 10.13 mediante el runtime lean, a cambio de una ligera perdida de velocidad frente a un motor compilado para una GPU concreta. La inferencia se ejecuta con TensorRT y Polygraphy sin PyTorch, y la decodificacion greedy corre sobre los motores con la cache en GPU.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida puntuada sobre audio mono a 16 kHz.
- Deteccion automatica del idioma: si se pasa `None` como idioma, el modelo lo identifica por si mismo.
- Cobertura de 30 idiomas y 22 dialectos chinos.
- Procesamiento por ventanas de atencion de 8 segundos para audio de entrada.
- Pipeline completo en numpy y TensorRT: caracteristicas mel, prompt de chat, decodificacion greedy y cache key/value en GPU.
- Ejecucion sin PyTorch: solo requiere numpy, tokenizers, soundfile, TensorRT 10.13 y Polygraphy.
- Interfaz programatica simple mediante `Qwen3ASRTrt` y funcion `load_audio`, o linea de comandos `python fp16/pipeline_trt.py speech.wav English`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo genera salida puntuada y detecta el idioma automaticamente, lo que permite procesar grabaciones multilingues sin configuracion manual previa.
- Subtitulado de video a gran escala: el RTF de 0,058 en fp16 (unas 17 veces mas rapido que tiempo real) permite transcribir horas de material en pocos minutos en una RTX 30 o superior.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas a 16 kHz mono para alimentar sistemas de analisis de sentimiento o busqueda sobre el texto resultante.
- Dictado y accesibilidad: integracion en aplicaciones de escritorio con GPU consumer para convertir voz en texto en tiempo real, gracias a la compatibilidad con RTX 30, 40 y 50 sin recompilar motores.
- Procesamiento de audio en dialectos chinos: cobertura especifica de 22 dialectos, util para mercados y productos dirigidos a China.
- Pipelines de datos para entrenamiento de modelos de voz: generacion masiva de transcripciones de alta calidad (WER 1,43 %) para etiquetar corpus de audio.
- Despliegue en entornos sin PyTorch: el runner basado en numpy, TensorRT y Polygraphy simplifica el empaquetado en contenedores ligeros y reduce dependencias.

## Benchmarks y rendimiento

Datos publicados en la model card para el build fp16:

| Metrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER | 1,43 % | 1,43 % |
| CER | 1,52 % | 1,52 % |
| RTF | 0,058 | 0,078 |
| Transcripciones identicas | 600 de 600 | referencia |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR (como Whisper) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el conjunto de motores fp16 suma aproximadamente 4,7 GB en disco (722,1 MB del encoder + 666,7 MB de embed + 666,7 MB del tokenizer no aplica + siete decoders entre 372,1 y 666,7 MB), por lo que se necesita una GPU con al menos 6-8 GB de VRAM para cargar todos los motores, aunque la cifra exacta no esta publicada.
- GPU compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series, asi como A100, H100 y GPUs de centro de datos de esas generaciones.
- Cabe en GPU consumer: si, en RTX 30-series y superiores segun la model card.
- Software necesario: TensorRT 10.x desde 10.13 (`tensorrt-cu12` o `tensorrt-lean-cu12`), Polygraphy, numpy, tokenizers y soundfile. No requiere PyTorch.
- Opciones de despliegue: los propios scripts incluidos (`pipeline_trt.py`, `trt_runner.py`, `device_chain.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: RTF de 0,058 en fp16, equivalente a unas 17 veces tiempo real; no se publican cifras de latencia absoluta ni de throughput en peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-TensorRT | 1,7 B | 8 s por ventana de atencion | WER 1,43 % / CER 1,52 % / RTF 0,058 | Apache 2.0 | Hugging Face (moonbox-dev) |
| Qwen3-ASR-1.7B (base) | 1,7 B | no disponible | no disponible en esta informacion | Apache 2.0 | Hugging Face (Qwen) |
| Whisper large-v3 | no disponible en esta informacion | no disponible | no disponible en esta informacion | no disponible en esta informacion | no disponible en esta informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una distribucion optimizada, no un modelo nuevo: cualquier limitacion del modelo base Qwen3-ASR-1.7B se hereda aqui.
- Solo se publica la precision fp16; no hay variantes int8 ni fp32 en este repositorio.
- Los motores estan compilados para Ampere y posteriores: no funcionan en GPUs Turing (RTX 20-series) ni anteriores.
- Requiere TensorRT 10.x desde 10.13; versiones anteriores no son compatibles.
- La compatibilidad de hardware y version implica una ligera perdida de velocidad frente a un motor compilado para una GPU concreta, segun la propia model card.
- Entrada restringida a audio mono a 16 kHz; otra frecuencia de muestreo requiere remuestreo previo.
- Procesamiento por ventanas de atencion de 8 segundos, lo que puede afectar a la coherencia en audios muy largos si no se gestiona el encadenamiento.
- Riesgo de alucinacion y errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes: no se documentan tasas de error en condiciones adversas.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ASR-1.7B antes de desplegarlo en produccion.
- No se documenta soporte de diarizacion de hablantes, marcas de tiempo por palabra ni otras funciones avanzadas de ASR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/Qwen3-ASR-1.7B-TensorRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Paper referenciado en los tags (arxiv:2601.21337): no disponible como enlace verificado en la informacion proporcionada
- Documentacion de TensorRT: no disponible en la informacion proporcionada
- Repositorio de Polygraphy: no disponible en la informacion proporcionada
