# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino (fine-tune) del modelo `zai-org/GLM-4.7-Flash`, desarrollado por el usuario de Hugging Face mr-andrey-isachenko dentro del proyecto Tenet-Lab. El modelo parte de una arquitectura MoE (Mixture of Experts) de tipo `glm4_moe_lite` con 31.221.488.576 parámetros totales en pesos y, segun la nomenclatura "30B-A3B", aproximadamente 3.000 millones de parámetros activos por token. El trabajo consiste en una pasada de "de-refusal" y "de-slop" mediante el motor Lancet, seguida de un entrenamiento GRPO con compuertas (gated unslop GRPO), y se exporta como checkpoint FP8 (E4M3) listo para proveedores.

El modelo resuelve un problema muy concreto: adaptar un modelo base MoE de 30B para uso agéntico, tool-use y coding, reduciendo rechazos excesivos y verbosidad ("slop"), y entregando un checkpoint sin código personalizado (`trust_remote_code`, `auto_map`), compatible directamente con vLLM, proveedores de OpenRouter, GGUF y MLX. Es relevante ahora porque el ecosistema de modelos MoE ligeros con FP8 y decodificación especulativa (MTP) está desplazando a los modelos densos en despliegues de producción con requisitos de latencia y coste.

La ficha se basa únicamente en los metadatos del Hub y la model card proporcionados; no hay información sobre longitud de contexto, número de tokens de entrenamiento ni detalles de la composición del dataset más allá de los nombres de los datasets citados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`glm4_moe_lite`), con soporte de MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 31.221.488.576 (~31,2B) |
| Parametros activos | ~3B (segun la nomenclatura "30B-A3B"; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo en el checkpoint; compatible con GGUF y MLX segun la model card |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8 E4M3) |
| Modelo base | zai-org/GLM-4.7-Flash |
| Tamano del repositorio | 73,9 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `glm4_moe_lite` del base `zai-org/GLM-4.7-Flash`: un transformer con capas de mezcla de expertos (MoE) y un total de ~31,2B parámetros en pesos, de los cuales se activan aproximadamente 3B por token. La model card menciona soporte de MTP (multi-token prediction) y decodificación especulativa, lo que permite acelerar la generación en vLLM. El checkpoint se exporta en FP8 (E4M3) sin código personalizado, sin `trust_remote_code` y sin `auto_map`, de modo que el repositorio se carga directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El entrenamiento combina tres fases segun la descripción del autor: (1) una pasada "Lancet" de de-refusal y de-slop quirúrgico sobre el modelo base; (2) un ajuste con GRPO con compuertas ("gated unslop GRPO") para reforzar comportamientos agénticos, tool-use y coding; y (3) exportación a FP8. Los datasets citados en la model card son `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento y matemáticas (evaluado en MATH-500 y GSM8K).
- Programación y tareas de coding, con etiquetas específicas `coding` en el Hub.
- Tool calling / function calling y uso agéntico (`agentic`, `tool-use`).
- Razonamiento multi-paso y flujos de agente.
- Decodificación especulativa mediante MTP, pensada para acelerar la inferencia en vLLM.
- Modo conversacional con reducción de rechazos ("de-refusal") y de verbosidad ("de-slop"), orientado a respuestas más directas.
- Compatibilidad con endpoints y proveedores de OpenRouter.
- No se mencionan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés, chino y ruso; la reducción de rechazos y de verbosidad ("unslop") mejora la tasa de respuestas útiles en dominios sensibles donde el base tiende a rechazar en exceso. La longitud de contexto no está documentada, por lo que habría que validarla antes de desplegar en producción.
- Generación de código en producción: con soporte de tool calling y etiquetas `coding`, puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y tareas de refactorización asistida.
- Agentes autónomos multi-paso: el entrenamiento GRPO con foco agéntico y tool-use lo hace adecuado para agentes que encadenan llamadas a herramientas, consultas SQL y acciones sobre APIs.
- Análisis de incidentes y SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento específico en consultas SQL y análisis de incidentes; útil en herramientas de observabilidad y SRE asistido.
- Evaluación de proveedores LLM: al ser un checkpoint FP8 sin código personalizado, se puede desplegar en vLLM y OpenRouter para comparar latencia, coste y calidad frente al base GLM-4.7-Flash.
- Razonamiento matemático asistido: con ~72,2% en MATH-500 y ~84,8% en GSM8K, es adecuado para tutores o asistentes de resolución de problemas de nivel escolar y preuniversitario.
- Procesamiento multilingüe (en/zh/ru): útil en soporte técnico o documentación para mercados hispanohablantes, chinos y rusos, aunque el español no figura entre los idiomas declarados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (fuente: Tenet OpenEvals sobre vLLM; métricas no verificadas):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 73,9 GB en FP8 (E4M3), por lo que la carga completa en FP8 requiere del orden de 70-80 GB de VRAM. Con cuantizaciones GGUF de menor precisión (no publicadas en este repo) podría reducirse, pero no hay datos oficiales.
- GPU recomendadas: para FP8 nativo, H100 (80 GB) o A100 (80 GB); en configuraciones multi-GPU también es viable con 2x A100 40 GB o 2x L40S.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8; sería necesario recurrir a cuantizaciones GGUF de 4-8 bits, no incluidas en este repositorio.
- Opciones de despliegue: vLLM (soporte explícito en la model card), proveedores de OpenRouter, GGUF y MLX. No se menciona Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card menciona MTP y decodificación especulativa como mecanismos de aceleración, pero sin cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base `zai-org/GLM-4.7-Flash` ni de otros modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | ~31,2B totales / ~3B activos | no disponible | apache-2.0 | Hugging Face, vLLM, OpenRouter |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un fine-tune de de-refusal, puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaba, lo que exige revisión de seguridad antes de uso en producción.
- Riesgo de alucinación: no cuantificado; el rendimiento en GPQA Diamond (31,3%) y MMLU-Pro (58,3%) sugiere cautela en tareas de conocimiento experto.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el español no figura entre los idiomas declarados (solo en, zh, ru).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `zai-org/GLM-4.7-Flash`, cuya licencia no se detalla en la información proporcionada.
- Caveats para producción: los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay comparación con el base; el tamaño del repositorio (73,9 GB) y la naturaleza FP8 dificultan el despliegue en hardware de consumo; la ausencia de datos de contexto y de throughput limita la planificación de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoría FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Datasets: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
