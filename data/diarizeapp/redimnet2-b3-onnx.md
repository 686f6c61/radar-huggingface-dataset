# diarizeapp/redimnet2-b3-onnx

## Resumen

ReDimNet2-B3 Speaker Embedding ONNX es un modelo de extraccion de embeddings de locutor (speaker embeddings) desarrollado y mantenido por el ecosistema diarizeapp, publicado bajo el identificador `diarizeapp/redimnet2-b3-onnx`. Su funcion es transformar fragmentos de audio en vectores de 192 dimensiones que representan la identidad de un locutor, lo que permite tareas de verificacion de locutor y diarizacion (segmentacion de quien habla en cada momento). El modelo se distribuye exclusivamente en formato ONNX, con variantes fp16 e int8, y esta optimizado para ejecucion en CPU, DirectML, CUDA y NPU Qualcomm Hexagon.

La relevancia actual del modelo reside en su enfoque en "short-turn duration-invariant" diarization: extrae embeddings estables incluso con turnos de habla cortos, un escenario problematico en reuniones, llamadas o transcripciones en tiempo real. Ademas, ofrece dos grafos de entrada distintos: uno que acepta la forma de onda directamente y otro que acepta un filterbank log-mel de 72 canales libre de STFT, lo que facilita el despliegue en aceleradores como la NPU Hexagon sin necesidad de preprocesado espectral en el host.

El repositorio es de tamano reducido (0,1 GB) y no contiene pesos FP32 legacy, solo artefactos cuantizados. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2-B3 (red neuronal para embeddings de locutor; detalles internos de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp16, int8 (artefactos publicados); la politica de auto-seleccion menciona fp8_e4m3fn, int4_w4a16_nbits, int8_qdq, w4a16_qnn_ctx, w8a16_qnn_ctx |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre caracteristicas acusticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (monolithic); variantes con entrada waveform y con entrada fbank |

Artefactos publicados:

| Artefacto | Precision | EP objetivo | SM / SoC minimo | Tamano | Coseno vs FP32 | SNR (dB) |
|---|---|---|---|---|---|---|
| `redimnet2_b3_lm.fp16.onnx` | fp16 | CUDA, DML, TensorRT | SM >= 7.5 | 9,7 MiB | 0,999982 | 44,42 |
| `redimnet2_b3_lm.int8.onnx` | int8 | CPU, CUDA | cualquiera | 15,9 MiB | 0,999789 | 33,74 |
| `redimnet2_b3_lm_fbank.fp16.onnx` | fp16 | CUDA, DML, TensorRT | SM >= 7.5 | 9,3 MiB | 0,999998 | 53,49 |
| `redimnet2_b3_lm_fbank.int8.onnx` | int8 | CPU, CUDA | cualquiera | 15,1 MiB | 0,999659 | 31,66 |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de ReDimNet2-B3, una red neuronal disenada para extraer embeddings de locutor de 192 dimensiones. No se detalla en la model card la composicion interna de capas, el numero de parametros totales ni el esquema exacto de entrenamiento (funcion de perdida, datasets, si hubo aumentacion de datos o entrenamiento con margen angular). Tampoco se especifica el numero de horas de audio de entrenamiento ni la composicion del corpus.

La innovacion tecnica destacable es la doble ruta de entrada: un grafo acepta directamente la forma de onda y otro acepta un filterbank log-mel de 72 canales, eliminando la necesidad de calcular la STFT en el dispositivo anfitrion. Esto permite ejecutar el modelo en la NPU Hexagon HTP de Snapdragon X Elite mediante QNN, ademas de en CPU, DirectML, CUDA y TensorRT. Los artefactos cuantizados se acompanan de un manifiesto (`quant_manifest.json`, schema v1) con hashes SHA-256 y metricas de fidelidad (similitud coseno y SNR) frente a los pesos FP32 originales, que ya no se distribuyen.

## Capacidades

- Extraccion de speaker embeddings de 192 dimensiones a partir de audio.
- Verificacion de locutor (comparacion de embeddings para decidir si dos fragmentos pertenecen a la misma persona).
- Diarizacion de locutores, con enfasis en invariancia a la duracion del turno de habla.
- Entrada dual: waveform directa o filterbank log-mel de 72 canales sin STFT.
- Ejecucion en multiples backends: CPU (x86_64 / ARM NEON), DirectML, CUDA, TensorRT y NPU Qualcomm Hexagon HTP.
- Cuantizacion con auto-seleccion segun hardware (fp16, int8, fp8_e4m3fn, int4_w4a16_nbits, int8_qdq, w4a16_qnn_ctx, w8a16_qnn_ctx).
- No soporta tool calling, agentes, vision ni audio generativo; es un extractor de caracteristicas, no un modelo generativo.

## Casos de uso

- Diarizacion en reuniones y transcripciones: el modelo genera embeddings por turno que un algoritmo de clustering agrupa por locutor; la invariancia a turnos cortos es clave en reuniones con intervenciones breves.
- Verificacion de locutor en autenticacion por voz: se compara el embedding de una muestra con el de referencia mediante similitud coseno; el tamano reducido permite ejecucion en dispositivo.
- Transcripcion con etiquetado de hablante en tiempo real: integrado en un pipeline de ASR, el modelo asigna etiquetas de locutor a cada segmento con baja latencia en CPU o NPU.
- Analisis de llamadas de atencion al cliente: separar agentes y clientes en grabaciones para metricas de calidad y cumplimiento.
- Despliegue en dispositivos Snapdragon X Elite: el grafo fbank cuantizado se ejecuta en la NPU Hexagon HTP mediante QNN, sin STFT en el host, util para aplicaciones de escritorio y edge.
- Indexacion y busqueda de archivos de audio: extraer embeddings de archivos historicos y agrupar por locutor para busqueda por hablante.
- Investigacion en biometria de voz: el formato ONNX y la licencia Apache 2.0 facilitan la integracion en experimentos y pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de verificacion (EER, minDCF) ni de diarizacion (DER) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion frente a FP32:

| Artefacto | Coseno vs FP32 | SNR (dB) |
|---|---|---|
| `redimnet2_b3_lm.fp16.onnx` | 0,999982 | 44,42 |
| `redimnet2_b3_lm.int8.onnx` | 0,999789 | 33,74 |
| `redimnet2_b3_lm_fbank.fp16.onnx` | 0,999998 | 53,49 |
| `redimnet2_b3_lm_fbank.int8.onnx` | 0,999659 | 31,66 |

## Requisitos de hardware

- VRAM estimada: minima; los artefactos pesan entre 9,3 y 15,9 MiB, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con SM >= 7.5 (Turing o superior) para fp16 con CUDA/DirectML/TensorRT; en Ada/Blackwell la politica prefiere fp8_e4m3fn con fallback a int8_qdq o int4_w4a16_nbits.
- Consumer GPU: si, cualquier GPU con soporte DirectML o CUDA; el modelo cabe en tarjetas de gama baja.
- CPU: ejecucion universal via ONNX Runtime con CPUExecutionProvider (int8) y SIMD x86_64 / ARM NEON.
- NPU: Qualcomm Hexagon HTP en Snapdragon X Elite mediante QNN, usando el grafo fbank.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT, QNN), con auto-routing segun el manifiesto de cuantizacion. No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Cualitativamente, ReDimNet2-B3 se posiciona frente a otros extractores de embeddings de locutor (por ejemplo, modelos de la familia ECAPA-TDNN o WeSpeaker) por su distribucion exclusiva en ONNX cuantizado y su soporte de NPU Hexagon, aunque no se aportan cifras de EER que permitan comparar rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ReDimNet2-B3 ONNX | no disponible | no aplica | Apache 2.0 | ONNX (fp16/int8) |
| Alternativas ECAPA-TDNN / WeSpeaker | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- No se publican metricas de rendimiento (EER, DER) que permitan validar la calidad en produccion.
- La model card no detalla sesgos conocidos; al operar sobre caracteristicas acusticas, puede tener sesgos por idioma, acento, edad o genero no documentados.
- No hay informacion sobre robustez frente a ruido, reverberacion o audio de telefonia.
- El modelo no es generativo: no produce texto ni respuestas; cualquier uso requiere un pipeline externo (clustering, comparacion por coseno, ASR).
- Los pesos FP32 originales han sido eliminados del repositorio; solo se distribuyen artefactos cuantizados, lo que limita la reproducibilidad exacta del modelo de referencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento originales, no documentada.
- El soporte de NPU Hexagon depende de binarios EPContext precompilados para QNN; la disponibilidad de estos artefactos en el repositorio no se detalla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/redimnet2-b3-onnx
- Repositorio GitHub del mantenedor: https://github.com/benzy/diarize
