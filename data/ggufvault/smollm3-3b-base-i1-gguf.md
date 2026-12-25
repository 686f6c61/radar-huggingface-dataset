# ggufvault/SmolLM3-3B-Base-i1-GGUF

## Resumen

SmolLM3-3B-Base-i1-GGUF es una recopilación de pesos cuantizados en formato GGUF del modelo base SmolLM3-3B-Base de HuggingFaceTB, publicada por el usuario ggufvault. El modelo original es un transformer causal de 3,08 mil millones de parámetros y 64K tokens de contexto, diseñado para generación de texto multilingüe (inglés, francés, español, italiano, portugués, chino, árabe y ruso). Esta variante i1-GGUF aplica cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas con un corpus híbrido de chat, herramientas, código y razonamiento.

La relevancia de esta ficha reside en que empaqueta un modelo de 3B con ventana larga en archivos ligeros para ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantización con protección de tensores de embedding y salida en Q8_0 (perfil sota_protect) busca preservar calidad frente a cuantizaciones k-quant estándar equivalentes.

No es un modelo instruct, sino la versión base: no incorpora plantilla de chat ni alignamiento por RLHF, por lo que su uso en aplicaciones conversacionales requiere prompt engineering o un ajuste posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (SmolLM3ForCausalLM) |
| Parámetros totales | 3.075.098.624 (3,08B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (calibración imatrix) |
| Idiomas soportados | en, fr, es, it, pt, zh, ar, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B-Base emplea una arquitectura transformer causal estándar de 3,08B de parámetros, con una ventana de contexto máxima de 65.536 tokens. No se dispone en la información proporcionada de detalles adicionales sobre número de capas, dimensión oculta o uso de GQA, ni sobre el volumen o composición del dataset de preentrenamiento original, ni si se aplicaron técnicas de RLHF o DPO (la versión Base no suele incluirlas).

La cuantización i1-GGUF se ha generado con llama.cpp y utiliza cuantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) con imatrix. La calibración emplea el corpus bartowski_v6 en su variante GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El perfil sota_protect mantiene los tensores de salida y de embedding en Q8_0 para reducir la degradación de calidad.

## Capacidades

- Generación de texto en ocho idiomas: inglés, francés, español, italiano, portugués, chino, árabe y ruso.
- Modelo base sin alignamiento: capacidad de continuación de texto y few-shot prompting, no de seguimiento fiable de instrucciones conversacionales.
- Contexto largo de hasta 65.536 tokens, con rendimiento medido en Ruler 32k (76,35), 64k (67,85) y 128k (61,03) en el modelo base.
- Razonamiento matemático y de sentido común en formato few-shot (GSM8K 5-shot 67,63; MATH 4-shot 46,10).
- Generación de código en tareas puntuales (HumanEval+ 30,48; MBPP+ 52,91).
- No incluye modo de pensamiento (etiquetas think), visión, audio ni tool calling nativo; al ser la variante Base, estas capacidades no están incorporadas.
- Ejecutable en entornos ligeros: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX según los tags del repositorio.

## Casos de uso

- Autocompletado de texto y código en IDE: al ser un modelo base, funciona bien como motor de continuación de contexto para plugins de autocompletado en local, sin dependencia de API.
- Procesamiento de documentos largos en local: sus 64K tokens de contexto permiten resumir o extraer información de contratos, informes o transcripciones sin truncar el material.
- Generación de datos sintéticos: sirve como modelo generador en pipelines de aumento de datos o destilación, continuando prompts con estilo controlado en varios idiomas.
- Traducción y adaptación multilingüe con few-shot: los benchmarks Flores-200 del modelo base (62,85 en francés, 48,25 en español) lo hacen utilizable como base para experimentos de traducción entre los ocho idiomas soportados.
- Prototipado de asistentes conversacionales: al ser base, se recomienda aplicar instrucciones o un ajuste ligero (LoRA) antes de integrarlo en chats; útil como punto de partida en entornos con poca VRAM.
- Investigación en cuantización: la disponibilidad simultánea de IQ3_M, IQ4_XS e IQ4_NL permite estudiar la degradación de calidad frente a los k-quants estándar del repositorio hermano.
- Despliegue en portátiles y equipos sin GPU: con cuantizaciones IQ3/IQ4, el modelo puede ejecutarse íntegramente en CPU mediante llama.cpp u Ollama, útil para demos offline.

## Benchmarks y rendimiento

Resultados del modelo base (pre-cuantización), tomados de la model card:

| Categoría | Métrica | SmolLM3-3B | Qwen2.5-3B | Llama3-3.2B | Qwen3-1.7B-Base | Qwen3-4B-Base |
|---|---|---|---|---|---|---|
| Razonamiento | HellaSwag | 76,15 | 74,19 | 75,52 | 60,52 | 74,37 |
| | ARC-CF (media) | 65,61 | 59,81 | 58,58 | 55,88 | 62,11 |
| | Winogrande | 58,88 | 61,41 | 58,72 | 57,06 | 59,59 |
| | CommonsenseQA | 55,28 | 49,14 | 60,60 | 48,98 | 52,99 |
| Conocimiento | MMLU-CF (media) | 44,13 | 42,93 | 41,32 | 39,11 | 47,65 |
| | MMLU Pro CF | 19,61 | 16,66 | 16,42 | 18,04 | 24,92 |
| | PIQA | 78,89 | 78,35 | 78,51 | 75,35 | 77,58 |
| | OpenBookQA | 40,60 | 40,20 | 42,00 | 36,40 | 42,40 |
| | BoolQ | 78,99 | 73,61 | 75,33 | 74,46 | 74,28 |
| Código y matemáticas | HumanEval+ | 30,48 | 34,14 | 25,00 | 43,29 | 54,87 |
| | MBPP+ | 52,91 | 52,11 | 38,88 | 59,25 | 63,75 |
| | MATH (4-shot) | 46,10 | 40,10 | 7,44 | 41,64 | 51,20 |
| | GSM8K (5-shot) | 67,63 | 70,13 | 25,92 | 65,88 | 74,14 |
| Contexto largo | Ruler 32k | 76,35 | 75,93 | 77,58 | 70,63 | 83,98 |
| | Ruler 64k | 67,85 | 64,90 | 72,93 | 57,18 | 60,29 |
| | Ruler 128k | 61,03 | 62,23 | 71,30 | 43,03 | 47,23 |

En español, el modelo base obtiene MLMM Hellaswag 65,85, Belebele 47,00, Global MMLU (CF) 38,51 y Flores-200 (5-shot) 48,25, superando a Qwen2.5-3B y Llama3.2 3B en MLMM Hellaswag y Global MMLU.

No hay benchmarks específicos publicados para los pesos cuantizados IQ de esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en IQ4_XS con 4K de contexto, alrededor de 1,8 GB en IQ3_M y cerca de 3,5 GB en IQ4_NL con contextos largos, según el tamaño del KV cache.
- Repo completo: 5,3 GB (incluye todas las variantes GGUF).
- GPUs recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, GTX 1660, RTX 4060 en adelante); en servidores, A100, H100 o L4 funcionan sin problemas aunque son sobredimensionadas.
- Cabe en GPU consumer: sí, en tarjetas de 4-8 GB (RTX 3050, RTX 4060, RTX 2060) y en Apple Silicon con 8 GB unificados o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, transformers.js y ONNX (según tags del repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SmolLM3-3B-Base (esta cuantización) | 3,08B | 65.536 | Apache 2.0 | Variante base sin alignamiento, GGUF IQ |
| Qwen2.5-3B | ~3B | 32.768 (modelo comparable) | Apache 2.0 | Mejor HumanEval+ (34,14) y GSM8K (70,13) que SmolLM3-3B-Base |
| Llama 3.2 3B | ~3B | 128K | Llama 3.2 Community License | Mejor Ruler 64k/128k; peor en matemáticas (GSM8K 25,92) |
| Qwen3-4B-Base | ~4B | 32.768 (según ficha de referencia) | Apache 2.0 | Mejor en MMLU Pro y HumanEval+, pero mayor tamaño |

En los benchmarks del modelo base, SmolLM3-3B-Base destaca en tareas de razonamiento y conocimiento en inglés y en idiomas europeos (francés, español, italiano, alemán), pero cae frente a Qwen3-4B-Base en código y matemáticas.

## Limitaciones y advertencias

- Es la versión Base: no sigue instrucciones, no tiene plantilla de chat ni alignamiento; usarla directamente en producción conversacional requiere ajuste o prompt engineering específico.
- Riesgo de alucinación alto en un modelo de 3B sin RLHF; supervisar siempre las salidas en casos de uso crítico.
- Degradación de calidad por cuantización: las variantes IQ3_M e IQ4_XS sacrifican precisión frente a Q8_0 o Q6_K; para tareas sensibles se recomienda IQ4_NL o los k-quants del repositorio hermano.
- La ficha incluye resultados de idiomas como alemán en la tabla de benchmarks del modelo base, pero el listado oficial de idiomas del repo no incluye "de"; conviene validar el rendimiento real en alemán antes de usarlo.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero no hay garantías del modelo ni del proceso de cuantización.
- Calibración del imatrix con mezcla chat/tool/code/CoT: puede sesgar ligeramente el comportamiento en dominios muy alejados de ese corpus.
- El repo pesa 5,3 GB por incluir varias variantes; para despliegue descargar solo el archivo GGUF necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/SmolLM3-3B-Base-i1-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Repositorio de k-quants estándar: https://huggingface.co/ggufvault/SmolLM3-3B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca (logo): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
