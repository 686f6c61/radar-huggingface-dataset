# mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3 es un ajuste fino (fine-tune) del modelo `zai-org/GLM-4.7-Flash`, desarrollado por el usuario mr-andrey-isachenko dentro del proyecto Tenet. El modelo aplica un proceso de "de-refusal" quirurgico y eliminacion de "slop" (texto generico y de baja calidad) mediante el motor Lancet, y se finaliza con GRPO con compuertas para la eliminacion de slop. Se exporta como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

Con 31.221.488.576 parametros totales y una arquitectura MoE (Mixture of Experts) del tipo `glm4_moe_lite`, el modelo esta orientado a generacion de texto conversacional, uso de herramientas (tool calling), razonamiento agentico y programacion. Su relevancia actual radica en que, segun el autor, no requiere codigo personalizado ni `trust_remote_code` ni `auto_map`, por lo que puede desplegarse directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El modelo se publica bajo licencia Apache-2.0 y declara soporte para ingles, chino y ruso. El repositorio ocupa 73,9 GB e incluye pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`glm4_moe_lite`), transformer con mezcla de expertos |
| Parametros totales | 31.221.488.576 |
| Parametros activos | 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en el checkpoint publicado; soporte GGUF y MLX mencionado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint FP8 E4M3) |

## Arquitectura y entrenamiento

El modelo parte de `zai-org/GLM-4.7-Flash` y conserva su arquitectura MoE con aproximadamente 31.200 millones de parametros totales y unos 3.000 millones activos por token (segun el sufijo A3B). Sobre esa base, el autor aplica el motor Lancet para realizar un trabajo quirurgico de de-refusal y de-slop, y finaliza el ajuste con GRPO con compuertas (gated unslop GRPO). El modelo emplea MTP (Multi-Token Prediction) y decodificacion especulativa, segun las etiquetas del repositorio.

El proceso de entrenamiento se apoya en tres conjuntos de datos propios: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. El autor destaca que el checkpoint exportado en FP8 (E4M3) no requiere codigo personalizado, ni `trust_remote_code`, ni `auto_map`, lo que facilita su integracion directa en vLLM, proveedores de OpenRouter, GGUF y MLX. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento ni sobre la composicion exacta de los datasets.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (evaluado en MATH-500 y GSM8K).
- Generacion de codigo y tareas de programacion.
- Uso de herramientas (tool calling / function calling).
- Comportamiento agentico y razonamiento multi-paso (etiqueta `agentic`).
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction).
- Modo conversacional y ajuste orientado a reducir rechazos (de-refusal) y texto generico (de-slop).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, gracias a su ajuste de de-refusal y de-slop, mantener respuestas utiles y directas sin rechazos innecesarios, aunque la longitud de contexto no esta disponible para dimensionar la ventana.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar codigo, con pesos FP8 desplegables directamente en vLLM.
- Agentes autonomos multi-paso: las etiquetas `agentic` y `tool-use` indican que el modelo esta orientado a flujos agenticos que requieren invocar herramientas y encadenar razonamiento.
- Analisis de datos y SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento especifico en tareas de SQL e incidentes, util para asistentes de bases de datos y diagnostico de incidencias.
- Razonamiento matematico asistido: con un 72,2 % en MATH-500 y un 84,99 % en GSM8K, es adecuado para tutoria o resolucion de problemas matematicos de nivel escolar y competitivo.
- Asistentes multilingues para mercados de habla inglesa, china y rusa: el soporte declarado de en, zh y ru permite desplegar un mismo modelo en entornos con esos idiomas.
- Despliegue en proveedores de inferencia: al exportarse en FP8 (E4M3) y ser compatible con OpenRouter y vLLM sin codigo personalizado, puede publicarse como endpoint gestionado con menor coste de integracion.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals sobre vLLM; no verificados):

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

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado en FP8 (E4M3) con 31.221.488.576 parametros requiere aproximadamente 31 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 40-48 GB de VRAM para el checkpoint FP8 completo.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para el checkpoint FP8; para cuantizaciones GGUF/MLX de menor precision se podria reducir el requisito.
- Cabe en GPU de consumo: no de forma directa con el checkpoint FP8 completo; seria necesario recurrir a cuantizaciones GGUF (mencionadas como soportadas) en GPUs de 24 GB o superiores, aunque el autor no detalla recetas concretas para este modelo.
- Opciones de despliegue: vLLM (compatibilidad declarada), proveedores de OpenRouter, GGUF y MLX; sin necesidad de `trust_remote_code` ni `auto_map`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 | 31,2B totales / ~3B activos (MoE) | no disponible | Apache-2.0 | Hugging Face (FP8, GGUF, MLX) |
| zai-org/GLM-4.7-Flash (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no permite construir una comparativa completa con modelos de la misma categoria; solo se conoce el modelo base `zai-org/GLM-4.7-Flash`, del que no se detallan especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tomarse con cautela.
- El rendimiento en GPQA Diamond (31,3 %) y MMLU-Pro (58,3 %) es bajo en comparacion con modelos frontera, lo que limita su uso en tareas de conocimiento avanzado o razonamiento cientifico complejo.
- El ajuste de de-refusal puede aumentar la probabilidad de respuestas a solicitudes sensibles que otros modelos rechazarian; es necesario evaluar politicas de contenido antes de desplegarlo en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La longitud de contexto no esta disponible, lo que dificulta planificar casos de uso con ventanas largas.
- El soporte multilingue declarado se limita a ingles, chino y ruso; no hay datos sobre otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados pueden tener condiciones adicionales no detalladas en la informacion disponible.
- El repositorio ocupa 73,9 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Space de auditoria FP8 y abliteration: https://huggingface.co/spaces/mr-andrey-isachenko/fp8-abliteration-inspector
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
