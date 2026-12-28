# mikelou/Qwen4-35B-A3B-PES

## Resumen

Qwen4-35B-A3B-PES es una cuantización del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado por el usuario mikelou. El objetivo del autor es permitir la ejecución del modelo en equipos Apple Silicon (Mac mini M4, M2 o posteriores) con tan solo 6-8 GB de memoria dedicada al modelo, mediante un formato propietario de cuantización por partes diseñado para el programa `pes`.

El repositorio ocupa 24,8 GB y almacena cada experto en cuatro partes de precisión creciente (2,125, 3,125, 4,125 y 5,125 bits por peso) que el runtime carga dinámicamente desde SSD según la RAM disponible. No es compatible con llama.cpp, MLX ni Transformers: requiere el ejecutable `pes`, cuyo repositorio no es público todavía. El modelo conserva la licencia Apache 2.0 del original y no ha sido reentrenado, solo redondeado y reordenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; incluye cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion por partes propietaria `pes`: 2,125 / 3,125 / 4,125 / 5,125 bits por peso segun numero de partes cargadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario `pes` (no safetensors ni GGUF; el runtime lee ademas una tabla n-gram de los safetensors originales) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 35B parametros totales con 3B activos por token, e incluye una cabeza MTP (multi-token prediction) que el runtime puede aprovechar. La cuantizacion `pes` divide cada experto en cuatro partes que se construyen de forma acumulativa: con 1 parte (2,125 bits) la coincidencia de siguiente token con el original es del 79,5%; con 2 partes (3,125 bits) sube al 86,6%; con 3 partes (4,125 bits) alcanza el 90,3%; y con las 4 partes (5,125 bits) llega al 91,9%, medido sobre 128 textos web.

El modelo no ha sido reentrenado: solo se redondearon a menos bits los expertos, el nucleo, la capa de salida y la cabeza MTP, y se reordenaron los pesos. El tokenizer es identico al original. La parte de vision del modelo base fue eliminada. El runtime `pes` decide en tiempo de ejecucion que partes mantiene en memoria, cuales lee del SSD y cuales omite, de modo que los mismos 25 GB de ficheros sirven para cualquier presupuesto de RAM indicado con `--ram`.

## Capacidades

- Generacion de texto autoregresiva en modo chat y completado, con API compatible con OpenAI en `http://127.0.0.1:8000/v1`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no verificados de forma independiente en esta cuantizacion).
- Decodificacion acelerada mediante la cabeza MTP y una tabla n-gram leida de los safetensors originales.
- Ejecucion local en Apple Silicon (M2 o posterior) con 6-8 GB de RAM para el modelo.
- Sin soporte de imagenes ni de tool calling segun la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac mini M4 con 16 GB: el modelo responde a 32-42 tokens/s con 6-8 GB de RAM, lo que permite un chatbot privado sin conexion a la nube en hardware de escritorio de bajo coste.
- Prototipado de aplicaciones de texto en Apple Silicon: al exponer una API compatible con OpenAI, se puede conectar un cliente existente cambiando solo la URL base, sin reescribir el codigo de integracion.
- Evaluacion de tecnicas de cuantizacion extrema en MoE: el repositorio incluye `bench/` con 16 textos de FineWeb en forma de numeros de token y las predicciones del modelo original, lo que permite reproducir la metrica de coincidencia de siguiente token.
- Investigacion sobre offloading a SSD: el formato de cuatro partes por experto y el parametro `--ram` sirven para estudiar el compromiso entre memoria, latencia y fidelidad de salida en modelos MoE de 35B.
- Generacion de texto por lotes en entornos con RAM limitada: con 8 GB dedicados al modelo se obtienen 42,2 tokens/s en un Mac mini M4, suficiente para tareas de resumen o redaccion en segundo plano.
- Docencia y demostraciones sin GPU: permite mostrar un MoE de 35B funcionando en un portatil Apple Silicon, aunque con las limitaciones de compatibilidad descritas.

## Benchmarks y rendimiento

Mediciones del autor en un Mac mini M4 con 16 GB, macOS 15.3.1 y SSD interno de unos 2 GB/s, sobre cuatro textos web de 1.024 tokens:

| Metrica | 6 GB | 7 GB | 8 GB |
|---|---|---|---|
| `pes`, tokens por segundo | 32,1 | 37,3 | 42,2 |
| Mismo siguiente token que el original | 90,5% | 90,8% | 90,7% |
| Strata 0.2.44 (Q3_K_XL), tokens por segundo | 8,2 | 9,7 | 11,2 |

Precision de los expertos frente al modelo original (128 textos web):

| Partes usadas | Bits por peso | Mismo siguiente token |
|---|---|---|
| 1 | 2,125 | 79,5% |
| 1 y 2 | 3,125 | 86,6% |
| 1 a 3 | 4,125 | 90,3% |
| 1 a 4 | 5,125 | 91,9% |

Un prompt de 1.024 tokens tarda 3,4 segundos con 6 GB de RAM. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM dedicada al modelo: 6, 7 u 8 GB seleccionables con `--ram`; el resto del sistema queda libre.
- Espacio en disco: 70 GB libres en SSD (25 GB del repo `pes` mas 42 GB de los safetensors originales necesarios para la tabla n-gram).
- Procesador: Apple Silicon M2 o posterior; el autor midio en un Mac mini M4 de 16 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas, el formato solo funciona con `pes` en macOS.
- Despliegue: `./pes serve models/Qwen4-35B-A3B-PES --ram 6GB`; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia: 3,4 s para un prompt de 1.024 tokens con 6 GB; throughput de 32,1 a 42,2 tokens/s segun RAM.
- Descarga: `hf download mikelou/Qwen4-35B-A3B-PES --local-dir models/Qwen4-35B-A3B-PES` y, por separado, los ficheros `model-00001` a `model-00011` del modelo original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PES | 35B totales / 3B activos | no disponible | 32,1-42,2 tok/s en Mac mini M4 (16 GB) | Apache 2.0 | Requiere `pes` (repo no publico) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, safetensors |
| Strata 0.2.44 con Q3_K_XL | 35B totales / 3B activos (mismo base) | no disponible | 8,2-11,2 tok/s en el mismo Mac | Apache 2.0 (modelo base) | Publico en GitHub |

La ventaja de PES es el throughput (3-4 veces mayor que Strata en el mismo equipo) con una fidelidad de siguiente token comparable (89,9% en Strata frente a 90,5-90,8% en PES). La desventaja principal es la dependencia de un runtime cerrado.

## Limitaciones y advertencias

- El programa `pes` no tiene repositorio publico, por lo que la reproducibilidad y el soporte a largo plazo no estan garantizados.
- No es compatible con llama.cpp, MLX, Transformers, vLLM ni Ollama.
- Sin soporte de imagenes ni de tool calling: la parte multimodal del modelo base fue eliminada.
- La fidelidad de siguiente token ronda el 90%, lo que implica un 9-10% de discrepancias respecto al modelo original en cada paso; el efecto se acumula en generaciones largas.
- Requiere descargar 42 GB adicionales del modelo original para la tabla n-gram del servidor.
- Solo funciona en Apple Silicon M2 o posterior con macOS; no hay version para Linux, Windows ni GPU NVIDIA.
- La cuantizacion agresiva (2-5 bits) puede degradar tareas sensibles como matematicas o codigo, aunque no se han publicado mediciones especificas.
- Licencia Apache 2.0: uso comercial permitido, pero el autor no ofrece garantias sobre el formato ni sobre el runtime.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mikelou/Qwen4-35B-A3B-PES
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Programa `pes`: https://github.com/mikelou1/pes (repositorio no publico segun la model card)
- Strata: https://github.com/Niko1221/Strata
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
