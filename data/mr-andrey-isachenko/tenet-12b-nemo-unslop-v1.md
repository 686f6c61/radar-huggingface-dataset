# mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1

## Resumen

Tenet-12B-Nemo-Unslop-v1 es un ajuste fino (fine-tune) del modelo Mistral-Nemo-Instruct-2407 de 12.247.782.400 parametros, desarrollado por el autor mr-andrey-isachenko dentro de su familia de modelos Tenet. El modelo se presenta como un checkpoint listo para proveedores, exportado en FP8 (E4M3) y sin codigo personalizado ni necesidad de `trust_remote_code` ni `auto_map`, lo que permite integrarlo directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El ajuste se centra en lo que el autor denomina "surgical de-refusal and de-slop work" mediante su motor Lancet, finalizado con GRPO con compuerta (gated unslop GRPO). Resuelve el problema de las respuestas excesivamente cautelosas o genericas ("slop") en tareas conversacionales, agenticas, de uso de herramientas y de programacion, manteniendo la base Mistral-Nemo. Su relevancia actual radica en que ofrece un modelo de 12B con licencia Apache-2.0, cuantizaciones GGUF oficiales y compatibilidad con despliegues estandar, orientado a entornos de produccion y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de mistralai/Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo llama.cpp usa `-c 16384`) |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; GGUF oficial con IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en repo companero |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Instruct-2407, una arquitectura transformer densa de 12.247.782.400 parametros. Sobre esa base, el autor aplica un proceso de ajuste fino denominado Lancet, consistente en trabajo quirurgico de "de-refusal" y "de-slop" (eliminacion de rechazos excesivos y de respuestas genericas), finalizado con GRPO con compuerta ("gated unslop GRPO"). El autor menciona tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, aunque no se detalla el numero de tokens ni la composicion del dataset.

Como innovacion tecnica destacable, el autor advierte que las cuantizaciones uniformes genericas de terceros comprimen uniformemente las compuertas del router MoE y degradan la ortogonalidad del subespacio Lancet, por lo que recomienda usar las cuantizaciones GGUF oficiales "CKA-protected". El checkpoint se exporta en FP8 (E4M3) para despliegue directo en proveedores, sin `auto_map` ni codigo personalizado. No se proporcionan detalles sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y matematicas (evaluado en GSM8K con distintos modos de extraccion).
- Programacion y generacion de codigo (etiquetado como "coding" y "agentic").
- Uso de herramientas y function calling (etiquetado como "tool-use").
- Razonamiento agente y multi-paso (etiquetado como "agentic").
- Seguimiento de instrucciones (evaluado con IFEval).
- Escritura creativa con baja tasa de "slop" y rechazo (evaluado con EQ-Bench Creative Writing & Slop).
- Capacidades especiales de la familia Tenet: reduccion de rechazos excesivos y de respuestas genericas ("unslop"), y ajuste especifico para tareas SQL/incidentes segun el dataset Tenet-Incident-SQL-RLVR.
- Compatibilidad con endpoints y despliegue en vLLM, OpenRouter, GGUF y MLX.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso con menor tasa de rechazos y respuestas genericas, gracias al ajuste "unslop" del autor, lo que reduce friccion en dialogos de soporte.
- Agentes con uso de herramientas: su etiquetado "tool-use" y "agentic" lo hace adecuado para orquestar llamadas a funciones y flujos multi-paso en pipelines de automatizacion.
- Generacion de codigo en produccion: puede integrarse en flujos de asistencia a programadores y revision de codigo, con despliegue estandar en vLLM sin codigo personalizado.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para tareas de diagnostico y consultas SQL, util en herramientas de observabilidad y bases de datos.
- Escritura creativa y generacion de contenido: la metrica de Slop & Refusal Rate de 0.0 en EQ-Bench indica un comportamiento adecuado para contenido creativo sin rechazos innecesarios.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF oficiales (IQ4_XS a Q8_0) permiten ejecutarlo en GPU de consumo y Mac mediante Ollama, llama.cpp o LM Studio.
- Servicio de inferencia en produccion: el checkpoint FP8 (E4M3) y la compatibilidad con vLLM y OpenRouter permiten servirlo como API compatible con endpoints.
- Razonamiento matematico asistido: util para tareas de resolucion de problemas con extraccion flexible de respuestas, aunque con precision estricta limitada.

## Benchmarks y rendimiento

Datos declarados por el autor (fuente: Tenet OpenEvals (vLLM), `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.55 |
| IFEval | Instruction-level Strict Accuracy | 0.650794 |
| GSM8K | Strict Match | 0.35 |
| GSM8K | Accuracy | 0.35 |
| GSM8K | Flexible Extract | 0.775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.0 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos para estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el repo pesa 32.6 GB y el checkpoint principal es FP8 (E4M3), por lo que el despliegue en precision completa/FP8 requiere aproximadamente 12-13 GB de VRAM solo para pesos; las cuantizaciones GGUF oficiales reducen el requisito segun el nivel elegido.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. El autor menciona el uso de vLLM y un notebook de Colab para T4.
- Compatibilidad con GPU de consumo: si, mediante las cuantizaciones GGUF oficiales (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0), que el autor presenta como aptas para GPU de 4-16 GB y Mac.
- Opciones de despliegue: vLLM, OpenRouter, GGUF (llama.cpp, Ollama, LM Studio), MLX y text-generation-inference (etiquetado como endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota del autor: preferir las cuantizaciones GGUF oficiales "CKA-protected" frente a cuantizaciones uniformes de terceros, que degradan la ortogonalidad del subespacio Lancet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-12B-Nemo-Unslop-v1 | 12.247.782.400 | no disponible | apache-2.0 | Hugging Face (safetensors, GGUF, FP8) |
| mistralai/Mistral-Nemo-Instruct-2407 (modelo base) | 12.247.782.400 | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos de la familia Tenet | no disponible | no disponible | no disponible | Hugging Face (coleccion Tenet v1) |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El modelo base Mistral-Nemo-Instruct-2407 es el referente directo, y el autor mantiene una coleccion Tenet v1 con otros modelos de la familia, pero no se ofrecen datos de rendimiento comparativos.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como `verified: false`; no han sido verificados de forma independiente.
- La precision estricta en GSM8K es baja (0.35 en Strict Match y Accuracy), aunque la extraccion flexible alcanza 0.775; el razonamiento matematico estricto puede ser limitado.
- El ajuste "de-refusal" puede reducir los mecanismos de rechazo ante solicitudes sensibles; es necesario evaluar el comportamiento de seguridad antes de usarlo en produccion.
- El autor advierte que las cuantizaciones uniformes de terceros degradan el modelo; usar las GGUF oficiales.
- Solo se declaran tres idiomas soportados (en, zh, ru); el rendimiento en castellano no esta documentado.
- La longitud de contexto no se indica en la informacion proporcionada; el ejemplo de llama.cpp usa 16384 tokens.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets empleados.
- No se detallan sesgos conocidos ni datos de entrenamiento (tokens, composicion), lo que limita la evaluacion de riesgos.
- El autor menciona que las cuantizaciones genericas comprimen las compuertas del router MoE, aunque el modelo base es denso; se recomienda precaucion con el material del autor.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- Repo GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
