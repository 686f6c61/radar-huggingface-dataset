# mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3

## Resumen

Tenet-125B-A6B-Qwen3.8-Unslop-v3 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el autor mr-andrey-isachenko bajo el paraguas del proyecto Tenet Lab. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 180.000 millones de parametros totales segun los metadatos del Hub, de los cuales aproximadamente 6.000 millones estarian activos por token (de ahi la nomenclatura "A6B"), orientado a generacion de texto, razonamiento, codigo, uso de herramientas (tool calling) y flujos agenticos.

El modelo incorpora tecnicas de entrenamiento especificas del proyecto Tenet, como "unslop" (eliminacion de respuestas genericas o de relleno), GRPO (Group Relative Policy Optimization) y decodificacion especulativa con MTP (Multi-Token Prediction). Su licencia Apache 2.0 permite uso comercial sin restricciones, lo que lo hace relevante para equipos que necesitan un modelo grande de codigo abierto con capacidades agenticas y soporte multilingue en ingles, chino y ruso.

La ficha se basa en la informacion publicada en el Hub y en la model card; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), segun la nomenclatura A6B y los tags del modelo |
| Parametros totales | 179.999.981.459 (~180B) segun metadatos del Hub |
| Parametros activos | ~6B (inferido de la nomenclatura "A6B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (tag fp8); GGUF oficial en repositorio companero (IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio companero |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 180.000 millones de parametros totales y aproximadamente 6.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso de tamano equivalente. El modelo base es Qwen/Qwen3.8-Flash-Next, sobre el que se aplica un ajuste fino con tecnicas del proyecto Tenet: "unslop" (reduccion de respuestas genericas), GRPO para optimizacion de politicas y un pipeline orientado a capacidades agenticas y uso de herramientas.

Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluacion de estilo y refuerzo sobre tareas SQL/incidentes. El modelo incluye soporte de MTP (Multi-Token Prediction) para decodificacion especulativa, y se distribuye en formato FP8 para inferencia con vLLM. No se dispone de datos sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multilingue (ingles, chino y ruso).
- Razonamiento y resolucion de problemas matematicos (GSM8K, MATH-500).
- Generacion de codigo y tareas de programacion (tag coding).
- Tool calling y function calling (tag tool-use).
- Flujos agenticos y razonamiento multi-paso (tag agentic).
- Modo de razonamiento con etiquetas think (segun la model card del proyecto base y los tags).
- Capacidades de vision imagen-texto (tag image-text-to-text y pipeline declarado en el Hub).
- Decodificacion especulativa mediante MTP para reducir latencia.
- Compatibilidad con endpoints y despliegue en vLLM y OpenRouter (tags endpoints_compatible, vllm, openrouter).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos (pedidos, tickets, bases de conocimiento) y mantener el contexto de la conversacion.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD y asistentes de IDE gracias a su soporte de tool calling y su capacidad de razonamiento multi-paso, permitiendo generar parches, explicar errores y proponer refactorizaciones.
- Agentes autonomos de resolucion de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en tareas de diagnostico SQL e incidentes, adecuado para agentes que consultan bases de datos y proponen mitigaciones.
- Analisis de imagenes y documentos: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion documental.
- Asistentes de investigacion y analisis matematico: con un 96,9% de acierto en GSM8K y un 53,2% en MATH-500, es util para tutoria matematica y resolucion de problemas de nivel escolar y universitario basico.
- Evaluacion y moderacion de contenido generado: el ajuste "unslop" reduce respuestas genericas, lo que resulta util en sistemas que requieren respuestas concretas y no plantillas vacias.
- Despliegue en entornos con GPU limitada mediante cuantizacion GGUF oficial (IQ2_XS a Q8_0), permitiendo ejecutar el modelo en estaciones de trabajo o servidores con VRAM reducida.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy | 0,348485 |
| GPQA Diamond | Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

Fuente declarada: Tenet OpenEvals (vLLM). No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 180B parametros totales en FP8 se requiere aproximadamente 180 GB de VRAM para los pesos, mas overhead de KV cache y activaciones. Con cuantizaciones GGUF de 2 a 8 bits, el rango estimado va de ~45 GB (IQ2_XS) a ~180 GB (Q8_0).
- GPU recomendadas: para FP8 completo, multiples H100 (80 GB) o A100 (80 GB) en configuracion tensor-parallel; para cuantizaciones bajas, una o dos RTX 4090 (24 GB) o A6000 (48 GB) podrian ser suficientes en IQ2_XS/IQ3_M.
- Cabe en GPU consumer: si, en cuantizaciones IQ2_XS, IQ3_M o IQ4_XS, con limitaciones de calidad y contexto.
- Opciones de despliegue: vLLM (soporte FP8 y MTP), llama.cpp, Ollama y LM Studio mediante los GGUF oficiales del repositorio companero; OpenRouter para acceso via API.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 | ~180B totales / ~6B activos | no disponible | Apache 2.0 | Hugging Face, GGUF oficial |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos MoE de ~100-200B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El modelo base Qwen/Qwen3.8-Flash-Next es la referencia directa, pero no se han publicado sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un finetune de Qwen3.8-Flash-Next, hereda los sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; los resultados de GPQA Diamond (34,8%) y MMLU-Pro (51,3%) indican un rendimiento moderado en conocimiento cientifico y razonamiento experto, por lo que conviene validar respuestas en dominios especializados.
- Limitaciones de contexto o idioma: solo se declaran ingles, chino y ruso; no hay soporte documentado para castellano. La longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los benchmarks son declarados por el autor y no estan verificados; la model card advierte de que cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet y los gates del router MoE, por lo que se recomienda usar los GGUF oficiales con receta CKA-protected. El modelo se distribuye en FP8, lo que requiere hardware compatible para aprovechar el formato.
- El repositorio ocupa 360 GB, lo que implica requisitos de almacenamiento considerables para descarga completa.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
