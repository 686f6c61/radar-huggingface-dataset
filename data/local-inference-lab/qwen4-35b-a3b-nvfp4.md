# local-inference-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado en precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicado por el colectivo local-inference-lab mediante NVIDIA Model Optimizer. No se trata de un modelo entrenado desde cero, sino de una optimización post-entrenamiento orientada a reducir el coste de memoria y acelerar la inferencia en hardware Blackwell, manteniendo el pipeline original de imagen-texto-a-texto. El checkpoint resultante ocupa 42,5 GiB en disco, de los cuales 23,4 GiB corresponden a pesos en GPU y 19,1 GiB a una tabla de embeddings PLE (n-gram) en FP8.

El modelo base es un MoE multimodal de arquitectura Qwen4 con 39.858.509.680 parámetros totales y, según la nomenclatura A3B, aproximadamente 3.000 millones de parámetros activos por token. Incorpora componentes poco habituales como Gated DeltaNet y QSA (atención con caché KV cuantizada), además de expertos compartidos, encoder de visión, MTP (multi-token prediction) y hyper-connections.

La relevancia de esta ficha radica en que es una de las primeras publicaciones que combina NVFP4 para los expertos enrutados con MXFP8 para las capas de atención y DeltaNet, un esquema agresivo que solo tiene sentido en GPUs con soporte nativo de FP4 (familia Blackwell). Es un artefacto de despliegue, no un modelo nuevo, y su utilidad depende de disponer de ese hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal Qwen4 con Gated DeltaNet, QSA, MTP y hyper-connections |
| Parámetros totales | 39.858.509.680 |
| Parámetros activos | ~3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (W4A4, grupo 16) en expertos enrutados; MXFP8 (grupo 32) en DeltaNet y QSA; FP8 en caché KV y tabla PLE; BF16 en shared experts, visión, MTP, lm_head, embeddings y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library_name: Model Optimizer) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) en 40 capas, donde los expertos enrutados se cuantizan a NVFP4 con tamaño de grupo 16 y los expertos compartidos permanecen en BF16. Las proyecciones de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`) y de QSA (`q/k/v/o_proj`) se almacenan en MXFP8 con grupo 32, mientras que la caché KV de QSA usa FP8 con escalas estáticas calibradas. La tabla de embeddings PLE n-gram se guarda en FP8 por tensor.

No hay información en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. Tampoco se detalla la innovación de decodificación especulativa más allá de la presencia de MTP (multi-token prediction) en BF16, que sugiere soporte para decodificación especulativa en el modelo original. El proceso de cuantización lo realiza NVIDIA Model Optimizer, una herramienta de la que no se especifican en la ficha ni la receta exacta de calibración ni el dataset usado para las escalas.

## Capacidades

- Generación de texto e imagen-texto-a-texto (pipeline declarado `image-text-to-text`).
- Razonamiento y matemáticas: no confirmado explícitamente en la información disponible.
- Generación de código: no confirmado explícitamente.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: presencia de MTP (multi-token prediction) en BF16, lo que sugiere decodificación especulativa; Gated DeltaNet como mecanismo de atención eficiente; encoder de visión y tabla PLE n-gram.
- No se mencionan modos de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Despliegue de un MoE multimodal de ~40B en una sola GPU Blackwell: el checkpoint NVFP4 reduce los pesos de GPU a 23,4 GiB, lo que permite servir el modelo en GPUs de 48 GB o 80 GB con margen para caché KV en FP8.
- Asistentes visuales de baja latencia: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o imágenes de producto en conversaciones multi-turno, siempre que el contexto disponible lo permita.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de NVFP4 en expertos enrutados frente a MXFP8 en atención, comparando contra el checkpoint BF16 original.
- Serving en entornos con restricciones de memoria: la tabla PLE en FP8 (19,1 GiB) puede mantenerse en CPU o en memoria secundaria, liberando VRAM para el resto del modelo.
- Evaluación de decodificación especulativa: el módulo MTP en BF16 permite medir ganancias de throughput en comparación con decodificación autoregresiva estándar.
- Prototipado de agentes multimodales: si el modelo base soporta tool calling (no confirmado aquí), este checkpoint permitiría ejecutar pipelines de agentes con menor huella de memoria.
- Benchmarking de kernels FP4: útil para validar el rendimiento de kernels NVFP4 en vLLM o TensorRT-LLM sobre hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos en GPU: 23,4 GiB (según la model card). Añadir caché KV en FP8 y overhead de activaciones.
- La tabla PLE n-gram en FP8 ocupa 19,1 GiB adicionales; puede residir en CPU o memoria del host si el runtime lo permite.
- GPU recomendadas: NVIDIA Blackwell (B100, B200, RTX 5090) por el soporte nativo de NVFP4. En GPUs Hopper o Ada, la inferencia en NVFP4 requeriría emulación y perdería la ventaja de rendimiento.
- Cabe en GPU consumer Blackwell de 32 GB solo si la tabla PLE se descarga a CPU; con pesos GPU de 23,4 GiB más caché KV, es ajustado.
- Opciones de despliegue: la model card remite al README del modelo base para instrucciones de serving; no se especifican vLLM, llama.cpp, Ollama ni TGI en esta ficha. TensorRT-LLM y vLLM son los candidatos naturales para NVFP4, pero no se confirma soporte explícito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 39,86B (~3B activos) | no disponible | NVFP4 + MXFP8 + FP8 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 39,86B (~3B activos) | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Alternativas de ~35B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros checkpoints cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere hardware con soporte NVFP4 (Blackwell); en GPUs anteriores el checkpoint no ofrece ventajas y puede no ser ejecutable.
- La cuantización NVFP4 en expertos y MXFP8 en atención puede degradar la calidad frente al BF16 original; no se publican métricas de degradación.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar comportamiento multilingüe o conversaciones largas.
- Riesgo de alucinación inherente al modelo base; no se documenta mitigación específica.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar el LICENSE incluido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La model card no documenta parámetros de sampling, plantilla de chat ni instrucciones de serving propias; remite al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- README del tokenizer: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4/blob/main/README-tokenizer.md
- Hilo de Reddit sobre Qwen4-4B, 27B y 35B-A3B: http://go/v1/AQk1cSamlBE3axIssAGiORtBlMupKU0nzA36JBDagkiwmI6sF0o5QMtF3CwGn2IaDpFt6gTfxqUK7vDej_oVJolS8U7gyAhomd4HpoTnvaH9yneUzMNVIch9PnfQs1xLcVGLQBoewMbFZI5gGtxpmJzn-Zuy254YXHQqr8-Xf89HUPdsyPu9V1pKHz9GVHfS7drb-IESI0Y7VVNiue68w6Eg09nhiXvDNZCo3W5p4UnmAo6p0Bw_d13EC1IBPdiQV3P_Hf5L-ZG3UJjvGw--hCtmHQw9MwQ
