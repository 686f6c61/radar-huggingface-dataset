# IteraCompute/OCC-4B-NVFP4

## Resumen

OCC-4B-NVFP4 es una cuantización de precisión NVFP4 (formato W4A16 empaquetado con la librería `compressed-tensors`) del modelo multimodal OCC-4B, desarrollado por occ-ai a partir de Qwen/Qwen3.5-4B. La publicación corre a cargo de IteraCompute, que distribuye esta variante con pesos en el formato estándar `nvfp4-pack-quantized` compatible con vLLM sobre GPU Ampere, Ada, Hopper y Blackwell. El objetivo es reducir la huella de memoria de 8,68 GiB en BF16 a 3,91 GiB (-55,0 %), permitiendo ejecutar el modelo completo en una única GPU de consumo de 6–8 GB.

El modelo conserva en BF16 nativo el codificador de visión (`model.visual.*`), los 15 tensores de decodificación especulativa (`mtp.*`), las compuertas del estado de DeltaNet (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`), los embeddings, `lm_head` y todas las normalizaciones: 2,04 GiB protegidos frente a 1,87 GiB de matrices lineales cuantizadas (200 matrices en 32 capas híbridas DeltaNet + atención completa). Es relevante porque permite desplegar un modelo multimodal con razonamiento y decodificación especulativa en hardware modesto, manteniendo los componentes sensibles a la precisión fuera de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrida DeltaNet (estado recurrente con compuertas) + atención completa, con codificador de visión y cabeza MTP (multi-token prediction); base Qwen3.5-4B |
| Parametros totales | No disponible (el autor no publica el recuento; el nombre del modelo indica variante de 4B sobre Qwen3.5-4B) |
| Parametros activos | No aplica (no es un MoE según la informacion disponible) |
| Longitud de contexto | La receta de lanzamiento en vLLM usa `--max-model-len 32768` (32 768 tokens); el contexto máximo del modelo base no está detallado |
| Tipos de cuantizacion | NVFP4 de dos niveles: `E2M1` en grupos de 16 con escala de bloque FP8 `E4M3` y escala global FP32; esquema W4A16 (pesos en 4 bits, activaciones en BF16); 8 bits de metadatos de escala; 200 matrices lineales del decodificador cuantizadas, resto en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe (etiqueta `multilingual` sin lista cerrada de idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors (1 shard, ~4,20 GB / 3,91 GiB) en `compressed-tensors` NVFP4; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base OCC-4B se apoya en Qwen3.5-4B y combina 32 capas híbridas: atención lineal recurrente mediante Gated DeltaNet (con compuertas de estado `A_log`, convolución `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`) y capas de atención completa. Incluye un codificador de visión con módulo de fusión (merger) para entrada imagen-texto y una cabeza de predicción multi-token (MTP) con 15 tensores para decodificación especulativa. Esta variante no reentrena el modelo: cuantiza a NVFP4 200 matrices de proyección lineal del decodificador (1,87 GiB empaquetados) y mantiene en BF16 2,04 GiB de componentes críticos, lo que da un artefacto de 3,91 GiB.

La cuantización se ajusta a la divisibilidad por grupos de 16 y a escalas duales (bloque FP8 + escala global FP32); las proyecciones hermanas comparten tensores `weight_global_scale` para una carga limpia en Marlin FP4 de vLLM. La integridad se verificó con sumas SHA256 (`SHA256SUMS`), ausencia de NaN/Inf y una auditoría previa. El autor informa de un SQNR medio de reconstrucción de pesos de 20,456 dB (mínimo 20,43 dB, equivalente a un RMSE del 9,49 %) medido sobre 1 138 tensores de salida frente a occ-ai/OCC-4B revisión `4dcad63a`. No se aportan datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) relativos al modelo base.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline `image-text-to-text`) con salida conversacional.
- Razonamiento: el modelo está etiquetado como `reasoning`; la model card no detalla si expone un modo de pensamiento explícito ni si emplea etiquetas think.
- Razonamiento multi-paso: soportado por la decodificación especulativa MTP (verificada y conservada en BF16) para acelerar generación autoregresiva.
- Procesamiento de imágenes mediante codificador de visión en BF16 nativo con módulo de fusión.
- Multilingüe: inglés, chino y soporte multilingüe declarado.
- Conversacional multi-turno.
- Compatibilidad con vLLM `compressed-tensors` NVFP4 (Marlin en Ampere/Ada/Hopper, kernels FP4 en Blackwell).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio o visión en vídeo.

## Casos de uso

- Análisis de documentos con imágenes en un servidor de gama media: en una GPU de 6–8 GB se puede servir con vLLM un modelo que recibe capturas de facturas o formularios y devuelve texto estructurado, con 32 768 tokens de ventana para documentos largos.
- Asistente de escritorio local: encaja en equipos con RTX 3060 / RTX 4060 o GPU de portátil, permite ejecutar el modelo completo offline sin depender de API en la nube.
- Conversaciones multilingües inglés-chino: el modelo declara soporte para en, zh y multilingüe, lo que cubre atención al cliente bilingüe con contexto de 32k tokens.
- Prototipado de pipelines multimodales: el formato safetensors más `compressed-tensors` permite cargar el modelo en transformers o vLLM sin conversión, útil para pruebas de investigación en laboratorios con presupuesto de VRAM reducido.
- Aceleración de inferencia con decodificación especulativa: al conservar los 15 tensores MTP, es posible activar generación especulativa en entornos de bajo VRAM donde un modelo multimodal BF16 de 8,68 GiB no cabría.
- Evaluación comparativa de esquemas de cuantización: sirve como referencia reproducible de NVFP4 W4A16 para medir degradación frente a BF16 a partir del SQNR publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card declara una entrada `OCC-4B-NVFP4` con lista de resultados vacía. La única métrica de calidad comunicada es el SQNR de reconstrucción de pesos de 20,456 dB (mínimo 20,43 dB, RMSE equivalente 9,49 %) sobre 1 138 tensores frente a occ-ai/OCC-4B.

## Requisitos de hardware

- VRAM estimada: el artefacto de pesos ocupa 3,91 GiB (4,20 GB). Con la caché KV en BF16 y margen de `--gpu-memory-utilization 0.90`, el autor indica un objetivo mínimo de 1 GPU de 6–8 GB, frente a 1 GPU de 12 GB para la versión BF16.
- GPU recomendadas: RTX 3060 y RTX 4060 para memoria justa; cualquier Ampere/Ada/Hopper/Blackwell con más de 8 GB ofrece margen para contexto de 32 768 tokens. Para kernels FP4 nativos, Blackwell.
- Sí cabe en GPU de consumo: RTX 3060, RTX 4060, GPU de portátil de 6–8 GB.
- Opciones de despliegue: vLLM >= 0.8.5 con `transformers>=4.51.0` y `compressed-tensors`, sirviendo con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño de pesos | Contexto | Licencia | Motor |
|---|---|---|---|---|---|
| IteraCompute/OCC-4B-NVFP4 | NVFP4 W4A16 (`compressed-tensors`) | 3,91 GiB / 4,20 GB | Hasta 32 768 tokens en la receta vLLM | Apache-2.0 | vLLM, transformers |
| occ-ai/OCC-4B (BF16) | BF16 nativo | 8,68 GiB / 9,32 GB, 5 shards | Igual que la variante NVFP4 | Apache-2.0 | transformers, vLLM |
| IteraCompute/OCC-4B-MXFP4 | MXFP4 (`compressed-tensors`) | No disponible en la información | No disponible | Apache-2.0 | vLLM |
| Qwen/Qwen3.5-4B (base) | No cuantizado | No disponible en la información | No disponible | No disponible en la información | transformers |

## Limitaciones y advertencias

- La cuantización introduce pérdida respecto a BF16: SQNR medio 20,456 dB, con un mínimo de 20,43 dB y RMSE equivalente de 9,49 % en reconstrucción de pesos; no se han medido degradaciones en tareas concretas.
- La cuantización solo cubre las 200 matrices lineales del decodificador; el modelo base no se ha reentrenado, por lo que hereda los sesgos y alucinaciones de OCC-4B y Qwen3.5-4B.
- El repositorio no tiene descargas ni likes y se publicó el 31 de diciembre de 2026: no existe validación de terceros reseñable en la información disponible.
- La longitud de contexto máxima real del modelo base no se documenta; los 32 768 tokens corresponden a la configuración de ejemplo de vLLM.
- La compatibilidad se limita a vLLM con `compressed-tensors` (>= 0.8.5) y transformers >= 4.51.0; no hay soporte documentado en llama.cpp, Ollama o TGI.
- Algunas proyecciones comparten escalas globales cofusionadas; modificaciones manuales de tensores o convertidores propios pueden romper la carga en vLLM.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales declaradas, heredada del modelo upstream.
- Los identificadores en inglés/chino y el soporte "multilingüe" no especifican idiomas adicionales, por lo que no hay garantía de calidad en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/OCC-4B-NVFP4
- Modelo base OCC-4B: https://huggingface.co/occ-ai/OCC-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Edición MXFP4: https://huggingface.co/IteraCompute/OCC-4B-MXFP4
- Repositorio `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/55_colab_occ_4b_nvfp4_mxfp4.ipynb
- Guía de cuantizaciones NVFP4/MXFP4/FP8 de IteraCompute: https://huggingface.co/IteraCompute
- Colección de modelos FP4 y FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- IteraCompute (sitio principal): https://iteracompute.com/
- IteraCompute API y catálogo de modelos: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Subprocessors de IteraCompute: https://platform.iteracompute.com/subprocessors/
- Prueba gratuita de API: https://iteracompute.com/free/
