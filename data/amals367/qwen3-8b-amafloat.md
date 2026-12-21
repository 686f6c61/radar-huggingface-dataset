# AmaLS367/Qwen3-8B-AmaFloat

## Resumen

Qwen3-8B-AmaFloat es un reempaquetado sin pérdida (lossless) de los pesos BF16 del modelo Qwen/Qwen3-8B, publicado por el usuario AmaLS367 dentro del proyecto AmaFloat. No es un finetune ni una cuantizacion: los pesos se mantienen identicos bit a bit (399/399 tensores verificados), pero se almacenan en un formato comprimido propietario (`.amaf`) que reduce el espacio en disco a 11.088 GB, un 67,7 % del BF16 original (16.382 GB).

El problema que resuelve es de memoria: en BF16 el decodificador de Qwen3-8B transmite unos 15620 MiB de pesos por token y no cabe en una GPU de 16 GB como la Tesla T4. Con AmaFloat los mismos pesos ocupan 10834 MiB y el modelo completo se ejecuta en 11528 MiB, permitiendo inferencia en una T4 gratuita de Colab con decodificacion a 15,4 tok/s.

Es relevante porque demuestra una via de compresion sin calibracion ni error de cuantizacion, aplicable a pesos BF16 de modelos grandes, aunque requiere un runtime propio en Rust con CUDA y no es compatible con `transformers` ni `vLLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica: compresion sin perdida de BF16 (formato `.amaf`); no es cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propietario AmaFloat); restaurable a `.safetensors` byte a byte |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer de 8B parametros desarrollado por Qwen. AmaFloat no modifica la arquitectura ni los pesos: actua unicamente sobre la representacion en disco y en memoria. Un valor BF16 se descompone en dos bytes: el byte alto (signo, exponente y bit superior de mantisa), con baja entropia (~2,6 bits) en redes entrenadas, se codifica con un codigo canonico Huffman de longitud limitada; el byte bajo (cola de mantisa), casi uniforme, se almacena en crudo.

La decodificacion se realiza en registros dentro del kernel GEMV, respetando el mismo orden de evaluacion FMA que el kernel BF16 estandar, lo que garantiza logits identicos a los del checkpoint original. La herramienta `amafloat verify` decodifica los 399 tensores de los 5 shards y confirma la reconstruccion exacta. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta todo el paso de decodificacion de Qwen3 en un unico kernel CUDA persistente.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Capacidades heredadas de Qwen3-8B: razonamiento, codigo, matematicas y modo de pensamiento (etiquetas think), segun el modelo base.
- Restauracion byte a byte a `.safetensors`, lo que permite usar cualquier capacidad del modelo base en otros runtimes tras descomprimir.
- Ejecucion en GPU NVIDIA `sm_75+` mediante el runtime `amafloat-run` con modo chat.
- No soporta carga directa en `transformers`, `vLLM` ni `llama.cpp`.

## Casos de uso

- Inferencia en GPU de 16 GB: ejecutar Qwen3-8B en BF16 exacto en una Tesla T4 de Colab o en GPUs consumer de 16 GB, donde el checkpoint BF16 original agota la memoria (11528 MiB totales frente a ~15620 MiB de pesos en BF16).
- Evaluacion reproducible de modelos: al ser bit-exacto, permite comparar resultados sin el sesgo introducido por cuantizaciones (GPTQ, AWQ, GGUF Q4), util en estudios de perplexidad y benchmarks.
- Servicio de chat en entornos con VRAM limitada: el modo `--chat` con `--hz` ofrece decodificacion a 15,4 tok/s en T4, suficiente para prototipos y demos interactivas.
- Distribucion de checkpoints: reducir el tamano de descarga y almacenamiento de un modelo de 8B un 32,3 % sin perder fidelidad, y reconstruir el `.safetensors` original cuando se necesite otro runtime.
- Investigacion en compresion de pesos: el codec Huffman sobre el byte alto de BF16 y la decodificacion en registros dentro del GEMV sirven como referencia para disenar formatos de pesos sin perdida.
- Pipelines de CI con GPU modesta: validar cambios de prompts o plantillas de chat contra logits identicos al modelo base en hardware de gama media.

## Benchmarks y rendimiento

Datos publicados por el autor en Tesla T4 (16 GB, 15360 MiB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0):

| Metrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamano en disco | 16.382 GB | 11.088 GB (67,7 %) |
| Pesos GEMV en VRAM | ~15620 MiB | 10834 MiB |
| Ejecucion en T4 de 16 GB | No (out of memory) | Si, 11528 MiB totales |
| Decodificacion (400 tokens, batch 1) | no disponible | 15,4 tok/s (15,35-15,36 en 3 ejecuciones) |
| Perplexidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | no disponible | 6,9200 |
| Carga (`.amaf` a GPU, 2 nucleos CPU) | no disponible | ~146 s |
| Pico de RAM host | no disponible | ~7,5 GB |

El autor indica que en T4 el modo `--hz` decodifica un 10 % mas lento que BF16 cuando el modelo cabe, pero en GPUs limitadas por ancho de banda (RTX 30/40 de portatil) es entre un 7 % y un 20 % mas rapido. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 11528 MiB para el modelo completo en modo `--hz` (10834 MiB de pesos); en BF16 el modelo no cabe en 16 GB.
- GPU recomendadas: Tesla T4 (16 GB) verificada; cualquier NVIDIA con `sm_75+` (incluye RTX 20/30/40 y A100/H100). En GPUs limitadas por ancho de banda el modo `--hz` rinde un 7-20 % mejor que BF16.
- GPU consumer: cabe en tarjetas de 16 GB (p. ej. RTX 4060 Ti 16 GB, RTX 4080, RTX 4090); no cabe en tarjetas de 8-12 GB en BF16 exacto.
- Despliegue: runtime propio `amafloat-run` (Rust + CUDA, compilado con `cargo build --release`); notebook de Colab incluido. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,4 tok/s en T4 (batch 1, 400 tokens); carga ~146 s con 2 nucleos CPU; RAM host ~7,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en T4 16 GB |
|---|---|---|---|---|---|
| Qwen3-8B-AmaFloat | 8B | no disponible | `.amaf` (lossless BF16) | Apache-2.0 | Si (11528 MiB) |
| Qwen/Qwen3-8B (BF16) | 8B | no disponible | safetensors | Apache-2.0 | No (out of memory) |
| Qwen/Qwen3-8B cuantizado GGUF Q4_K_M | 8B | no disponible | GGUF | Apache-2.0 | Si (con perdida) |

La diferencia clave frente a cuantizaciones GGUF/AWQ/GPTQ es la fidelidad: AmaFloat conserva los pesos BF16 bit a bit, mientras que las cuantizaciones introducen error. A cambio, exige un runtime especifico y no ofrece la portabilidad de GGUF.

## Limitaciones y advertencias

- `transformers`, `vLLM` y otros runtimes estandar no pueden leer `.amaf`; hay que usar `amafloat-run` o descomprimir a `.safetensors`.
- El megakernel requiere GPU NVIDIA `sm_75+` y decodifica con batch 1; no hay soporte multi-batch ni multi-GPU documentado.
- Es un reempaquetado, no un finetune: los sesgos, riesgos de alucinacion y limitaciones del modelo Qwen3-8B se heredan intactos.
- La licencia Apache-2.0 se hereda del modelo base; el codigo del proyecto tambien es Apache-2.0.
- El repo tiene 86 descargas y 0 likes; el ecosistema y la validacion comunitaria son muy limitados.
- Los benchmarks publicados se centran en memoria y velocidad en T4, no en calidad de generacion.
- La carga inicial tarda ~146 s y consume ~7,5 GB de RAM host.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Qwen3-8B-AmaFloat
- Repositorio GitHub del proyecto: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
