# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-14B publicado por el desarrollador independiente mr-andrey-isachenko bajo el paraguas del proyecto Tenet Lab. El modelo parte de la arquitectura transformer densa de Qwen3-14B (14.768.307.200 parametros segun los pesos en safetensors) y aplica una bateria de tecnicas propietarias agrupadas bajo las etiquetas "Lancet", "Unslop", "Tri-Anchor" y "CKA", orientadas a reducir el comportamiento de "slop" (texto generico y de relleno), mejorar la obediencia a instrucciones y preservar subespacios de representacion durante la cuantizacion.

El modelo se distribuye en formato safetensors (BF16/FP8) y dispone de cuantizaciones GGUF oficiales en un repositorio complementario, lo que permite su despliegue tanto en vLLM como en llama.cpp, Ollama y LM Studio. La model card declara compatibilidad con tool calling, uso agentico, codigo y modo de razonamiento con etiquetas think, e incluye un model-index con resultados de IFEval, GSM8K y EQ-Bench Creative Writing & Slop.

Es relevante ahora porque combina un modelo base ampliamente conocido y con licencia Apache-2.0 con un pipeline de ajuste orientado a produccion (cuantizacion protegida, evaluacion de "readiness" y auditorias reproducibles), lo que facilita su evaluacion rapida frente al Qwen3-14B original sin cambiar de stack de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repositorio complementario |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen3-14B, sin cambios estructurales declarados en la informacion disponible. Sobre esa base, el autor aplica un pipeline propio denominado Tenet v2 (componentes H14+, H15, H16 y H17), que incluye tecnicas de "Unslop" para reducir texto de relleno y refusals, "Tri-Anchor" para el anclaje de contraste y "CKA" para proteger subespacios de representacion frente a la cuantizacion. La model card menciona ademas el uso de GRPO (Group Relative Policy Optimization) como parte del entrenamiento, y cita tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

El autor declara metricas internas de "readiness" en BF16/FP8 (Crest = 3.5974 frente a un umbral de 25.0, y una "FP8 re-leakage" del 2.5898%) y una auditoria Foundry de 12 semillas comparando Base, Naive y Tenet v2, con una tasa de cumplimiento directo de 1.00 en los tres casos y una tasa de exito de "unslop" de 0.917 en los tres. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) segun la model card.
- Generacion de codigo y soporte de tool calling / function calling.
- Uso agentico y razonamiento multi-paso (etiqueta "agentic").
- Capacidades multilingues limitadas a en, zh y ru segun la model card.
- Reduccion de "slop" y de refusals en escritura creativa (evaluado en EQ-Bench).
- Compatibilidad declarada con vLLM, llama.cpp, Ollama y LM Studio.
- Capacidad de ejecucion en SQL de solo lectura segun las pruebas internas del autor (variante CKA-Q4_K_M: 6/6).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con tool calling para consultar sistemas internos; su ajuste "unslop" reduce respuestas de relleno, lo que mejora la concision en produccion.
- Generacion de codigo en pipelines de CI/CD: con soporte de function calling puede integrarse en flujos que invocan herramientas (linters, tests) y devolver parches, desplegado en vLLM para throughput alto.
- Agentes de automatizacion de tareas: el modo agentico y el razonamiento multi-paso permiten encadenar llamadas a herramientas en flujos de operaciones.
- Asistencia en analisis de datos con SQL: la variante CKA-Q4_K_M fue validada por el autor en consultas SQL de solo lectura (6/6), lo que la hace adecuada para asistentes de BI con permisos restringidos.
- Despliegue en hardware de consumo: las cuantizaciones GGUF oficiales (Q4_K_M, Q5_K_M, etc.) permiten ejecutar el modelo en GPU consumer y en Mac mediante llama.cpp u Ollama.
- Generacion de contenido creativo: el modelo declara una tasa de slop y refusal del 8,33 % en EQ-Bench, lo que lo hace util para borradores de marketing o narrativa donde se quiere evitar texto generico.
- Entornos con requisitos de licencia permisiva: al ser Apache-2.0, puede incorporarse en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) en la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.25 |
| IFEval | Instruction-level Strict Accuracy | 0.444444 |
| GSM8K | Strict Match | 0.05 |
| GSM8K | Accuracy | 0.05 |
| GSM8K | Flexible Extract | 0.25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.083333 |

No se han publicado en la informacion disponible resultados comparativos con el Qwen3-14B base ni con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 28-30 GB para pesos, mas overhead de KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en FP8: aproximadamente 15 GB para pesos; cabe en una RTX 4090 (24 GB) o L40S.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 9-10 GB; cabe en RTX 3060 12 GB, RTX 4070, RTX 4090 y en Mac con 16 GB o mas de memoria unificada.
- VRAM estimada en GGUF Q8_0: aproximadamente 16 GB; requiere RTX 4080/4090 o superior.
- Opciones de despliegue: vLLM (recomendado por el autor para las evaluaciones), llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio y text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B | no disponible | Apache-2.0 | HF (safetensors + GGUF) | Fine-tune con pipeline Unslop/CKA |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible | Apache-2.0 | HF | Modelo original sin ajuste |
| Otros fine-tunes de Qwen3-14B | ~14,77 B | variable | variable | HF | Depende del autor; no disponible comparativa directa |

No se dispone en la informacion proporcionada de datos de rendimiento del Qwen3-14B base en los mismos benchmarks, por lo que no es posible cuantificar la mejora del fine-tune.

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse con cautela.
- El rendimiento en GSM8K es muy bajo (0.05 en Strict Match y Accuracy), lo que sugiere poca fiabilidad en matematicas y razonamiento aritmetico.
- IFEval con Prompt-level Strict Accuracy de 0.25 indica obediencia limitada a instrucciones estrictas a nivel de prompt.
- Solo se declaran tres idiomas (en, zh, ru); el castellano no figura como soportado, por lo que su calidad en espanol es incierta.
- El autor advierte que los cuantizadores uniformes de terceros degradan los "router gates" y la ortogonalidad del subespacio Lancet; recomienda usar exclusivamente los GGUF oficiales.
- Existe riesgo de alucinacion inherente a los modelos de 14 B, no cuantificado en la informacion disponible.
- La model card incluye enlaces promocionales y de venta (Pro Pack, creditos Foundry); no constituyen evidencia tecnica.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos de los datasets de entrenamiento propios del autor antes de un uso comercial a gran escala.
- El modelo base Qwen3-14B puede heredar sesgos de su corpus original; no se documentan evaluaciones de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
