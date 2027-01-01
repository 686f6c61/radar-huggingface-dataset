# IteraCompute/DeepSeek-OCR-2-MXFP4

## Resumen

DeepSeek-OCR-2-MXFP4 es una cuantización en formato MXFP4 (mediante la librería `compressed-tensors`) del modelo DeepSeek-OCR-2 de segunda generación, publicada por IteraCompute. El modelo base es un VLM (vision-language model) especializado en OCR y comprensión de documentos, con arquitectura de codificador visual híbrido (SAM + Qwen2) acoplado a un decodificador MoE disperso. Esta variante reduce los pesos de 6,31 GiB (BF16) a 2,86 GiB, una compresión del 54,8 %, manteniendo en precisión nativa BF16/FP32 los módulos sensibles (SAM, codificador Qwen2, proyector, routers MoE, embeddings, lm_head y normas).

La relevancia de esta versión reside en que permite desplegar el modelo en una única GPU de 4-6 GB, algo imposible con los pesos originales en BF16. El formato MXFP4 (E2M1, grupo 32, escala de bloque E8M0) es compatible con el ecosistema estándar de `compressed-tensors` y con vLLM, lo que facilita su integración en pipelines de inferencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador MoE disperso con codificador visual híbrido SAM + Qwen2 y proyector (familia deepseek_vl_v2 / DeepseekOCR2ForCausalLM) |
| Parametros totales | No disponible (el autor advierte que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la configuración de ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | MXFP4 (OCP E2M1, grupo 32, escala de bloque E8M0) en 2.163 matrices lineales; módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 3,07 GB en disco (2,86 GiB) |

## Arquitectura y entrenamiento

Esta ficha describe una cuantización, no un entrenamiento nuevo. El modelo base DeepSeek-OCR-2 emplea la arquitectura de la familia `deepseek_vl_v2`: un codificador visual SAM junto a un codificador visual Qwen2 y un proyector que alimenta a un decodificador MoE disperso. Los pesos originales ocupan 6,31 GiB en BF16.

La versión MXFP4 aplica cuantización de pesos únicamente a 2.163 matrices lineales (1,25 GiB empaquetados), dejando intactos en BF16/FP32 1,61 GiB correspondientes a SAM (`model.sam_model.*`), el codificador Qwen2 (`model.qwen2_model.*`), el proyector, el `view_seperator`, los routers MoE, los embeddings, `lm_head` y las normas. La reconstrucción de pesos cuantizados reporta una SQNR media de 18,995 dB (mínima 18,70 dB, equivalente a RMSE del 11,23 %), medida offline sobre 4.870 tensores de salida frente a `deepseek-ai/DeepSeek-OCR-2@aaa02f38`. No se proporcionan detalles sobre los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni la existencia de RLHF/DPO.

## Capacidades

- OCR y comprensión de documentos: extracción de texto e imágenes en texto a partir de entradas imagen-texto (pipeline `image-text-to-text`).
- Codificación visual híbrida SAM + Qwen2 para segmentación y representación de documentos.
- Decodificador MoE con routing disperso.
- Uso como extractor de características (`feature-extraction`).
- Soporte multilingüe limitado a inglés (en) y chino (zh).
- Compatible con vLLM y `compressed-tensors` para inferencia de producción.
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni otras funcionalidades especiales.

## Casos de uso

- Digitalización masiva de archivos: el modelo procesa imágenes de documentos y devuelve texto estructurado; la cuantización MXFP4 permite ejecutarlo en GPU de 4-6 GB en servidores modestos.
- Extracción de datos de facturas y formularios: combinando OCR y comprensión visual, adecuado para pipelines de contabilidad en producción con una sola GPU.
- Procesamiento de documentos en chino e inglés: el soporte multilingüe de en/zh cubre casos de digitalización bilingüe.
- Servicio de OCR como API interna: desplegado con vLLM (`vllm serve`), con tamaño de contexto configurable hasta 16.384 tokens según el ejemplo de la model card.
- Integración en aplicaciones de escritorio: el tamaño reducido (2,86 GiB) facilita su inclusión en entornos con recursos limitados junto a asistentes de escritorio como los que promociona IteraCompute.
- Prototipado e investigación en VLM: la licencia Apache-2.0 y el formato estándar `compressed-tensors` permiten experimentar sin costes de licencia y con infraestructura accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` del repositorio declara una entrada sin resultados, y la model card indica explícitamente que no se afirma ningún resultado de precisión a nivel de tarea más allá del modelo base upstream. Como métrica interna de fidelidad de la cuantización, se reporta una SQNR media de 18,995 dB (mínima 18,70 dB, RMSE equivalente del 11,23 %).

## Requisitos de hardware

- VRAM estimada: 2,86 GiB de pesos más activaciones y overhead de runtime; objetivo declarado de 1 GPU de 4-6 GB.
- GPU recomendadas: Blackwell (W4A4), Ampere/Hopper con Marlin (W4A16) y AMD ROCm, según el soporte declarado de MXFP4.
- Cabe en GPU de consumo con 4-6 GB de VRAM o superior.
- Opciones de despliegue: vLLM (`vllm>=0.8.5`, `transformers>=4.53.0`, `compressed-tensors`); también carga con `trust_remote_code=True` en transformers para el código OCR personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2-MXFP4 (este) | No disponible | MXFP4 (compressed-tensors) | No disponible | Apache-2.0 | HF: IteraCompute/DeepSeek-OCR-2-MXFP4 |
| DeepSeek-OCR-2 (upstream) | No disponible | BF16 nativo (6,31 GiB) | No disponible | Apache-2.0 | HF: deepseek-ai/DeepSeek-OCR-2 |
| DeepSeek-OCR-2-NVFP4 | No disponible | NVFP4 (compressed-tensors) | No disponible | Apache-2.0 | HF: IteraCompute/DeepSeek-OCR-2-NVFP4 |

## Limitaciones y advertencias

- No se han publicado evaluaciones de precisión downstream; la fidelidad de la cuantización se limita a la SQNR reportada (18,995 dB), y la model card recomienda evaluar en el hardware y carga de trabajo objetivo antes de producción.
- Riesgo de degradación de calidad en OCR respecto al modelo BF16, no cuantificado en tareas reales.
- Idiomas limitados a inglés y chino; sin soporte documentado para otros idiomas.
- Sesgos y riesgo de alucinación no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial; no obstante, el código OCR personalizado requiere `trust_remote_code=True`.
- El modelo base puede contener sesgos inherentes a sus datos de entrenamiento, no analizados aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/DeepSeek-OCR-2-MXFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Edición NVFP4: https://huggingface.co/IteraCompute/DeepSeek-OCR-2-NVFP4
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma IteraCompute API: https://iteracompute.com/models/
- Asistente IteraBot: https://iteracompute.com/harness/
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
- Colección IteraCompute: https://huggingface.co/IteraCompute/collections
