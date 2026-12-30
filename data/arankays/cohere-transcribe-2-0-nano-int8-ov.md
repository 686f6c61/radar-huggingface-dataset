# arankays/cohere-transcribe-2.0-nano-int8-ov

## Resumen

Cohere Transcribe 2.0 Nano (INT8, OpenVINO) es una exportacion cuantizada del modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere y Cohere Labs, convertida a formato OpenVINO IR con pesos INT8 para ejecutarse en NPU, GPU y CPU de Intel. La ficha corresponde al repositorio `arankays/cohere-transcribe-2.0-nano-int8-ov`, una copia byte a byte del directorio `int8/` de la conversion original de jinhwan000, publicada para que el proyecto vinoWhisper pueda fijar un repositorio controlado por su autor mediante commit y SHA-256 por fichero.

El modelo resuelve transcripcion de audio multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) con soporte de marcas de tiempo a nivel de palabra y control de puntuacion y limpieza del texto mediante tokens especiales. Su relevancia practica esta en el despliegue local: en una NPU Intel Wildcat Lake, una ventana de 12 s se transcribe en 0,26-0,38 s, mas rapido que Canary 1B v2 (0,61-0,89 s) y Whisper small.en (0,68-1,60 s) en las mismas tres muestras.

La exportacion no es un reemplazo directo de `transformers` ni de OpenVINO GenAI: el modelo se divide en dos grafos (encoder y decoder de un paso) y el llamador debe calcular las caracteristicas log-mel y ejecutar el bucle de decodificacion voraz. La arquitectura concreta del modelo base y el numero de parametros no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer para ASR (encoder con convoluciones depthwise y 4 capas de decoder con cross-attention); arquitectura exacta del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio utilizada en la practica: 12 s, con T = 1201 y S = 151) |
| Tipos de cuantizacion | INT8 (pesos); existe una version fp16 del mismo port |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`), con `tokenizer.json` sin cambios del modelo base |

## Arquitectura y entrenamiento

El modelo base, CohereLabs/cohere-transcribe-2.0-nano, es un sistema encoder-decoder para reconocimiento del habla. La conversion a OpenVINO divide la red en dos grafos: un encoder que recibe `input_features` `(B, T, 128)` (caracteristicas log-mel) y `attention_mask` `(B, T)`, y produce `last_hidden_state`, `enc_mask` y `cross_kv` `(8, B, 8, S, 128)`, que contiene las claves y valores de cross-attention de cada una de las 4 capas del decoder; y un decoder de un solo paso sin estado interno que recibe `input_ids`, `position_ids`, `self_mask`, `past_kv` `(8, B, 4, P, 128)`, `cross_kv` y `cross_mask`, y devuelve `logits` y `new_kv` para que el llamador mantenga la cache. El converter pliega la normalizacion por lotes dentro de las convoluciones depthwise y el factor residual de 0,5 en los sesgos de la feed-forward.

El proceso de cuantizacion comprime las matrices a INT8. La verificacion frente a los pesos originales (`model.safetensors` en el commit `d99838e261282b5198596c33d7a106ca66230ff0`) indica que, en la version fp16 del port, cada peso de encoder y decoder coincide con los de Cohere salvo los plegados por el converter (diferencia inferior al 0,05%), y que las matrices INT8 quedan dentro de aproximadamente medio paso de cuantizacion de los originales. Las cabezas de marcas de tiempo a nivel de palabra se omiten en esta exportacion. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

El prompt de decodificacion es `▁<|startofcontext|><|startoftranscript|><|pnc|><|verbatim|><|en|>`, con `<|clean|>` para transcripciones sin muletillas y `<|unklang|>` para deteccion automatica de idioma. Para NPU hay que redimensionar ambos grafos a tamanos fijos antes de compilar (vinoWhisper usa ventana de 12 s, T = 1201, S = 151, y cache de 192 slots). Para GPU, con formas fijas y precision por defecto, el encoder fallo en una iGPU Intel Xe3 con OpenVINO 2026.5.1 (`[concat:aten::stack/Concat] could not execute a primitive`), por lo que se recomienda `INFERENCE_PRECISION_HINT=f32`.

## Capacidades

- Transcripcion automatica del habla en 14 idiomas, con deteccion de idioma mediante el token `<|unklang|>`.
- Generacion de transcripciones con puntuacion y sin muletillas mediante los tokens `<|pnc|>` y `<|clean|>`.
- Marca de tiempo por palabra: las cabezas existen en el modelo base, pero se han excluido de esta exportacion OpenVINO.
- Entrada de audio en forma de caracteristicas log-mel `(B, T, 128)` calculadas por el llamador.
- Decodificacion voraz en un bucle gestionado por el llamador, con cache KV propia alimentada por `cross_kv` y `new_kv`.
- No se ha documentado soporte de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado en directo en local: transcribir ventanas de 12 s con un bucle voraz y cache de 192 slots, como hace vinoWhisper, permite subtitular en tiempo real en una NPU o CPU Intel sin depender de la nube; la ventana encaja con la latencia medida de 0,26-0,38 s por segmento.
- Transcripcion de audiolibros y podcasts: el modelo mantiene un WER del 5,2% en los capitulos 1-3 de Pride and Prejudice de LibriVox (4,6 min, subtitulos concatenados), frente al 4,8% de Whisper small.en y el 5,8% de Canary 1B v2, suficiente para generar transcripciones largas en una maquina portatil.
- Notas de reunion multilingues: con `<|unklang|>` el sistema detecta el idioma y con `<|clean|>` elimina muletillas; el resultado es un acta limpia sin preprocesar manualmente el audio.
- Aplicaciones de accesibilidad en dispositivo: ejecucion en NPU/CPU Intel con un repositorio de 0,4 GB y licencia Apache 2.0 permite integrar dictado por voz en software de escritorio sin requisitos de GPU dedicada.
- Transcripcion en el borde para entornos industriales o sanitarios: procesar audio localmente con OpenVINO evita enviar grabaciones a servicios externos y reduce el consumo energetico al ejecutar en NPU.
- Evaluacion y prototipado de ASR: al estar fijados commit y SHA-256 por fichero, el repositorio sirve como referencia reproducible para comparar cuantizaciones INT8 frente a fp16 en el mismo hardware.
- Integracion en pipelines de audio con transcriptor propio: al separar encoder y decoder, se puede reutilizar el `cross_kv` del encoder entre pasos y ajustar el tamaño de la ventana (T, S) segun la latencia objetivo.

## Benchmarks y rendimiento

Latencia medida el 2026-12-29 en Intel Wildcat Lake NPU con OpenVINO 2026.5.1, ventana de 12 s, sobre tres clips:

| Modelo | Tiempo por ventana de 12 s |
|---|---|
| Cohere Transcribe 2 Nano, exportacion INT8 | 0,26-0,38 s |
| Canary 1B v2 | 0,61-0,89 s |
| Whisper small.en | 0,68-1,60 s |

Calidad (WER) en los capitulos 1-3 de Pride and Prejudice de LibriVox (4,6 min, subtitulos concatenados):

| Modelo | WER |
|---|---|
| Whisper small.en | 4,8% |
| Cohere Transcribe 2 Nano, exportacion INT8 | 5,2% |
| Canary 1B v2 | 5,8% |

El propio autor advierte que una sola maquina y un solo audiolibro no bastan para ordenar los modelos por WER. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM/espacio en disco: el repositorio pesa 0,4 GB con pesos INT8; la memoria de trabajo adicional depende de la ventana y de la cache KV.
- NPU Intel: requiere redimensionar ambos grafos a tamanos fijos antes de compilar. Configuracion de referencia: T = 1201, S = 151 (ventana de 12 s) y cache de 192 slots.
- GPU Intel: recommended `INFERENCE_PRECISION_HINT=f32`; con precision por defecto y formas fijas, el encoder fallo en una iGPU Intel Xe3 con OpenVINO 2026.5.1 por un error de `Concat` en `aten::stack`.
- CPU Intel: soportada por OpenVINO IR, sin datos de latencia publicados.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el modelo esta exportado para el stack de OpenVINO en Intel, no para CUDA.
- Despliegue: OpenVINO (runtime o Python API). No es compatible como drop-in con `transformers` ni con OpenVINO GenAI; no se mencionan exportaciones a GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia medida: 0,26-0,38 s por ventana de 12 s en NPU Intel Wildcat Lake. Throughput agregado no disponible.

## Comparativa con modelos similares

| Aspecto | Cohere Transcribe 2 Nano INT8 (OpenVINO) | Canary 1B v2 | Whisper small.en |
|---|---|---|---|
| Parametros | no disponible | 1B | no disponible (small) |
| Contexto / ventana | no disponible (12 s en la practica) | no disponible | no disponible |
| WER (Pride and Prejudice, 4,6 min) | 5,2% | 5,8% | 4,8% |
| Latencia por 12 s (NPU Wildcat Lake) | 0,26-0,38 s | 0,61-0,89 s | 0,68-1,60 s |
| Licencia | Apache 2.0 | no disponible en la informacion | no disponible en la informacion |
| Disponibilidad | Hugging Face, repositorios `arankays` y `jinhwan000` | no disponible en la informacion | no disponible en la informacion |

Comparativa adicional: la version fp16 del mismo port de Cohere Transcribe 2 Nano existe en `jinhwan000/cohere-transcribe-2.0-nano-ov`; no hay datos de rendimiento publicados para compararla con la INT8.

## Limitaciones y advertencias

- La evaluacion de calidad se basa en un solo audiolibro y un solo portatil; las diferencias de WER frente a Whisper small.en (4,8% frente a 5,2%) no permiten extraer conclusiones generales.
- El modelo no incluye cabezas de marcas de tiempo a nivel de palabra; quien las necesite debe usar el modelo base o anadir esa cabeza.
- El formato de entrada requiere log-mel de 128 bandas, columna y tiempo `(B, T, 128)` calculados por el llamador; un preprocesado incorrecto invalida la transcripcion.
- La exportacion no es un reemplazo directo de `transformers` ni de OpenVINO GenAI: el llamador debe implementar el bucle de decodificacion y la gestion de cache KV.
- En NPU hay que fijar las formas (T, S) antes de compilar; ventanas distintas exigen recompilar o rehacer el reshape.
- En GPU Intel con precision por defecto y formas fijas se ha observado un fallo en el encoder con OpenVINO 2026.5.1; usar `INFERENCE_PRECISION_HINT=f32`.
- La cuantizacion INT8 introduce un error de redondeo de alrededor de medio paso de cuantizacion en las matrices; no hay evaluacion publicada del impacto en WER respecto a fp16.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no se documentan sesgos por idioma ni comportamientos conocidos en audio ruidoso.
- Licencia Apache 2.0 con atribucion a Cohere y Cohere Labs, y a jinhwan000 por la conversion y cuantizacion; el repositorio no esta afiliado ni respaldado por Cohere.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arankays/cohere-transcribe-2.0-nano-int8-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversion OpenVINO original: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-nano-ov
- Proyecto vinoWhisper: https://github.com/karanshukla/vinoWhisper
