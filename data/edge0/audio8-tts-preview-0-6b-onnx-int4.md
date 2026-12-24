# Edge0/Audio8-TTS-Preview-0.6B-ONNX-INT4

## Resumen

Audio8-TTS-Preview-0.6B-ONNX-INT4 es la distribucion ONNX en cuantizacion INT4 del modelo de sintesis de voz (text-to-speech) Audio8 TTS Preview 0.6B, publicado por el usuario Edge0 y desarrollado por Audio8/Edge0. Se trata de un modelo TTS multilingue de 601 millones de parametros con clonacion de voz zero-shot, orientado a inferencia en CPU sin dependencias de CUDA. La arquitectura es DualAR (inspirada en Fish Audio S2 Pro), con dos transformers autorregresivos: un Slow AR que predice un token semantico por trama de audio y un Fast AR que predice los codebooks acusticos del codec condicionado en el estado oculto del Slow AR.

El modelo cubre 11 idiomas (cantonés, chino, neerlandes, ingles, frances, aleman, italiano, japones, coreano, polaco y castellano) y comprime los pesos de los dos transformers a INT4 solo en pesos, manteniendo activaciones y KV cache en FP16, con un codec neuronal FP16 a 44,1 kHz. Su relevancia practica actual es que permite desplegar un TTS clonador de voces en portatiles y servidores sin GPU: la huella en memoria en un Apple M2 de 16 GB con cinco hilos de ONNX Runtime es de aproximadamente 1004 MiB tras la carga, con un pico de sintesis de 1,1-1,2 GiB, y un pico de registro de voz de aproximadamente 1,55 GiB.

El repositorio ocupa unos 968 MiB incluyendo el codificador opcional de registro de voces; los ficheros estrictamente de inferencia online son unos 572 MiB. El estado es de "preview": la cobertura de idiomas es deliberadamente limitada y se anuncia ampliacion futura. El codigo de inferencia y de servicio (CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI) no va incluido y reside en el repositorio GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DualAR (dos transformers autorregresivos, Slow AR y Fast AR) con codec neuronal, exportada a ONNX Runtime |
| Parametros totales | 601.159.424 (modelo principal, excluyendo el codec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto y audio |
| Tipos de cuantizacion | Peso-solo INT4 en los pesos Slow AR y Fast AR; activaciones, estados ocultos y KV cache en FP16; codec decoder y encoder en FP16; salida de onda en FP32 |
| Idiomas soportados | 11: cantonés (yue), chino (zh), neerlandes (nl), ingles (en), frances (fr), aleman (de), italiano (it), japones (ja), coreano (ko), polaco (pl), castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ficheros `.onnx` con `.data` externos), ejecutados con ONNX Runtime |

Detalles adicionales de configuracion:

| Componente | Configuracion |
|---|---|
| Slow AR | 24 capas, ancho 896, 14 cabezas de atencion, 2 cabezas KV |
| Fast AR | 4 capas, ancho 896, 14 cabezas de atencion, 2 cabezas KV |
| Tokens acusticos | 10 codebooks, 4.096 entradas por codebook |
| Codec | 44,1 kHz, 2.048 muestras por trama de modelo (aproximadamente 21,5 tramas/s) |
| Salida | Mono, 44,1 kHz, FP32 |
| Execution provider | ONNX Runtime `CPUExecutionProvider` |
| Requisitos de runtime | Python 3.11 o superior; probado en macOS arm64 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura DualAR. El transformer Slow AR, de 24 capas y 896 de ancho con atencion de 14 cabezas y 2 cabezas KV (GQA), predice un token semantico por trama de audio. El transformer Fast AR, de 4 capas con la misma anchura y configuracion de atencion, predice los codebooks del codec de esa trama, condicionado en el estado oculto del Slow AR y en los codebooks ya generados. El codec neuronal trabaja a 44,1 kHz con 2.048 muestras por trama, lo que corresponde a unas 21,5 tramas por segundo y 10 codebooks de 4.096 entradas cada uno. El contexto maximo es de 2.048 posiciones empaquetadas de texto y audio.

La distribucion ONNX aplica cuantizacion solo en pesos INT4 a los dos transformers, mientras que activaciones, estados ocultos y KV cache se mantienen en FP16, y el codificador y decodificador del codec en FP16. El codificador del codec en FP16 se incluye en el subdirectorio `registration/` para construir perfiles de voz reutilizables localmente, y solo se carga durante el registro, liberando antes las sesiones de inferencia online. El modelo esta inspirado en Fish Audio S2 Pro segun la model card. No se proporcionan en la informacion disponible datos sobre volumen de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Sintesis de voz multilingue en 11 idiomas: cantonés, chino, neerlandes, ingles, frances, aleman, italiano, japones, coreano, polaco y castellano.
- Clonacion de voz zero-shot a partir de una grabacion de referencia de entre 0,5 y 30 segundos con su transcripcion exacta.
- Registro local de perfiles de voz reutilizables mediante el codificador FP16 incluido en `registration/`.
- Streaming de audio PCM y servicio HTTP local con CLI, interfaz web en `http://127.0.0.1:8024` y endpoint compatible con la API de OpenAI.
- Ejecucion nativa en CPU con el `CPUExecutionProvider` de ONNX Runtime, sin requisito de CUDA.
- Runtime autocontenido: no requiere PyTorch, Transformers ni acceso a Hugging Face Hub despues de la descarga.
- Inferencia con huella de memoria baja: aproximadamente 1004 MiB tras la carga en un Apple M2 de 16 GB con cinco hilos.

## Casos de uso

- Atencion al cliente automatizada: el modelo genera respuestas habladas en castellano o ingles con una voz de marca registrada previamente a partir de una grabacion de 0,5-30 segundos, y puede exponerse mediante el endpoint compatible con OpenAI para integrarlo en el mismo stack que ya consume APIs de chat.
- Lectura de contenidos y accesibilidad: conversion de articulos, documentacion o correos a audio en cualquiera de los 11 idiomas soportados, ejecutandose en CPU en un portatil o en un servidor modesto con unos 1,1-1,2 GiB de pico durante la sintesis.
- Generacion de audiolibros y narracion: los perfiles de voz registrados localmente permiten mantener voces consistentes entre capitulos y sesiones, con salida a 44,1 kHz mono en FP32 lista para posprocesado.
- Doblaje y localizacion de contenido: sintesis en los idiomas en y fuera del repo (por ejemplo, castellano, frances, aleman e italiano) para doblaje de videos cortos o notas de producto, clonando la voz del creador original.
- Prototipado de asistentes de voz: el servicio local con streaming PCM y la interfaz web permiten probar conversaciones de voz en local antes de contratar infraestructura GPU o un servicio TTS en la nube.
- Sistemas embebidos o desplegables sin GPU: el peso online de unos 572 MiB y el pico de 1,1-1,2 GiB lo hacen viable en dispositivos con 2 GB de memoria disponible y CPU moderna, sin dependencias de CUDA ni de PyTorch.
- Generacion de avisos y mensajes dinamicos: integracion en pipelines batch que sintetizan avisos de pedidos, alertas o notificaciones en varios idiomas usando Python 3.11 y ONNX Runtime como unico runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye medidas de consumo de recursos, no de calidad:

| Medida | Valor |
|---|---|
| Memoria tras carga del servicio | ~1004 MiB (Apple M2, 16 GB, 5 hilos de ONNX Runtime) |
| Pico de memoria en sintesis | ~1,1-1,2 GiB |
| Pico de memoria en registro de voz | ~1,55 GiB |
| Tamano de los ficheros online | ~572 MiB |
| Tamano total del repositorio | ~968 MiB (1,0 GB segun Hugging Face) |

## Requisitos de hardware

- VRAM estimada: no aplica en la configuracion prevista, ya que el modelo se ejecuta en CPU con ONNX Runtime. En el caso de usar un execution provider de GPU de ONNX Runtime (no documentado en la model card), no se publica consumo de VRAM.
- GPU recomendadas: no se especifica ninguna; el diseno esta orientado a CPU (`CPUExecutionProvider`).
- Ejecucion en consumer: validado en un Apple M2 de 16 GB con macOS arm64 y cinco hilos de ONNX Runtime; no se documentan pruebas en otras plataformas. La memoria indicada (pico de 1,1-1,2 GiB en sintesis y 1,55 GiB en registro) sugiere viabilidad en CPUs con 2 GB o mas disponibles.
- Opciones de despliegue: ONNX Runtime como runtime de inferencia; servicio local incluido en el repositorio `Audio8_Audio8_AudioTTS` (concretamente `onnx_runtime/`) con CLI, interfaz web, API HTTP, streaming PCM y endpoint compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de sintesis ni factor de tiempo real; solo el consumo de memoria y que se usaron cinco hilos en el equipo de prueba.

## Comparativa con modelos similares

La model card cita como inspiracion arquitectonica Fish Audio S2 Pro, pero no proporciona parametros, contexto ni licencia de ese modelo en la informacion disponible, y no se dispone de datos de otros modelos TTS comparables dentro de la informacion suministrada.

| Modelo | Parametros | Contexto | Rendimiento TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Audio8-TTS-Preview-0.6B-ONNX-INT4 | 601.159.424 (sin codec) | 2.048 posiciones | Sin datos publicados | Apache 2.0 | ONNX en Hugging Face (Edge0) |
| Audio8/Audio8-TTS-Preview-0.6b (base) | 0.6B | No disponible | Sin datos publicados | No disponible en la informacion suministrada | Hugging Face (modelo base) |
| Fish Audio S2 Pro | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub citado como inspiracion |

## Limitaciones y advertencias

- Estado de preview: la cobertura de idiomas esta limitada deliberadamente a los 11 idiomas recomendados; la model card indica que la cobertura multilingue amplia y los dialectos chinos llegaran en versiones futuras.
- Clonacion de voz: requiere una grabacion de referencia de 0,5-30 segundos y su transcripcion exacta; una transcripcion incorrecta o un audio limpio insuficiente degradan la calidad del perfil de voz.
- Sin datos de calidad: no se publican benchmarks de naturalidad, similitud de voz (por ejemplo, MOS o SIM) ni de error de reconocimiento; la evaluacion debe hacerse de forma interna antes de usar en produccion.
- Plataforma probada limitada: el release esta probado en macOS arm64 con Python 3.11 o superior; otras plataformas no estan validadas y la memoria real varia segun la plataforma y el comportamiento del allocator.
- Huella de memoria: mientras el registro de voz carga el codificador del codec (pico de aproximadamente 1,55 GiB), no puede mantener las sesiones de inferencia online; conviene planificar el registro fuera de la ruta caliente.
- Codigo de inferencia no incluido: el repositorio de Hugging Face solo contiene pesos y manifiestos; el servicio, la API y el registro de voces viven en el repositorio de GitHub del proyecto.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe garantizar que las voces de referencia clonadas cuentan con consentimiento y no infringen derechos de imagen o voice rights, ningun dato de la model card regula ese uso.
- Riesgo de alucinacion acustica: no se documenta nada en la informacion disponible sobre artefactos, ruido, omision o insercion de palabras en textos largos, por lo que la validacion de sintesis con textos de prueba es imprescindible.
- Idiomas: aunque el castellano esta soportado, no se detallan variantes regionales ni voces masculinas/femeninas disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.6B-ONNX-INT4
- Modelo base: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.6b
- Codigo de inferencia (ONNX Runtime): https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime
- Repositorio GitHub del proyecto: https://github.com/Audio8-AI/Audio8_TTS
- Demo en vivo: https://audio8-ai.github.io/Audio8_TTS/
- Web de Edge0: https://edge0.ai/
- ONNX Runtime: https://onnxruntime.ai/
- Inspiracion arquitectonica (Fish Speech): https://github.com/fishaudio/fish-speech
- Licencia: https://github.com/Audio8-AI/Audio8_TTS/blob/master/LICENSE
