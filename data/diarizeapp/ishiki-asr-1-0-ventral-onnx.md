# diarizeapp/ishiki-asr-1.0-ventral-onnx

## Resumen

Ishiki ASR 1.0 Ventral ONNX es un paquete de artefactos ONNX optimizados por hardware para un modelo de reconocimiento automatico del habla (ASR) identificado como `diarizeapp/ishiki-asr-1.0-ventral-onnx`. Lo publica la organizacion `diarizeapp` en Hugging Face y esta disenado para integrarse con la herramienta `diarize`, que selecciona automaticamente la variante de cuantizacion mas adecuada segun el hardware disponible. El modelo base se etiqueta como `qwen3_asr`, lo que sugiere que deriva de la familia Qwen3 orientada a tareas de audio.

El repositorio contiene artefactos ONNX (no pesos en formato nativo) pensados para ejecucion con `onnxruntime` y distintos execution providers: CUDA, DirectML, TensorRT y el NPU Hexagon HTP de Qualcomm. La variante documentada en la model card es un encoder en `fp16` de 606 MiB con una similitud coseno de 0.999999 frente a FP32 y una relacion senal-ruido de 59.63 dB, lo que indica una perdida de calidad practicamente nula en la conversion.

Es relevante para desarrolladores que necesitan desplegar ASR en produccion sobre hardware heterogeneo (GPU NVIDIA, GPU integradas via DirectML, CPU y NPU moviles) sin recompilar el modelo. La informacion publica es escasa: no se detallan parametros, contexto, idiomas ni licencia, por lo que muchos campos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `qwen3_asr`; artefactos ONNX con encoder separado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8_e4m3fn, int8_qdq, int4_w4a16_nbits, w4a16_qnn_ctx, w8a16_qnn_ctx (seleccion automatica por hardware) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (onnxruntime); encoder en `audio_encoder.fp16.onnx` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. La etiqueta `qwen3_asr` apunta a un modelo de la familia Qwen3 adaptado a reconocimiento del habla, y la presencia de un artefacto denominado `audio_encoder` confirma una separacion entre encoder de audio y el resto del grafo. El repositorio no incluye informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica documentada es el pipeline de cuantizacion y enrutado automatico de `diarize`: un manifiesto `quant_manifest.json` (schema v1) describe cada artefacto con su rol, precision, execution providers objetivo, requisito minimo de SM o SoC, tamano, similitud coseno frente a FP32, SNR y hash SHA-256. La politica de seleccion prefiere `fp8_e4m3fn` en Ada/Blackwell con TensorRT, `int8_qdq` o `int4_w4a16_nbits` en Turing/Ampere, `int4_w4a16_nbits`/`fp16`/`int8` en DirectML y CPU SIMD, y binarios EPContext precompilados en el NPU Hexagon. Los pesos FP32 legacy no se han eliminado del repositorio.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto), segun la etiqueta `qwen3_asr` y el rol del encoder.
- Ejecucion optimizada en multiples backends: CUDA, DirectML, TensorRT y NPU Hexagon HTP.
- Cuantizacion adaptativa con seleccion automatica de artefacto segun GPU, SoC o CPU.
- Encoder en fp16 con calidad practicamente identica a FP32 (coseno 0.999999, SNR 59.63 dB).
- Soporte de binarios EPContext para despliegue en NPU Qualcomm.
- Capacidades de tool calling, agentes, vision o modo thinking: no disponibles en la informacion publica.
- Cobertura multilingue: no disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en servidores con GPU NVIDIA: se desplegaria el artefacto `int8_qdq` o `fp8_e4m3fn` con TensorRT EP para maximizar throughput en Ampere o Ada/Blackwell.
- Subtitulado en tiempo real en estaciones de trabajo Windows: el artefacto `fp16` con DirectML permite ejecutar el encoder en GPUs integradas o discretas sin CUDA.
- Notas de voz en aplicaciones moviles con NPU Qualcomm: los binarios `w4a16_qnn_ctx` o `w8a16_qnn_ctx` estan precompilados para Hexagon HTP, reduciendo consumo energetico.
- Pipelines de transcripcion en CPU sin GPU: la politica de enrutado selecciona `int4_w4a16_nbits` o `int8` en CPU SIMD, adecuado para servidores sin acelerador.
- Procesamiento por lotes de archivos de audio en entornos con VRAM limitada (<= 8 GB): `int4_w4a16_nbits` con CUDA EP reduce la huella de memoria.
- Integracion en herramientas de diarizacion de hablantes: el tag `diarize` y el ecosistema del mismo nombre sugieren uso combinado con segmentacion de hablantes para actas y analisis de conversaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica objetiva es la fidelidad de la cuantizacion del encoder fp16 frente a FP32:

| Artefacto | Precision | Coseno vs FP32 | SNR (dB) | Tamano |
|---|---|---|---|---|
| `audio_encoder.fp16.onnx` | fp16 | 0.999999 | 59.63 | 606.0 MiB |

No hay datos de WER, MMLU, HumanEval ni latencia/throughput publicados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el encoder fp16 ocupa 606 MiB y el repo completo pesa 9.4 GB (incluye pesos FP32 legacy y variantes cuantizadas).
- GPU NVIDIA: Turing/Ampere (SM 7.5-8.6) con `int8_qdq` o `int4_w4a16_nbits`; Ada/Blackwell (SM >= 8.9) con `fp8_e4m3fn` o TensorRT.
- GPU con DirectML: cualquier GPU compatible con DirectX 12; se prefiere `int4_w4a16_nbits` o `fp16`.
- NPU: Qualcomm Hexagon HTP con binarios EPContext `w4a16_qnn_ctx`/`w8a16_qnn_ctx`.
- CPU: ejecucion SIMD con `int4_w4a16_nbits` o `int8`.
- Cabe en GPU de consumo: si, dado el tamano del encoder (606 MiB en fp16) y las variantes int4/int8; el requisito minimo documentado es SM >= 7.5 (por ejemplo, GTX 16xx o superior).
- Despliegue: `onnxruntime` con los execution providers CUDA, TensorRT, DirectML o QNN; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion publica no identifica el modelo base con suficiente detalle (parametros, contexto, licencia) ni ofrece alternativas comparables dentro del ecosistema `diarize`.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial sin verificacion adicional.
- No se especifican idiomas soportados ni calidad por idioma.
- No hay datos de WER ni evaluaciones de robustez (ruido, acentos, audio telefónico).
- El repositorio conserva pesos FP32 legacy, lo que infla el tamano a 9.4 GB y puede confundir en el despliegue.
- La seleccion automatica de artefactos depende del manifiesto `quant_manifest.json` y de la herramienta `diarize`; un uso manual de `onnxruntime` requiere elegir el artefacto correcto segun el hardware.
- Riesgo de alucinacion y sesgos: no documentados, pero aplicables a cualquier modelo ASR en dominios no vistos.
- Solo hay un artefacto documentado en la tabla de cuantizacion (`audio_encoder.fp16.onnx`); el resto de variantes se mencionan en la politica pero no se detallan con metricas.
- Fecha de creacion y actualizacion (2026) y bajo numero de descargas (30) indican un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/ishiki-asr-1.0-ventral-onnx
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
