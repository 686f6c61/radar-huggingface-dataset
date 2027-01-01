# IteraCompute/Molmo3-4B-NVFP4

## Resumen

Molmo3-4B-NVFP4 es una cuantización de pesos en formato NVFP4 (compressed-tensors) del modelo multimodal allenai/Molmo3-4B, publicada por IteraCompute. El modelo base pertenece a Allen Institute for AI (Ai2) y es una variante de 4.000 millones de parámetros de la familia Molmo3, orientada a tareas image-text-to-text con capacidades de grounding (localización de puntos y regiones en imágenes). La cuantización reduce el peso del repositorio de 18,16 GiB en BF16 a 6,53 GiB, una reducción del 64,0 %, manteniendo sin comprimir los módulos sensibles (conector multimodal, visión, cabezas de localización, LayerNorm, embeddings).

El problema que resuelve es permitir la inferencia de un VLM de 4B con capacidades de grounding en GPUs de consumo de 8-12 GB, donde el modelo original en BF16 no cabe. La cuantización es weight-only (W4A16), de modo que los pesos se almacenan en FP4 con escalas de bloque y la activación se ejecuta en FP16/BF16. Es relevante porque no existían versiones NVFP4, MXFP4 ni FP8 previas del modelo upstream en Hugging Face en el momento de la publicación.

La desaparecida actividad del repositorio (0 descargas, 0 likes, creado el 2027-01-01) indica que es una publicación reciente. El modelo soporta inglés y chino, hereda la licencia Apache-2.0 del modelo base y está pensado para despliegue con vLLM y compressed-tensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Molmo3ForConditionalGeneration) con torre de visión, subpatch convolutions, conector multimodal y cabezas de grounding |
| Parametros totales | 4B (según denominación del modelo base); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (configurado en ejemplo de despliegue con vLLM); contexto máximo no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16): pesos FP4 E2M1, escala de bloque FP8 E4M3 con grupo de 16 y escala global FP32; compatible con Marlin/Blackwell |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, compressed-tensors), 6,53 GiB / 7,01 GB en disco |

## Arquitectura y entrenamiento

El modelo base es allenai/Molmo3-4B, un VLM de generación condicionada a imagen y texto con arquitectura Molmo3ForConditionalGeneration. Incluye torre de visión, módulo conector multimodal, subpatch convolutions y cabezas de localización de puntos y máscaras (grounding). El modelo cuantizado conserva en BF16/FP32 las siguientes partes críticas: embeddings, torre de visión, conector multimodal, subpatch conv, cabezas de localización y máscara, y todas las LayerNorm/RMSNorm. Solo se cuantizan 144 matrices lineales (1,90 GiB en empaquetado FP4).

La cuantización se realizó con compressed-tensors y se verificó offline mediante auditoría de integridad (SHA256SUMS, divisibilidad de grupos, formas de los tensores de escala, cero valores NaN/Inf). La SQNR media de reconstrucción de pesos medida es de 20,454 dB (mínimo 20,42 dB, RMSE equivalente del 9,49 %) sobre 1.021 tensores de salida frente a la revisión fijada allenai/Molmo3-4B@5df8da1a. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto condicionada a imagen (image-text-to-text) y conversación multimodal.
- Grounding visual: localización de puntos y regiones en imágenes, gracias a la preservación en BF16 de las cabezas correspondientes.
- Razonamiento multimodal y respuesta a preguntas sobre imágenes.
- Procesamiento de entradas de texto e imagen combinadas en contexto de hasta 16.384 tokens.
- Capacidades multilingües limitadas a inglés y chino.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se dispone de información sobre tool calling, function calling, modo agente o modo thinking en la información proporcionada.

## Casos de uso

- Asistente de accesibilidad: describir imágenes y señalar objetos concretos mediante las cabezas de grounding, útil para aplicaciones que generan descripciones con referencias espaciales. La preservación en BF16 de las cabezas de localización asegura la precisión del pointing.
- Inspección de imágenes en placas de trabajo: el modelo en FP4 cabe en una RTX 4060 Ti o RTX 4070 y permite análisis rápido de imágenes de campo con menos de 12 GB de VRAM.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto de 16.384 tokens y entrada de imágenes (capturas, fotos de producto); el peso reducido permite co-despliegue con otros servicios en una sola GPU.
- Análisis de documentos escaneados en chino e inglés: detección de regiones relevantes y preguntas sobre documentos con anotaciones de localización.
- Prototipado en investigación de VLMs: evaluación rápida de quantization effects con licencia Apache-2.0 y sin restricciones comerciales.
- Clasificación y etiquetado asistido de imágenes: descripción + coordenadas de objetos como preetiquetado en pipelines de anotación.
- Despliegue en servidores con vLLM y GPUs L4/A10 (24 GB): el modelo cuantizado consume 6,53 GiB, dejando margen para KV cache en batches concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara que no existe afirmación de precisión a nivel de tarea más allá del modelo upstream; solo se reporta SQNR de reconstrucción de pesos (20,454 dB medio). Los benchmark del modelo base (allenai/Molmo3-4B) no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,53 GiB de pesos + overhead de KV cache y runtime; el despliegue con vLLM se configura con gpu-memory-utilization 0.90 y max-model-len 16384.
- GPU objetivo declarada: 1x GPU de consumo de 8-12 GB.
- Cabe en GPUs de consumo: RTX 4060 Ti 16 GB, RTX 4070 12 GB, RTX 4080, RTX 4090 24 GB.
- Formatos compatibles: W4A16 con kernels Marlin y Blackwell FP4; requiere vLLM >= 0.8.5, transformers >= 4.53.0 y compressed-tensors.
- Opciones de despliegue: vLLM (recomendado, `vllm serve IteraCompute/Molmo3-4B-NVFP4 --dtype bfloat16 --max-model-len 16384`), API de IteraCompute para uso sin GPU local.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|
| IteraCompute/Molmo3-4B-NVFP4 | 4B | NVFP4 W4A16 | compressed-tensors safetensors | 16.384 (config. despliegue) | Apache-2.0 | Disponible |
| IteraCompute/Molmo3-4B-MXFP4 | 4B | MXFP4 | compressed-tensors | no disponible | Apache-2.0 | Disponible |
| allenai/Molmo3-4B (BF16) | 4B | Sin cuantizar | safetensors BF16 | no disponible | Apache-2.0 | Disponible |

Las versiones MXFP4 y FP8 previas del modelo no existían en Hugging Face según la model card. Otros VLM alternativos de 4B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización solo se ha verificado mediante SQNR de reconstrucción de pesos y comprobaciones estructurales; no hay evaluación de precisión a nivel de tarea. Ejecutar benchmarks propios antes de producción.
- Riesgo de degradación en tareas de grounding fino o reconocimiento de texto en imagen, no cuantificado.
- Riesgo de alucinación inherente al modelo base, no evaluado en la versión cuantizada.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está verificado.
- La model card indica "8-bit" en los tags, una inconsistencia con el formato NVFP4 declarado; debe confirmarse la configuración de carga en compressed-tensors.
- Licencia Apache-2.0 permite uso comercial; sin restricciones adicionales declaradas por IteraCompute.
- El repositorio tiene 0 descargas y 0 likes, por lo que el soporte de la comunidad y la verificación independiente son inexistentes por el momento.
- Requiere vLLM reciente y kernels adecuados (Marlin o Blackwell); hardware no soportado puede dar fallos de carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Molmo3-4B-NVFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-4B
- Revisión fijada del modelo base: https://huggingface.co/allenai/Molmo3-4B/tree/5df8da1a719944671ebdae201991efdde512662c
- Edición MXFP4: https://huggingface.co/IteraCompute/Molmo3-4B-MXFP4
- Colección IteraCompute: https://huggingface.co/IteraCompute/collections
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
