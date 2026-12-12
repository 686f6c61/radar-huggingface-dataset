# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino (fine-tune) del modelo `zai-org/GLM-4.7-Flash` desarrollado por el autor independiente mr-andrey-isachenko dentro de su familia de modelos Tenet. El trabajo se presenta como una intervención quirúrgica de "de-refusal" y "de-slop" realizada con el motor Lancet, seguida de una fase de GRPO con compuertas (gated unslop GRPO) y exportada como checkpoint FP8 (E4M3) listo para proveedores de inferencia. El objetivo declarado es reducir rechazos innecesarios y mejorar la calidad de respuesta conversacional, manteniendo el soporte de tool calling, uso agéntico y generación de código.

El modelo conserva la arquitectura MoE ligera del GLM-4.7-Flash original (`glm4_moe_lite`) con 31.221.488.576 parámetros totales y, según el nombre, aproximadamente 3B parámetros activos por token (A3B). El repositorio es de 73,9 GB y se distribuye en safetensors FP8, sin código personalizado, sin `trust_remote_code` y sin `auto_map`, lo que facilita su despliegue directo en vLLM, proveedores de OpenRouter, GGUF y MLX. La licencia es Apache-2.0.

Es relevante para quienes buscan un modelo de ~30B totales con activación dispersa, orientado a agentes y tool use, con pesos ya cuantizados en FP8 para reducir requisitos de VRAM en producción. No obstante, conviene tratarlo con cautela: los benchmarks son declarados por el autor (no verificados) y el modelo procede de una intervención de abliteración parcial, lo que introduce riesgos de sesgo y de fiabilidad que deben evaluarse antes de usarlo en entornos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE ligera (`glm4_moe_lite`), derivada de GLM-4.7-Flash |
| Parametros totales | 31.221.488.576 (31,2B) |
| Parametros activos | ~3B (según nomenclatura A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint principal; se mencionan GGUF y MLX como formatos de exportación compatibles |
| Idiomas soportados | inglés, chino, ruso (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3) |

## Arquitectura y entrenamiento

El modelo parte de `zai-org/GLM-4.7-Flash`, un transformer con mezcla de expertos (MoE) de tipo ligero (`glm4_moe_lite`). El checkpoint final tiene 31,2B parámetros totales con activación dispersa de aproximadamente 3B por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card menciona soporte de MTP (multi-token prediction) y decodificación especulativa entre las etiquetas técnicas, aunque no se detallan los mecanismos exactos ni su configuración.

El proceso de ajuste combina varias fases: una intervención de "de-refusal" y "de-slop" mediante el motor Lancet, seguida de un GRPO con compuertas. Los datasets citados son `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, lo que sugiere un entrenamiento orientado a contraste de respuestas, reducción de respuestas vacías o genéricas ("slop") y tareas de tipo SQL/incidentes con refuerzo verificable (RLVR). No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de DPO o RLHF más allá del GRPO mencionado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento matemático y resolución de problemas (MATH-500, GSM8K).
- Generación de código y tareas de tipo SQL (dataset de incidentes SQL con RLVR).
- Tool calling y function calling, según las etiquetas `tool-use` y `agentic`.
- Uso agéntico y razonamiento multi-paso.
- Reducción de rechazos ("de-refusal") y de respuestas genéricas ("de-slop") respecto al modelo base.
- Compatibilidad con decodificación especulativa y MTP (multi-token prediction).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, estado de cuenta) y, gracias a la reducción de rechazos, responder a consultas legítimas que el modelo base podría haber declinado por exceso de cautela.
- Asistentes agénticos de soporte técnico: con soporte de tool use y razonamiento multi-paso, puede encadenar llamadas a APIs (logs, métricas, tickets) para diagnosticar incidencias y proponer resoluciones.
- Generación y revisión de SQL en pipelines de datos: el ajuste con `Tenet-Incident-SQL-RLVR` lo hace adecuado para traducir lenguaje natural a consultas SQL, revisar consultas existentes y detectar errores en contextos de incidentes.
- Copiloto de código en IDE o CI/CD: puede integrarse en flujos de revisión de parches, generación de tests y explicación de errores de compilación, con pesos FP8 desplegables en vLLM.
- Automatización de documentación técnica: redacción de guías, changelogs y respuestas de FAQ a partir de fuentes internas, aprovechando el contexto conversacional y el multilingüismo (en, zh, ru).
- Enrutamiento y clasificación de tickets: uso como modelo de razonamiento ligero para clasificar, priorizar y resumir incidencias antes de escalarlas a un modelo mayor.
- Despliegue en proveedores de inferencia: al estar exportado en FP8 y sin código personalizado, encaja en plataformas tipo OpenRouter o endpoints compatibles con vLLM para servir aplicaciones de chat a coste moderado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy (zero-shot) | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la información disponible resultados de HumanEval, MBPP ni comparativas directas con el modelo base GLM-4.7-Flash u otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 de 31,2B parámetros ocupa aproximadamente 31 GB solo en pesos; con overhead de KV cache y activaciones, se recomienda al menos 40-48 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para FP8 nativo con vLLM.
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8; requeriría cuantizaciones GGUF de 4-5 bits (no incluidas en este repo) o descarga por capas, con degradación de rendimiento.
- Opciones de despliegue: vLLM (recomendado por el autor), endpoints compatibles con OpenRouter, exportación a GGUF (llama.cpp/Ollama) y MLX para Apple Silicon.
- Latencia y throughput: no disponibles. La activación de ~3B parámetros por token y el soporte de decodificación especulativa deberían reducir el coste por token frente a un denso de 30B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B totales / ~3B activos | no disponible | Apache-2.0 | Fine-tune FP8 de GLM-4.7-Flash con de-refusal y GRPO |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | Modelo original del que deriva; referencia directa |
| Alternativas MoE de ~30B (p. ej. familia Qwen MoE) | ~30B totales / ~3B activos | variable | variable | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de comparativas verificadas con modelos alternativos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; deben tomarse como orientativos.
- La intervención de "de-refusal" puede aumentar la probabilidad de responder a peticiones que el modelo base rechazaría; es imprescindible añadir filtros y políticas propias antes de exponerlo a usuarios finales.
- GPQA Diamond (0,313) y MMLU-Pro (0,583) sugieren un rendimiento limitado en conocimiento experto y razonamiento avanzado; no es adecuado como modelo de referencia para tareas científicas complejas.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ajuste GRPO no elimina este problema y la reducción de rechazos puede incrementar respuestas seguras pero incorrectas.
- Idiomas documentados limitados a inglés, chino y ruso; el rendimiento en castellano no está evaluado.
- Longitud de contexto no documentada; no se debe asumir una ventana mayor que la del modelo base sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de GLM-4.7-Flash y conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- El repositorio incluye enlaces promocionales y de venta (Pro Pack, créditos Foundry); no afectan a la licencia del modelo, pero deben ignorarse como fuente técnica.
- No se documentan evaluaciones de sesgo, toxicidad ni robustez adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoría FP8 y abliteración: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
