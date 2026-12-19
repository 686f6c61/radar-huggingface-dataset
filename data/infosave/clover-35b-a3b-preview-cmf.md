# infosave/Clover-35B-A3B-Preview-cmf

## Resumen

Clover-35B-A3B-Preview-cmf es la version cuantizada en formato CMF del modelo de difusion de lenguaje Clover-35B-A3B-Preview, desarrollado por DiffuSpace y empaquetada por el usuario infosave para el motor de inferencia `cortiq`, escrito en Rust y sin dependencias de Python ni de frameworks de machine learning. El modelo base se construye sobre el backbone Qwen3.6-35B-A3B, una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenada para generar texto en bloques de 32 tokens mediante pasadas repetidas de denoising.

El paquete CMF incluye tres variantes de cuantizacion (4 bits GPTQ, 4 bits sin calibrar y 8 bits) que permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM o incluso solo en CPU, usando backends CUDA, Vulkan, Metal y CPU. Su relevancia radica en que demuestra un flujo de despliegue de un modelo de difusion de lenguaje de gran tamano fuera del ecosistema PyTorch, con soporte de decodificacion causal, especulacion propia y denoising por bloques, y con un servidor compatible con la API de OpenAI integrado en el propio motor.

La ficha describe esta version cuantizada; los datos de arquitectura, entrenamiento y capacidades provienen de la model card del paquete CMF y de la referencia al modelo base Diffuspace/Clover-35B-A3B-Preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet y atencion completa; modelo de difusion de lenguaje por bloques (block-diffusion) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 128.000 tokens (128k) |
| Tipos de cuantizacion | 4 bits GPTQ (`q4tp-v2`), 4 bits sin calibrar (`q4tp`), 8 bits (`q8_2f`); atencion, proyecciones Gated DeltaNet, embeddings y cabeza en 8 bits en todos los ficheros |
| Idiomas soportados | Ingles, ruso y chino (segun la model card); el campo `language` de Hugging Face solo lista ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (ficheros unicos para el motor `cortiq`) |
| Tamano del repositorio | 93,1 GB |
| Tamano por fichero | `q4tp-v2`: 19,36 GB; `q4tp`: 19,38 GB; `q8_2f`: 35,00 GB |
| Libreria | cortiq |
| Modelo base | Diffuspace/Clover-35B-A3B-Preview |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos, top-8 mas un experto compartido, y 40 capas en total: 30 capas Gated DeltaNet (una atencion lineal recurrente) y 10 capas de atencion completa con compuerta. Esta combinacion hibrida reduce el coste de atencion en contextos largos de hasta 128.000 tokens. Sobre ese backbone, DiffuSpace anade un objetivo de difusion de lenguaje que genera texto en bloques de 32 tokens mediante pasadas repetidas de denoising, aunque el tronco tambien puede leerse como un modelo causal ordinario, lo que permite decodificacion autorregresiva clasica.

La cuantizacion `q4tp-v2` calibra los expertos con GPTQ sobre 262.000 tokens de texto de Wikipedia, chat y codigo, manteniendo el mismo tamano que `q4tp`. La model card reporta una perplejidad de 16,80 en wikitext-2 para `q4tp-v2` frente a 18,22 para `q4tp` y 15,86 para `q8_2f`, y una coincidencia top-1 en la primera pasada de denoising de 93/96 filas respecto a la implementacion oficial en bf16 (62/64 en `q8_2f`). No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva y por denoising de bloques de 32 tokens.
- Modo de razonamiento con etiquetas think: sin `--no-think`, el modelo razona primero dentro de un bloque think antes de responder.
- Generacion de codigo, con rendimiento medido en tareas de codigo (121 tok/s en RTX 5090 en modo causal).
- Razonamiento de multiples pasos y autoespeculacion: un pase de denoising propone 16 tokens y el camino causal los verifica.
- Multilingue: la model card declara soporte de ingles, ruso y chino.
- Servidor compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) con streaming y panel web.
- Control de penalizaciones de respuesta (presencia 0,9, repeticion 1,05) y empuje gradual hacia el token de parada tras 8192 tokens de respuesta.
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo genera funciones y fragmentos de codigo a 121 tok/s en una RTX 5090 en modo causal, con la opcion de activar razonamiento previo para tareas de depuracion o diseno de algoritmos.
- Chat interactivo en estacion de trabajo: con 19,36 GB de pesos en `q4tp-v2`, cabe en GPUs de 24 GB y ofrece un servidor compatible con OpenAI para integrarse en interfaces tipo ChatGPT.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir o analizar contratos, informes o repositorios completos en una sola pasada, con una lectura de prompt de 2356 tok/s en una RTX A5000 con CUDA.
- Despliegue en equipos sin GPU dedicada: la variante `q4tp-v2` corre solo en CPU a 13,8 tok/s en prosa con 15 nucleos Xeon, adecuada para entornos de desarrollo o servidores sin acelerador.
- Ejecucion en Apple Silicon: en un Mac mini M4 de 24 GB, el prompt se procesa en Metal y la decodificacion en CPU a 13-18 tok/s, util para prototipado local en macOS.
- Generacion por bloques para tareas de relleno o edicion: el modo `denoise` con denoising por bloques de baja confianza permite generar texto de forma paralela por bloques, aunque a menor velocidad (18-26 tok/s en prosa en RTX 5090).
- Integracion en pipelines de Rust sin Python: al ser un fichero CMF consumido por `cortiq`, se puede incrustar en servicios Rust sin dependencias de PyTorch, reduciendo el tamano de la imagen de despliegue.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar como MMLU, HumanEval o GSM8K. Los datos de rendimiento disponibles son de calidad de cuantizacion y velocidad de inferencia:

| Metrica | `q4tp-v2` | `q4tp` | `q8_2f` |
|---|---:|---:|---:|
| Tamano | 19,36 GB | 19,38 GB | 35,00 GB |
| Perplejidad wiki (wikitext-2) | 16,80 | 18,22 | 15,86 |
| Top-1 primera pasada de denoising | 93/96 | 93/96 | 62/64 |

Velocidad de decodificacion con `q4tp-v2`:

| Hardware | Prosa (tok/s) | Codigo (tok/s) | Prompt de 2048 tokens (tok/s) |
|---|---:|---:|---:|
| RTX 5090 (32 GB), Vulkan | 120 | 121 | 1143 |
| 16 GB de VRAM, Vulkan + CPU | 54 | 53 | no disponible |
| Mac mini M4 (24 GB), prompt en Metal y decode en CPU | 13-18 | 14-18 | ~170 |
| CPU solo, 15 nucleos Xeon | 13,8 | 10,9 | no disponible |
| RTX A5000 (24 GB), CUDA | 111,5-112,5 | no disponible | 2356 (primer token 1,7 s) |
| RTX A5000 (24 GB), Vulkan | 76 | no disponible | 445 (9,2 s) |

Modos de decodificacion en RTX 5090:

| Modo | Descripcion | Prosa (tok/s) | Codigo (tok/s) |
|---|---|---:|---:|
| `ar` (por defecto) | Decodificacion causal con penalizaciones de respuesta | 120 | 121 |
| `draft` | Autoespeculacion: denoising propone 16 tokens y el camino causal los verifica | 42 | 104 |
| `denoise` | Denoising por bloques con umbral de baja confianza | 18-26 | 63-95 |

## Requisitos de hardware

- VRAM estimada: 18,7 GB para el modelo completo y su cabeza en `q4tp-v2`; 35 GB para `q8_2f`. La variante `q8_2f` no cabe entera en 32 GB y corre a 46-49 tok/s en una RTX 5090.
- GPU recomendadas: RTX 5090 (32 GB) para `q4tp-v2` y `q8_2f`; RTX A5000 (24 GB) o cualquier GPU de 24 GB o mas para `q4tp-v2`; GPUs mas pequenas pueden ejecutar las primeras capas en GPU y el resto en CPU.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o mas con `q4tp-v2`; en GPUs de 16 GB funciona en modo hibrido Vulkan + CPU a 53-54 tok/s.
- Opciones de despliegue: motor `cortiq` (binarios precompilados para Linux, macOS y Windows, con backends CUDA, Vulkan, Metal y CPU), servidor OpenAI-compatible con `cortiq serve`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 1,7 s para un prompt de 4096 tokens en RTX A5000 con CUDA; 1143 tok/s de lectura de prompt de 2048 tokens en RTX 5090 con Vulkan.
- Requisitos adicionales en Linux headless: `libvulkan1`, `libglvnd0`, `libegl1`, `libgl1`, `libglx0` y `XDG_RUNTIME_DIR=/tmp`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-cmf (`q4tp-v2`) | 35B totales, ~3B activos | 128k | CMF / cortiq | Apache 2.0 | Hugging Face, 79 descargas |
| Diffuspace/Clover-35B-A3B-Preview (base) | 35B totales, ~3B activos | 128k | Pesos originales (bf16) | no disponible en esta ficha | Hugging Face |
| Qwen3.6-35B-A3B (backbone) | 35B totales, ~3B activos | no disponible | safetensors / ecosistema PyTorch | no disponible en esta ficha | Hugging Face |

La comparativa con otras alternativas de la misma categoria (modelos de difusion de lenguaje o MoE de ~35B) no esta disponible en la informacion proporcionada. El modelo base y el backbone Qwen3.6-35B-A3B son las referencias directas, pero no se han facilitado sus especificaciones completas ni resultados de benchmarks comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre texto web, chat y codigo, es previsible que herede sesgos de esos corpus.
- Riesgo de alucinacion: no se cuantifica; el modo de razonamiento con etiquetas think puede aumentar la longitud de la respuesta y el consumo de tokens antes de contestar.
- Limitaciones de contexto e idioma: el campo `language` de Hugging Face solo lista ingles, aunque la model card declara ingles, ruso y chino; el soporte real de ruso y chino no esta verificado con benchmarks.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Diffuspace/Clover-35B-A3B-Preview y del backbone Qwen3.6-35B-A3B, no disponibles en esta ficha.
- Dependencia de un motor especifico: los ficheros CMF solo se ejecutan con `cortiq` (version 0.8.52 o posterior); no son compatibles con llama.cpp, vLLM ni transformers sin conversion.
- El modo `denoise` es entre 4 y 6 veces mas lento que el modo causal en prosa (18-26 tok/s frente a 120 tok/s en RTX 5090), por lo que no es adecuado para produccion de baja latencia.
- La variante `q8_2f` no cabe completa en GPUs de 32 GB y requiere 48 GB o CPU con mucha memoria.
- Sin `--no-think`, el modelo genera un bloque de razonamiento previo; en produccion conviene fijar `--max-tokens` en miles o usar `--no-think` para respuestas directas.
- El repositorio ocupa 93,1 GB, por lo que la descarga completa de las tres variantes es costosa; se recomienda descargar solo el fichero necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Clover-35B-A3B-Preview-cmf
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Repositorio del motor CMF: https://github.com/infosave2007/cmf
- Releases de `cortiq`: https://github.com/infosave2007/cmf/releases
- Crate `cortiq-core` en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
