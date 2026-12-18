# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen
Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Tenet-35B-A3B-Qwen3.6-Unslop-v3, un fine-tune del Qwen/Qwen3.6-35B-A3B realizado por mr-andrey-isachenko mediante su pipeline "Lancet" de de-refusal y de-slop. El modelo base es un transformer MoE (mixture of experts) de 35B parametros totales con 3B activos, orientado a generacion de texto y vision (pipeline image-text-to-text).

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantizacion mixta Strata-MLX (en lugar de un convert uniforme de 4 bits), soporte nativo para Apple Silicon via mlx-lm y mlx-vlm, y una receta de fine-tuning que elimina rechazos y "slop" conversacional. El repo ocupa 22,4 GB y declara licencia Apache-2.0, con soporte para ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con MTP (multi-token prediction) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (receta Strata-MLX de precision mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 22,4 GB en repo |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del Qwen3.6-35B-A3B: 35B parametros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso equivalente. Los tags indican soporte de MTP (multi-token prediction) y decodificacion especulativa, tecnicas que aceleran la generacion autoregresiva al predecir varios tokens por paso.

Sobre el base se aplico un fine-tune "Unslop-v3" con el motor Lancet del autor, orientado a eliminar comportamientos de rechazo y respuestas genericas. Los datasets asociados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La cuantizacion se realizo con la receta Strata-MLX de precision mixta, que asigna bits de forma no uniforme segun la sensibilidad de cada capa, en lugar de un convert 4-bit uniforme de mlx_lm.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en GSM8K y MATH-500).
- Capacidades multimodales de vision: el pipeline es image-text-to-text y los tags incluyen vision.
- Soporte multilingue en ingles, chino y ruso.
- Decodificacion especulativa y MTP para acelerar inferencia.
- Comportamiento "desinhibido" (de-refusal) por el fine-tune Lancet, con menor tendencia a rechazar peticiones.
- Compatibilidad con LM Studio y con el ecosistema MLX (mlx-lm, mlx-vlm).
- No se documenta explicitamente soporte de tool calling ni de agentes multi-paso.

## Casos de uso
- Asistente conversacional local en Apple Silicon: el modelo corre nativo via MLX en Macs con memoria unificada, con 4-bit para reducir huella y MTP para mejorar latencia en respuestas largas.
- Analisis de imagenes con texto asociado: al declarar pipeline image-text-to-text, puede usarse para describir imagenes, extraer informacion de capturas o documentos escaneados y responder preguntas sobre ellos.
- Resolucion de problemas matematicos y razonamiento cuantitativo: los resultados declarados en GSM8K (~94%) y MATH-500 (~82%) lo hacen adecuado para tutoria o generacion de ejercicios resueltos.
- Generacion de codigo y SQL en pipelines internos: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico en consultas SQL para analisis de incidentes, util en herramientas de observabilidad.
- Atencion al cliente en produccion con menor tasa de rechazos: el fine-tune de-refusal reduce respuestas evasivas, aunque requiere revision de seguridad propia.
- Evaluacion de instrucciones estrictas: el 82,8% prompt-level y 88,2% instruction-level en IFEval lo hace util para tareas que exigen cumplir formatos y restricciones.
- Prototipado rapido en LM Studio: al estar empaquetado para LM Studio, permite pruebas de concepto sin infraestructura GPU dedicada.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados), fuente Tenet OpenEvals (vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,8281 |
| IFEval | Instruction-level Strict Accuracy | 0,8825 |
| MATH-500 | Accuracy | 0,8240 |
| GSM8K | Strict Match | 0,9439 |
| GSM8K | Accuracy | 0,9431 |
| GSM8K | Flexible Extract | 0,9431 |
| GPQA Diamond | Accuracy | 0,4343 |
| GPQA Diamond | Zero-shot Accuracy | 0,4343 |
| MMLU-Pro | Accuracy | 0,7460 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: el repo pesa 22,4 GB en pesos 4-bit; la inferencia requiere al menos ~24 GB de memoria unificada o VRAM para cargar los pesos completos con margen para KV cache.
- Plataforma objetivo: Apple Silicon (M-series) con memoria unificada de 32 GB o superior; el tag apple-silicon y la libreria mlx indican que no esta pensado para CUDA.
- GPU consumer: no cabe en GPUs consumer de 16 GB ni en RTX 4090 (24 GB) por el formato MLX; para NVIDIA habria que convertir a GGUF o usar el modelo base en otro formato.
- Despliegue: MLX (mlx-lm, mlx-vlm), LM Studio; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este repo concreto (los benchmarks se midieron en vLLM sobre otra variante).
- Latencia y throughput: no disponible; el MTP y la decodificacion especulativa deberian mejorar el throughput frente a un MoE sin estas tecnicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit | 35B totales / 3B activos | no disponible | Apache-2.0 | MLX 4-bit | Fine-tune de-refusal, vision, solo Apple Silicon |
| Qwen/Qwen3.6-35B-A3B (base) | 35B / 3B | no disponible | Apache-2.0 | safetensors | Modelo original sin fine-tune |
| Tenet-Qwen3.6-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B / 3B | no disponible | no disponible | GGUF (~9,7 GiB) | Version compacta v4 del mismo autor, para GPU consumer |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF | 4B | no disponible | no disponible | GGUF (~2,6 GiB) | Alternativa ligera del mismo ecosistema |

## Limitaciones y advertencias
- El fine-tune "Abliterated/Unslop" reduce los rechazos del modelo; en produccion conviene anadir capas de moderacion propias para evitar usos indebidos.
- Los benchmarks son declarados por el autor y marcados como no verificados; deben tomarse como orientativos.
- GPQA Diamond en ~43% indica rendimiento moderado en razonamiento cientifico de alto nivel, muy por debajo de modelos frontier.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta documentado.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente usable en infraestructura NVIDIA sin conversion.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo tiene 0 likes y 365 descargas; es un proyecto de autor individual, con menor validacion comunitaria que modelos oficiales.
- Aunque la licencia es Apache-2.0, el modelo base y los datasets pueden tener condiciones adicionales que conviene revisar antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo fuente sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web: https://tenet-lab.org
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI v4 Paper: https://doi.org/10.5281/zenodo.24945467
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
