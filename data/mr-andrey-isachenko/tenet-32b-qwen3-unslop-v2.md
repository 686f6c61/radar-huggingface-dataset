# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-32B desarrollado por el autor independiente mr-andrey-isachenko dentro del proyecto Tenet Lab. El modelo parte de la arquitectura transformer densa de Qwen3-32B y aplica un pipeline propio denominado "Tenet v2" (variantes H15, H16, H14+ y H17) orientado a tres objetivos concretos: preservar la integridad del razonamiento con etiquetas think, eliminar el denominado "slop" (verbosidad y relleno en las respuestas) y reforzar el uso de herramientas y el razonamiento agéntico mediante GRPO.

El modelo mantiene los 32.762.123.264 parametros del Qwen3-32B original y se distribuye en safetensors (BF16/FP8), GGUF F16 y GGUF cuantizado CKA-Q4_K_M, con licencia Apache 2.0. Su propuesta de valor es un modelo de razonamiento de 32B con respuestas mas concisas y verificables, pensado para despliegue en vLLM y OpenRouter, y con soporte declarado de tool calling y generacion de codigo.

Es relevante por dos motivos: primero, porque demuestra un flujo de trabajo de ajuste fino reproducible sobre un modelo abierto consolidado; segundo, porque publica un conjunto de evaluaciones propias (Tenet OpenEvals sobre vLLM) con metricas de instrucciones, matematicas y conocimiento, ademas de datasets y un informe tecnico con DOI de Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, GGUF F16, GGUF CKA-Q4_K_M (receta 4.952 bpw, realizado 4.896 bpw) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-32B, sin modificaciones estructurales declaradas. El ajuste se realiza mediante un pipeline propio del proyecto Tenet (variantes H15, H16, H14+ y H17) que combina entrenamiento con GRPO (Group Relative Policy Optimization) y un conjunto de datasets publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El objetivo declarado del pipeline es el "unslop", es decir, reducir la verbosidad y el relleno en las respuestas, preservar la integridad de la cadena de pensamiento con etiquetas think y reforzar el comportamiento agéntico y el uso de herramientas.

El autor publica un informe de sistemas con DOI (10.5281/zenodo.24845085) y un paper v4 (10.5281/zenodo.24945467) que documentan la receta. La model card menciona verificaciones internas sobre artefactos generados (24/24 artefactos validos, integridad de CoT del 100%, 100% unslop, 6/6 consultas SQL de solo lectura) y una unica puerta no superada en la variante CKA-Q4_K_M con imatrix (97,92 HP, 23/24 semillas). No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con etiquetas think (modo thinking).
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Generacion y asistencia de codigo, incluyendo consultas SQL.
- Tool calling y function calling, reforzado mediante GRPO.
- Comportamiento agéntico y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Cumplimiento de instrucciones verificables (IFEval).
- Despliegue compatible con vLLM y OpenRouter.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con respuestas concisas gracias al ajuste "unslop", lo que reduce la verbosidad tipica de los modelos base en entornos de soporte.
- Generacion de codigo en produccion: el soporte de tool calling y su entrenamiento con GRPO permiten integrarlo en pipelines de CI/CD para generar parches, revisar diffs o escribir tests.
- Analisis de incidentes con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un uso orientado a generar consultas SQL de solo lectura para diagnostico de incidentes en produccion.
- Asistentes agénticos multi-paso: su capacidad de razonamiento con etiquetas think y de invocar herramientas lo hace adecuado para orquestadores de agentes que necesitan planificar y ejecutar subtareas.
- Razonamiento matematico asistido: con un 74,8% en MATH-500 y un 92,19% en GSM8K (extraccion flexible), es util para tutoria o verificacion de calculos en dominios acotados.
- Cumplimiento de instrucciones estrictas: con un 84,47% de precision estricta a nivel de prompt en IFEval, encaja en tareas de formateo y transformacion de datos donde el formato de salida es critico.
- Despliegue en infraestructura propia: las variantes GGUF F16 y CKA-Q4_K_M permiten servir el modelo en llama.cpp, Ollama o LM Studio ademas de vLLM.

## Benchmarks y rendimiento

Datos declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFEval | Precision estricta a nivel de prompt | 0,844732 |
| IFEval | Precision estricta a nivel de instruccion | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict match (CoT) | 0,809704 |
| GSM8K | Accuracy (extraccion matematica) | 0,921911 |
| GSM8K | Extraccion flexible | 0,921911 |
| GPQA Diamond | Accuracy zero-shot | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 65 GB de pesos, mas overhead de KV cache; se recomienda un minimo de 80 GB.
- VRAM estimada en FP8: aproximadamente 33 GB de pesos; encaja en una A100 80GB o H100 80GB con margen para contexto largo.
- VRAM estimada en GGUF CKA-Q4_K_M (4,896 bpw): aproximadamente 20 GB de pesos; cabe en una RTX 4090 (24 GB) con contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB para BF16/FP8; RTX 4090 o RTX 3090 (24 GB) para la variante Q4_K_M.
- Despliegue: vLLM para safetensors FP8/BF16; llama.cpp, Ollama y LM Studio para los GGUF; compatible con OpenRouter.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32,76B | no disponible | Apache 2.0 | Fine-tune de Qwen3-32B con GRPO y "unslop" |
| Qwen/Qwen3-32B | 32,76B | no disponible | Apache 2.0 | Modelo base; referencia directa |
| Otros fine-tunes de Qwen3-32B | ~32B | variable | variable | Depende del autor; no disponible |

No se dispone de datos comparativos de rendimiento frente a Qwen3-32B original ni frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo "verified: false").
- El modelo solo declara soporte para ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la model card, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- El ajuste "unslop" puede reducir la verbosidad pero tambien eliminar matices utiles en tareas que requieren explicaciones extensas.
- Riesgo de alucinacion inherente a los modelos de 32B, especialmente en GPQA Diamond (40,4% de accuracy), donde el conocimiento cientifico de nivel avanzado es limitado.
- La variante CKA-Q4_K_M con imatrix no supera una de las puertas internas del autor (clasificacion de artefactos, 97,92 HP); se recomienda BF16/FP8 o CKA-Q4_K_M puro para produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen3-32B y de los datasets empleados.
- El proyecto incluye enlaces promocionales y de venta (Pro Pack, creditos Foundry); no afectan a la licencia del modelo pero deben considerarse al evaluar el ecosistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
