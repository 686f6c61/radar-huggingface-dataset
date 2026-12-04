# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino del modelo Qwen/Qwen2.5-32B-Instruct desarrollado por un laboratorio independiente de una sola persona (mr-andrey-isachenko). El modelo aplica una técnica propia denominada Lancet, que realiza una cirugía de subespacios con doble proyección y preservación de norma para eliminar la dirección de rechazo tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), restaurando exactamente la norma residual para mantener las magnitudes de activación en la variedad original. El objetivo es reducir los rechazos falsos positivos ante peticiones benignas y el llamado slop estilístico (prosa recargada, preámbulos moralizantes, vocabulario grandilocuente) sin degradar el razonamiento, la codificación ni el razonamiento estructurado del modelo base.

Tras la cirugía se aplica un pase de GRPO con compuertas de recompensa (gated unslop GRPO) que penaliza patrones de slop solo en las regiones donde la cirugía debilitó el circuito de rechazo, reforzando así las capacidades analíticas del modelo base en lugar de dañarlas. El checkpoint se exporta en FP8 (E4M3) listo para proveedores, sin código personalizado ni trust_remote_code, por lo que se integra directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El modelo cuenta con 32.763.876.352 parámetros totales (aproximadamente 32,8 mil millones), se distribuye bajo licencia Apache 2.0 y está etiquetado para inglés, chino y ruso. Es relevante ahora porque combina un proceso de des-rechazo quirúrgico con evaluación sobre un conjunto completo de 3.566 prompts en vLLM OpenEvals, y porque ofrece cuantizaciones GGUF oficiales con protección CKA para despliegue en consumer GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino del base Qwen2.5-32B-Instruct |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-32B-Instruct) |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; GGUF oficial con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles, chino, ruso (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer decoder-only denso de aproximadamente 32,8 mil millones de parámetros. Sobre esa base se aplica el motor Lancet, descrito por el autor como una cirugía de subespacios con doble proyección y preservación de norma: la dirección de rechazo se identifica tanto en la proyección de entrada (residual stream) como en la de salida (unembedding), se elimina de forma bidireccional y se restaura exactamente la norma residual, de modo que las magnitudes de activación y las distribuciones de tokens posteriores permanecen en la variedad original. El autor contrasta este enfoque con la ablación ingenua (abliteration), que según él no preserva esas propiedades.

Tras la cirugía se ejecuta un pase de GRPO con compuertas de recompensa (gated unslop GRPO): la recompensa penaliza patrones de slop (prosa recargada, vocabulario tipo tapestry, preámbulos moralizantes) únicamente en las regiones donde la cirugía debilitó el circuito de rechazo, con el objetivo de reforzar el razonamiento y la codificación del modelo base en lugar de deteriorarlos. El pipeline de publicación incluye las etapas H9 (cirugía bi-proyectada Lancet), H10 (GRPO con compuertas), H11 (cuantización FP8 E4M3) y H12 (merge TIES seguro para subespacios). Los conjuntos de datos citados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento estructurado y preservación de JSON, según declara el autor.
- Codificación y uso de herramientas (tool calling / function calling), etiquetado como agentic y tool-use.
- Razonamiento multi-paso para agentes.
- Capacidades multilingües en inglés, chino y ruso.
- Modo sin rechazos ante peticiones benignas (de-refusal quirúrgico) y reducción de slop estilístico.
- No se mencionan capacidades de visión ni audio en la información disponible.
- No se menciona un modo de razonamiento explícito con etiquetas think en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multi-turno: el modelo hereda la ventana de contexto de Qwen2.5-32B-Instruct y está afinado para mantener coherencia en diálogos largos, lo que lo hace adecuado para atención al cliente o asistentes de soporte donde los rechazos falsos ante peticiones benignas rompen la experiencia.
- Generación de código en producción: las etiquetas coding y tool-use, junto con la preservación del subespacio de razonamiento del base, permiten integrarlo en pipelines de CI/CD para generación de parches, revisión de código y llamadas a herramientas de compilación o test.
- Agentes autónomos multi-paso: el soporte de function calling y razonamiento agentic lo hace apto para orquestar flujos con varias herramientas, como consultas a bases de datos y ejecución de acciones encadenadas.
- Generación creativa sin slop: el resultado de 0,0 en Slop & Refusal Rate de EQ-Bench Creative Writing & Slop indica que puede emplearse en escritura creativa y marketing donde se quiere evitar prosa recargada y preámbulos moralizantes.
- Procesamiento de instrucciones estrictas: con 0,75 de precisión estricta a nivel de prompt en IFEval, es adecuado para tareas que exigen cumplir formatos y restricciones concretas, como extracción de datos estructurados o generación de informes con plantilla fija.
- Despliegue en infraestructura propia con FP8: el checkpoint FP8 (E4M3) y las cuantizaciones GGUF oficiales permiten servirlo en vLLM o en llama.cpp/Ollama/LM Studio según el presupuesto de VRAM, por ejemplo para prototipos en una sola GPU o en estaciones de trabajo.
- Análisis de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un uso orientado a consultas SQL y análisis de incidentes, aprovechable en herramientas internas de observabilidad y soporte técnico.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), obtenidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 32,8 mil millones de parámetros requiere aproximadamente 33 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 40-48 GB para contexto moderado.
- En cuantización GGUF Q4_K_M el peso ronda los 19-20 GB, lo que permite ejecución en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado.
- IQ4_XS reduce algo más el peso y puede facilitar el ajuste en 24 GB; Q8_0 se acerca al tamaño FP16 y exige GPUs de 40 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP8 con vLLM y contexto largo; RTX 4090 o 3090 para GGUF Q4/Q5.
- Opciones de despliegue: vLLM (soporte nativo, sin trust_remote_code), llama.cpp, Ollama, LM Studio y proveedores de OpenRouter.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | 32,8 B | No disponible | Apache 2.0 | Ajuste con de-rechazo quirúrgico y GRPO anti-slop; FP8 y GGUF oficiales |
| Qwen2.5-32B-Instruct (base) | 32,8 B | No disponible en esta ficha | Apache 2.0 | Modelo base sin cirugía; mantiene rechazos y estilo original |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El proceso de de-rechazo quirúrgico puede reducir la cautela del modelo ante peticiones sensibles; el autor declara explícitamente fuera de alcance el uso para operaciones cibernéticas ofensivas, generación de malware o contenido ilícito.
- El rendimiento en GSM8K es bajo en coincidencia estricta (0,225), aunque sube a 0,675 con extracción flexible; conviene validar el formato de respuesta en tareas matemáticas.
- Los idiomas declarados son inglés, chino y ruso; el rendimiento en castellano no está documentado.
- El autor advierte que los cuantizadores automáticos de terceros degradan la ortogonalidad del subespacio Lancet y recomprimen las compuertas del router; recomienda usar los GGUF oficiales con protección CKA.
- La longitud de contexto no se especifica en la información proporcionada; debe confirmarse contra la model card del base antes de usarlo en producción con contextos largos.
- Riesgo de alucinación inherente a los modelos de 32B, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Código y informe técnico (GitHub): https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4 de LoRA Studio: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Inspector FP8 y abliteración (Space): https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
