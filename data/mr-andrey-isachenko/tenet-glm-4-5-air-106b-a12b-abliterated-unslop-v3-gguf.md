# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, realizada por el autor mr-andrey-isachenko, del modelo ajustado Tenet-106B-A12B-GLM4.5-Unslop-v3, que a su vez deriva del checkpoint base zai-org/GLM-4.5-Air de Z.ai. Se trata de un modelo de mezcla de expertos (MoE) con 110.468.824.832 parametros totales y 12B activos, orientado a generacion de texto conversacional, programacion, uso de herramientas y flujos agenticos.

El ajuste aplica la tecnica denominada Lancet (cirugia de subespacios para eliminar rechazos y "slop" en las respuestas) combinada con Unslop GRPO, y la cuantizacion emplea una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize. El modelo conserva las etiquetas de razonamiento del original (etiquetas think), soporta decodificacion especulativa con MTP y se distribuye bajo licencia Apache-2.0, lo que lo hace directamente desplegable en llama.cpp, Ollama, LM Studio o Jan.

Su relevancia actual radica en que ofrece una alternativa afinada y cuantizada de un MoE de gran tamano pero activacion reducida (12B), con contexto largo y soporte multilingue (en, zh, ru), publicada con benchmarks abiertos y un repositorio de 423,5 GB con multiples niveles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con MTP (multi-token prediction) |
| Parametros totales | 110.468.824.832 (aproximadamente 106B-110B) |
| Parametros activos | 12B (A12B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (incluye Q4_K_M, entre otros niveles) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo padre) |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-4.5-Air, un transformer de mezcla de expertos con 106B-110B parametros totales y 12B activos, que incorpora prediccion multi-token (MTP) para decodificacion especulativa. Sobre esta base, el autor aplica un ajuste fino denominado Lancet, descrito como cirugia de subespacios orientada a eliminar comportamientos de rechazo y "slop", seguido de Unslop GRPO (optimizacion por politica con recompensa grupal). Los datasets asociados en el Hub son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere datos de contraste, evaluacion de estilo y refuerzo sobre tareas SQL/incidentes.

La cuantizacion no es un pase uniforme de llama-quantize, sino una receta de precision mixta protegida por CKA (analisis de similitud de representaciones), orientada a preservar la calidad del modelo tras la compresion. El resultado se empaqueta en GGUF compatible con llama.cpp, Ollama, LM Studio y Jan, e incluye el tag imatrix. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (GSM8K, MATH-500).
- Generacion de codigo y tareas de programacion (tag coding).
- Uso de herramientas y function calling (tag tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Modo de razonamiento con etiquetas think heredado del modelo base.
- Capacidades multilingues en ingles, chino y ruso.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Tareas de SQL e incidentes (segun el dataset Tenet-Incident-SQL-RLVR).
- No se declara soporte de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento interno (etiquetas think) y puede integrarse en un backend con Ollama o llama.cpp para respuestas consistentes en ingles, chino y ruso.
- Generacion de codigo en produccion: su soporte de tool calling y su naturaleza MoE de 12B activos permiten integrarlo en pipelines de CI/CD o asistentes de IDE con latencia contenida.
- Agentes autonomos: los tags agentic y tool-use lo hacen adecuado para orquestacion de tareas multi-paso con llamadas a herramientas externas.
- Analisis de incidentes y consultas SQL: el ajuste sobre Tenet-Incident-SQL-RLVR lo orienta a tareas de diagnostico y generacion de consultas en entornos de datos.
- Razonamiento matematico asistido: con un 88,8% de accuracy en GSM8K (segun el autor) puede usarse en tutoria o verificacion de calculos.
- Despliegue en estaciones de trabajo con GPU consumer: al estar cuantizado en GGUF con niveles como Q4_K_M, es viable en equipos con 24-48 GB de VRAM o en Mac con memoria unificada.
- Evaluacion de estilo y reduccion de rechazos: util para equipos que necesitan un modelo menos restrictivo en dominios tecnicos, siempre respetando la licencia Apache-2.0.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals con vLLM, medidos sobre el checkpoint BF16 padre, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,824399 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,784685 |
| GSM8K | Accuracy | 0,887794 |
| GSM8K | Flexible Extract | 0,887794 |
| GPQA Diamond | Accuracy | 0,414141 |
| GPQA Diamond | Zero-shot Accuracy | 0,414141 |
| MMLU-Pro | Accuracy | 0,462302 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 110B parametros totales y cuantizacion Q4_K_M se requiere aproximadamente 60-70 GB de memoria, y en niveles de menor precision puede reducirse, pero el dato exacto no figura en la informacion.
- GPU recomendadas: no disponible; por tamano, se orienta a A100 80GB, H100 o configuraciones multi-GPU.
- GPU consumer: el modelo completo no cabe en una RTX 4090 (24 GB) en cuantizaciones estandar; el autor referencia variantes Compact/Edge de otros modelos para 4-16 GB, no para este.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado en las evaluaciones).
- Latencia y throughput: no disponibles; se menciona decodificacion especulativa via MTP como mecanismo de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Unslop-v3-GGUF | 110B | 12B | no disponible | Apache-2.0 | GGUF en HF |
| zai-org/GLM-4.5-Air (base) | 106B-110B | 12B | no disponible | Apache-2.0 | safetensors en HF |
| Tenet-106B-A12B-GLM4.5-Unslop-v3 (padre BF16) | 110B | 12B | no disponible | Apache-2.0 | safetensors en HF |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben interpretarse con cautela.
- El ajuste "de-refusal" puede incrementar el riesgo de respuestas inapropiadas en dominios sensibles; conviene aplicar filtros y politicas de uso.
- Riesgo de alucinacion propio de modelos de lenguaje; los resultados en GPQA Diamond (41,4%) y MMLU-Pro (46,2%) son moderados y no garantizan fiabilidad en conocimiento experto.
- Cobertura linguistica limitada a ingles, chino y ruso; no se declara soporte de espanol.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados deben respetarse segun sus propias condiciones.
- El repositorio ocupa 423,5 GB, lo que exige planificacion de almacenamiento y descarga selectiva de cuantizaciones.
- No se dispone de informacion sobre sesgos especificos ni sobre evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
