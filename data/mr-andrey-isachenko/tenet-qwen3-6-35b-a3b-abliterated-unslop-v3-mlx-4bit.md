# mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit es una cuantizacion de 4 bits en formato MLX del fine-tune Tenet-35B-A3B-Qwen3.6-Unslop-v3, desarrollado por el laboratorio independiente de Andrey Isachenko (mr-andrey-isachenko) sobre el modelo base Qwen/Qwen3.6-35B-A3B de Alibaba. El modelo conserva la arquitectura MoE del original (35.107 millones de parametros totales, con 3.000 millones activos por token segun la nomenclatura A3B) y anade un proceso de "de-refusal" (abliteration) y "de-slop" (eliminacion de respuestas genericas) mediante la tecnica Lancet, ademas de soporte de vision (pipeline image-text-to-text).

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un MoE de 35B optimizado para Apple Silicon mediante la receta Strata-MLX de precision mixta, soporte multimodal de imagen-texto, y decodificacion especulativa con MTP (multi-token prediction). El resultado es un modelo conversacional y de razonamiento que cabe en 22,4 GB de repositorio y puede ejecutarse nativamente con mlx, mlx-lm y mlx-vlm en equipos con memoria unificada, o mediante la escalera GGUF oficial en CUDA, Linux y Windows.

La licencia Apache 2.0 y los idiomas declarados (ingles, chino y ruso) lo sitúan como una alternativa practica para despliegues locales de razonamiento, matematicas e instrucciones estrictas, aunque con caveats importantes derivados del proceso de abliteration y de la ausencia de verificacion independiente de sus benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5 MoE), con MTP y decodificacion especulativa |
| Parametros totales | 35.107.181.936 (35,1B) |
| Parametros activos | 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con receta Strata-MLX de precision mixta; escalera GGUF oficial con proteccion CKA |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), GGUF en el repositorio hermano |
| Tamano del repositorio | 22,4 GB |
| Libreria | mlx |
| Pipeline | image-text-to-text (vision) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |
| Dataset de entrenamiento | Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR |
| DOI | 10.5281/zenodo.24705758 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) en el que solo se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un denso de 35B. Sobre esa base, el autor aplica un fine-tune quirurgico con el motor Lancet que combina dos objetivos: abliteration (eliminacion de comportamientos de rechazo) y unslop (correccion de respuestas genericas o de relleno). El proceso se apoya en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo orientado a generacion de SQL y razonamiento sobre incidentes.

La innovacion tecnica principal de esta version MLX es la receta Strata-MLX de precision mixta, que mantiene en BF16 o 8 bits los pesos fragiles del MoE (routers `ffn_gate_inp` y `shared_expert`) para que los logits de enrutamiento de expertos sean identicos a bit respecto al checkpoint original, y solo comprime la capacidad "fria". Ademas, el modelo incorpora MTP (multi-token prediction) y decodificacion especulativa, y conserva las capacidades de vision del modelo base, lo que permite entrada image-text-to-text. No se dispone de datos sobre el numero exacto de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de plantilla de chat.
- Razonamiento matematico y resolucion de problemas con chain-of-thought (resultados de GSM8K y MATH-500 en la seccion de benchmarks).
- Generacion de codigo y SQL, con dataset especifico de RLVR orientado a incidentes SQL.
- Cumplimiento estricto de instrucciones (IFEval prompt-level e instruction-level).
- Vision image-text-to-text: descripcion de graficos, imagenes y documentos.
- Soporte de tool calling y function calling segun los tags del modelo (conversational, text-generation).
- Capacidades de agente y razonamiento multi-paso gracias a MTP y decodificacion especulativa.
- Multilingue en ingles, chino y ruso.
- Modo de razonamiento con etiquetas think (herencia de la familia Qwen3).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto conversacional y plantilla de chat, y su naturaleza MoE con 3B activos reduce el coste por token en despliegues locales.
- Generacion de codigo y SQL en produccion: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para consultas SQL y razonamiento sobre incidentes, lo que lo hace adecuado para asistentes de bases de datos y pipelines de analitica.
- Razonamiento matematico asistido: con un 94,3% en GSM8K y un 82,4% en MATH-500, es util para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Procesamiento de documentos con vision: al soportar image-text-to-text, puede describir graficos, extraer informacion de capturas y responder preguntas sobre imagenes en flujos de analisis documental.
- Despliegue local en Apple Silicon: la cuantizacion MLX 4-bit permite ejecutarlo en Macs con memoria unificada mediante mlx-vlm y LM Studio, sin necesidad de GPU dedicada.
- Agentes autonomos con tool calling: la combinacion de function calling, MTP y decodificacion especulativa facilita bucles de agente con latencia reducida en tareas de automatizacion.
- Generacion de contenido multilingue: cubre ingles, chino y ruso para localizacion de documentacion tecnica y respuestas de soporte.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, medidos sobre el checkpoint padre FP8 con Tenet OpenEvals sobre vLLM, 3.566 prompts). La conversion Strata-MLX 4-bit los mantiene dentro del ruido de medicion segun el autor. No verificados de forma independiente.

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

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 22,4 GB en 4-bit MLX; en Apple Silicon se necesita al menos 24 GB de memoria unificada para cargar los pesos, y 32 GB o mas para contexto largo y vision.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 Pro, Max y Ultra) para la version MLX; para la version GGUF, GPUs NVIDIA (RTX 4090, A100, H100) o AMD via llama.cpp.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizacion GGUF Q4 y en Macs con 24 GB o mas de memoria unificada.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm, LM Studio (Apple Silicon); llama.cpp, Ollama y vLLM (via GGUF o checkpoint padre) en CUDA/Linux/Windows.
- Latencia y throughput: no disponibles de forma oficial; la decodificacion especulativa con MTP deberia reducir la latencia frente a un denso equivalente, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Benchmarks clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tenet-Qwen3.6-35B-A3B-Unslop-v3-MLX-4bit | 35,1B | 3B | no disponible | GSM8K 0,94; MMLU-Pro 0,75; GPQA 0,43 | Apache 2.0 | Hugging Face, MLX y GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,1B | 3B | no disponible | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Tenet-35B-A3B-Qwen3.6-Unslop-v3 (padre FP8) | 35,1B | 3B | no disponible | mismos resultados declarados | Apache 2.0 | Hugging Face |
| Modelos densos de ~30B (referencia generica) | ~30B | 30B | variable | variable | variable | variable |

La comparativa directa con alternativas de la misma categoria (MoE de ~35B con ~3B activos) no esta disponible en la informacion proporcionada; el competidor natural es el propio Qwen3.6-35B-A3B sin fine-tune, cuyos benchmarks no se incluyen en esta ficha.

## Limitaciones y advertencias

- El proceso de abliteration elimina comportamientos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o inseguro en produccion; se recomienda filtrado adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el fine-tune unslop que prioriza respuestas directas sobre matices.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no esta declarado como idioma soportado.
- Longitud de contexto no disponible en la informacion proporcionada, lo que impide garantizar ventanas largas en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la abliteration.
- La version MLX esta pensada para Apple Silicon; en CUDA/Linux/Windows debe usarse la escalera GGUF oficial, no estos pesos.
- Modelo de un laboratorio independiente de una sola persona, con 168 descargas y 3 likes en el momento de la ficha; madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-35B-A3B-Qwen3.6-Unslop-v3
- Version GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.6-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24705758
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Web del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
