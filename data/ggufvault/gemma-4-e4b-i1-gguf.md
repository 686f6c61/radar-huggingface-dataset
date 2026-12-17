# ggufvault/gemma-4-E4B-i1-GGUF

## Resumen
`ggufvault/gemma-4-E4B-i1-GGUF` es una coleccion de cuantizaciones GGUF en formato iMatrix (i1) del modelo multimodal `google/gemma-4-E4B`, publicada por el usuario ggufvault el 14 de diciembre de 2026. El modelo base, Gemma 4 E4B, es un modelo de la familia Gemma 4 de Google con arquitectura `Gemma4ForConditionalGeneration`, disenado para tareas image-text-to-text y any-to-any (entrada de imagen y texto, salida de texto). El repositorio cuantizado pesa 17,5 GB en total y ofrece tres variantes de cuantizacion: IQ4_NL, IQ4_XS e IQ3_M.

Esta ficha es relevante porque permite desplegar un modelo multimodal de ~8.000 millones de parametros en hardware de consumo mediante llama.cpp, Ollama, LM Studio o Jan. Las cuantizaciones iMatrix usan calibracion por importancia de tensores para conservar calidad a 3-4 bits, lo que reduce el peso a entre 5,56 GB y 6,05 GB por archivo, con requisitos minimos de VRAM/RAM de entre 6,8 GB y 7,3 GB.

El modelo se distribuye bajo licencia Apache 2.0 y soporta el formato de turnos de Gemma 4, con tokens de parada `<turn|>` y `<eos>`. Incluye soporte de vision mediante proyector multimodal (mmproj) y tool calling nativo cuando se ejecuta con `--jinja`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, image-text-to-text / any-to-any) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); la model card indica 8.00B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el Modelfile de ejemplo usa `num_ctx 8192`) |
| Tipos de cuantizacion | IQ4_NL (~4.50 bpw), IQ4_XS (~4.25 bpw), IQ3_M (~3.66 bpw); las K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en otro repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector multimodal mmproj |

## Arquitectura y entrenamiento
El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, un transformer multimodal que acepta texto e imagenes como entrada (pipeline `image-text-to-text` y `any-to-any`). El repositorio cuantizado no documenta detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta publicacion es el metodo de cuantizacion: GGUF con iMatrix ponderado, generado con llama.cpp y un corpus de calibracion estratificado denominado `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, codigo y chain-of-thought). El corpus de calibracion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40` y `--chunk 512` (~20.480 tokens). El perfil de cuantizacion usa proteccion de tensores (`sota_protect`, corpus de referencia `bartowski_v6`). Segun la model card, las variantes iMatrix superan a las K-quants equivalentes en tamano (IQ4_NL frente a Q4_K_S, IQ3_M frente a Q3_K_M).

## Capacidades
- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante proyector multimodal (mmproj) en llama.cpp.
- Tool calling / function calling nativo con `--jinja`.
- Soporte de conversaciones multi-turno con el formato de turnos de Gemma 4.
- Capacidades de codigo y matematicas segun el corpus de calibracion (OpenHermes-2.5, GSM8K, Python code instructions).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio u otras modalidades: no disponible.

## Casos de uso
- Asistente multimodal local en escritorio: el modelo puede responder preguntas sobre imagenes (capturas, diagramas, fotos) ejecutandose con llama-mtmd-cli y `--mmproj-auto` en una GPU de consumo con ~7,2 GB de VRAM usando IQ4_XS.
- Atencion al cliente con soporte de imagenes: integrado via llama-server con API compatible con OpenAI, permite que el usuario envie capturas de error o productos y el modelo responda en conversaciones multi-turno.
- Automatizacion de flujos con tool calling: con `--jinja` habilitado, el modelo puede invocar funciones en un pipeline de agentes (consultas a APIs, extraccion de datos de imagenes) desde Open WebUI o LM Studio.
- Analisis de documentos escaneados: extraccion de texto y resumen de facturas, tickets o formularios mediante entrada image-text-to-text en un servidor local.
- Generacion y revision de codigo en entornos sin conexion: el corpus de calibracion incluye codigo Python, y el modelo puede usarse en IDE o CLI local para autocompletado y explicacion de fragmentos.
- Despliegue en portatiles y equipos de gama media: la variante IQ3_M (5,56 GB, ~6,8 GB de VRAM/RAM) permite ejecutar el modelo en GPUs de 8 GB o incluso en CPU con llama.cpp u Ollama.
- Prototipado de agentes multi-paso: el modelo puede encadenar razonamiento y llamadas a herramientas en entornos de desarrollo con llama-swap para gestionar varios modelos en un mismo servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM minima segun cuantizacion (datos de la model card):
  - IQ4_NL: 6,05 GB de pesos, ~7,3 GB de VRAM/RAM.
  - IQ4_XS: 5,93 GB de pesos, ~7,2 GB de VRAM/RAM (recomendado como equilibrio calidad/tamano).
  - IQ3_M: 5,56 GB de pesos, ~6,8 GB de VRAM/RAM.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada. Por el tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100 con margen amplio.
- Cabe en GPU de consumo: si, con las tres cuantizaciones en GPUs de 8 GB o superiores; IQ3_M es la opcion para equipos con ~7 GB disponibles.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), Ollama (via Modelfile), LM Studio, Jan, Open WebUI y llama-swap.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-i1-GGUF (este) | ~7,5B (8.00B segun model card) | no disponible | apache-2.0 | GGUF iMatrix (IQ4_NL, IQ4_XS, IQ3_M) | Multimodal con mmproj, tool calling con `--jinja` |
| ggufvault/gemma-4-E4B-GGUF | ~7,5B (8.00B segun model card) | no disponible | apache-2.0 | GGUF K-quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Mismo modelo base con cuantizacion estandar |
| google/gemma-4-E4B | ~7,5B (8.00B segun model card) | no disponible | apache-2.0 | safetensors (transformers) | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de ~8B, debe validarse en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; el ejemplo de configuracion usa 8192 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E4B`.
- Caveats para produccion: las cuantizaciones de 3-4 bits (IQ3_M, IQ4_XS, IQ4_NL) introducen perdida de calidad frente al modelo en safetensors; para tareas sensibles a precision conviene evaluar IQ4_NL o las K-quants del repositorio hermano. El soporte de vision requiere el proyector mmproj y un runtime compatible (llama-mtmd-cli o llama-server con `--mmproj-auto`). El tool calling nativo depende de `--jinja`. Los archivos pueden estar divididos en shards (`00001-of-0000N.gguf`), en cuyo caso hay que descargar todos y pasar solo el primero al runtime.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/gemma-4-E4B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Archivo IQ4_XS: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/gemma-4-E4B-i1-GGUF/resolve/main/gemma-4-E4B.i1-IQ3_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
