# mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3

## Resumen

Tenet-35B-A3B-Qwen3.6-Unslop-v3 es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen3.6-35B-A3B, publicado por el usuario mr-andrey-isachenko dentro de la familia Tenet v3. El modelo aplica un proceso de "de-refusal" y "de-slop" mediante el motor Lancet, seguido de una fase de GRPO con compuertas de calidad, y se exporta como checkpoint FP8 (E4M3) listo para proveedores de inferencia. Su objetivo es reducir rechazos innecesarios y respuestas de baja calidad sin eliminar la utilidad generalista del modelo base.

Con 35.951.822.704 parámetros totales y una arquitectura MoE de tipo Qwen3.5 (según el tag `qwen3_5_moe`), el modelo está orientado a generación de texto, uso de herramientas, razonamiento agéntico y programación. Se distribuye bajo licencia Apache-2.0, en safetensors, y declara compatibilidad directa con vLLM, GGUF, MLX y proveedores de OpenRouter, sin requerir código personalizado ni `trust_remote_code`.

Su relevancia actual radica en que ofrece una alternativa de pesos abiertos y licencia permisiva para despliegues en producción que necesitan un MoE de ~36B con comportamiento más directo y menos "slop", manteniendo soporte para decodificación especulativa (MTP) y flujos agénticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (tag `qwen3_5_moe`), derivada de Qwen/Qwen3.6-35B-A3B |
| Parametros totales | 35.951.822.704 |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) nativo; se menciona compatibilidad con GGUF y MLX, sin detalle de variantes |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 116.8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE). El autor indica que aplica un proceso quirurgico de "de-refusal" y "de-slop" mediante el motor denominado Lancet, y que finaliza el ajuste con GRPO (Group Relative Policy Optimization) con compuertas de calidad ("gated unslop GRPO"). El checkpoint se exporta en FP8 (E4M3) para su uso directo en proveedores de inferencia.

Se mencionan tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO. Entre las innovaciones tecnicas declaradas destacan el soporte de MTP (multi-token prediction) para decodificacion especulativa y la ausencia de codigo personalizado (`auto_map`), lo que facilita el despliegue en vLLM y otros motores estandar.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento matematico y resolucion de problemas (segun los benchmarks declarados en MATH-500 y GSM8K).
- Programacion y generacion de codigo (tag `coding`).
- Uso de herramientas y function calling (tags `tool-use` y `agentic`).
- Razonamiento agéntico multi-paso (tag `agentic`).
- Capacidades multimodales de entrada imagen-texto (tag `image-text-to-text`), aunque la pipeline declarada es `text-generation`.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Decodificacion especulativa mediante MTP (tag `speculative-decoding`).
- Comportamiento "deslop" y de-refusal: respuestas mas directas y con menos rechazos innecesarios.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y responder de forma directa gracias al ajuste de de-refusal, reduciendo rechazos innecesarios en consultas legitimas. La longitud exacta de contexto no esta disponible, por lo que habria que validarla antes de desplegar.
- Generacion de codigo en produccion: con soporte de tool calling y tags de coding, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, y conectarse a herramientas externas mediante function calling.
- Agentes autonomos multi-paso: el tag `agentic` y el soporte de tool-use permiten construir flujos donde el modelo planifica, invoca herramientas y razona sobre resultados intermedios.
- Analisis de incidencias y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL y resolucion de incidentes, util para asistentes de operaciones o SRE.
- Razonamiento matematico asistido: con un 94,3% en GSM8K y 82,4% en MATH-500 (datos del autor), es adecuado para tutoria o resolucion de problemas paso a paso.
- Asistencia multimodal imagen-texto: el tag `image-text-to-text` habilita casos de descripcion de imagenes o extraccion de informacion, aunque la pipeline declarada es text-generation y conviene verificar el soporte real.
- Despliegue en proveedores de inferencia: al exportarse en FP8 y ser compatible con vLLM y OpenRouter, puede servirse como endpoint gestionado sin infraestructura propia.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,828096 |
| IFEval | Instruction-level Strict Accuracy | 0,882494 |
| MATH-500 | Accuracy | 0,824 |
| GSM8K | Strict Match | 0,943897 |
| GSM8K | Accuracy | 0,943139 |
| GSM8K | Flexible Extract | 0,943139 |
| GPQA Diamond | Accuracy | 0,434343 |
| GPQA Diamond | Zero-shot Accuracy | 0,434343 |
| MMLU-Pro | Accuracy | 0,746032 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 116,8 GB en safetensors; en FP8 (E4M3) el checkpoint ocupa aproximadamente la mitad de los pesos en BF16, por lo que se estima un requisito de ~36-40 GB de VRAM para inferencia en FP8, aunque el dato exacto no esta disponible.
- GPU recomendadas: H100, A100 80GB o GPUs con >=40 GB de VRAM para FP8 nativo; para cuantizaciones GGUF de menor precision podria reducirse el requisito.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional; seria necesario usar GGUF de baja precision o variantes compactas de la familia Tenet v4.
- Opciones de despliegue: vLLM (soporte declarado), GGUF (llama.cpp), MLX, proveedores de OpenRouter. No se menciona Ollama ni TGI explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 | 35,95B (MoE) | no disponible | Apache-2.0 | Fine-tune de Qwen3.6-35B-A3B con de-refusal y GRPO |
| Qwen/Qwen3.6-35B-A3B (base) | ~35B (MoE) | no disponible | Apache-2.0 | Modelo base sin ajuste de de-refusal |
| Tenet v4 Compact (Qwen3.6-16B-A3B) | ~16B (MoE, REAP) | no disponible | no disponible | Variante compacta <10 GiB en GGUF, segun la model card |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`), por lo que deben tomarse con cautela.
- El ajuste de de-refusal puede aumentar el riesgo de respuestas inapropiadas o de contenido que el modelo base rechazaria; conviene evaluar salvaguardas en produccion.
- El soporte multilingue se limita a ingles, chino y ruso; no se garantiza calidad en castellano.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de contexto largo sin validacion previa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.6-35B-A3B y conviene revisar las condiciones del modelo base.
- El tag `image-text-to-text` sugiere capacidades multimodales, pero la pipeline declarada es `text-generation`; el soporte real de vision no esta confirmado.
- El tamano del repo (116,8 GB) implica costes de almacenamiento y descarga considerables.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Space inspector FP8: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Foundry: https://foundry.tenet-lab.org
