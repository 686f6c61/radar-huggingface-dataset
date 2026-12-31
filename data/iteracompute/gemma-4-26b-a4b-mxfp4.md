# IteraCompute/gemma-4-26B-A4B-MXFP4

## Resumen

IteraCompute/gemma-4-26B-A4B-MXFP4 es una cuantización en formato OCP MXFP4 (W4A16, escalas de grupo E8M0 con tamaño de grupo 32) del modelo google/gemma-4-26B-A4B, un modelo vision-language MoE disperso con 128 expertos y 4B parámetros activos por token. La publica IteraCompute, un estudio que distribuye cuantizaciones reproducibles en formatos NVFP4, MXFP4 y FP8 orientadas a despliegue en GPUs Blackwell y ROCm, manteniendo la licencia Apache 2.0 heredada del modelo base.

El problema que resuelve es el del coste de despliegue: el checkpoint BF16 original ocupa 48,07 GiB (51,61 GB) y exige una GPU de 80 GB, mientras que esta versión reduce el artefacto a 14,58 GiB (15,65 GB) —una reducción del 69,7 %— repartidos en 4 shards, de modo que entra en una única GPU de 24 GB como RTX 3090, RTX 4090 o L4. Lo hace cuantizando 7.885 matrices lineales del decodificador y de los expertos MoE (12,11 GiB empaquetados) y dejando intactos en BF16 nativo 2,46 GiB de pesos críticos: la torre de visión, el puente multimodal, todos los routers MoE, los layer_scalar, las embeddings y las normalizaciones.

Es relevante porque combina dos cosas difíciles de mantener a la vez en una cuantización agresiva: por un lado, la precisión estructural del enrutado MoE de 128 expertos; por otro, la fidelidad del encoder de visión, que suele degradarse en cuantizaciones de solo-pesos. La model card reporta una SQNR de reconstrucción de pesos de 19,009 dB de media (mínimo 18,28 dB, equivalente a un RMSE del 11,21 %), medida sobre 1.278 tensores de salida frente a la revisión fijada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (128 expertos, top-k no detallado) multimodal vision-language; decodificador con routers por capa (30 MoE routers) y torre de visión |
| Parámetros totales | 26B (según denominación del modelo base; recuento sin verificar en el repo) |
| Parámetros activos | 4B por token |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se declara explícitamente en la documentación) |
| Tipos de cuantización | OCP MXFP4 (E2M1, W4A16, grupo de 32, escalas E8M0 power-of-2); pesos críticos y visión en BF16 nativo |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 4 shards, 15,7 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso multimodal de 128 expertos con 4B parámetros activos por token y unos 26B totales, con una torre de visión y una proyección de embeddings de visión (`model.embed_vision.embedding_projection`) que conectan la entrada de imagen con el decodificador. Cada capa MoE tiene su router (`router.proj`, `router.scale`, `router.per_expert_scale`) y escalas por capa (`layer_scalar`). La cuantización de IteraCompute afecta a 7.885 matrices lineales del decodificador y de los expertos, y protege en BF16 la totalidad de la torre de visión, el puente multimodal, los routers, las embeddings y las normas.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineamiento: la model card es un README de cuantización, no del modelo upstream. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal. Lo que sí documenta la ficha es la metodología de verificación: SHA256SUMS bit-exacto, comprobación de divisibilidad de grupos, formas de doble escala y E8M0, y ausencia de NaN/Inf, con SQNR de reconstrucción de pesos de 19,009 dB de media (mínimo 18,28 dB, RMSE equivalente del 11,21 %) frente a google/gemma-4-26B-A4B@24548b62.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, acepta imagen y texto de entrada.
- Comprensión de imágenes mediante torre de visión mantenida en BF16 nativo, lo que preserva la calidad visual frente a cuantizaciones completas.
- Enrutado disperso con 128 expertos y 4B parámetros activos, pensado para abaratar el coste por token frente a un modelo denso de 26B.
- Capacidades multilingües declaradas: inglés, chino y etiqueta multilingüe.
- Compatibilidad de despliegue con vLLM (formato `compressed-tensors` estándar, `mxfp4-pack-quantized`).
- No figura soporte explícito de tool calling, function calling, agentes, modo de razonamiento con etiquetas think ni modalidad de audio en la información disponible.

## Casos de uso

- Despliegue en una sola GPU de 24 GB: el artefacto de 14,58 GiB permite servir un MoE de 26B totales con 4B activos en RTX 3090, RTX 4090 o L4, escenario imposible para el BF16 de 48,07 GiB.
- Atención al cliente con contexto de 32K: conversaciones multi-turno con historial largo y documentos adjuntos, aprovechando la ventana de 32.768 tokens configurada en el ejemplo de vLLM.
- Análisis de documentos e imágenes en back office: extracción de campos de facturas, albaranes o capturas, usando el pipeline image-text-to-text con la torre de visión intacta en BF16.
- Asistentes técnicos sobre código y documentación en inglés y chino: el modelo base es generalista y multilingüe; la cuantización W4A16 mantiene el coste por token bajo gracias a los 4B activos.
- Prototipado e investigación con presupuesto reducido: la cuantización permite validar pipelines antes de comprar acceso a una A100/H100 de 80 GB, con una pérdida de señal de pesos medida del 11,21 % de RMSE.
- Servidores con ROCm o Blackwell: el formato OCP MXFP4 con escalas E8M0 es estándar y está soportado por `compressed-tensors` en vLLM, lo que facilita portabilidad entre NVIDIA Blackwell y AMD ROCm.
- Evaluación comparativa de cuantizaciones: el repo incluye la edición NVFP4 y un notebook de reproducción en Colab, útil para medir el impacto de MXFP4 frente a NVFP4 en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El `model-index` de la model card está vacío: únicamente contiene el nombre del modelo sin entradas de resultados. El único dato numérico de calidad es la SQNR de reconstrucción de pesos (19,009 dB de media, mínimo 18,28 dB, RMSE equivalente del 11,21 %), que no es un benchmark de tarea sino una métrica de fidelidad de cuantización; la propia model card advierte que la validación de calidad en servido GPU es distinta de esa SQNR.

## Requisitos de hardware

- VRAM estimada: el artefacto medida es de 14,58 GiB (15,65 GB) en 4 shards; la model card indica que el despliegue completo ocupa aproximadamente 16-17 GiB, dando margen para KV cache y activaciones en 24 GB.
- GPU mínima: una GPU de 24 GB, según el autor (RTX 3090, RTX 4090, L4); el BF16 original requiere una GPU de 80 GB (A100/H100).
- Compatibilidad de arquitectura: el formato W4A16 MXFP4 está orientado a Blackwell y AMD ROCm; no se detalla el soporte en generaciones Ampere/Ada en la documentación.
- Opciones de despliegue: vLLM ≥ 0.8.5 con transformers ≥ 4.51.0 y `compressed-tensors`, con `--dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Disponibilidad |
|---|---|---|---|---|
| IteraCompute/gemma-4-26B-A4B-MXFP4 | 26B totales, 4B activos | 32.768 (en ejemplo de vLLM) | MXFP4 `compressed-tensors`, 14,58 GiB, Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la ficha |
| google/gemma-4-26B-A4B (base) | 26B totales, 4B activos | no disponible | BF16 nativo, 48,07 GiB, Apache 2.0 | Hugging Face (upstream oficial) |
| IteraCompute/gemma-4-26B-A4B-NVFP4 | 26B totales, 4B activos | no disponible | NVFP4, Apache 2.0 | Hugging Face (misma colección del autor) |
| Otras cuantizaciones del mismo base (FP8 u otras) | 26B totales, 4B activos | no disponible | FP8 / no disponible | Colección de 174 modelos de IteraCompute en Hugging Face |

La comparativa se limita a variantes del mismo modelo base, porque en la información proporcionada no hay alternativas externas de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Los benchmarks de tarea están vacíos: no hay evidencia publicada de MMLU, HumanEval, GSM8K ni similares para esta cuantización; la SQNR de pesos no predice el rendimiento en tareas.
- La propia model card separa la calidad de reconstrucción de pesos de la validación de calidad en servido GPU, de modo que el rendimiento real en producción debe medirse.
- La cuantización es de solo pesos (W4A16), con grupos de 32 y escalas E8M0; la pérdida medida es de 11,21 % de RMSE, no despreciable, y puede afectar a tareas sensibles a precisión numérica.
- El soporte de MXFP4 en vLLM está atado a Blackwell y ROCm por el perfil W4A16; en otras arquitecturas el servido puede no funcionar o requerir rutas alternativas no documentadas.
- La longitud de contexto no se declara de forma explícita en la documentación: los 32.768 tokens proceden del comando de ejemplo de vLLM y deben verificarse contra la configuración del modelo base.
- El recuento de parámetros está marcado como sin verificar en la información del repositorio; no se debe inferir el tamaño de pesos ni la VRAM a partir de ese dato.
- Repo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de uso en producción.
- Licencia Apache 2.0 heredada del upstream, permisiva para uso comercial; conviene revisar los términos de uso de Gemma que el modelo base pueda tener asociados, aunque en la documentación proporcionada solo consta Apache 2.0.
- No hay información sobre sesgos del modelo base, composición del dataset ni riesgos de alucinación específicos; aplica lo que documente google/gemma-4-26B-A4B.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-MXFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Edición NVFP4: https://huggingface.co/IteraCompute/gemma-4-26B-A4B-NVFP4
- Colección de cuantizaciones NVFP4, MXFP4 y FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Organización IteraCompute en Hugging Face: https://huggingface.co/IteraCompute
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/64_colab_gemma_4_26b_a4b_nvfp4_mxfp4.ipynb
- Sitio del autor: https://iteracompute.com/
- Listado de modelos del autor: https://iteracompute.com/models/
- `compressed-tensors` (vLLM): https://github.com/vllm-project/compressed-tensors
- IteraBot Desktop: https://iteracompute.com/harness/
