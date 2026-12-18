# diarizeapp/canary-qwen-2.5b-onnx

## Resumen

`diarizeapp/canary-qwen-2.5b-onnx` es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla NVIDIA Canary-Qwen 2.5B, publicada por el usuario diarizeapp. El artefacto empaqueta el encoder de audio y el decoder basado en Qwen 2.5B en ficheros ONNX cuantizados (FP16 y W8A16) listos para ejecutarse con ONNX Runtime en distintos Execution Providers (CUDA, TensorRT, DirectML y CPU).

La relevancia de esta publicacion es practica: elimina los pesos FP32 originales y ofrece un manifiesto (`quant_manifest.json`) con seleccion automatica del artefacto segun el hardware disponible, con metricas de fidelidad (coseno frente a FP32 y SNR en dB) por variante. El repo ocupa 21,6 GB e incluye seis ficheros ONNX que cubren encoder, prefill y decode del decoder.

El proposito declarado es servir como backend ASR para la herramienta `diarize`, orientada a transcripcion con diarizacion de hablantes. La informacion disponible no detalla la arquitectura interna ni los datos de entrenamiento del modelo base, por lo que esos apartados se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Canary-Qwen 2.5B: encoder de audio + decoder basado en Qwen 2.5B) |
| Parametros totales | no disponible (el nombre del modelo base indica 2.5B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 y W8A16 (`w8a16_nbits`); la politica de seleccion menciona tambien FP8 E4M3FN, INT4 W4A16, INT8 QDQ y variantes QNN EPContext W4A16/W8A16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento. Lo que si documenta es la descomposicion del grafo en artefactos ONNX: un `audio_encoder` (1,53 GiB en FP16, 1,17 GiB en W8A16), un `decoder_prefill` weight-shared (3,21 GiB en FP16, 2,68 GiB en W8A16) y un `decoder_decode` weight-shared (3,21 GiB en FP16, 2,68 GiB en W8A16). La nomenclatura prefill/decode indica un esquema de inferencia en dos fases tipico de decoders autorregresivos, con pesos compartidos entre ambas fases.

Las metricas de fidelidad reportadas frente a FP32 son altas: el encoder FP16 alcanza coseno 0,999999 y SNR 57,91 dB, mientras que el encoder W8A16 baja a coseno 0,999280 y SNR 28,36 dB. En el decoder, FP16 queda en coseno ~0,99997 (SNR 37,86-41,96 dB) y W8A16 en coseno ~0,9998-0,99997 (SNR 34,09-40,84 dB). No se especifican tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, segun el `pipeline_tag` del repositorio.
- Transcripcion con soporte de diarizacion de hablantes, segun la etiqueta `diarize` y el proposito declarado de la herramienta.
- Ejecucion en ONNX Runtime con seleccion automatica de artefacto por hardware.
- Soporte de multiples Execution Providers: CUDA, TensorRT, DirectML, CPU SIMD y Qualcomm Hexagon HTP NPU.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones con identificacion de hablantes: el modelo se ejecutaria con el artefacto FP16 en GPU para obtener transcripciones etiquetadas por participante, usando el encoder de audio y el decoder en modo prefill/decode.
- Generacion de subtitulos en ingles para contenido audiovisual: el pipeline ASR permite procesar audio por lotes y producir texto con marcas temporales si la herramienta `diarize` las expone.
- Analisis de llamadas de atencion al cliente: la combinacion de ASR y diarizacion permite separar agente y cliente en grabaciones, util para auditoria de calidad.
- Despliegue en equipos sin GPU dedicada: la variante W8A16 con CPUExecutionProvider reduce el peso del encoder a 1,17 GiB y el decoder a 2,68 GiB, haciendo viable la inferencia en CPU con SIMD.
- Procesamiento en dispositivos con NPU Qualcomm: la politica de seleccion menciona binarios EPContext W4A16/W8A16 para Hexagon HTP, orientados a moviles o portatiles ARM con acelerador NPU.
- Integracion en pipelines de transcripcion bajo demanda en servidores con GPU Turing o Ampere: la seleccion automatica elige INT8 QDQ en TensorRT o W8A16 en CUDA EP cuando la VRAM es limitada (<= 8 GB).
- Transcripcion en entornos Windows con DirectML: la variante FP16 o W8A16 se ejecuta sobre DmlExecutionProvider sin requerir CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion (coseno frente a FP32 y SNR en dB), no metricas de calidad ASR como WER.

## Requisitos de hardware

- VRAM estimada para inferencia: con FP16, encoder 1,53 GiB + decoder prefill 3,21 GiB + decoder decode 3,21 GiB; con W8A16, encoder 1,17 GiB + decoder prefill 2,68 GiB + decoder decode 2,68 GiB. El total del repo es 21,6 GB, pero la inferencia solo carga los artefactos necesarios.
- GPU recomendadas: NVIDIA con SM >= 7.5 para CUDA, DirectML y TensorRT; Ada/Blackwell (SM >= 8.9) con TensorRT para FP8; Turing/Ampere (SM 7.5-8.6) para INT8 QDQ o W8A16.
- Cabe en GPU de consumo: si, con W8A16 el conjunto encoder + decoder ronda los 6,5 GiB, por lo que es viable en tarjetas de 8 GB o superiores; con FP16 el conjunto ronda los 8 GiB y puede requerir 10-12 GB para margen de activaciones.
- Opciones de despliegue: ONNX Runtime con CUDAExecutionProvider, TensorrtExecutionProvider, DmlExecutionProvider, CPUExecutionProvider y QNN EPContext para Hexagon HTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como Whisper o Parakeet.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| diarizeapp/canary-qwen-2.5b-onnx | no disponible (base 2.5B) | no disponible | apache-2.0 | ONNX cuantizado | ASR en ingles, diarizacion |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evidencia de capacidades multilingues.
- No se publican metricas de calidad ASR (WER) ni benchmarks, por lo que el rendimiento real en transcripcion no esta verificado en la informacion disponible.
- La cuantizacion W8A16 reduce el SNR del encoder a 28,36 dB frente a 57,91 dB en FP16; puede haber degradacion en audio ruidoso o con acentos marcados.
- El repo ocupa 21,6 GB por incluir multiples variantes; en produccion conviene descargar solo los artefactos seleccionados por el manifiesto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de NVIDIA y conviene revisar los terminos del modelo original `nvidia/canary-qwen-2.5b`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y poco validado por la comunidad.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo ASR, el riesgo principal es la transcripcion erronea en audio de baja calidad.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/canary-qwen-2.5b-onnx
- Modelo base: https://huggingface.co/nvidia/canary-qwen-2.5b
