# diarizeapp/ishiki-asr-1.0-ventral-onnx

## Resumen

Ishiki ASR 1.0 Ventral ONNX es una distribucion optimizada para hardware del modelo de reconocimiento automatico del habla ishiki-labs/ishiki-asr-1.0, publicada por el usuario diarizeapp. No se trata de un modelo entrenado desde cero, sino de un conjunto de artefactos ONNX cuantizados y seleccionados automaticamente por la herramienta `diarize`, pensados para ejecutarse con onnxruntime sobre distintos backends (CUDA, TensorRT, DirectML, CPU SIMD y NPU Hexagon). El modelo base pertenece a la familia Qwen3-ASR, segun los tags del repositorio.

El repositorio empaqueta el encoder de audio y el decoder (en variantes prefill y decode con pesos compartidos) en precision fp16 e int8 con esquema w8a16. El objetivo es claro: ofrecer un pipeline ASR listo para produccion que se adapte al hardware disponible sin que el integrador tenga que convertir ni calibrar los pesos. El tamano total del repo es de 17,4 GB, aunque cada artefacto individual pesa entre 362 MiB y 3,21 GiB.

La relevancia actual radica en la combinacion de un modelo ASR moderno con un manifiesto de cuantizacion que documenta fidelidad numerica (cosine similarity frente a FP32 y relacion senal-ruido) por artefacto, algo poco habitual en publicaciones de este tipo. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3-ASR; encoder de audio + decoder autorregresivo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int8 con esquema w8a16 (weight 8-bit, activation 16-bit); el manifiesto menciona ademas fp8_e4m3fn, int4_w4a16_nbits e int8_qdq como preferencias de seleccion segun hardware |
| Idiomas soportados | ingles (en) y japones (ja) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (artefactos separados: audio_encoder, decoder_prefill, decoder_decode) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3-ASR y de la separacion en un encoder de audio y un decoder autorregenerativo con fases de prefill y decode. El repositorio no documenta el numero de parametros, los datos de entrenamiento, el numero de tokens procesados ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal.

Lo que si esta documentado es el proceso de optimizacion: los pesos FP32 originales se han eliminado y sustituidos por artefactos fp16 e int8_w8a16. El manifiesto `quant_manifest.json` (schema v1) registra por cada artefacto su rol (encoder, decoder, decoder_step), los execution providers objetivo, el minimo de compute capability (SM >= 7.5), el tamano, la similitud coseno frente a FP32 y la SNR en dB. Los valores de cosine se mantienen por encima de 0,9993 en todos los casos, con SNR que van de 28,66 dB (decoder_decode int8) a 65,53 dB (decoder_prefill fp16).

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y japones.
- Ejecucion en multiples backends mediante onnxruntime: CUDAExecutionProvider, TensorrtExecutionProvider, DmlExecutionProvider y CPUExecutionProvider.
- Seleccion automatica de artefacto segun hardware: fp8/int4/int8_qdq para Ada y Blackwell con TensorRT, int8_qdq o int4_w4a16 para Turing y Ampere, int4_w4a16/w8a16/fp16/int8 para DirectML y CPU SIMD, y binarios EPContext w4a16/w8a16 para NPU Qualcomm Hexagon HTP.
- Soporte de pesos compartidos entre las variantes prefill y decode del decoder, lo que reduce el espacio en disco y la carga en memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni modo thinking.

## Casos de uso

- Transcripcion de reuniones en ingles y japones: el par encoder/decoder ONNX permite procesar audio por lotes en servidores con GPU Turing o Ampere usando int8_qdq o w8a16, reduciendo el consumo de VRAM frente a fp16.
- Subtitulado en tiempo real en aplicaciones de escritorio: la variante DirectML con int4_w4a16 o w8a16 esta pensada para equipos Windows sin GPU dedicada potente, lo que habilita transcripcion local sin enviar audio a la nube.
- Procesamiento en el borde (edge) con NPU Qualcomm Hexagon: los binarios EPContext precompilados permiten desplegar ASR en dispositivos moviles o embebidos con aceleracion NPU.
- Pipelines de diarizacion de hablantes: el autor (diarizeapp) orienta el paquete a integrarse con herramientas de diarizacion; el modelo ASR aporta la transcripcion por segmento que luego se etiqueta por hablante.
- Servicio de transcripcion por API en CPU: la variante int8_w8a16 con CPUExecutionProvider permite montar un endpoint de bajo coste en maquinas sin GPU, con SNR de 38,59 dB en el encoder.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones en ingles y japones para indexacion y busqueda textual, aprovechando la fidelidad numerica documentada (cosine > 0,999) para evitar degradacion perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, HumanEval u otros) en la informacion disponible. El manifiesto solo aporta metricas de fidelidad de cuantizacion frente a FP32:

| Artefacto | Precision | Cosine vs FP32 | SNR (dB) | Tamano |
|---|---|---|---|---|
| audio_encoder.fp16.onnx | fp16 | 0,999999 | 57,01 | 605,8 MiB |
| audio_encoder.int8_w8a16.onnx | w8a16 | 0,999935 | 38,59 | 362,5 MiB |
| decoder_decode.fp16.onnx | fp16 | 0,999999 | 52,33 | 3,21 GiB |
| decoder_decode.int8_w8a16.onnx | w8a16 | 0,999330 | 28,66 | 2,68 GiB |
| decoder_prefill.fp16.onnx | fp16 | 1,000000 | 65,53 | 3,21 GiB |
| decoder_prefill.int8_w8a16.onnx | w8a16 | 0,999985 | 43,94 | 2,68 GiB |

## Requisitos de hardware

- VRAM estimada: la variante fp16 requiere aproximadamente 0,6 GiB para el encoder mas 3,21 GiB para el decoder (prefill y decode comparten pesos), en torno a 3,8 GiB en total. La variante int8_w8a16 baja a unos 0,36 GiB de encoder mas 2,68 GiB de decoder, aproximadamente 3,0 GiB.
- GPU recomendadas: NVIDIA con SM >= 7.5 (Turing en adelante). Para TensorRT y fp8 se recomienda Ada o Blackwell (SM >= 8.9). Ampere (A100, RTX 30xx) funciona con int8_qdq o w8a16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GiB de VRAM efectiva (por ejemplo RTX 3060, RTX 4060) usando int8_w8a16. En fp16 tambien cabe en GPUs de 8 GiB.
- Opciones de despliegue: onnxruntime con CUDAExecutionProvider, TensorrtExecutionProvider, DmlExecutionProvider, CPUExecutionProvider o el EPContext para NPU Hexagon. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se posiciona frente a otros ASR multilingues (Whisper, por ejemplo) por su empaquetado ONNX cuantizado y su soporte de NPU, pero no se aportan cifras de WER ni de velocidad.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ishiki-asr-1.0-ventral-onnx | no disponible | no disponible | en, ja | cc-by-4.0 | ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se documentan dos idiomas (ingles y japones); no hay evidencia de soporte para castellano ni otros idiomas.
- No se publican metricas de calidad ASR (WER) ni comparaciones con el modelo base en fp32, por lo que la degradacion real en transcripcion es desconocida mas alla de las metricas de similitud numerica.
- La cuantizacion int8_w8a16 reduce la SNR del decoder_decode a 28,66 dB, el valor mas bajo del manifiesto; en escenarios exigentes conviene validar la calidad frente a fp16.
- Riesgo de alucinacion y de errores en audio con ruido, acentos o dominio tecnico: no cuantificado en la informacion disponible.
- La licencia CC-BY-4.0 exige atribucion; es compatible con uso comercial pero requiere mantener el credito al autor.
- El paquete depende de la herramienta `diarize` para la seleccion automatica de artefactos; fuera de ese flujo hay que escoger manualmente el ONNX y el execution provider adecuados.
- El repositorio ha eliminado los pesos FP32 originales, de modo que no es posible reproducir la referencia completa desde este repo.
- No se documentan limitaciones de contexto de audio (duracion maxima por segmento) ni requisitos de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/ishiki-asr-1.0-ventral-onnx
- Modelo base: https://huggingface.co/ishiki-labs/ishiki-asr-1.0
- Manifiesto de cuantizacion: quant_manifest.json (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
