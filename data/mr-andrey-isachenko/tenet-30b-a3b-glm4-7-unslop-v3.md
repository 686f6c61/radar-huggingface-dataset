# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino (fine-tune) del modelo zai-org/GLM-4.7-Flash, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko bajo la marca Tenet. El modelo parte de una arquitectura MoE (mixture of experts) de tipo glm4_moe_lite con 31.221.488.576 parámetros totales (~31,2 B) y aproximadamente 3 B activos por token (de ahí el sufijo A3B), y se distribuye como checkpoint FP8 (E4M3) listo para proveedores. Su propósito declarado es aplicar lo que el autor llama "cirugía Lancet": una eliminación quirúrgica de la dirección de rechazo (de-refusal) y una limpieza de "slop" (de-slop) mediante GRPO con compuertas, orientada a uso agéntico, tool-use y código.

El modelo es relevante ahora porque combina un backbone MoE eficiente en cómputo con un proceso de ajuste orientado a producción: sin código personalizado, sin `trust_remote_code`, sin `auto_map`, y con exportación directa a vLLM, proveedores OpenRouter, GGUF y MLX. Esto lo sitúa en la categoría de modelos "listos para servir" con licencia Apache-2.0, lo que facilita su integración comercial sin fricción legal.

La información disponible sobre el modelo es limitada: la model card está parcialmente truncada, no se detalla la longitud de contexto ni la composición exacta de los datos de entrenamiento, y los benchmarks publicados proceden únicamente del propio autor (no verificados de forma independiente). Aun así, la ficha se completa con los datos disponibles y se marcan explícitamente las carencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | glm4_moe_lite (transformer MoE, según tag de la model card) |
| Parámetros totales | 31.221.488.576 (~31,2 B) |
| Parámetros activos | ~3 B (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3) en el repo principal; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX-4bit en repositorios compañeros |
| Idiomas soportados | en, zh, ru (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal, FP8); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo se basa en GLM-4.7-Flash de zai-org, un transformer con mezcla de expertos (MoE) de tipo glm4_moe_lite, con ~31,2 B de parámetros totales y ~3 B activos por token. La model card menciona soporte de MTP (multi-token prediction) y decodificación especulativa, lo que reduce la latencia en inferencia. El checkpoint se exporta en FP8 (E4M3) sin código personalizado, lo que permite cargarlo directamente en vLLM y en proveedores compatibles.

El entrenamiento declarado por el autor incluye tres fases: (1) "cirugía Lancet", descrita como una intervención de subespacio bi-proyectada que preserva la norma para eliminar la dirección de rechazo sin ablación ingenua; (2) ajuste con GRPO con compuertas ("gated unslop GRPO") sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR); y (3) exportación a FP8. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. El autor advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y recomienda usar los GGUF oficiales protegidos por CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (resultados declarados en GSM8K y MATH-500).
- Generación de código y tareas de tipo agentic/coding (según tags).
- Tool calling / function calling (tag `tool-use`).
- Uso agéntico y razonamiento multi-paso (tag `agentic`).
- Capacidades multilingües en inglés, chino y ruso.
- Decodificación especulativa mediante MTP.
- Modo "de-refusal" y "de-slop": el modelo está ajustado para reducir rechazos y respuestas genéricas, según el autor.
- No se confirma soporte de visión en la información disponible, pese a que la model card menciona una "vision tower" en el contexto de MLX; no hay confirmación explícita de capacidades multimodales.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos; su naturaleza MoE con ~3 B activos reduce el coste por token en despliegues de alto volumen. La longitud de contexto no está confirmada, por lo que conviene validarla antes de usarlo con historiales largos.
- Generación de código en producción: los tags `coding` y `tool-use` y el soporte de vLLM lo hacen adecuado para pipelines de CI/CD donde el modelo genera parches, tests o explicaciones de errores, con la ventaja de un checkpoint FP8 listo para servir.
- Agentes autónomos multi-paso: el tag `agentic` y la decodificación especulativa MTP permiten construir agentes que encadenan llamadas a herramientas con latencia reducida; útil en orquestación de tareas con múltiples pasos.
- Asistencia en SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste específico para consultas SQL y análisis de incidentes, aplicable a herramientas de observabilidad y soporte técnico.
- Despliegue en Apple Silicon: los pesos MLX-4bit permiten ejecutar el modelo en Mac con memoria unificada mediante LM Studio, útil para prototipado local y demos.
- Despliegue en GPU de consumo: los GGUF oficiales (IQ4_XS, Q4_K_M, etc.) permiten ejecución local con llama.cpp u Ollama, adecuado para entornos con VRAM limitada.
- Investigación sobre alineación y rechazo: el proceso Lancet de de-refusal es un caso de estudio para investigadores que analizan cómo se modifica la dirección de rechazo en modelos ajustados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GPQA Diamond | Accuracy (zero-shot) | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado resultados de benchmarks verificados por terceros en la información disponible. No se ofrecen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: el repo principal ocupa 73,9 GB, por lo que se necesita al menos ~74 GB de VRAM para cargar el checkpoint completo en FP8 (sin margen para KV cache).
- GPU recomendadas para FP8: H100 (80 GB), A100 80 GB, o múltiples GPU con tensor parallelism en vLLM.
- GPU de consumo: no cabe en FP8 en una RTX 4090 (24 GB). Con GGUF Q4_K_M (~18-19 GB estimados, no confirmado) podría caber en RTX 4090 o RTX 3090; con IQ4_XS en GPUs de 16 GB. Las cifras exactas de VRAM por cuantización no están publicadas.
- Apple Silicon: pesos MLX-4bit para memoria unificada; requiere un Mac con al menos ~20 GB de memoria unificada (estimación no confirmada).
- Opciones de despliegue: vLLM (recomendado, FP8), llama.cpp, Ollama, LM Studio, MLX, proveedores OpenRouter.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP debería reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks verificados ni de comparaciones oficiales con modelos de la misma categoría en la información proporcionada. Se indica "no disponible" para una comparativa rigurosa. Como referencia estructural, el modelo deriva de zai-org/GLM-4.7-Flash (misma arquitectura y licencia), pero no se han publicado métricas comparativas entre ambos en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | ~31,2 B (MoE, ~3 B activos) | no disponible | Apache-2.0 | Hugging Face (FP8, GGUF, MLX) |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El proceso de de-refusal puede aumentar el riesgo de respuestas dañinas o no alineadas con políticas de seguridad; requiere evaluación propia antes de producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación.
- Idiomas confirmados: inglés, chino y ruso; el soporte de castellano no está garantizado ni documentado.
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificación.
- Los cuantizadores uniformes de terceros degradan el subespacio Lancet según el autor; se recomienda usar los GGUF oficiales protegidos por CKA.
- La model card está parcialmente truncada en la información disponible; pueden faltar detalles sobre entrenamiento y evaluación.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ajustado.
- El modelo tiene un único "like" y procede de un laboratorio unipersonal; el soporte y mantenimiento a largo plazo no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- MLX-4bit oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-MLX-4bit
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
