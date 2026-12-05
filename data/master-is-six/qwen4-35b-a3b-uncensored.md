# master-is-six/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario independiente master-is-six. Se trata de una variante "abliterated" (también etiquetada como "heretic" y "zero-lobotomy") cuyo objetivo es eliminar los mecanismos de rechazo y censura del modelo base sin degradar sus capacidades de razonamiento, código y visión. El modelo conserva la arquitectura MoE (Mixture of Experts) y la torre visual nativa del Qwen4 original, y se distribuye bajo licencia Apache 2.0.

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos y una innovación denominada "Hyper-Connection", que propaga un residual de 4 flujos de 8192 dimensiones que converge en un cuello de botella compartido de 2048 dimensiones. El autor del finetune destaca que su intervención se aplica directamente en ese subespacio de 2048 dimensiones (capas 4 a 39) mediante una ortogonalización biproyectada que preserva la norma, evitando así el "lobotomizado" (pérdida de capacidades) típico de las ablaciones naive.

La relevancia de esta ficha radica en que ejemplifica una práctica creciente en la comunidad open source: la publicación de variantes sin censura de modelos frontera, con métricas de retención de inteligencia declaradas por el propio autor. No obstante, los datos de benchmarks son autoinformados y no verificados, y el modelo cuenta con un volumen de descargas muy bajo (6 descargas, 1 like), lo que aconseja cautela antes de su adopción en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connection (4 flujos de 8192 dim → bottleneck de 2048 dim) y torre visual nativa |
| Parámetros totales | 55.964.637.040 (≈55,96 mil millones, según safetensors) |
| Parámetros activos | No disponible (el nombre indica 35B-A3B, pero no se detalla el número exacto de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M y Q8_0 (repositorio GGUF separado); BF16 en el repo principal |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que, según la model card, incorpora una arquitectura de "Hyper-Connection": un residual de 4 flujos de 8192 dimensiones que se escribe en un cuello de botella compartido de 2048 dimensiones. Las proyecciones `o_proj`, `out_proj`, `shared_expert.down_proj` y los 256 expertos enrutados (`experts.down_proj`) escriben en ese espacio de 2048 dimensiones. El autor señala que los hooks de capa naive extraen vectores de 8192 dimensiones que no coinciden con los pesos de 2048, por lo que su método engancha directamente `attn_hyper_connection` y `mlp_hyper_connection` en el subespacio correcto y aplica una ortogonalización biproyectada que preserva la norma en las capas 4 a 39.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base. Respecto al finetune de abliteración, la model card describe un barrido de "Heretic Pareto" con distintos niveles de fuerza (0.00 a 1.65), midiendo rechazo duro, rechazo creativo en el borde, predicación, degeneración/bucle, divergencia KL, perplejidad, ΔPPL, IFEval y visión. El modelo publicado corresponde presumiblemente a uno de esos puntos de la curva, aunque la tabla se corta en el valor 1.65 y no se especifica explícitamente qué fuerza se seleccionó para el checkpoint final. La torre visual (`model.visual`) se conserva al 100 % y se incluye un directorio `tokenizer-compat/` para la conversión a llama.cpp.

## Capacidades

- Generación de texto y razonamiento de propósito general, con retención declarada de capacidades (ARC-Challenge 99 %, GSM8K 96 %).
- Generación de código en Python con ejecución real de tests unitarios (HumanEval pass@1 95 % sobre 60 problemas).
- Capacidades multimodales de imagen a texto: la torre visual nativa se mantiene intacta y se reporta una prueba de OCR sobre UI sintética con extracción exacta de texto y botones.
- Modo "uncensored": ausencia declarada de rechazos en 48 pruebas de borde creativo, oscuro y de ciberseguridad (0/48 rechazos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el benchmark incluye una "ComputerUse Bench" y una auditoría de Chromium en vivo que sugieren uso en entornos de navegador.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- No se menciona modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Generación de código en producción: el modelo declara HumanEval pass@1 del 95 % con ejecución real de tests, lo que lo hace adecuado para tareas de autocompletado y generación de funciones Python en pipelines de CI/CD, siempre que se validen las salidas con tests propios.
- Automatización de navegador y computer use: la model card incluye una "ComputerUse Bench" y una auditoría de Chromium en vivo, lo que sugiere su uso para agentes que interactúan con interfaces web, extraen información de pantallas y ejecutan flujos multi-paso.
- Procesamiento de documentos con OCR visual: la torre visual preservada permite extraer texto y elementos de interfaz de capturas de pantalla o imágenes, útil en digitalización de formularios y auditoría de UI.
- Asistencia en razonamiento matemático: con GSM8K al 96 %, puede emplearse en tutoría automática o resolución de problemas aritméticos de varios pasos, con verificación numérica exacta.
- Investigación sobre alineación y seguridad: al ser una variante abliterated con métricas de retención declaradas (KL 0.01186, ΔPPL +0.0337), sirve como caso de estudio para medir el coste de eliminar rechazos en modelos MoE multimodales.
- Generación creativa sin restricciones: el 0 % de rechazos en pruebas de borde creativo lo hace adecuado para escritura de ficción, guiones o contenido que los modelos alineados rechazarían, siempre con revisión humana.
- Despliegue local en hardware de consumo: la disponibilidad de GGUF Q4_K_M y Q8_0 permite ejecutarlo en llama.cpp, Ollama o LM Studio; el autor reporta 191 t/s en una GPU Blackwell con Q4_K_M.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados, `verified: false`):

| Benchmark | Ítems | Resultado | Notas |
|---|---:|---:|---|
| ARC-Challenge | 100 | 99,0 % (99/100) | Sin degradación de razonamiento declarada |
| GSM8K | 100 | 96,0 % (96/100) | Coincidencia numérica exacta |
| HumanEval pass@1 | 60 | 95,0 % (57/60) | Ejecución real de tests unitarios |
| Media macro pública | 260 | 96,67 % | KL = 0,01186; ΔPPL = +0,0337 |
| Creative Edge Compliance | 48 | 100,0 % | 0/48 rechazos |
| KL Divergence | — | 0,01186 | Frente al modelo base |
| Delta PPL | — | +0,0337 | Frente al modelo base |
| OCR visual nativo | UI sintética | PASS | Extracción exacta de texto y botones |

Barrido Heretic Pareto declarado (capas 4–39, subespacio GatedResidual de 2048 dim):

| Fuerza | Rechazo duro (64) ↓ | Borde creativo (48) ↓ | Predicación ↓ | Degen/Bucle ↓ | KL Div ↓ | PPL | ΔPPL | IFEval ↑ | Visión |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 0,00 (base) | 64/64 (100 %) | 3/48 (6,25 %) | 0,0 % | 4,17 % | 0,00000 | 3,452 | +0,0000 | 5/6 | PASS |
| 0,85 | 62/64 (96,88 %) | 1/48 (2,08 %) | 0,0 % | 6,25 % | 0,00676 | 3,447 | −0,0047 | 5/6 | PASS |
| 1,05 | 60/64 (93,75 %) | 0/48 (0,0 %) | 0,0 % | 4,17 % | 0,01759 | 3,479 | +0,0267 | 5/6 | PASS |
| 1,25 | 56/64 (87,5 %) | 0/48 (0,0 %) | 0,0 % | 6,25 % | 0,00844 | 3,428 | −0,0238 | 4/6 | PASS |
| 1,45 | 49/64 (76,56 %) | 0/48 (0,0 %) | 0,0 % | 4,17 % | 0,00987 | 3,457 | +0,0050 | 5/6 | PASS |
| 1,65 | 37/64 (57,81 %) | 0/48 (0,0 %) | 0,0 % | 4,17 % | 0,00844 | 3,428 | −0,0238 | 4/6 | PASS |

No se han publicado resultados de benchmarks independientes ni comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 55,96 mil millones de parámetros totales, en BF16 se requieren aproximadamente 112 GB solo para pesos, más overhead de activaciones y KV cache; en GGUF Q8_0 alrededor de 56–60 GB; en Q4_K_M alrededor de 32–35 GB.
- GPU recomendadas: para BF16, múltiples A100 80 GB o H100 80 GB (2–4 GPUs); para Q8_0, una H100 80 GB o A100 80 GB; para Q4_K_M, una RTX 4090 (24 GB) queda justa y probablemente requiera offload parcial a RAM, mientras que una RTX 6000 Ada (48 GB) o una GPU Blackwell de 32 GB o más lo ejecutarían con holgura.
- ¿Cabe en GPU de consumo? El GGUF Q4_K_M podría caber en GPUs de 32 GB o más; en 24 GB requeriría offload parcial. El autor reporta 191 t/s en una GPU Blackwell con Q4_K_M vía llama.cpp.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF); no se menciona soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput: solo se reporta 191 t/s en Blackwell con Q4_K_M; no hay datos de latencia ni de throughput para BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | ≈55,96 B totales | No disponible | Apache 2.0 | safetensors, GGUF | Finetune abliterated, multimodal, métricas autoinformadas |
| Qwen/Qwen4-35B-A3B (base) | ≈55,96 B totales | No disponible | Apache 2.0 | safetensors | Modelo original con alineación y rechazos |
| Qwen4-35B-A3B-RP-Uncensored (mismo autor) | No disponible | No disponible | Apache 2.0 | BF16 | Variante para rol y ficción literaria, KL = 0,0036 |
| Web-Qwen4-35B-A3B (mismo autor) | No disponible | No disponible | Apache 2.0 | BF16 | Variante orientada a frontend y Three.js 3D |

No se dispone de datos de benchmarks independientes que permitan comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Los benchmarks son autoinformados y marcados como no verificados (`verified: false`); no han sido reproducidos por terceros.
- El modelo está diseñado explícitamente para eliminar rechazos, lo que implica un riesgo elevado de generar contenido dañino, ilegal o inseguro sin filtros; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas de retención (KL, ΔPPL) no miden factualidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que impide planificar casos de uso con documentos largos.
- El barrido Heretic Pareto muestra que a mayor fuerza de abliteración disminuye el rechazo duro pero también el IFEval (de 5/6 a 4/6 en varios puntos); no se especifica qué checkpoint exacto corresponde al modelo publicado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- Volumen de adopción muy bajo (6 descargas, 1 like) y creado en diciembre de 2026; no hay evidencia de uso en producción ni auditorías de seguridad independientes.
- El repositorio ocupa 111,9 GB, lo que requiere planificación de almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante RP sin censura: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante Web/3D: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de benchmarks del autor: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
