# litert-community/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B en formato LiteRT-LM es una conversión cuantizada del modelo MoE de 30 000 millones de parámetros de NVIDIA, empaquetada por la comunidad litert-community para su ejecución en dispositivos locales mediante la librería `litert-lm`. El paquete distribuye tres ficheros `.litertlm` de unos 20 GB cada uno, todos con una longitud de contexto de 4 096 tokens: dos de ellos son variantes para GPU con un grafo nuevo (v1 y v2) y el tercero es el fichero original compatible con CPU y con versiones anteriores del runtime.

El modelo base combina capas de atención y capas híbridas Mamba-2 con una arquitectura de mezcla de expertos (MoE), e incorpora un modo de razonamiento explícito que se activa por defecto. En un Apple M5 Max de 64 GB y con `litert-lm` 0.21.0, el fichero GPU v2 alcanza 1 267 tokens/s en prefill y 114,4 tokens/s en decodificación con un pico de memoria de 21,4 GB, lo que lo convierte en una opción viable de inferencia local de un modelo de 30B con expertos enrutados para portátiles y equipos Apple de gama alta.

Su relevancia radica en que demuestra que modelos MoE de gran tamaño, orientados a razonamiento y generación de texto en inglés, pueden ejecutarse en hardware de consumo con cuantización mixta de 4 y 8 bits, sin necesidad de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer + Mamba-2 con mezcla de expertos (MoE) |
| Parametros totales | 30 000 millones (30B) |
| Parametros activos | 3 000 millones (A3B) |
| Longitud de contexto | 4 096 tokens (ficheros LiteRT-LM distribuidos) |
| Tipos de cuantizacion | Mixta int4/int8: expertos enrutados en 4 bits; en GPU file v2 también expertos compartidos y matrices de entrada de Mamba-2 en 4 bits (bloques de 32, con 64 filas de cada matriz de entrada en 8 bits) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | `.litertlm` (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo base, `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, es un modelo de mezcla de expertos de 30 000 millones de parámetros totales con 3 000 millones activos por token, construido sobre una arquitectura híbrida que alterna capas de atención con capas Mamba-2 (modelo de espacio de estados). El paquete LiteRT-LM declara 52 capas en el grafo de ejecución y mantiene en su cuantización los expertos enrutados en 4 bits, mientras que los expertos compartidos y las matrices de entrada de las capas Mamba-2 permanecen en 8 bits en los ficheros v1 y original, y bajan a 4 bits en el fichero GPU v2. En esa variante v2, las matrices rebajadas a 4 bits se redondearon usando las matrices de importancia publicadas por bartowski y mradermacher en sus conversiones GGUF del mismo modelo base.

La model card de la conversión no documenta el detalle del entrenamiento del modelo original (número de tokens, composición del corpus, uso de RLHF o DPO), por lo que esos datos no están disponibles en la información proporcionada. La conversión incorpora un modo de razonamiento —"thinking"— activado por defecto y desactivable mediante `ThinkingConfig(enable_thinking=False)`. Con el modo activado, el runtime vuelve a hacer prefill del mensaje del usuario y de la respuesta completa tras cada turno (opción `filter_channel_content_from_kv_cache`, activada por defecto); desactivarla produjo las mismas respuestas en una prueba de tres turnos sobre CPU x86 Linux. Las llamadas a herramientas se devuelven como texto dentro de un bloque `tool_call` de la propia plantilla del modelo.

## Capacidades

- Generación de texto en inglés con razonamiento explícito activable o desactivable por conversación.
- Razonamiento aritmético y matemático: 38 de 40 aciertos en las primeras 40 preguntas de GSM8K con razonamiento activado, y 90 de 100 con razonamiento desactivado (fichero GPU v2).
- Seguimiento de instrucciones cortas: 8 de 8 en un conjunto de 8 preguntas breves, con y sin modo de razonamiento.
- Recuperación de información en contexto: localiza un número en un texto de aproximadamente 1 500 tokens con razonamiento activado y desactivado.
- Mantenimiento de estado conversacional multirrurno: resuelve correctamente una conversación de tres turnos con operaciones aritméticas y referencias a turnos anteriores.
- Copia literal de cadenas largas: 12 de 12 números de 48 dígitos reproducidos correctamente.
- Llamadas a herramientas: la plantilla devuelve bloques `tool_call` en texto, interpretables por el código cliente; no se documenta un parser nativo en el runtime.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Inferencia local con privacidad de datos: en un Apple M5 Max de 64 GB el modelo decodifica a 114,4 tokens/s con un pico de 21,4 GB, lo que permite ejecutar un MoE de 30B sobre documentos que no pueden salir de la máquina del usuario.
- Asistente de razonamiento matemático en escritorio: con el modo de razonamiento activado resuelve 38 de 40 problemas de GSM8K, por lo que sirve como tutor o calculista local para problemas aritméticos de varios pasos.
- Automatización de agentes con llamadas a herramientas: el modelo emite bloques `tool_call` en texto que un orquestador en Python puede parsear y ejecutar; el contexto de 4 096 tokens acota el alcance a flujos de pocos pasos y payloads pequeños.
- Procesado de documentos con extracción de datos: localiza valores concretos dentro de textos de unos 1 500 tokens, caso típico de extracción de campos desde facturas o informes cortos.
- Prototipado de chatbots conversacionales de dominio cerrado: mantiene coherencia en conversaciones de tres turnos con referencias cruzadas y operaciones sobre turnos anteriores, adecuado para demos y pruebas internas.
- Generación y validación de cadenas de formato fijo: reproduce 12 de 12 cadenas de 48 dígitos, útil para tareas de transcripción controlada, generación de identificadores o serialización de registros.
- Investigación en cuantización de MoE híbridos: los tres ficheros distribuidos permiten comparar el efecto de cuantizar a 4 bits los expertos compartidos y las matrices de entrada de Mamba-2 frente a mantenerlos en 8 bits (GPU v2 frente a v1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre el modelo original (MMLU, HumanEval u otros) en la información disponible. Los datos medidos por el autor de la conversión son:

| Metrica | GPU file v2 | GPU file v1 | Older file (CPU/GPU) |
|---|---:|---:|---:|
| Prefill, Apple M5 Max (tokens/s) | 1 267 | 1 266 | 1 137 |
| Decode, Apple M5 Max (tokens/s) | 114,4 | 108,2 | 84,2 |
| Memoria pico, Apple M5 Max | 21,4 GB | 21,8 GB | 23,0 GB |
| Prefill, Apple M4 Max (tokens/s) | no disponible | 873 | 811 |
| Decode, Apple M4 Max (tokens/s) | no disponible | 95,4 | 74,0 |
| GSM8K, 100 preguntas, thinking off | 90/100 | 94/100 | 94/100 |
| GSM8K, 40 primeras preguntas, thinking on (hasta 3 000 tokens nuevos) | 38/40 | 38/40 | no disponible |
| 8 preguntas cortas, thinking on / off | 8/8 | 8/8 | no disponible |

Condiciones del benchmark de velocidad: `litert_lm.Benchmark` de PyPI, 1 024 tokens de texto en inglés de entrada, 256 de salida, contexto configurado a 2 048, caché de GPU desactivada, dos mediciones de tres procesos cada una y el valor más bajo de las dos medianas. En precisión, GPU file v1 produjo las mismas respuestas palabra por palabra que el fichero antiguo en los 168 casos probados; GPU file v2 cedió 4 puntos en GSM8K sin razonamiento respecto a v1 (90 frente a 94).

## Requisitos de hardware

- Memoria pico medida del modelo en ejecución: 21,4 GB (GPU v2 en M5 Max), 21,8 GB (GPU v1 en M5 Max) y 22,0 GB (GPU v1 en M4 Max). El fichero pesa 20,1 GB (v2) o 20,6 GB (v1 y antiguo).
- Hardware verificado: Apple M5 Max con 64 GB y Apple M4 Max con 128 GB, ambos con LiteRT-LM 0.21.0. No se ha comprobado en Macs con menos de 64 GB de memoria.
- GPU consumer: no hay datos de GPUs dedicadas (RTX 4090, A100, H100) porque el autor no probó GPUs reales en Windows ni Linux. El backend es WebGPU y está optimizado para GPU de Apple.
- CPU: el fichero antiguo `nemotron_labs_cascade3_30b_a3b_mixed_int4_ekv4096.litertlm` es la opción documentada para CPU; las velocidades de CPU no se publican, salvo la verificación funcional en CPU x86 Linux con LiteRT-LM 0.21.0.
- Opciones de despliegue: LiteRT-LM 0.21.0 o posterior vía `pip install litert-lm==0.21.0 huggingface_hub` (Python 3.11+), con descarga del fichero mediante `hf download`. Existen además conversiones GGUF cuantizadas del modelo base de bartowski y mradermacher, enlazadas desde la model card de la conversión, aunque no se documentan sus métricas.
- Throughput de referencia: 114,4 tokens/s de decodificación y 1 267 tokens/s de prefill en M5 Max con GPU v2 y caché de GPU desactivada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (LiteRT-LM, esta ficha) | 30B totales / 3B activos | 4 096 | OpenMDW 1.1 | Hugging Face, `litert-community`, 624 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (modelo base) | 30B totales / 3B activos | no disponible | OpenMDW 1.1 | Hugging Face, repositorio oficial |
| Conversiones GGUF de bartowski del mismo base | 30B / 3B activos | no disponible | según modelo base | Hugging Face |
| Conversiones GGUF i1 de mradermacher del mismo base | 30B / 3B activos | no disponible | según modelo base | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a modelos de otras familias de tamaño o arquitectura equivalente en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no hay evaluación en castellano ni en otros idiomas.
- Contexto recortado: los ficheros distribuidos fijan la ventana en 4 096 tokens, muy inferior a la del modelo base, por lo que tareas de contexto largo no son adecuadas sin otra conversión.
- Riesgo de alucinación no medido: no hay benchmarks de veracidad ni de seguridad; las pruebas publicadas se limitan a GSM8K, 8 preguntas cortas, localización de un número, un chat de tres turnos y copias de números de 48 dígitos.
- Ficheros GPU incompatibles con LiteRT-LM 0.19.1: dos de las 52 capas del GPU file v1, ejecutadas con un backend de GPU por software en esa versión, no dieron error pero calcularon probabilidades de palabra erróneas. GPU file v2 tiene el mismo grafo y no se probó en 0.19.1.
- Caché de GPU: debe mantenerse desactivada (`cache_dir=":nocache"`); todas las velocidades y respuestas publicadas se tomaron con ella desactivada.
- Estado de validación incompleto: no se ha comprobado el modelo completo en LiteRT-LM 0.20, ni en Macs distintos del M5 Max y el M4 Max, ni con menos de 64 GB de memoria, ni en GPUs reales bajo Windows o Linux. GPU file v2 no se ejecutó en M4 Max ni en CPU.
- Modo de razonamiento: al estar activado por defecto, el runtime repite el prefill del mensaje y de la respuesta tras cada turno, lo que aumenta el coste de cómputo en conversaciones largas.
- Llamadas a herramientas: se devuelven como texto (`tool_call`), sin parser nativo documentado en el runtime; el cliente debe implementar la extracción.
- Licencia: OpenMDW 1.1, licencia distinta de las habituales permisivas y con enlace propio; debe revisarse antes de uso comercial.
- Diferencia de precisión entre ficheros: GPU v2 reduce la cuantización de expertos compartidos y matrices de entrada de Mamba-2 a 4 bits, lo que le hace perder 4 puntos en GSM8K sin razonamiento respecto a GPU v1.
- Sincronización: el fichero antiguo no ha cambiado; las dos variantes GPU se añadieron el 2026-12-25 y el rendimiento del fichero GPU v2 está declarado como en ajuste activo.

## Enlaces

- Repositorio Hugging Face de la conversión: https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Conversiones GGUF de bartowski: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Conversiones GGUF i1 de mradermacher: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
