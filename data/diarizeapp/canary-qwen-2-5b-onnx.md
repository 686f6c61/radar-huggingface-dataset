# diarizeapp/canary-qwen-2.5b-onnx

## Resumen

`diarizeapp/canary-qwen-2.5b-onnx` es un repositorio de artefactos ONNX optimizados para hardware del modelo `diarizeapp/canary-qwen-2.5b`, distribuidos por el proyecto `diarize`. No se trata de un modelo entrenado desde cero por este autor, sino de una conversion a formato ONNX con cuantizacion selectiva por hardware, pensada para su uso mediante el enrutado automatico de la libreria `diarize` sobre `onnxruntime`.

El repositorio incluye un manifiesto `quant_manifest.json` (schema v1) que describe los artefactos disponibles, sus precisiones, los execution providers (EP) objetivo y las metricas de fidelidad respecto a los pesos FP32 originales. En la version documentada solo se lista un artefacto: `audio_encoder.fp16.onnx`, con rol `encoder`, precision FP16 y 1,53 GiB de tamano, destinado a CUDA, DirectML y TensorRT.

El interes del repositorio reside en la politica de auto-seleccion por hardware: en funcion de la arquitectura de GPU (SM de NVIDIA), la VRAM disponible o la presencia de NPU (Qualcomm Hexagon HTP), la libreria elige entre `fp8_e4m3fn`, `int4_w4a16_nbits`, `w8a16_nbits`, `int8_qdq` o binarios EPContext QNN. El nombre sugiere un componente de audio (probablemente encoder de un modelo de diarizacion basado en Qwen 2.5B), aunque la model card no documenta la arquitectura completa ni el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto ONNX de un encoder de audio; modelo base no documentado) |
| Parametros totales | no disponible (el nombre sugiere ~2.5B en el modelo base, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (artefacto publicado); politica de enrutado: fp8_e4m3fn, int4_w4a16_nbits, w8a16_nbits, int8_qdq, w4a16_qnn_ctx, w8a16_qnn_ctx |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (onnxruntime); FP32 legacy conservado segun manifiesto (`Legacy FP32 Weights Removed: no`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card solo describe el proceso de conversion y cuantizacion a ONNX, no el diseno del modelo original.

La innovacion tecnica documentada esta en la capa de despliegue: un manifiesto de cuantizacion con enrutado automatico por hardware. Para NVIDIA Ada/Blackwell (SM >= 8.9) con TensorRT EP se prefiere `fp8_e4m3fn`, con fallback a variantes de 4 y 8 bits; para Turing/Ampere (SM 7.5-8.6) se prefiere `int8_qdq` en TensorRT o `int4_w4a16_nbits`/`w8a16_nbits` cuando la VRAM es ajustada (<= 8 GB); para DirectML y CPU SIMD se usan variantes de 4/8 bits o fp16/int8; y para NPU Qualcomm Hexagon HTP se emplean binarios EPContext precompilados con pesos compartidos (`w4a16_qnn_ctx`/`w8a16_qnn_ctx`). El artefacto FP16 publicado reporta una similitud coseno de 0,999999 y un SNR de 57,99 dB frente a FP32, lo que indica una degradacion numerica practicamente despreciable en ese encoder.

## Capacidades

- El unico artefacto documentado es un encoder de audio (`audio_encoder.fp16.onnx`); no se documentan capacidades de generacion de texto, razonamiento, codigo o matematicas.
- La etiqueta `diarize` sugiere uso en diarizacion de hablantes (segmentacion y atribucion de voz), aunque la model card no lo confirma explicitamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- No se documentan modos especiales (thinking, vision, audio generativo).

## Casos de uso

- Diarizacion de reuniones: usar el encoder de audio como componente de extraccion de caracteristicas en un pipeline de separacion de hablantes, aprovechando la precision FP16 y la similitud coseno de 0,999999 frente a FP32.
- Despliegue en GPUs de consumo: el enrutado automatico selecciona `int4_w4a16_nbits` o `w8a16_nbits` cuando la VRAM es <= 8 GB, permitiendo ejecutar el encoder en tarjetas como RTX 3060/4060.
- Aceleracion en TensorRT: en GPUs Ada/Blackwell el sistema escoge `fp8_e4m3fn` para maximizar throughput en servidores con H100/L40S/RTX 4090.
- Inferencia en NPU movil: los binarios EPContext QNN (`w4a16_qnn_ctx`/`w8a16_qnn_ctx`) permiten desplegar el encoder en dispositivos con Qualcomm Hexagon HTP, como portatiles Snapdragon X o moviles de gama alta.
- Ejecucion en CPU sin GPU: la politica prefiere variantes de 4/8 bits o int8 para CPU SIMD, habilitando procesamiento en servidores sin acelerador.
- Procesamiento en DirectML (Windows): el enrutado soporta DmlExecutionProvider con fp16, util para aplicaciones de escritorio en Windows que necesiten diarizacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es de fidelidad de cuantizacion del encoder FP16: coseno 0,999999 y SNR 57,99 dB frente a FP32.

## Requisitos de hardware

- VRAM estimada para el encoder FP16: ~1,53 GiB de pesos, mas overhead de activaciones y runtime (no cuantificado en la informacion disponible).
- GPUs recomendadas segun la politica: NVIDIA Ada/Blackwell (SM >= 8.9) con TensorRT para fp8; Turing/Ampere (SM 7.5-8.6) para int8/int4.
- Cabe en GPU de consumo: si, en tarjetas con SM >= 7.5 y al menos ~2-4 GB de VRAM libre estimados para el encoder FP16 (cifra de VRAM total no confirmada).
- Opciones de despliegue: `onnxruntime` con CUDAExecutionProvider, DmlExecutionProvider, TensorrtExecutionProvider y QNN EPContext; la libreria `diarize` gestiona la seleccion automatica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el entrenamiento ni el pipeline del modelo base; solo describe los artefactos ONNX y la politica de cuantizacion.
- Solo se publica un artefacto (`audio_encoder.fp16.onnx`); las variantes int4/int8/fp8/QNN mencionadas en la politica de enrutado no aparecen listadas como artefactos disponibles en el repositorio.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el modelo base `diarizeapp/canary-qwen-2.5b`.
- Idiomas soportados no documentados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion.
- El nombre sugiere un componente de audio de un modelo Qwen 2.5B, pero esta asociacion no esta confirmada en la documentacion.
- Riesgo de sesgos y alucinacion: no evaluable con la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/canary-qwen-2.5b-onnx
- Modelo base referenciado en la model card: `diarizeapp/canary-qwen-2.5b` (sin URL directa en la informacion proporcionada)
- Manifiesto de cuantizacion: `quant_manifest.json` (schema v1, incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
