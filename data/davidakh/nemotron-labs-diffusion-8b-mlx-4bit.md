# DavidAkh/Nemotron-Labs-Diffusion-8B-MLX-4bit

## Resumen

Nemotron-Labs-Diffusion-8B-MLX-4bit es una conversion no oficial a 4 bits en formato MLX del modelo nvidia/Nemotron-Labs-Diffusion-8B, realizada por el usuario DavidAkh para ejecucion en Apple Silicon. El modelo original emplea una arquitectura de difusion para generacion de texto, un enfoque distinto del transformer autorregresivo clasico, y esta orientado a decodificacion especulativa: propone bloques de tokens en paralelo y los verifica, reduciendo el numero de pasadas necesarias para generar una secuencia.

Esta variante concreta incorpora los pesos cuantizados en MLX affine 4-bit (tamano de grupo 64) junto con una copia 4-bit de cada proyeccion `o_proj` con el LoRA drafter de NVIDIA fusionado, lo que permite ejecutar el modo especulativo en hardware de Apple. El repositorio ocupa 5,9 GB y declara 1.868.845.056 parametros en los metadatos del Hub. Es relevante porque demuestra que la decodificacion especulativa basada en difusion puede acelerar la inferencia local en un Mac (hasta 1,37x de media y 2,11x en matematicas segun el autor), aunque requiere codigo y kernels Metal propios y no carga en `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de texto (Nemotron Labs Diffusion), con decodificacion especulativa y drafter LoRA |
| Parametros totales | 1.868.845.056 (metadatos del Hub; el modelo base se denomina 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, tamano de grupo 64; embeddings y normas en fp16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (MLX), con `mlx.json` como marcador de formato |
| Tamano del repositorio | 5,9 GB |
| Libreria | mlx |
| Modelo base | nvidia/Nemotron-Labs-Diffusion-8B |

## Arquitectura y entrenamiento

El modelo base es un modelo de difusion para texto de NVIDIA Labs, no un transformer autorregresivo tradicional. En lugar de generar token a token, el modelo puede proponer un bloque de tokens (en los benchmarks del autor, bloque de 8) y verificarlos, lo que se conoce como decodificacion especulativa. La conversion de DavidAkh mantiene todas las proyecciones y la cabeza de salida en 4 bits, con embeddings y normas en fp16, y anade una copia 4-bit de cada `o_proj` con el LoRA drafter de NVIDIA fusionado para acelerar la propuesta de tokens. Los pesos del drafter solo afectan a que tokens se proponen, nunca a la salida final.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se detalla la innovacion interna de la arquitectura de difusion mas alla de su uso para decodificacion especulativa.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: el autor reporta la mayor aceleracion especulativa en tareas de matematicas (2,11x).
- Generacion de codigo: soportada y evaluada en los benchmarks del autor (1,61x de aceleracion).
- Generacion de listas y prosa: evaluada en los benchmarks del autor.
- Decodificacion especulativa por bloques (block 8) con verificacion, que acelera la generacion en Apple Silicon.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta disenado para ejecutarse en M2 Max (32 GB) con kernels Metal propios, ofreciendo 85,7 tokens/s en modo especulativo, lo que lo hace adecuado para asistentes locales sin GPU dedicada.
- Generacion de codigo en local: el modo especulativo alcanza 101,6 tokens/s en tareas de codigo, util para autocompletado o generacion de fragmentos en entornos de desarrollo sin conexion.
- Razonamiento matematico asistido: con 131,4 tokens/s en matematicas, puede usarse para resolver problemas paso a paso en aplicaciones educativas o de analisis local.
- Chat conversacional en escritorio: 69,2 tokens/s en modo chat permite conversaciones interactivas fluidas en una aplicacion de escritorio para Mac.
- Prototipado de investigacion sobre decodificacion especulativa: al incluir el drafter LoRA fusionado y kernels Metal, sirve como banco de pruebas para estudiar el equilibrio entre velocidad y fidelidad de la salida especulativa.
- Generacion de listas y prosa estructurada: util para tareas de extraccion o redaccion local con requisitos de privacidad, aunque con menor ganancia de aceleracion (1,26x y 1,13x respectivamente).

## Benchmarks y rendimiento

Resultados publicados por el autor en Mac Studio (M2 Max, 32 GB), 10 prompts (2 de codigo, matematicas, chat, prosa y listas), hasta 256 tokens nuevos, decodificacion greedy, bloque 8. Unidades en tokens/s.

| Tarea | Un token por pasada | Especulativo | Aceleracion |
|---|---|---|---|
| Matematicas | 62,2 | 131,4 | 2,11x |
| Codigo | 63,0 | 101,6 | 1,61x |
| Listas | 62,8 | 78,9 | 1,26x |
| Prosa | 63,2 | 71,4 | 1,13x |
| Chat | 62,1 | 69,2 | 1,11x |
| **Total** | **62,7** | **85,7** | **1,37x** |

La salida especulativa coincidio con la salida token a token en 9 de los 10 prompts. En el decimo, ambas divergen tras unas frases porque un bloque de 8 y un token individual redondean de forma distinta en aritmetica de 16 bits. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 5,9 GB en disco; el autor lo ejecuta en un M2 Max con 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M2 Max, 32 GB) segun los benchmarks del autor; no se reportan datos para GPUs NVIDIA.
- Cabe en GPU de consumo: si, en Apple Silicon con memoria unificada suficiente (32 GB en el caso probado); no hay datos para RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: requiere el codigo de inferencia y los kernels Metal de github.com/davidakh/Nemotron-Labs-Diffusion-8B-MLX; no carga en `mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 85,7 tokens/s de media en modo especulativo y 62,7 tokens/s en modo token a token sobre M2 Max (32 GB), segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DavidAkh/Nemotron-Labs-Diffusion-8B-MLX-4bit | 1.868.845.056 (metadatos Hub) | no disponible | 85,7 tok/s especulativo en M2 Max | NVIDIA Nemotron Open Model License | Hugging Face, requiere codigo propio |
| nvidia/Nemotron-Labs-Diffusion-8B | 8B (denominacion) | no disponible | no disponible | NVIDIA Nemotron Open Model License | Hugging Face |
| Otros modelos de difusion para texto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta afiliada ni respaldada por NVIDIA.
- Requiere codigo y kernels Metal propios del repositorio de GitHub; no es compatible con `mlx-lm` ni con herramientas estandar de MLX.
- La salida especulativa puede divergir de la generacion token a token por diferencias de redondeo en aritmetica de 16 bits (observado en 1 de 10 prompts).
- Los pesos del drafter solo afectan a la propuesta de tokens, no a la salida final, pero su presencia aumenta el tamano del repositorio.
- Licencia NVIDIA Nemotron Open Model License: es necesario revisar sus terminos para uso comercial y redistribucion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El modelo esta orientado a Apple Silicon; no hay datos de rendimiento ni compatibilidad en GPUs NVIDIA u otros aceleradores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/DavidAkh/Nemotron-Labs-Diffusion-8B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Codigo de inferencia y kernels Metal: https://github.com/davidakh/Nemotron-Labs-Diffusion-8B-MLX
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
