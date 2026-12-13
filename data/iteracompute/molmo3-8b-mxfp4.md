# IteraCompute/Molmo3-8B-MXFP4

## Resumen

Molmo3-8B-MXFP4 es una cuantización de precisión mixta en formato OCP MXFP4 del modelo multimodal allenai/Molmo3-8B, desarrollada por IteraCompute. El modelo base, obra de AllenAI, es un VLM (vision-language model) especializado en grounding espacial 2D y 3D y segmentación, capaz de localizar objetos en imágenes y razonar sobre geometría tridimensional. Esta versión comprimida reduce el checkpoint original de 32,39 GiB a 9,95 GiB (una reducción del 69,3%), lo que permite desplegarlo en una única GPU de 12-16 GB.

La cuantización afecta únicamente a las 144 matrices lineales del backbone del transformer (3,44 GiB), que se almacenan en FP4 con escalas de bloque E8M0 y group_size=32. Los componentes críticos para la precisión espacial —el Vision Transformer completo (6,52 GiB, 403 tensores), el conector, las cabezas de grounding 2D/3D, los embeddings y la cabeza de lenguaje— se mantienen en precisión nativa. El SQNR medio medido es de 18,920 dB.

El modelo resulta relevante para quienes necesitan desplegar un VLM de grounding espacial en hardware de consumo o en GPUs de gama media, manteniendo intacta la precisión de localización y segmentación. Está pensado para su uso con vLLM, incluyendo soporte Marlin en RTX 30/40 y Hopper, Blackwell nativo y ROCm en AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ViT + conector + LLM backbone con cabezas de grounding 2D/3D); detalles completos del backbone no disponibles |
| Parametros totales | 8.695.178.240 (~8,7 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas de bloque E8M0 uint8, búsqueda MSE de 3 candidatos); tensores protegidos en precisión nativa |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 877 tensores |
| Tamano del checkpoint | 9,95 GiB (10,69 GB) |
| SQNR medio | 18,920 dB (mínimo 17,99 dB, ~11,32% RMSE relativo) |
| Commit base | b00d957bc9516a4483c7ee83d63718c25a53c108 de allenai/Molmo3-8B |

## Arquitectura y entrenamiento

El modelo base Molmo3-8B es un VLM que combina un Vision Transformer (ViT) con un conector y un backbone de lenguaje, al que se añaden cabezas especializadas para grounding espacial 2D y 3D, máscaras de subparche y localización. En esta cuantización, los 403 tensores del ViT (6,52 GiB), el conector, las cabezas de grounding, los embeddings de entrada (wte), la cabeza de lenguaje (lm_head) y las capas de normalización se conservan en precisión nativa para evitar cualquier deriva en las coordenadas de localización.

Solo las 144 matrices lineales del backbone (3,44 GiB) se cuantizan a MXFP4 mediante `compressed-tensors` con el esquema `mxfp4-pack-quantized`. Cada bloque de 32 elementos usa una escala E8M0 en uint8 seleccionada por búsqueda de mínima MSE entre tres candidatos. El proceso de cuantización es reproducible: parte de un commit fijado del modelo base, incluye validación estructural previa (`scripts/validate_artifact.py`) y publica sumas SHA256. No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens ni si se aplicaron técnicas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal sobre imágenes.
- Grounding espacial 2D: localización de objetos mediante coordenadas en la imagen.
- Grounding espacial 3D: razonamiento sobre posición y geometría tridimensional.
- Segmentación de imágenes mediante cabezas de máscara dedicadas.
- Localización de subparches y puntos.
- Conversación multi-turno image-text-to-text.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponible en la información proporcionada.

## Casos de uso

- Robótica de manipulación: el modelo puede localizar objetos en 3D dentro de la escena captada por una cámara y proporcionar coordenadas de agarre, aprovechando las cabezas de grounding 3D que se conservan en precisión nativa.
- Análisis de imágenes médicas o industriales con segmentación: las cabezas de máscara permiten delimitar regiones de interés, y el footprint reducido facilita el despliegue en equipos con GPU de 16 GB en el borde.
- Asistentes de accesibilidad visual: describir y localizar objetos en imágenes para usuarios con discapacidad visual, con inferencia en una RTX 5080 o 5090 de consumo.
- Etiquetado y anotación automática de datasets: generar bounding boxes y máscaras de segmentación para pipelines de anotación, reduciendo el coste manual en proyectos de visión por computador.
- Inspección de calidad en manufactura: detectar y localizar defectos o componentes en imágenes de línea de producción, con despliegue en GPU AMD vía ROCm o en GPUs NVIDIA de gama media con Marlin.
- Sistemas de realidad aumentada: anclar objetos virtuales a posiciones físicas reales mediante el grounding 3D, ejecutando el modelo en hardware de consumo.
- Prototipado e investigación en VLMs: servir como referencia cuantizada de un modelo de grounding espacial para experimentos que requieran bajo consumo de VRAM y comparación con la versión NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (144 matrices lineales) | 18,920 dB |
| SQNR mínimo | 17,99 dB |
| RMSE relativo | ~11,32% |
| Reducción de tamano vs base | -69,3% (32,39 GiB → 9,95 GiB) |
| Tensores en precisión nativa | 6,52 GiB (ViT, conector, cabezas, wte, lm_head, norms) |
| Tensores cuantizados | 3,44 GiB (144 matrices lineales) |

Comparación de fidelidad entre variantes de cuantización del mismo autor:

| Checkpoint | Tamano | SQNR medio |
|---|---|---|
| Molmo3-8B (base) | 32,39 GiB | Referencia |
| Molmo3-8B-NVFP4 | 10,16 GiB | 20,466 dB |
| Molmo3-8B-MXFP4 | 9,95 GiB | 18,920 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 9,95 GiB; se recomienda al menos 12-16 GB de VRAM para acomodar el checkpoint más activaciones y caché KV.
- GPU recomendadas: NVIDIA Blackwell (RTX 5080, 5090, B200) de forma nativa; RTX 30/40 y Hopper mediante kernels Marlin; AMD mediante ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB o superiores (RTX 3080/4080/5080 y superiores).
- Opciones de despliegue: vLLM con el paquete `molmo3-vllm` de Ai2, y Transformers con `compressed-tensors`. Otros motores (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano checkpoint | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Molmo3-8B-MXFP4 | ~8,7 B | 9,95 GiB | no disponible | Apache 2.0 | Hugging Face |
| IteraCompute/Molmo3-8B-NVFP4 | ~8,7 B | 10,16 GiB | no disponible | Apache 2.0 | Hugging Face |
| allenai/Molmo3-8B (base) | ~8,7 B | 32,39 GiB | no disponible | Apache 2.0 | Hugging Face |

La elección entre MXFP4 y NVFP4 depende del hardware: NVFP4 ofrece mayor fidelidad (20,466 dB frente a 18,920 dB) pero requiere Blackwell; MXFP4 es más compacto y compatible con RTX 30/40, Hopper y ROCm. No se dispone de información sobre otros modelos comparables de grounding espacial 2D/3D en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad medible (SQNR 18,920 dB, ~11,32% RMSE relativo) en las capas lineales del backbone; aunque las cabezas de grounding se conservan en precisión nativa, el razonamiento lingüístico puede degradarse ligeramente frente al modelo base.
- Riesgo de alucinación inherente a los VLM: el modelo puede generar descripciones o coordenadas incorrectas, especialmente en imágenes ambiguas o fuera de distribución.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está documentado.
- No se dispone de información sobre sesgos conocidos del modelo base.
- Requiere el paquete `molmo3-vllm` de Ai2 o Transformers con `compressed-tensors`; la compatibilidad con otros motores de inferencia no está garantizada.
- El soporte de kernels Marlin y ROCm depende de la versión del runtime y del hardware; conviene validar el despliegue antes de producción.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base allenai/Molmo3-8B para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Molmo3-8B-MXFP4
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Variante NVFP4: https://huggingface.co/IteraCompute/Molmo3-8B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de scripts de cuantización y verificación: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
