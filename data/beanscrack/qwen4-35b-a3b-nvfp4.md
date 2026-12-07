# beanscrack/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta NVFP4/FP8 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario de la comunidad beanscrack. El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de la familia Qwen4, con arquitectura que combina atención lineal Gated DeltaNet, atención QSA y una tabla de embeddings n-gram PLE de 20.500 millones de entradas. La cuantización reduce el checkpoint de 113,7 GB en BF16 a 45,6 GB, manteniendo en BF16 las partes sensibles (embeddings de tokens, LM head, expertos compartidos, router, torre de visión y cabeza MTP).

La relevancia de esta ficha es doble: por un lado, demuestra una receta práctica de cuantización NVFP4 para GPUs Blackwell (SM100/SM120) orientada a cargas de trabajo de código y agentes de ingeniería de software; por otro, incluye datos medidos de perplejidad, divergencia KL y precisión en GSM8K frente al modelo BF16, así como el efecto de la decodificación especulativa MTP. El autor calibra sobre una mezcla sesgada a código (trazas de agentes SWE, programación competitiva, matemáticas y multilingüe), a diferencia de otras builds NVFP4 públicas que usan datos de chat general.

Se trata de una cuantización comunitaria, no oficial de Qwen ni de NVIDIA, publicada bajo licencia Apache 2.0. El checkpoint está pensado para vLLM sobre GPUs Blackwell y requiere una build de vLLM con soporte para Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal Gated DeltaNet, atención QSA y tabla de embeddings n-gram PLE; torre de visión (multimodal) |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), FP8 W8A8 (atención lineal y QSA), FP8 weight-only (tabla PLE), KV cache FP8 E4M3; BF16 para embeddings, LM head, expertos compartidos, router, hyper-connections, indexer QSA, torre de visión y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt para transformers/vLLM); existe un GGUF del mismo checkpoint calibrado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa. Incorpora mecanismos poco habituales: atención lineal Gated DeltaNet, atención QSA con indexer, hyper-connections y una tabla de embeddings n-gram PLE de 20.500 millones de entradas. La cuantización mantiene los expertos enrutados en NVFP4 W4A4 con bloques de 16 elementos y escalas de bloque FP8, mientras que las proyecciones de atención lineal y QSA pasan a FP8 W8A8 por tensor y la tabla PLE a FP8 weight-only. El resto de componentes críticos permanece en BF16, incluida la cabeza MTP, lo que permite usar decodificación especulativa sin cambios.

El proceso de cuantización se realizó con NVIDIA Model Optimizer (ModelOpt) mediante PTQ, con escalas estáticas para los expertos NVFP4 obtenidas por búsqueda MSE con barrido de escalas FP8, y escalas de activación por calibración de máximos. La calibración usó 512 muestras de 2048 tokens con una mezcla sesgada a código: 128 muestras de Nemotron-SFT-SWE-v2 (trazas de agentes de ingeniería de software), 128 de Nemotron-Competitive-Programming-v1, 96 de Nemotron-SFT-Multilingual-v1, 64 de Nemotron-Math-v2 y 96 de Magpie-Pro-MT-300K-v0.1. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento, con soporte de modo de razonamiento (reasoning) mediante `--reasoning-parser qwen4` en vLLM.
- Generación de código y matemáticas, reforzada por la calibración orientada a código y trazas de agentes SWE.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con torre de visión mantenida en BF16.
- Soporte de tool calling / function calling, con parser dedicado `--tool-call-parser qwen4` en vLLM.
- Soporte de agentes y razonamiento multi-paso, evidenciado por la calibración sobre trazas de agentes de ingeniería de software.
- Capacidades multilingües, según la mezcla de calibración (Nemotron-SFT-Multilingual-v1), aunque el número de idiomas no está disponible.
- Decodificación especulativa MTP integrada (cabeza MTP en BF16), con hasta 3 tokens especulativos por paso.
- Uso solo de texto opcional mediante `--language-model-only`.

## Casos de uso

- Asistencia a la programación en producción: el modelo puede integrarse en editores o pipelines de CI/CD para generación y revisión de código, aprovechando su calibración sobre trazas de agentes SWE y programación competitiva, que reduce la degradación de calidad en tareas de código frente al BF16 (perplejidad en código +1,5%).
- Agentes de ingeniería de software: con soporte de tool calling y razonamiento multi-paso, puede orquestar tareas de resolución de incidencias, navegación de repositorios y ejecución de comandos a través de herramientas, con parser de tool calls nativo en vLLM.
- Razonamiento matemático y resolución de problemas: la calibración incluye Nemotron-Math-v2 y los resultados en GSM8K (97,5% en 200 preguntas) lo hacen adecuado para asistentes de matemáticas y verificación de cálculos.
- Servicio de chat multimodal: al conservar la torre de visión en BF16, puede gestionar conversaciones imagen-texto, por ejemplo para descripción de capturas, extracción de información de documentos escaneados o asistencia sobre diagramas.
- Despliegue de alto rendimiento en GPUs Blackwell: con decodificación especulativa MTP alcanza 2.498 tok/s de salida frente a 1.628 tok/s sin MTP en el benchmark interno, lo que lo hace apto para servicios con concurrencia (32 peticiones en la medición).
- Atención al cliente automatizada con contexto largo: el ejemplo de despliegue configura 32.768 tokens de ventana, suficiente para conversaciones multi-turno con historial extenso y documentación adjunta.
- Inferencia en local con llama.cpp: existe un GGUF del mismo checkpoint calibrado, lo que permite ejecutar el modelo fuera de vLLM, por ejemplo en estaciones con llama-server, con una precisión en GSM8K de 97,0% frente al 98,0% del BF16 de referencia.

## Benchmarks y rendimiento

Los datos disponibles son comprobaciones acotadas del autor, no una suite completa de benchmarks.

| Métrica | BF16 | NVFP4 (este) |
|---|---|---|
| Perplejidad Wikitext-2 (test) | 7,2988 ± 0,137 | 7,3496 ± 0,137 (+0,7%) |
| Perplejidad en código (Python + C++) | 3,1448 ± 0,057 | 3,1911 ± 0,058 (+1,5%) |
| KLD media en código vs BF16 | — | 0,0940 |
| KLD mediana en código | — | 0,0102 |
| Mismo token top-1 que BF16 en código | — | 91,2% |

| GSM8K (primeras 200 preguntas, thinking off, greedy) | Precisión |
|---|---|
| NVFP4 (este), vLLM | 97,5% (195/200) |
| GGUF NVFP4 de los mismos pesos, llama-server | 97,0% (194/200) |
| GGUF BF16, llama-server (referencia) | 98,0% (196/200) |

| Decodificación especulativa MTP (vLLM, 3 tokens especulativos, 32 peticiones concurrentes) | Sin MTP | Con MTP |
|---|---|---|
| Precisión GSM8K-200 | 97,5% | 98,5% (197/200) |
| Throughput de salida | 1.628 tok/s | 2.498 tok/s (1,53×) |
| Longitud media de aceptación | — | 2,90 tokens por paso (63,4% de aceptación; por posición ~0,94 / 0,65 / 0,31) |

Las mediciones de perplejidad y KLD se hicieron con `llama-perplexity` sobre el GGUF convertido del mismo checkpoint, con contexto de 512 tokens, 80 fragmentos (wikitext) y 60 fragmentos (código), en una RTX PRO 6000 Blackwell. Las de GSM8K se hicieron en vLLM con decodificación greedy y respuesta tomada como el último número de la salida.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 45,6 GB en disco; en vLLM con KV cache FP8 y margen de trabajo, el ejemplo usa `--gpu-memory-utilization 0.90` sobre una GPU de 96 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100 / SM120). El autor probó en RTX PRO 6000 Blackwell (96 GB). NVFP4 requiere arquitectura Blackwell; no funciona en generaciones anteriores.
- Cabe en GPU de consumo: no hay datos de consumo para NVFP4; el GGUF del mismo checkpoint permite usar llama.cpp, pero no se especifican requisitos de VRAM para ese formato.
- Opciones de despliegue: vLLM (build con soporte Qwen4, probado en el PR #71659, commit `ce124f7`, CUDA 13.2) y llama.cpp/llama-server mediante el GGUF publicado.
- Latencia y throughput: en la medición del autor, 1.628 tok/s sin MTP y 2.498 tok/s con MTP (3 tokens especulativos), con 32 peticiones concurrentes en GSM8K-200.
- Nota operativa: en el primer arranque, FlashInfer compila kernels JIT, lo que puede tardar más de 10 minutos; los arranques posteriores usan la caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56.823.261.843 (nominal 35B-A3B) | no disponible (ejemplo a 32.768) | safetensors NVFP4/FP8, GGUF | Apache 2.0 | Hugging Face, comunidad |
| Qwen/Qwen4-35B-A3B (BF16) | 56.823.261.843 (nominal 35B-A3B) | no disponible | BF16 safetensors (113,7 GB) | Apache 2.0 | Hugging Face, oficial |
| Otras builds NVFP4 públicas de Qwen4-35B-A3B | mismas | no disponible | NVFP4/FP8 | Apache 2.0 | Hugging Face, comunidad |

La diferencia principal frente al BF16 es el tamaño (45,6 GB frente a 113,7 GB) y el rendimiento en GPUs Blackwell, con una degradación medida de +0,7% en perplejidad Wikitext-2 y +1,5% en código. Frente a otras builds NVFP4 públicas, la receta de calibración de este checkpoint está sesgada a código y trazas de agentes SWE. No se dispone de datos comparativos de benchmarks completos frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria: no está hecha ni respaldada por Qwen ni por NVIDIA; para capacidades, uso previsto y limitaciones hay que consultar la model card del modelo base.
- Requiere GPU Blackwell (SM100 / SM120); no es ejecutable en arquitecturas anteriores en formato NVFP4.
- Requiere una build de vLLM con soporte Qwen4; el autor probó una build concreta (PR #71659, commit `ce124f7`), por lo que la compatibilidad con releases estables puede variar.
- Los benchmarks publicados son comprobaciones pequeñas (GSM8K con 200 preguntas, perplejidad con contexto de 512 tokens), no una evaluación completa; pueden no reflejar el comportamiento en otras tareas.
- La calibración sesgada a código puede introducir un sesgo de dominio: el rendimiento en chat general podría diferir del de otras builds calibradas con datos de chat.
- La decodificación especulativa y el batching pueden alterar ligeramente las salidas greedy (2 preguntas de diferencia en GSM8K-200).
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben evaluarse antes de usar en producción.
- Idiomas soportados: no disponible; la mezcla de calibración incluye datos multilingües, pero no se especifica cobertura.
- Licencia Apache 2.0 permite uso comercial, pero al ser una obra derivada conviene verificar los términos del modelo base y de los datasets de calibración.
- El primer arranque en vLLM implica compilación JIT de kernels FlashInfer (más de 10 minutos), lo que afecta a despliegues con arranque en frío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con cabeza MTP afinada para código: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP
- GGUF del mismo checkpoint calibrado: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-GGUF
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
- Dataset Nemotron-SFT-SWE-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v2
- Dataset Nemotron-Competitive-Programming-v1: https://huggingface.co/datasets/nvidia/Nemotron-Competitive-Programming-v1
- Dataset Nemotron-SFT-Multilingual-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v1
- Dataset Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset Magpie-Pro-MT-300K-v0.1: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-MT-300K-v0.1
