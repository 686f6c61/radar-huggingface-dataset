# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-32B-Instruct, desarrollado por el usuario mr-andrey-isachenko dentro del proyecto Tenet. El modelo aplica una combinacion de tecnicas que el autor denomina "Lancet" (cirugia selectiva de subespacios de pesos para eliminar comportamientos de rechazo) y "Unslop" (eliminacion de muletillas y respuestas genericas mediante GRPO con compuertas), y se exporta como checkpoint en FP8 (E4M3) listo para proveedores de inferencia.

El objetivo declarado es reducir los rechazos innecesarios y el "slop" (texto generico, repetitivo o evasivo) del modelo base manteniendo sus capacidades de generacion de codigo, uso de herramientas y conversacion. El modelo tiene 32.763.876.352 parametros (arquitectura densa de Qwen2.5-32B) y se distribuye bajo licencia Apache 2.0, con safetensors como formato de pesos y compatibilidad directa con vLLM, OpenRouter, GGUF y MLX sin requerir codigo personalizado.

Su relevancia actual radica en que propone un flujo reproducible de "de-refusal" y "de-slop" con evaluaciones publicadas (IFEval, GSM8K, EQ-Bench) y una escalera de cuantizaciones GGUF oficiales, aunque los resultados de benchmarks son declarados por el autor y no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-32B-Instruct, familia Qwen2) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) en el repo principal; GGUF oficial (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repositorio complementario |
| Idiomas soportados | Ingles, chino, ruso (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo principal); GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B-Instruct, un transformer denso de 32.7 mil millones de parametros. Sobre esa base, el autor aplica dos etapas descritas en la model card: primero, una intervencion quirurgica sobre subespacios de pesos (denominada "Lancet") orientada a eliminar comportamientos de rechazo ("de-refusal"), y despues un ajuste con GRPO con compuertas ("gated unslop GRPO") para reducir muletillas y respuestas evasivas. El checkpoint final se exporta en FP8 (E4M3) sin codigo personalizado, sin `trust_remote_code` y sin `auto_map`, lo que permite cargarlo directamente en vLLM, proveedores de OpenRouter, GGUF y MLX.

El autor publica tres datasets asociados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas adicionales como DPO o RLHF clasico. La model card advierte que las cuantizaciones uniformes de terceros pueden comprimir de forma uniforme las compuertas del router y degradar la ortogonalidad del subespacio Lancet, por lo que recomienda usar la escalera GGUF oficial protegida con CKA.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y resolucion de problemas matematicos (con resultados declarados en GSM8K).
- Generacion de codigo y tareas de programacion (etiquetas coding, tool-use y agentic en el repositorio).
- Soporte de tool calling / function calling y flujos agente con razonamiento multi-paso (etiquetas agentic y tool-use).
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Reduccion de rechazos y de "slop" (texto generico o evasivo), con una tasa declarada de slop y rechazo de 0.0 en EQ-Bench Creative Writing & Slop.
- Compatibilidad directa con vLLM, OpenRouter, GGUF y MLX sin codigo personalizado.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con menor tasa de rechazos y respuestas evasivas, lo que reduce escalados innecesarios a agentes humanos en consultas legitimas.
- Generacion de codigo en produccion: al soportar tool calling y estar etiquetado como agentic y coding, puede integrarse en pipelines de CI/CD para generar parches, tests o revisiones de codigo asistidas.
- Agentes autonomos con uso de herramientas: su soporte de function calling y razonamiento multi-paso permite orquestar tareas que requieren llamadas a APIs externas, consultas a bases de datos o ejecucion de comandos.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para consultas SQL en contextos de incidentes, util en herramientas de observabilidad y respuesta a incidentes.
- Escritura creativa y generacion de contenido: la metrica declarada de slop y rechazo de 0.0 en EQ-Bench lo hace adecuado para tareas de redaccion donde se penalizan las respuestas genericas o evasivas.
- Despliegue en entornos con VRAM limitada: la escalera GGUF oficial (IQ4_XS a Q8_0) permite ejecutar el modelo en GPUs de consumo o Mac mediante llama.cpp, Ollama o LM Studio.
- Evaluacion comparativa de tecnicas de de-refusal: investigadores pueden usar el modelo y sus datasets asociados para reproducir y comparar metodos de cirugia de pesos y GRPO.

## Benchmarks y rendimiento

Los siguientes resultados son declarados por el autor del modelo en el model-index de la model card y no estan verificados por terceros. La fuente es "Tenet OpenEvals (vLLM)".

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.75 |
| IFEval | Instruction-level Strict Accuracy | 0.84127 |
| GSM8K | Strict Match | 0.225 |
| GSM8K | Accuracy | 0.225 |
| GSM8K | Flexible Extract | 0.675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.0 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, etc.) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo principal en FP8 (E4M3) ocupa 65.5 GB, por lo que requiere aproximadamente 66-70 GB de VRAM para cargar los pesos completos, mas memoria para el contexto KV.
- GPU recomendadas para FP8: H100, H200, A100 (80 GB) o GPUs con soporte nativo de FP8 como L40S; en configuraciones multi-GPU con tensor parallelism.
- Cabe en GPU de consumo: si, mediante las cuantizaciones GGUF oficiales (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) del repositorio complementario Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF. Con Q4_K_M el modelo puede caber en GPUs de 24 GB (RTX 3090, RTX 4090) y en Mac con memoria unificada.
- Opciones de despliegue: vLLM (soporte nativo, sin codigo personalizado), OpenRouter (proveedores compatibles), llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El autor incluye una herramienta CLI (`pip install tenet-lab`) con comandos `tenet fit`, `tenet inspect` y `tenet compact` para dimensionar VRAM y compactar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | 32.7B (denso) | No disponible | IFEval strict 0.75; GSM8K flexible 0.675 (declarado por el autor) | Apache 2.0 | Hugging Face, GGUF oficial, vLLM, OpenRouter |
| Qwen/Qwen2.5-32B-Instruct (modelo base) | 32.7B (denso) | 128K tokens (segun documentacion publica de Qwen2.5) | No disponible en esta ficha | Apache 2.0 | Hugging Face, vLLM, GGUF de terceros |
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32.7B (denso) | No disponible | No disponible | Apache 2.0 | Hugging Face (cuantizaciones GGUF oficiales) |

La comparativa con modelos de otros desarrolladores del mismo tamano (por ejemplo, Llama 3.1 70B o Mistral Large) no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-32B-Instruct es la referencia directa mas relevante, ya que Tenet-32B-Qwen2.5-Unslop-v1 es un fine-tune suyo.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros; deben interpretarse con cautela.
- La tasa de slop y rechazo de 0.0 en EQ-Bench indica una reduccion agresiva de rechazos, lo que puede aumentar el riesgo de generar contenido inapropiado o de responder a solicitudes que el modelo base rechazaria por politica de seguridad.
- La tecnica de "de-refusal" mediante cirugia de subespacios puede degradar la calibracion del modelo y su capacidad de negarse ante peticiones daninas; no se han publicado evaluaciones de seguridad en la informacion disponible.
- La longitud de contexto no se especifica en la model card; no debe asumirse el contexto de 128K del modelo base sin verificacion.
- Los idiomas soportados se limitan a ingles, chino y ruso segun la model card; el rendimiento en castellano no esta documentado.
- Las cuantizaciones uniformes de terceros pueden degradar la ortogonalidad del subespacio Lancet y las compuertas del router; el autor recomienda usar exclusivamente la escalera GGUF oficial protegida con CKA.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-32B-Instruct, por lo que deben respetarse tambien las condiciones de la licencia del modelo base.
- El repo principal en FP8 requiere hardware con soporte FP8 o conversion a otro formato para GPUs sin esa capacidad.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de robustez en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
