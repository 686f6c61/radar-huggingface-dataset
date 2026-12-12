# headroomlabs/LeanQwen-35B-A3B-Basalt

## Resumen

LeanQwen-35B-A3B-Basalt es un empaquetado de inferencia del modelo Qwen4-35B-A3B (arquitectura MoE con 3B de parametros activos) al que se le ha fusionado un LoRA de Headroom orientado a codigo agente (run `v2b-2ep`). Lo desarrolla headroomlabs y su proposito no es otro que ofrecer los pesos listos para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (compute capability 12.0 y 12.1), que decodifica mas rapido en tarjetas RTX 50-series que llama.cpp segun el autor.

El modelo conserva la licencia Apache 2.0 del Qwen4 original y se distribuye en dos variantes de cuantizacion propietaria del formato Basalt: NVFP4 (expertos en 4 bits calibrados, 34.4 GB) y MXFP8 (expertos en 8 bits, 61.9 GB). Cada fichero incluye pesos, tokenizer, plantilla de chat, torre de vision, el drafter MTP propio del modelo y el drafter de bloques DFlash 2 de RadixArk.

Es relevante ahora porque demuestra el patron de publicacion de pesos especificos para un runtime concreto (no GGUF ni safetensors genericos), con decodificacion especulativa integrada y una orientacion clara a hardware Blackwell. La informacion publicada es escasa: no hay benchmarks de calidad, no se declaran idiomas y el test realizado se limita a una peticion de codigo y otra de tool call.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (GDN) y expertos enrutados; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo base) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de prueba (max-context del ejemplo); limite maximo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (expertos 4 bits calibrados, proyecciones densas int8) y MXFP8 (expertos 8 bits, proyecciones densas Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B de parametros totales y 3B activos, que combina atencion estandar con atencion lineal (GDN, Gated DeltaNet presumiblemente) y proyecciones de expertos compartidos. Sobre ese checkpoint BF16 se fusiono en fp32 (W + alpha/r · B·A) un LoRA de Headroom entrenado para codigo agente (run `v2b-2ep`), que afecta a las proyecciones de atencion, atencion lineal y expertos compartidos. Los expertos enrutados y el router no se modifican respecto al modelo base.

Tras la fusion, las proyecciones se castearon a BF16 porque el conversor de Basalt solo lee proyecciones en ese formato; segun el autor, entre el 92% y el 99,9% del cambio introducido por el LoRA sobrevive al redondeo posterior a Q8_0 o int8, con `o_proj` como el tensor que mas pierde (92-94%). Para la calibracion NVFP4 se ejecuto `qwen4_expert_stats.py` sobre conversaciones de smoltalk, aya_dataset (filas no inglesas) y self-oss-instruct-sc2, usadas unicamente para medir la distribucion de entradas de cada experto, sin entrenamiento adicional. El empaquetado incluye decodificacion especulativa mediante el drafter MTP nativo del checkpoint y el drafter de bloques DFlash 2 de RadixArk, entrenado contra el modelo base (no contra LeanQwen), por lo que la tasa de aceptacion puede ser algo menor.

## Capacidades

- Generacion de texto y codigo: el LoRA se entrena especificamente para tareas de codificacion agente.
- Tool calling / function calling: el test del autor confirma una llamada `bash` bien formada.
- Razonamiento multi-paso y uso como agente: orientado a flujos de codigo agente segun la model card.
- Vision: cada fichero incluye la torre de vision del modelo base.
- Decodificacion especulativa integrada: drafter MTP propio y DFlash 2, con tasas de aceptacion medidas del 67% al 89%.
- Capacidades multilingues: no disponibles como dato declarado; la calibracion uso filas no inglesas de aya_dataset, pero no se especifica cobertura.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre RTX 50-series: con NVFP4 los expertos caben en una tarjeta de 32 GB y el modelo decodifica a 594 tok/s en una RTX PRO 6000, lo que lo hace viable para autocompletado y chat de codigo interactivo en estaciones de trabajo Blackwell.
- Agente de terminal automatizado: el modelo genera tool calls bien formadas (verificado con `bash`), por lo que puede integrarse en bucles de agente que ejecutan comandos y leen salidas en un entorno controlado.
- Servidor OpenAI-compatible interno: Basalt expone una API compatible con OpenAI en el puerto configurado, lo que permite sustituir endpoints remotos por este modelo en herramientas que ya hablan ese protocolo.
- Pipeline de CI/CD con revision de codigo: el modelo puede recibir diffs y contexto de repositorio dentro de la ventana de 16.384 tokens y devolver sugerencias o parches; el throughput de 550 tok/s en tool call reduce el coste por revision.
- Procesamiento de documentacion tecnica con vision: la torre de vision incluida permite pasar capturas de pantalla o diagramas junto con texto para explicaciones o extraccion de informacion.
- Despliegue en DGX Spark o RTX PRO Blackwell: la variante MXFP8 esta pensada para tarjetas de 96 GB que alojan el modelo completo, adecuada para experimentacion con mayor fidelidad al BF16.
- Prototipado de agentes con decodificacion especulativa: permite medir el impacto de los drafters MTP y DFlash 2 en latencia real sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no se ha ejecutado una evaluacion completa frente a las cuantizaciones GGUF. Los unicos datos medidos son de velocidad en una RTX PRO 6000 Blackwell Server Edition con `--kv int8` y contexto maximo de 16.384, sobre peticiones cortas (55 a 291 tokens de salida):

| Fichero | Decodificacion chat | Aceptacion de drafts (chat) | Decodificacion tool call | Aceptacion de drafts (tool call) |
|---|---:|---:|---:|---:|
| NVFP4 | 594 tok/s | 73% | 550 tok/s | 89% |
| MXFP8 | 431 tok/s | 71% | 386 tok/s | 67% |

## Requisitos de hardware

- GPU NVIDIA Blackwell con compute capability 12.0 o 12.1: RTX 50-series, RTX PRO Blackwell y DGX Spark.
- Runtime CUDA 13 y driver R580 o superior.
- Basalt v0.7.3 o posterior.
- VRAM: NVFP4 ocupa 34,4 GB (32,0 GiB); MXFP8 ocupa 61,9 GB (57,6 GiB).
- En tarjeta de 32 GB cabe la variante NVFP4 completa; en tarjeta de 16 GB los expertos que no caben permanecen en RAM del sistema, con la penalizacion de latencia correspondiente.
- La variante MXFP8 requiere una tarjeta de 96 GB para alojar todo el modelo.
- Despliegue: exclusivamente mediante Basalt (`bin/basalt serve`), que ofrece API compatible con OpenAI. Para llama.cpp existe el repo GGUF separado `headroomlabs/LeanQwen-35B-A3B-GGUF`; vLLM, Ollama y TGI no estan soportados con estos ficheros.
- Throughput medido: 594 tok/s (NVFP4, chat) y 431 tok/s (MXFP8, chat) en RTX PRO 6000; no hay datos de latencia en tarjetas consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| LeanQwen-35B-A3B-Basalt | 35B | 3B | 16.384 en prueba | Apache 2.0 | `.basalt` / Basalt | LoRA de codigo agente fusionado; drafters MTP y DFlash 2 |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors / vLLM, etc. | Sin LoRA; referencia de calidad y comportamiento |
| LeanQwen-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF / llama.cpp | Mismo modelo para llama.cpp; calidad no comparada aun |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se ha publicado evaluacion de calidad frente a las cuantizaciones GGUF ni frente al modelo base; el unico test es una peticion de codigo y una de tool call.
- El drafter DFlash 2 se entreno contra Qwen4-35B-A3B base, no contra LeanQwen, por lo que la aceptacion de drafts puede ser inferior a la del modelo base; los drafts se verifican siempre, de modo que la salida final es la de LeanQwen.
- La fusion del LoRA pierde entre el 0,1% y el 8% del cambio segun el tensor tras el redondeo (peor caso en `o_proj`); el redondeo NVFP4 de los expertos introduce mas ruido que este efecto, segun el autor.
- Dependencia estricta de hardware Blackwell y del runtime Basalt: no es portable a GPUs anteriores ni a otros motores sin pasar por el repo GGUF.
- El formato `.basalt` es propietario y requiere Basalt v0.7.3 o superior; la version del conversor usada es la commit `fc721dec25adfb0ea7fb1dcbc2bd05c6508599af`.
- Idiomas soportados no declarados: riesgo de comportamiento irregular fuera del ingles y del castellano.
- Riesgo de alucinacion no cuantificado; como todo modelo de codigo, puede generar APIs o comandos inexistentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los drafters (RadixArk) por separado.
- No hay datos de rendimiento en tarjetas consumer RTX 50-series: el autor no las ha probado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-Basalt
- Version GGUF para llama.cpp: https://huggingface.co/headroomlabs/LeanQwen-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de Basalt: https://github.com/jesdga95/basalt
