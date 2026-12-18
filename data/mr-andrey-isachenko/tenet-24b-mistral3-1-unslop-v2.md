# mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2

## Resumen

Tenet-24B-Mistral3.1-Unslop-v2 es un ajuste fino (fine-tune) del modelo Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI, desarrollado por Andrey Isachenko dentro del proyecto Tenet. El modelo se presenta como un trabajo de "de-refusal" quirurgico y "de-slop" realizado con el motor Lancet, finalizado con GRPO con compuertas (gated unslop GRPO) y exportado como checkpoint FP8 (E4M3) listo para proveedores. Cuenta con 24.011.361.280 parametros y un repositorio de 62,5 GB.

El objetivo declarado es eliminar rechazos excesivos y respuestas genericas o de relleno del modelo base, manteniendo capacidades de razonamiento, generacion de codigo, uso de herramientas y comportamiento agentico. Se distribuye sin codigo personalizado ni necesidad de `trust_remote_code`, de modo que puede cargarse directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

Su relevancia actual radica en que ofrece un checkpoint de 24B con licencia Apache-2.0, cuantizacion FP8 nativa y soporte multimodal (image-text-to-text), orientado a despliegues de produccion con agentes y tool calling, con benchmarks publicados por el autor sobre IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral-Small-3.1-24B-Instruct-2503, familia Mistral 3.1) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3); exportaciones GGUF y MLX mencionadas en la model card |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP8 E4M3) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Small-3.1-24B-Instruct-2503`, un transformer denso de 24B parametros con capacidad multimodal (pipeline image-text-to-text). Sobre esa base, el autor aplica un proceso denominado Lancet para "de-refusal" quirurgico y "de-slop", seguido de una fase de GRPO (Group Relative Policy Optimization) con compuertas ("gated unslop GRPO") y una exportacion final a FP8 (E4M3).

Los datasets citados en la model card son `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`. No se proporcionan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF clasico. El autor publica un informe tecnico (Systems Report) con DOI 10.5281/zenodo.24845085 y un paper v4 con DOI 10.5281/zenodo.24945467, que probablemente contienen esos detalles, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo y tareas de programacion (etiqueta `coding`).
- Uso de herramientas y function calling (etiquetas `tool-use`, `agentic`).
- Comportamiento agentico y razonamiento multi-paso.
- Capacidades multimodales de entrada (pipeline image-text-to-text, heredadas del modelo base).
- Soporte multilingue limitado a ingles, chino y ruso segun los metadatos de idioma.
- Capacidad de seguir instrucciones estrictas (evaluada con IFEval).
- Modo "thinking" y "safe" mencionados en la coleccion Tenet v2; no se detalla su funcionamiento en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto conversacional y, gracias a su ajuste de "de-refusal", responder de forma mas directa a consultas legitimas que el modelo base rechazaria por exceso de cautela.
- Generacion de codigo en produccion: con soporte de tool calling y etiqueta `coding`, puede integrarse en pipelines de CI/CD para generar parches, explicar errores o escribir tests, y conectarse a herramientas externas mediante function calling.
- Agentes autonomos multi-paso: su orientacion agentica permite encadenar llamadas a herramientas y razonamiento secuencial en flujos de automatizacion (por ejemplo, agentes de recuperacion de informacion o de operaciones sobre APIs).
- Analisis de incidencias y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y analisis de incidentes, util para asistentes de bases de datos o diagnostico operativo.
- Procesamiento de documentos con imagen y texto: al heredar la capacidad image-text-to-text del modelo base, puede usarse en extraccion de informacion de capturas, formularios o imagenes acompanadas de texto.
- Despliegue como proveedor de inferencia: al exportarse en FP8 (E4M3) sin codigo personalizado, encaja en vLLM y en proveedores de OpenRouter para servir el modelo con menor huella de memoria que un checkpoint BF16.
- Evaluacion de instrucciones estrictas: util en tareas que requieren cumplimiento literal de formatos (JSON, plantillas, restricciones de longitud), donde IFEval reporta 0,7579 de precision estricta a nivel de prompt.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals sobre vLLM; `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos para estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 (E4M3) de 24B parametros ocupa aproximadamente 24 GB en pesos; con overhead de KV cache y activaciones se recomienda al menos 32 GB de VRAM para contexto moderado. En BF16 el requisito se duplica (~48 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para el checkpoint FP8 con margen. En consumer, una RTX 4090 (24 GB) queda muy justa para FP8 sin cuantizacion adicional; las versiones GGUF cuantizadas (Q4/Q5) permiten ejecucion en GPUs de 16-24 GB.
- Cabe en consumer GPU: si, mediante cuantizacion GGUF o MLX (la model card menciona exportaciones GGUF y MLX, y la coleccion Tenet incluye variantes compactas para GPUs de 4-16 GB, aunque no especificamente para este 24B).
- Opciones de despliegue: vLLM (soporte nativo FP8), proveedores de OpenRouter, llama.cpp/GGUF y MLX. No requiere `trust_remote_code`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-24B-Mistral3.1-Unslop-v2 | 24,0B | no disponible | Apache-2.0 | Fine-tune de Mistral-Small-3.1-24B con de-refusal y FP8 |
| Mistral-Small-3.1-24B-Instruct-2503 (base) | 24,0B | no disponible en la informacion | Apache-2.0 | Modelo base oficial de Mistral AI, multimodal |
| Mistral-Small-3.2-24B-Instruct (si existe) | 24,0B | no disponible | Apache-2.0 | Version posterior de la familia; no confirmada en la informacion proporcionada |

No se dispone en la informacion proporcionada de comparativas con otros modelos de 24B (por ejemplo, Qwen o Gemma de tamano similar) ni de sus resultados en los mismos benchmarks.

## Limitaciones y advertencias

- Los benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- El ajuste de "de-refusal" puede incrementar el riesgo de generar contenido que el modelo base rechazaria; conviene evaluar politicas de seguridad antes de uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; GPQA Diamond (0,394) y MMLU-Pro (0,635) sugieren margen de mejora en razonamiento cientifico y de conocimiento avanzado.
- Cobertura linguistica limitada a ingles, chino y ruso segun los metadatos; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion proporcionada; debe consultarse la model card o el informe tecnico antes de disenar flujos con contexto largo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados pueden tener condiciones adicionales que deben revisarse.
- El repositorio ocupa 62,5 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.
- Existen referencias a un "AppSec Pro Pack" de pago y a creditos de GPU en la model card; son elementos comerciales del autor ajenos a la licencia del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Space de auditoria FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
