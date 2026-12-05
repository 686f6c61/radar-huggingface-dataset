# diarizeapp/parakeet-tdt-0.6b-v3-onnx

## Resumen

Parakeet-tdt-0.6b-v3-onnx es la conversión a ONNX del modelo de reconocimiento automático del habla NVIDIA Parakeet TDT 0.6B v3, publicada por el usuario diarizeapp dentro del ecosistema de la herramienta `diarize`. El modelo original emplea una arquitectura TDT (Token-and-Duration Transducer) con unos 600 millones de parámetros, orientada a transcripción multilingüe en 25 idiomas europeos, y esta versión empaqueta los artefactos en formato ONNX con cuantizaciones seleccionables según el hardware de destino.

El interés de esta ficha radica en que no se trata de un modelo nuevo, sino de una distribución optimizada para inferencia: incluye variantes fp16 e int8 del encoder y del decoder-joint, con métricas de fidelidad frente a los pesos FP32 originales (similitud coseno y SNR) y una política de enrutamiento automático por hardware que cubre GPUs NVIDIA (Turing, Ampere, Ada, Blackwell), DirectML, CPU con SIMD y NPUs Qualcomm Hexagon.

La relevancia actual está en la portabilidad: al eliminar los pesos FP32 heredados y ofrecer artefactos ONNX ligeros (el encoder fp16 ocupa 1,16 GiB), el modelo se puede desplegar con onnxruntime en entornos de escritorio, servidores sin CUDA y dispositivos con aceleradores heterogéneos, manteniendo una fidelidad numérica alta respecto al modelo de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder-joint en ONNX |
| Parámetros totales | 0,6 B (aprox. 600 millones, según nombre del modelo) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, int8; la política de auto-selección menciona además fp8_e4m3fn, int4_w4a16_nbits, w8a16_nbits, w4a16_qnn_ctx y w8a16_qnn_ctx |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (artefactos separados: audio_encoder y decoder_joint) |

## Arquitectura y entrenamiento

El modelo subyacente es un transducer TDT de NVIDIA, una variante de RNN-Transducer en la que el decoder predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y reduce el coste de decodificación frente a transducers clásicos. La versión publicada aquí no incluye información sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o técnicas de aumento de datos); esos detalles corresponden a la model card de nvidia/parakeet-tdt-0.6b-v3, que no se ha proporcionado.

La innovación de esta distribución es el empaquetado: el encoder y el decoder-joint se exportan por separado a ONNX, con variantes fp16 e int8 y metadatos de fidelidad. El encoder fp16 (1,16 GiB) alcanza una similitud coseno de 0,999024 y una SNR de 27,05 dB frente a FP32; el decoder-joint fp16 (23,3 MiB) logra coseno 1,000000 y SNR 61,27 dB; el decoder-joint int8 (11,8 MiB) mantiene coseno 0,999459 y SNR 29,65 dB. La política de enrutamiento elige el artefacto según la GPU (por ejemplo, fp8 o int8_qdq en Ada/Blackwell con TensorRT, int8_qdq o cuantizaciones de 4/8 bits en Turing/Ampere con poca VRAM, y binarios QNN precompilados en NPU Hexagon).

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 idiomas europeos, incluidos eslavos, bálticos, nórdicos, romance y griego.
- Transcripción con marcas de tiempo a nivel de token gracias al mecanismo TDT de predicción de duraciones.
- Ejecución en múltiples backends de onnxruntime: CPU, CUDA, TensorRT, DirectML y NPU Qualcomm Hexagon.
- Selección automática de precisión y proveedor de ejecución según el hardware detectado.
- Integración con la herramienta `diarize` para pipelines de transcripción y diarización.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y actas: el modelo puede procesar audio multilingüe en 25 idiomas y generar texto con duraciones por token, lo que facilita alinear la transcripción con hablantes en la herramienta `diarize`.
- Subtitulado automático de vídeo: la salida con marcas temporales a nivel de token permite generar subtítulos sincronizados sin un paso de alineación forzada adicional.
- Atención al cliente y análisis de llamadas: al ejecutarse en CPU o GPU de gama media mediante ONNX, se puede desplegar en servidores sin aceleradores dedicados para transcribir grabaciones por lotes.
- Aplicaciones de escritorio con DirectML: el artefacto fp16 funciona en GPUs integradas y discretas bajo Windows, lo que habilita dictado y notas de voz locales sin depender de la nube.
- Despliegue en dispositivos con NPU: los binarios QNN precompilados permiten transcripción en equipos con Qualcomm Hexagon, útil para captura de voz en movilidad.
- Investigación en ASR multilingüe: la disponibilidad de variantes fp16 e int8 con métricas de fidelidad permite medir el impacto de la cuantización en la precisión de transcripción por idioma.
- Pipelines de accesibilidad: transcripción en tiempo real de contenido audiovisual en entornos con recursos limitados, aprovechando el enrutamiento automático a int8 en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión ASR (WER, CER) en la información disponible. La model card solo aporta métricas de fidelidad numérica de los artefactos cuantizados frente a FP32:

| Artefacto | Rol | Precisión | Coseno vs FP32 | SNR (dB) | Tamaño |
|---|---|---|---|---|---|
| audio_encoder.fp16.onnx | encoder | fp16 | 0,999024 | 27,05 | 1,16 GiB |
| decoder_joint.fp16.onnx | decoder_joint | fp16 | 1,000000 | 61,27 | 23,3 MiB |
| decoder_joint.int8.onnx | decoder_joint | int8 | 0,999459 | 29,65 | 11,8 MiB |

No se dispone de datos de latencia ni throughput en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el encoder fp16 ocupa 1,16 GiB y el decoder-joint fp16 23,3 MiB, por lo que la inferencia cabe holgadamente en GPUs con 2-4 GB de VRAM; la variante int8 del decoder reduce aún más el consumo.
- GPUs recomendadas: NVIDIA con SM >= 7,5 (Turing, Ampere, Ada, Blackwell) para fp16 con CUDA, DirectML o TensorRT; en Ada/Blackwell la política prefiere fp8 o int8_qdq con TensorRT.
- Consumer GPU: sí, cabe en cualquier GPU NVIDIA desde Turing (por ejemplo, RTX 2060 en adelante) y en GPUs integradas compatibles con DirectML.
- CPU: la variante decoder_joint.int8 está pensada para CPUExecutionProvider y funciona en cualquier CPU; el encoder en fp16 puede requerir conversión o ejecución en CPU con soporte adecuado.
- NPU: binarios QNN precompilados para Qualcomm Hexagon HTP.
- Opciones de despliegue: onnxruntime con los execution providers CUDA, TensorRT, DirectML, CPU y QNN; integración con la herramienta `diarize`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| diarizeapp/parakeet-tdt-0.6b-v3-onnx | 0,6 B | no disponible | 25 | cc-by-4.0 | ONNX (fp16/int8) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | 25 | cc-by-4.0 | pesos originales (no especificado) |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe amplio | no disponible en la información | safetensors, GGUF, etc. |

La comparación con Whisper u otros modelos ASR no puede completarse con datos verificados en esta información; se indica "no disponible" para los campos no confirmados.

## Limitaciones y advertencias

- No se han publicado métricas de calidad de transcripción (WER/CER) para esta conversión, por lo que el impacto real de la cuantización en la precisión no está cuantificado más allá de la similitud coseno.
- La cobertura lingüística se limita a 25 idiomas europeos; no se documentan idiomas asiáticos, africanos ni variantes dialectales.
- Al ser una conversión comunitaria del modelo de NVIDIA, no hay garantía de paridad funcional con el modelo original ni soporte oficial.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base de NVIDIA antes de producción.
- El riesgo de alucinación en ASR se manifiesta como transcripciones plausibles pero incorrectas en audio con ruido o acentos no cubiertos; no hay datos específicos de robustez.
- Los artefactos fp16 requieren hardware con soporte de precisión media; en CPUs sin conversión puede ser necesario usar las variantes int8.
- No se documentan sesgos demográficos ni de acento para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diarizeapp/parakeet-tdt-0.6b-v3-onnx
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio de la herramienta diarize: no disponible en la información proporcionada
- Paper o blog de Parakeet TDT: no disponible en la información proporcionada
