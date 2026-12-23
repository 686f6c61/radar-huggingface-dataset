# asf0/Muse-Glimmer-1.5-30B-GSQ-W4A16

## Resumen

Muse-Glimmer-1.5-30B-GSQ-W4A16 es una cuantización mixta de precisión del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicada por el usuario asf0. El checkpoint emplea el formato estándar `compressed-tensors` (`pack-quantized`) en lugar del formato propietario `fractional_q4` de Meta, lo que permite ejecutarlo directamente en vLLM upstream sin operadores personalizados y reduce el peso en disco de 56 GB (BF16) a 24 GB.

El modelo base es un transformer multimodal de 30.000 millones de parámetros con capacidad de percepción de imagen y vídeo, etiquetado en Hugging Face con el pipeline `image-text-to-text`. La cuantización aplica W4A16 en la mayoría de las proyecciones lineales del bloque de texto y promueve el 15% más sensible a W8A16, manteniendo el codificador de visión, los embeddings y la cabeza de salida en BF16. Según la model card, esto reduce a la mitad la degradación de perplejidad respecto al INT4 oficial de Meta y mejora GSM8K en 6,8 puntos.

Su relevancia actual radica en que ofrece una alternativa compatible con vLLM estándar que cabe en GPUs de 24 GB (20,23 GiB en modo solo texto) sin sacrificar las capacidades multimodales, algo que el formato oficial de Meta no permite de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), 52 capas en el bloque de texto |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | W4A16-g32 (mayoría) y W8A16-g128 (15% superior, 104 proyecciones); `uint4b8` + `uint8b128` simétricos; visión, embeddings y lm_head en BF16 |
| Idiomas soportados | no disponible (el calibrado incluyó inglés, francés y español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer multimodal con un codificador de visión (`vision.*`) acoplado a un bloque de texto de 52 capas. La cuantización se realizó en tres etapas sobre el checkpoint BF16: primero, una calibración de 150 pasos de Gradient-Steered Quantization (GSQ) con straight-through estimator sobre 64 secuencias de 1024 tokens de dominios diversos (WikiText-103, código Python, GSM8K, Wikipedia en francés y español); después, un presupuesto extra de bytes guiado por sensibilidad (RCO) que promueve el 15% superior —104 proyecciones lineales fusionadas— a W8A16-g128; y finalmente, un ajuste KL-QAD de 160 pasos sobre escalas por grupo y pesos RMSNorm contra logprobs top-64 del profesor BF16.

Las innovaciones técnicas destacables son la compatibilidad con vLLM estándar (sin operadores personalizados), la preservación íntegra de los pesos de percepción de imagen y vídeo en BF16, y el soporte de decodificación especulativa DFlash2 con el modelo asistente `Muse-Glimmer-1.5-30B-assistant` en FP8. No se detallan en la información disponible los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y vídeo junto con texto).
- Razonamiento multi-paso con modo de pensamiento (la model card menciona soporte de reasoning parser `muse_glimmer`; las etiquetas think se gestionan mediante el parser).
- Tool calling / function calling nativo, con parser `muse_glimmer` y `--enable-auto-tool-choice` en vLLM.
- Comprensión de imágenes y vídeo (pipeline `image-text-to-text`, con pesos de visión intactos en BF16).
- Capacidades multilingües parciales: el calibrado incluyó inglés, francés y español, aunque no se publica la lista oficial de idiomas soportados.
- Decodificación especulativa compatible con DFlash2 (hasta 7 tokens especulativos) para acelerar la generación.
- Soporte de contexto largo (hasta 131.072 tokens en la configuración de despliegue).

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, productos, documentos) gracias a su ventana de 131.072 tokens y al soporte de tool calling para consultar sistemas internos.
- Análisis de vídeo y documentos visuales: con el codificador de visión en BF16, es adecuado para tareas de descripción, extracción de información y preguntas sobre vídeo o imagen en entornos de producción con GPU de 24 GB.
- Generación de código asistida por contexto visual: puede recibir capturas de pantalla o diagramas y producir código, integrándose en pipelines de CI/CD mediante function calling.
- Agentes autónomos de razonamiento multi-paso: el modo de pensamiento y el parser de reasoning permiten construir agentes que planifican, llaman a herramientas y verifican resultados.
- Razonamiento matemático en producción: la mejora de +6,8 puntos en GSM8K frente al INT4 oficial de Meta lo hace viable para tareas de cálculo y resolución de problemas con presupuesto de VRAM limitado.
- Despliegue en hardware de consumo o estaciones AMD Strix Halo: con `libstrix` y DFlash2 alcanza 35,4 tok/s (c=1) y 102,9 tok/s (c=4), lo que permite servir el modelo en un equipo con Radeon 8060S.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que quieran medir el impacto de GSQ + KL-QAD frente a otros esquemas de cuantización.

## Benchmarks y rendimiento

Mediciones de la model card en AMD Strix Halo (Radeon 8060S) con `ghcr.io/asf0/strix-vllm:latest` (vLLM V1):

| Checkpoint | Disco | VRAM (solo texto) | BOS-KLD @ 2k (↓) | p95 KLD (↓) | PPL vs BF16 (4.001) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| Muse-Glimmer-1.5-30B (BF16 ref) | 56 GB | 52,4 GiB | 0,000 | 0,000 | 4,001 | — |
| Meta Official INT4 (`fractional_q4`) | 15 GB | 14,2 GiB | 0,04568 | 0,1679 | 4,155 (+3,84%) | 175/250 (70,0%) |
| GSQ-W4A16 (vLLM estándar) | 24 GB | 20,23 GiB | 0,03791 (-17,0%) | 0,1446 | 4,068 (+1,67%) | — |
| GSQ-W4A16 (`libstrix`) | 24 GB | 22,92 GiB | 0,03826 (-16,2%) | 0,1400 | 4,076 (+1,88%) | 192/250 (76,8%) |

- GSM8K emparejado (n=250, greedy, thinking off, DFlash2 SPEC_TOKENS=7): 192/250 (76,8%) frente a 175/250 (70,0%) del INT4 oficial de Meta, +6,8 puntos, McNemar exacto p=0,005.
- Pérdida de perplejidad más de 2× menor (+1,67% frente a +3,84%) y KLD 16–17% inferior que el INT4 oficial.
- Velocidad en Strix Halo 8060S con `libstrix`: decodificación 11,83 tok/s (2,71× BF16 de 4,37 tok/s), prefill 620,9 tok/s (+88% frente a vLLM estándar con 330,6 tok/s).
- Con DFlash2 servido (asistente FP8, SPEC_TOKENS=7, KV int8): 35,4 tok/s (c=1) y 102,9 tok/s (c=4), 3,86 tok/step de aceptación.
- Multimodal `smoke.py` (vídeo activado, GPU_UTIL=0,80): pesos 30,13 GiB, KV 59,49 GiB (5,72M tokens int8, 43,6× a 131k); texto, prefill largo (4347 tokens), imagen, tool calling y razonamiento pasan.

## Requisitos de hardware

- VRAM para inferencia solo texto: 20,23 GiB con vLLM estándar; 22,92 GiB con `libstrix`; 52,4 GiB para la referencia BF16.
- VRAM multimodal (vídeo activado, `libstrix`): pesos 30,13 GiB incluyendo visión, borrador DFlash2 FP8 y cabezas w4rescore; KV 59,49 GiB para 5,72M tokens int8.
- GPUs recomendadas: NVIDIA con 24 GB o más (por ejemplo RTX 4090, L4, A10G) para modo solo texto en vLLM estándar; AMD ROCm también soportado según la model card. Para multimodal completo se requiere más VRAM (por encima de 30 GiB de pesos).
- Cabe en GPU de consumo de 24 GB (RTX 4090) en modo solo texto con vLLM estándar.
- Opciones de despliegue: vLLM upstream (NVIDIA 24 GB+ / AMD ROCm), imagen `ghcr.io/asf0/strix-vllm:latest` para Strix Halo con `libstrix` y DFlash2. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11,83 tok/s de decodificación y 620,9 tok/s de prefill en Strix Halo con `libstrix`; 35,4 tok/s (c=1) y 102,9 tok/s (c=4) con DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B INT4 oficial (Meta) | 30B | no disponible | `fractional_q4` (formato propietario) | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-GSQ-W4A16 (este) | 30B | 131.072 | `compressed-tensors` W4A16/W8A16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant (FP8) | no disponible | no disponible | FP8 por canal (borrador especulativo) | Apache 2.0 | Hugging Face |

Frente al INT4 oficial de Meta, este checkpoint ocupa más disco (24 GB frente a 15 GB) y más VRAM (20,23 GiB frente a 14,2 GiB), pero ofrece mejor calidad (PPL +1,67% frente a +3,84%; GSM8K +6,8 puntos) y compatibilidad directa con vLLM estándar. Frente al BF16, reduce el peso a menos de la mitad con una degradación de perplejidad inferior al 2%.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base de Meta, arrastra los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad o alucinación para esta cuantización.
- Limitaciones de contexto o idioma: no se publica la lista oficial de idiomas soportados; el calibrado cubrió inglés, francés y español, por lo que el rendimiento en otros idiomas es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la cuantización hereda la licencia del modelo base y conviene verificar los términos de Meta Superintelligence Labs.
- Caveats para producción: el recuento de parámetros no está verificado; el modo multimodal completo requiere más de 30 GiB de pesos y no cabe en una GPU de 24 GB; el rendimiento medido corresponde a AMD Strix Halo y puede variar en NVIDIA; el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
- El formato `compressed-tensors` requiere una versión de vLLM que soporte `pack-quantized`; versiones antiguas pueden no cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Muse-Glimmer-1.5-30B-GSQ-W4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen de contenedor: ghcr.io/asf0/strix-vllm:latest
