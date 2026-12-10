# IteraCompute/Nanbeige4.3-3B-MXFP4

## Resumen

Nanbeige4.3-3B-MXFP4 es una cuantización en precisión mixta OCP MXFP4 del modelo base Nanbeige/Nanbeige4.3-3B, publicada por IteraCompute. El modelo base es un transformer compacto de aproximadamente 4.170 millones de parámetros (4,17 B) orientado a razonamiento y generación de texto bilingüe inglés-chino, desarrollado por Nanbeige. Esta versión cuantizada reduce el peso de los safetensors de 7,77 GiB a 3,46 GiB (un 55,5 % menos), lo que permite desplegarlo en GPU de consumo con 4-8 GB de VRAM.

La cuantización se aplica exclusivamente a las 154 matrices lineales de atención y MLP del backbone, manteniendo en BF16 nativo los embeddings, el `lm_head` y las capas de normalización (1,90 GiB protegidos). El formato es OCP MXFP4 con `group_size=32` y escalas de bloque E8M0 en uint8, empaquetado mediante `compressed-tensors` y compatible con vLLM (incluido el kernel Marlin para RTX 30/40 y Hopper, y soporte ROCm).

Es relevante ahora porque ofrece una vía práctica para ejecutar un modelo de razonamiento bilingüe en hardware modesto, con una fidelidad de cuantización medida (SQNR medio de 18,986 dB) y un formato abierto y verificable, con sumas SHA256 publicadas y validación estructural del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B); cuantización MXFP4 sobre capas lineales |
| Parametros totales | 4.169.800.704 (4,17 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OCP MXFP4 (E2M1 4-bit, group_size=32, escalas E8M0 uint8); embeddings, lm_head y norms en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized); 1 shard, 355 tensores |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de aproximadamente 4,17 B de parámetros. La model card de esta cuantización no detalla la arquitectura interna del base (número de capas, dimensión oculta, tipo de atención) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Tampoco se especifica la longitud de contexto nativa.

La innovación de esta ficha es el proceso de cuantización: se cuantizan las 154 matrices lineales del backbone (atención y MLP, 1,56 GiB) a MXFP4 con `group_size=32` y escalas de bloque E8M0 seleccionadas mediante búsqueda MSE entre 3 candidatas. Los embeddings, `lm_head` y LayerNorm/RMSNorm se conservan en BF16 byte a byte (1,90 GiB) para preservar la calibración de tokens bilingüe y la estabilidad numérica en cadenas de razonamiento largas. La cuantización se construyó desde el commit fijado `e46ac262e4e8baad8ac4c34ea96e49ab4d3a81de` del modelo base, con validación estructural previa y sumas SHA256 publicadas.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento (tag `reasoning` en la model card; el modelo base está orientado a cadenas de razonamiento).
- Capacidades bilingües inglés-chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; el tag `reasoning` sugiere capacidad de razonamiento, pero no se detalla soporte de agentes.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Razonamiento en hardware de consumo: desplegar el modelo en una GPU de 6-8 GB (RTX 5060/5070, o RTX 30/40 con kernel Marlin) para tareas de razonamiento y generación de texto, aprovechando el peso de 3,46 GiB y el espacio restante para caché KV.
- Asistentes conversacionales bilingües inglés-chino: el modelo conserva embeddings y `lm_head` en BF16, lo que preserva la calibración de tokens en ambos idiomas para diálogos multi-turno.
- Inferencia en el borde (edge): el tamaño reducido permite ejecutar el modelo en portátiles con 6-8 GB de VRAM o en GPU de borde, con vLLM y prefix caching habilitado.
- Prototipado e investigación: servir el modelo con vLLM (`--quantization compressed-tensors`) para experimentar con un modelo de razonamiento compacto sin requerir hardware de datacenter.
- Evaluación de cuantización: usar esta ficha como referencia para comparar MXFP4 frente a NVFP4 (SQNR 18,986 dB frente a 20,446 dB) en tareas de razonamiento bilingüe.
- Servicio en AMD ROCm: el soporte ROCm del formato MXFP4 permite desplegar el modelo en GPU AMD, ampliando las opciones de hardware frente a NVFP4, que se limita a Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (capas lineales) | 18,986 dB |
| SQNR mínimo | 18,80 dB |
| RMSE relativo | ~11,24 % |
| Tamano safetensors | 3,46 GiB (3,71 GB) |
| Reduccion vs base | -55,5 % (7,77 GiB → 3,46 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,46 GiB de pesos; con caché KV y overhead de runtime, el objetivo práctico es 4-8 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060/5070/5080/5090), RTX 30/40 y Hopper mediante kernel Marlin, y GPU AMD con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB (y en 4 GB con margen limitado para contexto corto).
- Opciones de despliegue: vLLM con `--quantization compressed-tensors --trust-remote-code --enable-prefix-caching`; el formato es específico de compressed-tensors y no se indica soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano pesos | SQNR medio | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 4,17 B | 7,77 GiB | Referencia | Apache 2.0 | 1× 12-16 GB+ |
| Nanbeige4.3-3B-NVFP4 | 4,17 B | 3,55 GiB | 20,446 dB | Apache 2.0 | 1× 6-8 GB+ NVIDIA Blackwell |
| Nanbeige4.3-3B-MXFP4 (esta ficha) | 4,17 B | 3,46 GiB | 18,986 dB | Apache 2.0 | 1× 4-8 GB+ (Blackwell, RTX 30/40 Marlin, Hopper, ROCm) |

No se dispone de comparativas con otros modelos de la misma categoría (mismo tamaño o tarea) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: SQNR medio de 18,986 dB y RMSE relativo de ~11,24 %, inferior al NVFP4 (20,446 dB); puede degradar tareas de razonamiento sensibles a la precisión.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Limitaciones de contexto e idioma: solo se declaran inglés y chino; la longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero conviene verificar las condiciones del modelo base.
- Caveat de producción: el formato requiere `compressed-tensors` y `--trust-remote-code` en vLLM; el soporte fuera de vLLM no está documentado. El modelo tiene pocas descargas (68) y ningún like, por lo que su validación comunitaria es escasa.
- El modelo base no documenta en esta ficha su arquitectura interna ni sus datos de entrenamiento, lo que limita la evaluación de riesgos.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/IteraCompute/Nanbeige4.3-3B-MXFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante NVFP4: https://huggingface.co/IteraCompute/Nanbeige4.3-3B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts y sumas de verificación: https://github.com/IteraCompute/qwen4-35b-a3b-quant
