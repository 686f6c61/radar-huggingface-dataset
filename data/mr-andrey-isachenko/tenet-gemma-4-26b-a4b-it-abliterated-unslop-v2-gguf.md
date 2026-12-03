# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es una cuantización GGUF oficial para llama.cpp del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, construido sobre `google/gemma-4-26B-A4B-it`. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigación independiente de una sola persona, y aplica la técnica que el autor denomina *Lancet*, descrita como un ajuste fino quirúrgico de de-refusal (eliminación de rechazos) y de-slop (eliminación de respuestas de baja calidad) sobre el modelo base de Google.

El modelo conserva la arquitectura Mixture of Experts (MoE) del Gemma 4 original, con 25.233.142.046 parámetros totales y 4B de parámetros activos por token (según la nomenclatura A4B del nombre). Mantiene la capacidad multimodal image-text-to-text, el soporte de tool calling y el modo conversacional del modelo base, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan.

Su relevancia actual radica en dos factores: por un lado, ofrece una variante sin censura (abliterated/uncensored) de un modelo MoE multimodal de 26B con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales; por otro, introduce una receta de cuantización mixta con protección CKA que preserva los pesos del router MoE en F16 y aplica capas quirúrgicas en Q6_K/Q8_0 para evitar que la cuantización a 4 bits reintroduzca rechazos. El repositorio acumula 8.941 descargas desde su publicación en noviembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal image-text-to-text, derivada de google/gemma-4-26B-A4B-it |
| Parámetros totales | 25.233.142.046 |
| Parámetros activos | 4B (según nomenclatura A4B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); MLX 4-bit en repo separado |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj F16 para visión; safetensors en el modelo padre FP8 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B de Google: un transformer con capas MoE, 25.233 millones de parámetros totales y aproximadamente 4B activos por token, con torre de visión para entrada image-text-to-text. Sobre esta base, el autor aplica el pipeline *Lancet*, que combina tres conjuntos de datos propios: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El tercero sugiere entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) orientado a tareas de SQL e incidentes. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación técnica principal está en la cuantización. En lugar de un pase uniforme de `llama-quantize`, se emplea una receta mixta protegida por CKA (Centered Kernel Alignment): los pesos del router MoE (`ffn_gate_inp`) se mantienen en F16 para no degradar el enrutamiento de expertos, y determinadas capas se preservan en Q6_K/Q8_0 por su relevancia en el subespacio de de-refusal y de-slop. La calibración usa matrices de importancia (imatrix) y conserva los pesos del drafter de decodificación especulativa (MTP) cuando aplica. El modelo padre FP8 se evalúa con vLLM OpenEvals sobre 3.566 prompts, y el autor afirma que la escalera CKA-GGUF mantiene las puntuaciones dentro del ruido de medición.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (MATH-500, GSM8K).
- Generación y razonamiento sobre código, incluyendo tareas de SQL.
- Tool calling / function calling, con etiqueta `tool-use` y `endpoints_compatible`.
- Comportamiento agéntico y razonamiento multi-paso (etiquetas `agentic`, `agentic`).
- Visión e inferencia multimodal image-text-to-text mediante el proyector `mmproj-model-f16.gguf`.
- Modo sin censura (abliterated/uncensored): reduce los rechazos del modelo base.
- Decodificación especulativa mediante pesos MTP preservados en la cuantización.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- **Atención al cliente automatizada:** el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos; su naturaleza MoE con 4B activos reduce el coste por token frente a un denso de 26B.
- **Asistentes de código en producción:** integración en pipelines de CI/CD para revisión de parches, generación de tests y consultas SQL, aprovechando el entrenamiento RLVR sobre `Tenet-Incident-SQL-RLVR` y el soporte de function calling.
- **Análisis de documentos con imágenes:** con `llama-mtmd-cli` y el proyector mmproj, se pueden procesar capturas, diagramas o formularios junto a texto para extracción de datos estructurados.
- **Agentes multi-paso:** la etiqueta `agentic` y el soporte de tool use permiten construir agentes que planifican, invocan herramientas y sintetizan resultados en entornos de investigación.
- **Despliegue en estaciones de trabajo con GPU de consumo:** la cuantización IQ4_XS (15,38 GB) o Q4_K_M (17,44 GB) cabe en GPUs de 24 GB como la RTX 4090, permitiendo inferencia local sin depender de la nube.
- **Investigación sobre alineación y censura:** al ser una variante abliterated de un modelo abierto, sirve para estudiar el efecto de la de-refusal en benchmarks de instrucciones y seguridad, comparando contra el Gemma 4 original.
- **Procesamiento multilingüe en inglés, chino y ruso:** útil para equipos que operan en esos tres idiomas y necesitan un único modelo con contexto conversacional y tool calling.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index, medidos sobre el checkpoint padre FP8 con Tenet OpenEvals (vLLM). No están verificados de forma independiente (`verified: false`).

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- **VRAM estimada por cuantización:** IQ4_XS 15,38 GB; Q4_K_M 17,44 GB; Q5_K_M 19,66 GB; Q6_K 22,66 GB; Q8_0 26,86 GB. Añadir aproximadamente 1-2 GB para el proyector de visión y el contexto KV.
- **GPU recomendadas:** A100 40/80 GB o H100 para Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090 (24 GB) para las mismas cuantizaciones.
- **GPU de consumo:** sí cabe. IQ4_XS y Q4_K_M entran en GPUs de 16-24 GB; Q5_K_M y Q6_K requieren 24 GB; Q8_0 requiere 32 GB o más.
- **Apple Silicon:** existe un repo MLX 4-bit separado (`Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit`) con routers MoE y torre de visión congelados y capas quirúrgicas en 6 bits.
- **Opciones de despliegue:** llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan, vLLM (para el checkpoint padre FP8).
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,23B | 4B | no disponible | Apache 2.0 | GGUF | Variante abliterated multimodal, cuantización CKA |
| google/gemma-4-26B-A4B-it | 25,23B | 4B | no disponible | Gemma license (no confirmada en la información) | safetensors | Modelo base original, con alineación de seguridad estándar |
| Tenet-26B-A4B-Gemma4-Unslop-v2 (FP8) | 25,23B | 4B | no disponible | Apache 2.0 | safetensors (FP8) | Checkpoint padre sin cuantizar del que deriva esta ficha |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- **Naturaleza abliterated/uncensored:** el ajuste elimina rechazos del modelo base, lo que implica que puede generar contenido dañino, sesgado o inapropiado sin las salvaguardas originales de Google. No es apto para aplicaciones de cara al público sin filtros adicionales.
- **Riesgo de alucinación:** como todo LLM, puede inventar hechos, citas o código. Los benchmarks de conocimiento (MMLU-Pro 0,25; GPQA Diamond 0,32) son bajos, lo que sugiere cautela en tareas que requieren conocimiento factual preciso.
- **GSM8K bajo (0,43-0,46):** el rendimiento en aritmética de primaria es notablemente inferior al de MATH-500 (0,87), lo que puede indicar inconsistencias en razonamiento numérico simple o un formato de evaluación desfavorable.
- **Idiomas limitados:** solo se declaran en, zh y ru; el rendimiento en castellano no está documentado.
- **Contexto no especificado:** no se indica la longitud de contexto soportada, lo que complica el dimensionamiento de memoria KV en producción.
- **Benchmarks no verificados:** todos los resultados tienen `verified: false` y proceden del propio autor; no hay validación independiente.
- **Licencia:** Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Gemma 4 de Google, ya que las condiciones de Gemma pueden imponer restricciones adicionales que prevalezcan sobre la del fine-tune.
- **Repo de gran tamaño:** 103,2 GB, lo que implica descargas largas y espacio en disco considerable si se quieren varias cuantizaciones.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante MLX 4-bit: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
