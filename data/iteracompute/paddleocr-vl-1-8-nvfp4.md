# IteraCompute/PaddleOCR-VL-1.8-NVFP4

## Resumen

PaddleOCR-VL-1.8-NVFP4 es una cuantización de 4 bits en formato NVFP4 del modelo PaddlePaddle/PaddleOCR-VL-1.8, publicada por IteraCompute. El modelo base es un sistema de OCR y comprensión de documentos (image-text-to-text) desarrollado por PaddlePaddle, y esta versión comprimida reduce el checkpoint de 1,79 GiB en BF16 a 1,44 GiB, un 19,1 % menos, manteniendo intactos en BF16 el codificador visual completo, el proyector multimodal, los embeddings y la cabeza de salida.

La cuantización se aplica únicamente a las 126 matrices lineales del decodificador de lenguaje, con un SQNR medio de reconstrucción de 20,472 dB (mínimo 20,41 dB, RMSE relativo aproximado del 9,47 %). El resultado es un modelo de menos de mil millones de parámetros totales (958.588.736 según los safetensors) pensado para despliegue de alta concurrencia en tareas de OCR documental sobre GPUs Blackwell con soporte nativo de FP4.

La relevancia de esta ficha radica en que combina un modelo de OCR especializado con un formato de cuantización de última generación empaquetado para vLLM mediante compressed-tensors, lo que permite servir cargas de trabajo de digitalización documental con una huella de memoria muy reducida. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder visual + proyector MLP + decodificador de lenguaje), según tags `paddleocr_vl` |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales compartidas FP32); resto de subsistemas en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); 1 shard, 872 tensores |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un sistema de visión-lenguaje para reconocimiento y comprensión de documentos. La arquitectura, según los tags y la model card, consta de un codificador visual (`visual.vision_model.*`), un proyector multimodal (`mlp_AR.*`) y un decodificador de lenguaje con 126 matrices lineales cuantificables. Esta versión NVFP4 mantiene el codificador visual, el proyector, los embeddings, la cabeza de salida y las capas de normalización en BF16 nativo, y solo comprime las capas lineales del decodificador de lenguaje.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta publicación es la cuantización NVFP4 con escalas globales compartidas compatibles con vLLM, que reduce el tamaño del checkpoint un 19,1 % respecto a BF16 con un SQNR medio de 20,472 dB en la reconstrucción de las matrices lineales.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Comprensión de documentos con salida texto-a-texto a partir de imagen (pipeline `image-text-to-text`).
- Conversación multimodal (tag `conversational`).
- Procesamiento de documentos de alta concurrencia gracias a la reducción de memoria del checkpoint.
- Despliegue optimizado en vLLM con cuantización `compressed-tensors`.
- Inferencia en GPUs Blackwell con soporte nativo de FP4.
- No se ha documentado en la información disponible soporte de tool calling, agentes, modo de razonamiento extendido, audio ni otras modalidades adicionales.

## Casos de uso

- Digitalización masiva de documentos: el modelo puede procesar lotes de imágenes de facturas, formularios y contratos en un pipeline de OCR, y la reducción de memoria del checkpoint NVFP4 permite mayor concurrencia por GPU.
- Extracción de texto en archivos históricos: adecuado para escanear colecciones de documentos con un modelo especializado en reconocimiento visual, sirviendo la versión cuantizada para abaratar el coste por página.
- Automatización de entrada de datos en back office: integración en flujos que convierten imágenes de documentos en texto estructurado, con despliegue en vLLM y cuantización de 4 bits para reducir requisitos de VRAM.
- Procesamiento en el borde con GPUs de consumo: al ocupar 1,44 GiB el checkpoint, puede caber en GPUs consumer con memoria limitada, habilitando OCR local en entornos con restricciones de privacidad.
- Servicio de OCR como API interna: servir el modelo con `vllm serve` y la cuantización `compressed-tensors` para atender peticiones de múltiples aplicaciones internas con una sola instancia.
- Investigación en cuantización: usar esta versión como referencia para estudiar el impacto de NVFP4 en tareas de OCR comparándola con el modelo base BF16 y con la variante MXFP4 gemela.
- Evaluación de pipelines documentales: al conservar el codificador visual en BF16, sirve para medir cuánto degrada la cuantización del decodificador en la calidad final del OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas de cuantización: SQNR medio de reconstrucción lineal de 20,472 dB (mínimo 20,41 dB, RMSE relativo aproximado del 9,47 %), tamaño del checkpoint de 1,44 GiB frente a 1,79 GiB en BF16 (-19,1 %), 126 matrices lineales cuantizadas (0,13 GiB) y 1,31 GiB de subsistemas protegidos en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,44 GiB; con overhead de activaciones y caché KV, se estima un uso de VRAM del orden de 2 a 4 GB, aunque no se dispone de cifras oficiales.
- GPUs recomendadas: GPUs Blackwell con soporte nativo de FP4 para aprovechar el formato NVFP4; también puede ejecutarse en otras GPUs compatibles con vLLM y `compressed-tensors`.
- Cabe en GPU consumer: sí, por el reducido tamaño del checkpoint, aunque el soporte de FP4 depende de la generación de GPU.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --trust-remote-code`; no se ha documentado soporte para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/PaddleOCR-VL-1.8-NVFP4 | 958.588.736 | no disponible | NVFP4 + BF16 (compressed-tensors) | Apache 2.0 | Cuantización 4 bits, checkpoint 1,44 GiB |
| IteraCompute/PaddleOCR-VL-1.8-MXFP4 | no disponible | no disponible | MXFP4 | Apache 2.0 | Variante gemela en formato OCP MXFP4 |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar, 1,79 GiB |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce un error de reconstrucción con SQNR medio de 20,472 dB y RMSE relativo aproximado del 9,47 % en las capas lineales del decodificador; puede degradar ligeramente la calidad del OCR frente al modelo base BF16.
- El formato NVFP4 requiere hardware y software compatibles; el rendimiento óptimo depende de GPUs Blackwell y de vLLM con soporte de `compressed-tensors`.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código personalizado del repositorio.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base PaddlePaddle/PaddleOCR-VL-1.8 antes de un despliegue comercial.
- No se han publicado benchmarks de calidad OCR para esta versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-NVFP4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante MXFP4 gemela: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-MXFP4
- Colección HF de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
