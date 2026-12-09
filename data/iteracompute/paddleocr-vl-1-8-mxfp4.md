# IteraCompute/PaddleOCR-VL-1.8-MXFP4

## Resumen

PaddleOCR-VL-1.8-MXFP4 es una cuantización de 4 bits en formato OCP MXFP4 del modelo PaddleOCR-VL-1.8, un modelo visual-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos desarrollado por PaddlePaddle. La versión cuantizada la publica IteraCompute, un proyecto que genera variantes de pesos comprimidos para inferencia eficiente en hardware diverso.

El modelo original resuelve tareas de extracción de texto y estructura de documentos (image-text-to-text), y esta variante reduce el peso total del checkpoint de 1,79 GiB a 1,44 GiB (un -19,5 % frente a BF16), manteniendo en BF16 nativo los subsistemas críticos para la percepción visual: el codificador visual (`visual.vision_model.*`), las proyecciones `mlp_AR.*`, los embeddings, el `lm_head` y las capas de normalización. Solo se cuantizan las 126 matrices lineales del componente de lenguaje.

La relevancia de esta ficha radica en que permite desplegar un OCR-VL de ~958 millones de parámetros en GPUs de consumo y en entornos ROCm con vLLM, sin sacrificar la fidelidad del encoder visual, que es donde se concentra la calidad del reconocimiento. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visual-lenguaje (image-text-to-text) basado en PaddleOCR-VL; codificador visual + componente de lenguaje con proyecciones `mlp_AR` |
| Parametros totales | 958.588.736 (~0,96 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (`group_size=32`, escalas E8M0 con 3 candidatos MSE); resto de subsistemas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `mxfp4-pack-quantized`), 1 shard, 746 tensores |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un sistema visual-lenguaje orientado a OCR y document AI: combina un codificador de imagen con un componente de lenguaje que genera la transcripción y la estructura del documento. La variante MXFP4 no reentrena el modelo; aplica cuantización post-entrenamiento sobre el checkpoint BF16 original (commit `104b2c07`), conservando intactos el encoder visual, las proyecciones `mlp_AR`, los embeddings, el `lm_head` y las normas.

La innovación técnica de esta exportación es el esquema de cuantización: formato OCP MXFP4 con `group_size=32` y escalas E8M0 seleccionadas por error cuadrático medio entre tres candidatos. Se cuantizan 126 matrices lineales del componente de lenguaje (0,13 GiB en total) mientras que 1,31 GiB permanecen en BF16 nativo. La reconstrucción lineal media alcanza 18,927 dB de SQNR (mínimo 18,30 dB, ~11,31 % de RMSE relativo). El paquete incluye verificación `SHA256SUMS`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Comprensión de documentos y extracción de estructura (image-text-to-text).
- Generación de texto conversacional a partir de imágenes de entrada.
- Procesamiento de documentos de varias páginas o regiones, sujeto a la ventana de contexto del modelo base (no disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Digitalización masiva de facturas y albaranes: el modelo transcribe y estructura campos de documentos escaneados; la cuantización reduce el coste por GPU en pipelines de alto volumen.
- Extracción de tablas de informes financieros: al conservar el encoder visual en BF16, mantiene la fidelidad de lectura de tablas complejas mientras el componente de lenguaje genera la estructura.
- Procesamiento de formularios en atención al cliente: integración en un servicio vLLM que recibe imágenes de documentos y devuelve texto estructurado en tiempo real.
- Enriquecimiento de archivos históricos: OCR sobre corpus de documentos digitalizados con despliegue en GPUs de consumo (RTX 30/40) o AMD ROCm, gracias al formato MXFP4.
- Automatización de back-office en ROCm: despliegue en clústeres AMD con vLLM usando `--quantization compressed-tensors`, evitando GPUs NVIDIA.
- Preprocesado para RAG documental: conversión de PDFs e imágenes a texto estructurado antes de indexar en un sistema de recuperación, con menor huella de memoria (1,44 GiB de pesos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, precisión OCR) en la información disponible. El único dato de rendimiento publicado es la métrica de reconstrucción de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 18,927 dB |
| SQNR minimo | 18,30 dB |
| RMSE relativo aproximado | 11,31 % |
| Reduccion de tamano vs BF16 | -19,5 % (1,79 GiB → 1,44 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,44 GiB; con overhead de activaciones y caché KV, un despliegue típico requiere del orden de 3-6 GiB, aunque el valor exacto no está publicado.
- GPU recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), RTX 30/40 y A100/H100 vía kernels Marlin, y GPUs AMD con ROCm.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores con margen amplio.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --trust-remote-code`; otros backends (llama.cpp, Ollama, TGI) no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-MXFP4 (este) | ~0,96 B | no disponible | MXFP4 (4 bits) | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.8 (BF16) | ~0,96 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| PaddleOCR-VL-1.8-NVFP4 (IteraCompute) | ~0,96 B | no disponible | NVFP4 (4 bits) | Apache 2.0 | Hugging Face |

La comparación con otros OCR-VL de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción de ~11,31 % de RMSE relativo en las matrices lineales del componente de lenguaje; puede degradar ligeramente la calidad de generación frente al BF16.
- El formato MXFP4 requiere kernels compatibles (Blackwell, Marlin en RTX 30/40/A100/H100, ROCm); en hardware sin soporte puede no ejecutarse o caer a rutas lentas.
- Requiere `--trust-remote-code` en vLLM por el código personalizado del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; en OCR conviene validar la transcripción en documentos críticos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; verificar el comportamiento multilingüe antes de producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (PaddleOCR).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-MXFP4
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Variante NVFP4 gemela: https://huggingface.co/IteraCompute/PaddleOCR-VL-1.8-NVFP4
- Colección de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
