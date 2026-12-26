# mlboydaisuke/edge-llm-bench-files

## Resumen

`edge-llm-bench-files` es un repositorio de artefactos cuantizados publicado por el usuario mlboydaisuke, orientado a alimentar el proyecto edge-llm-bench, una herramienta que compara runtimes de inferencia en el borde (edge) con la condicion de que cada runtime use el mismo modelo con el mismo numero de bits por grupo de pesos. No es un modelo entrenado por el autor, sino una coleccion de ficheros GGUF y LiteRT-LM derivados de terceros.

El repositorio agrupa cuantizaciones de una veintena de modelos base de distintos fabricantes (Qwen, Liquid AI, IBM Granite, Mistral, Google Gemma, OpenBMB, NVIDIA, ai9stars), principalmente en el rango de 0,6B a 9B, con un caso de 27B. La mayoria de los ficheros son GGUF en cuantizacion Q4_0 con embeddings en Q4_0 o Q8_0, y tres ficheros son LiteRT-LM (int4, bloque 32) para ejecucion en CPU o NPU.

Su relevancia es practica: facilita comparativas reproducibles de runtime (llama.cpp frente a LiteRT-LM) sobre pesos identicos por grupo de cuantizacion. El repositorio ocupa 92,1 GB y los metadatos del Hub indican 2.988.656.640 parametros en el conjunto de pesos, cifra agregada que no corresponde a un unico modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (coleccion de modelos base heterogeneos: familias transformer de Qwen, Granite, Gemma, Mistral, MiniCPM, Liquid y NVIDIA) |
| Parametros totales | 2.988.656.640 segun metadatos del Hub (agregado del repo, no de un modelo unico) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en el fichero LiteRT-LM de Qwen3-0.6B aparece `p1024_ekv2048` en el nombre: prefijo 1024, KV cache 2048) |
| Tipos de cuantizacion | GGUF Q4_0 en cuerpo, con embeddings en Q4_0 o Q8_0, cabeza en Q4_0 o Q8_0 y tensores pequenos (normas) en F32; LiteRT-LM int4 con bloque de 32 |
| Idiomas soportados | no disponibles |
| Licencia | per-file, con enlace a la seccion Files del README; muchas entradas Apache-2.0 (Qwen, G9v3) |
| Formato de pesos | GGUF, LiteRT-LM (.litertlm) |

## Arquitectura y entrenamiento

Este repositorio no aplica entrenamiento propio: cada fichero es una conversion cuantizada de un modelo publicado por terceros. El README documenta el revision hash exacto de cada modelo fuente y enlaza a un `HOW_MADE.md` por subcarpeta que describe el procedimiento de cuantizacion. Las cuantizaciones se construyen con criterios explicitos: cuerpo Q4_0, embeddings en Q4_0 o Q8_0 segun el fichero, cabeza ligada a los embeddings en algunos casos (Qwen3.5-4B, Qwen3.5-4B-3D-Coder, Qwen3-4B) o cuantizada por separado (Qwen3.8-27B, Qwen3.5-9B, Qwen3-1.7B, G9v3-3B), y tensores pequenos como las normas en F32.

Los ficheros LiteRT-LM incluidos son `gemma-4-E2B-it_int4_b32_gpuopt.litertlm`, `Qwen3.5-0.8B_int4_b32_gpuopt.litertlm` y `Qwen3-0.6B_qualcomm_npu_p1024_ekv2048_chatcal.litertlm`, este ultimo destinado a la NPU de un Snapdragon SM8850 y que requiere compilacion previa para ese chip. El autor reporta pruebas con llama.cpp b12986 en CPU x86-64 Linux y versiones b12359 y b12590 en Mac, y con litert-lm 0.21.0 en CPU x86-64 Linux. En el caso de Qwen3.5-0.8B conviene mantener el modo thinking desactivado, ya que con thinking activo puede repetirse en sus pensamientos y no llegar a responder. El repositorio tambien cubre granite-4.2-3b, granite-4.2-8b, Ministral-3-8B-Instruct-2512, gemma-4-26B-A4B-it, LFM2.5-1.2B-Instruct, LFM2.5-1.2B-Thinking, LFM2.5-2.6B, MiniCPM5-1B, MiniCPM5-2B, Nemotron-3.5-Bolt-E4B-BF16, Qwen3-0.6B y Qwen3.5-0.8B, aunque el extracto de la model card solo detalla la tabla de ficheros hasta granite-4.2-3b. Los ficheros de Qwen3.5-4B y Qwen3.5-9B son solo texto, sin codificador de vision.

## Capacidades

- Ejecucion de inferencia en el borde: los ficheros estan pensados para correr en CPU x86-64 y Apple Silicon con llama.cpp, y en CPU o NPU de movil con litert-lm.
- Comparativa de runtimes bajo condiciones controladas: la premisa del proyecto es comparar solo cuando cada runtime almacena cada grupo de pesos con el mismo numero de bits, lo que permite aislar diferencias de implementacion.
- Generacion de texto conversacional: el README proporciona ejemplos de uso con `-p "Hello" -n 256` y la etiqueta `conversational` aparece en el repositorio.
- Modo thinking en los modelos base que lo soportan (Qwen3.5-0.8B, LFM2.5-1.2B-Thinking); en Qwen3.5-0.8B el autor recomienda desactivarlo.
- Ejecucion en NPU de Qualcomm: el fichero de Qwen3-0.6B esta preparado para la NPU del Snapdragon SM8850 tras compilacion para ese chip.
- Compilacion de soporte en cabeceado 3D: `Qwen3.5-4B-3D-Coder` es gentileza de un tercero, orientado a generacion de codigo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingueismo especificas de estos ficheros.

## Casos de uso

- Benchmark de runtimes de borde: usar los pares GGUF y LiteRT-LM del mismo modelo para medir latencia y throughput de llama.cpp frente a litert-lm con pesos equivalentes por grupo, tal como propone edge-llm-bench.
- Seleccion de modelo para dispositivos limitados: probar Qwen3-0.6B, Qwen3.5-0.8B o MiniCPM5-1B en Q4_0 para determinar el modelo minimo viable en un movil o mini-PC antes de fijar arquitectura.
- Despliegue en moviles Snapdragon: compilar y ejecutar `Qwen3-0.6B_qualcomm_npu_p1024_ekv2048_chatcal.litertlm` en la NPU del SM8850 para inferencia local sin GPU externa.
- Linea base de cuantizacion pura Q4_0: comparar `Q4_0-pure` frente a `Q4_0-head-emb-Q8_0` en el mismo modelo para medir la perdida de calidad atribuible a cuantizar embeddings y cabeza a 4 bits.
- Generacion de codigo asistida en local: usar `Qwen3.5-4B-3D-Coder-Q4_0-head-emb-Q8_0.gguf` con llama.cpp en CPU para autocompletado o explicacion de codigo en entornos sin GPU.
- Reproduccion de experimentos academicos de cuantizacion: emplear las tablas y los `HOW_MADE.md` como referencia documentada de configuracion exacta de bits por tensor.
- Evaluacion de modelos de 27B cuantizados en CPU: utilizar `Qwen3.8-27B-Q4_0-pure.gguf` o la variante con embeddings y cabeza en Q8_0 para medir si el coste de memoria justifica la calidad frente a modelos de 4B a 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta notas de ejecucion, no puntuaciones: con llama.cpp b12986 en CPU x86-64 Linux, `gemma-4-E2B-it-Q4_0-pure.gguf` requirio anadir `-t 4` y, sin ese parametro, no dio respuesta en 280 segundos en una maquina Linux con la CPU bajo carga. En litert-lm 0.21.0, Qwen3.5-0.8B con thinking activo puede repetirse y no responder, y el proceso imprime numerosas lineas `ERROR: ... allow_blockwise was not true.` antes de la respuesta.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible como cifra publicada. Por tamano de modelo en Q4_0, los modelos de 0,6B a 1,7B requieren del orden de unos pocos cientos de MB a 1 GB; los de 4B, unos 2,5 GB; los de 9B, unos 5 GB; el de 27B, en torno a 15 GB. Son estimaciones a partir del numero de parametros y no datos del repositorio.
- GPU recomendadas: no se documentan. El autor reporta ejecuciones en CPU x86-64 Linux y en Mac (Apple Silicon, versiones b12359 y b12590 de llama.cpp).
- Cabe en GPU de consumo: si para los modelos de hasta 9B en Q4_0; el fichero de 27B en Q4_0 no cabe en GPU de 8, 12 ni 16 GB y requiere 24 GB o descarga a RAM del sistema.
- Opciones de despliegue: llama.cpp (probado con b12986, b12359 y b12590) y litert-lm 0.21.0 (requiere Python 3.11 o superior, instalable con `pip install litert-lm`).
- Latencia y throughput: no disponibles; las unicas referencias son las notas de ejecucion descritas en la seccion de benchmarks.

## Comparativa con modelos similares

| Aspecto | edge-llm-bench-files | Qwen3-4B (original) | gemma-4-E2B-it (original) | Qwen3.5-0.8B (original) |
|---|---|---|---|---|
| Naturaleza | Coleccion de cuantizaciones y artefactos de benchmark | Modelo base publicado por Qwen | Modelo base publicado por Google | Modelo base publicado por Qwen |
| Parametros | Metadatos agregados: 2.988.656.640 | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Formato | GGUF y LiteRT-LM | safetensors (original) | safetensors (original) | safetensors (original) |
| Licencia | per-file; Apache-2.0 en Qwen3-4B y G9v3-3B | Apache-2.0 | no disponible | no disponible |
| Uso previsto | Comparar runtimes de borde con pesos equivalentes | Uso general | Uso general y vision | Uso general con thinking |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es per-file: cada fichero hereda la licencia del modelo fuente y hay que consultar la tabla del README y el fichero LICENSE correspondiente antes de uso comercial. Las entradas Qwen y G9v3 son Apache-2.0; el resto de licencias no estan detalladas en el extracto disponible.
- El repositorio no es un modelo: descargarlo completo supone 92,1 GB. Descargar solo las subcarpetas necesarias con `hf download` sobre rutas concretas.
- La cifra de parametros de los metadatos del Hub (2.988.656.640) es un agregado, no el tamano de ningun modelo individual; no debe usarse en fichas de modelo.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Al ser cuantizaciones Q4_0 de modelos pequenos, la perdida de calidad frente al original no esta medida en el repositorio.
- Qwen3.5-0.8B en LiteRT-LM puede entrar en bucle en modo thinking y no responder; se recomienda desactivarlo.
- `gemma-4-E2B-it-Q4_0-pure.gguf` puede no responder en tiempos razonables en CPU cargada si no se limita el numero de hilos con `-t`.
- El fichero de Qwen3-0.6B para NPU solo funciona tras compilacion para el Snapdragon SM8850 (paso 2 de su `HOW_MADE.md`); no es portable a otros chips sin recompilar.
- Los ficheros GGUF de Qwen3.5-4B y Qwen3.5-9B son solo texto, sin codificador de vision: no sirven para tareas multimodales.
- Idiomas soportados no documentados; la calidad multilingue de cada cuantizacion no esta verificada.
- Los avisos `ERROR: ... allow_blockwise was not true.` de litert-lm no impiden la respuesta, pero complican el parseo de la salida en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/edge-llm-bench-files
- Herramienta edge-llm-bench: https://github.com/john-rocky/edge-llm-bench
- Modelos base citados en la model card:
  - https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
  - https://huggingface.co/Qwen/Qwen3-4B
  - https://huggingface.co/Qwen/Qwen3.8-27B
  - https://huggingface.co/Qwen/Qwen3-1.7B
  - https://huggingface.co/Qwen/Qwen3.5-4B
  - https://huggingface.co/Qwen/Qwen3.5-9B
  - https://huggingface.co/ai9stars/G9v3-3B
  - https://huggingface.co/ibm-granite/granite-4.2-3b
  - https://huggingface.co/ibm-granite/granite-4.2-8b
  - https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
  - https://huggingface.co/google/gemma-4-26B-A4B-it
  - https://huggingface.co/google/gemma-4-E2B-it
  - https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
  - https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
  - https://huggingface.co/LiquidAI/LFM2.5-2.6B
  - https://huggingface.co/openbmb/MiniCPM5-1B
  - https://huggingface.co/openbmb/MiniCPM5-2B
  - https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
  - https://huggingface.co/Qwen/Qwen3-0.6B
  - https://huggingface.co/Qwen/Qwen3.5-0.8B
- Documentacion interna de cada fichero: ficheros `HOW_MADE.md` en cada subcarpeta del repositorio, por ejemplo https://huggingface.co/mlboydaisuke/edge-llm-bench-files/blob/main/Qwen3-0.6B/HOW_MADE.md
