# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino (fine-tune) del modelo Mistral-Small-3.1-24B-Instruct-2503, desarrollado por el autor independiente mr-andrey-isachenko dentro de su proyecto Tenet. El modelo se presenta como un trabajo de "de-refusal" quirurgico (eliminacion selectiva de rechazos) y "de-slop" (reduccion de texto generico o relleno) realizado con el motor Lancet, finalizado con una fase de GRPO con compuertas (gated unslop GRPO) y exportado como checkpoint en FP8 (E4M3) listo para proveedores.

La relevancia del modelo radica en su enfoque practico de despliegue: no requiere codigo personalizado, ni `trust_remote_code`, ni `auto_map`, por lo que el repositorio se puede cargar directamente en vLLM, proveedores de OpenRouter, GGUF y MLX. Con 24.011.361.280 parametros, arquitectura Mistral3 (transformer multimodal image-text-to-text), licencia Apache-2.0 y soporte declarado para ingles, chino y ruso, se orienta a casos de uso agenticos, tool calling y programacion.

El modelo esta etiquetado con capacidades de razonamiento agentico, uso de herramientas, generacion de codigo y conversacion, y se distribuye junto con datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) y un informe tecnico con DOI en Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (transformer multimodal image-text-to-text) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3); GGUF y MLX mencionados como formatos de despliegue |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP8); GGUF y MLX disponibles |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Small-3.1-24B-Instruct-2503`, un transformer multimodal de 24B parametros con capacidad image-text-to-text. Sobre esa base, el autor aplica el motor Lancet para un proceso de "de-refusal" quirurgico y "de-slop", seguido de una fase de GRPO (Group Relative Policy Optimization) con compuertas para eliminar relleno y mejorar la calidad de las respuestas. El resultado se exporta como checkpoint FP8 (E4M3) sin requerir codigo personalizado.

Los datos de entrenamiento provienen de tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset. El modelo esta etiquetado con `grpo`, `agentic`, `tool-use`, `coding` y `conversational`, lo que indica que las fases de RL se orientaron a estas capacidades. No se menciona decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento agentico y multi-step reasoning (etiqueta `agentic`).
- Soporte de tool calling y function calling (etiqueta `tool-use`).
- Generacion de codigo (etiqueta `coding`).
- Capacidad multimodal image-text-to-text heredada de la base Mistral-Small-3.1.
- Capacidades matematicas (evaluado en GSM8K y MATH-500).
- Soporte multilingue en ingles, chino y ruso.
- Reduccion de rechazos ("de-refusal") y de texto generico ("de-slop") mediante el motor Lancet.
- No se menciona modo de pensamiento (thinking mode) explicito ni capacidades de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, gracias a su base instruct de 24B y a la capacidad agentica declarada.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o corregir codigo, con la ventaja de un checkpoint FP8 desplegable directamente en vLLM.
- Agentes autonomos con uso de herramientas: las etiquetas `agentic` y `tool-use` y el entrenamiento con GRPO lo orientan a tareas de planificacion multi-paso con llamadas a funciones.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para consultas SQL en contextos de incidentes, util en herramientas de observabilidad y respuesta a incidentes.
- Razonamiento matematico asistido: con un 89,8 % de accuracy en GSM8K, es adecuado para tutoria o resolucion de problemas aritmeticos de nivel escolar.
- Despliegue como proveedor en OpenRouter: al no requerir codigo personalizado ni `trust_remote_code`, el repositorio se puede servir directamente como endpoint compatible con proveedores.
- Procesamiento multimodal imagen-texto: hereda la capacidad image-text-to-text de Mistral-Small-3.1 para tareas de descripcion o extraccion de informacion de imagenes.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals via vLLM; `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 24B parametros requiere aproximadamente 24 GB de VRAM en FP8; en cuantizaciones GGUF de 4-8 bits el requisito baja a rangos de 12-16 GB, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para el checkpoint FP8.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con FP8, o en GPUs de 16 GB con cuantizacion GGUF.
- Opciones de despliegue: vLLM, GGUF (llama.cpp/Ollama), MLX, y proveedores de OpenRouter.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24B | no disponible | Apache-2.0 | Fine-tune de Mistral-Small-3.1 con de-refusal, de-slop y GRPO |
| Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible | Apache-2.0 | Modelo base; sin las fases Lancet ni GRPO unslop |
| Mistral-Small-3.2-24B-Instruct | 24B | no disponible | Apache-2.0 | Version posterior de la familia Mistral Small |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- El proceso de "de-refusal" puede aumentar el riesgo de generar contenido que el modelo base rechazaria; requiere evaluacion de seguridad antes de uso en produccion.
- Riesgo de alucinacion no cuantificado; GPQA Diamond (39,4 %) y MMLU-Pro (63,5 %) indican margen de mejora en razonamiento cientifico y de conocimiento.
- Cobertura linguistica limitada a ingles, chino y ruso; no se declara soporte para castellano.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El checkpoint esta en FP8 (E4M3); la inferencia en precision completa o en otras cuantizaciones puede requerir conversion adicional.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados deben cumplir sus propias condiciones.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- HF Collection Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- FP8 & Abliteration Inspector Space: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
