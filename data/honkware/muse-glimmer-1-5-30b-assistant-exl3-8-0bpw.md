# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw

## Resumen

Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw es una cuantizacion en formato EXL3 a 8,0 bits por peso del modelo meta-models/Muse-Glimmer-1.5-30B-assistant, realizada por Honkware con la herramienta pack-llama y pensada para ExLlamaV3 (version 1.7.5 o superior). NO es un modelo independiente: se trata del borrador (*drafter*) de decodificacion especulativa DFlash-2 asociado al modelo objetivo Muse-Glimmer-1.5-30B.

Su relevancia radica en que permite acelerar la inferencia del modelo objetivo de 30B en aproximadamente 1,11x respecto a BF16 en una unica RTX 4090 desde 24 GB, manteniendo una longitud media de aceptacion (tau) de 4,118 en modo greedy y 3,827 con temperatura 0,6, con una tasa de generacion de 141,08 tokens por segundo. Frente a la linea base sin borrador (51,88 tok/s greedy), la mejora de velocidad es sustancial.

El repositorio ocupa 3,0 GB (2,8 GB de pesos cuantizados) y se distribuye bajo licencia Apache 2.0, heredada del modelo base. El modelo emplea 5 capas y un tamano de bloque de 16 para proponer tokens que el modelo objetivo valida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador de decodificacion especulativa), 5 capas, block_size 16 |
| Parametros totales | 1.494.831.360 (1,5 B) segun metadatos del Hub; el modelo objetivo es de 30B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 8,0 bits por peso (receta fc/attn/mlp=8, convoluciones a 16 bits, codebook mul1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de tipo DFlash2DraftModel con 5 capas y un tamano de bloque de 16, disenado para la decodificacion especulativa en ExLlamaV3. La cuantizacion se ha realizado a 8,0 bits por peso mediante pack-llama, empleando Hessianas OAS con mascara exacta (H_in) y escalado de salida YAQA (--out_scales yaqa) sobre un conjunto de calibracion mixto 50/50 de 202.752 tokens. La receta aplica 8 bits a las capas fully connected, de atencion y MLP, y mantiene las convoluciones en 16 bits.

No se dispone de informacion detallada sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La innovacion principal visible en el repositorio es la propia estrategia de cuantizacion a 8,0 bpw con escalado YAQA, que mantiene practicamente identica la tasa de aceptacion del borrador respecto a BF16 (tau 4,118 en ambos casos en greedy) mientras reduce el peso de 5,2 GB a 2,8 GB.

## Capacidades

- Decodificacion especulativa para el modelo objetivo Muse-Glimmer-1.5-30B-assistant: propone bloques de 16 tokens que el modelo objetivo valida en paralelo.
- Aceleracion de la inferencia del modelo objetivo con una tasa media de aceptacion de 4,118 tokens en greedy y 3,827 a temperatura 0,6.
- Integracion con ExLlamaV3 (1.7.5 o superior) y con TabbyAPI mediante el parametro draft_model.
- Compatible con cuantizaciones del modelo objetivo tanto de la coleccion Base SC como de la coleccion Uncensored SC de Honkware.
- No es un modelo autonomo: no genera texto por si solo y no soporta tool calling, agentes ni capacidades multilingues de forma independiente.

## Casos de uso

- Aceleracion de inferencia en produccion con ExLlamaV3: se cargaria junto al modelo objetivo Muse-Glimmer-1.5-30B (por ejemplo con la cuantizacion 4.0bpw) para aumentar la tasa de generacion de 51,88 a 146 tok/s en una RTX 4090, reduciendo la latencia por peticion sin perder calidad.
- Servidor de API con TabbyAPI: se configuraria el campo draft_model apuntando a este repositorio, lo que permite ofrecer respuestas mas rapidas a traves de un endpoint compatible con OpenAI en una unica GPU de consumo.
- Generacion de codigo de baja latencia: en pipeline de autocompletado o asistente de codigo, el borrador acelera la generacion de sugerencias en dominios de codigo (incluidos en la suite de 12.800 tokens por modo usada en la medicion).
- Razonamiento matematico y de tipo chain-of-thought: la evaluacion del borrador cubre prompts de matematicas y razonamiento, donde mantiene tasas de aceptacion cercanas a 4 tokens por paso.
- Chat multi-turno y salidas estructuradas: la suite de evaluacion incluye chat y salidas estructuradas, por lo que el borrador es adecuado para servicios conversacionales con formato JSON o plantillas controladas.
- Entornos con memoria VRAM ajustada: frente al borrador en BF16 (5,2 GB), esta version de 2,8 GB libera 2,4 GB de VRAM, permitiendo cargar el modelo objetivo en configuraciones con menor capacidad de memoria.

## Benchmarks y rendimiento

Datos extraidos de la model card. Las mediciones se realizaron en 1x RTX 4090 (24 GB) con el modelo objetivo Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw sobre una suite de 50 prompts multidominio (12.800 tokens por modo: codigo, matematicas, razonamiento, chat y estructurado). Tokens por segundo y factor frente a BF16 medidos en modo greedy. Linea base sin borrador: 51,88 tok/s greedy / 52,23 tok/s a t=0,6.

| Version del borrador | Tamano | tau (greedy) | tau (t=0,6) | tok/s | vs BF16 |
|---|---:|---:|---:|---:|---:|
| 3.0 bpw | 1,3 GB | 4,122 | 3,792 | 146,55 | 1,15x |
| 4.0 bpw | 1,6 GB | 4,113 | 3,824 | 148,09 | 1,16x |
| 6.0 bpw | 2,2 GB | 4,125 | 3,837 | 145,71 | 1,14x |
| 8.0 bpw (este repositorio) | 2,8 GB | 4,118 | 3,827 | 141,08 | 1,11x |
| BF16 (base original) | 5,2 GB | 4,118 | 3,824 | 127,43 | 1,00x |

No se han publicado resultados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para el borrador ni para el modelo base.

## Requisitos de hardware

- VRAM del borrador: 2,8 GB en EXL3 a 8,0 bpw (frente a 5,2 GB en BF16). Debe sumarse a la VRAM del modelo objetivo de 30B, por ejemplo la cuantizacion 4.0bpw de Honkware.
- GPU recomendada para las mediciones: 1x RTX 4090 (24 GB), configuracion en la que el funcionamiento esta validado.
- Cabe en GPU consumer: si, siempre que quede espacio libre tras cargar el modelo objetivo; con un modelo objetivo de 30B a 4.0 bpw y el borrador de 2,8 GB se ha demostrado en una RTX 4090.
- Opciones de despliegue: ExLlamaV3 (version 1.7.5 o superior) y TabbyAPI (parametro draft_model). No es compatible con llama.cpp, Ollama ni TGI segun la informacion disponible, ya que el formato EXL3 es especifico de ExLlamaV3.
- Rendimiento medido: 141,08 tok/s greedy con este borrador, 146,55 tok/s con el borrador de 3.0 bpw y 148,09 tok/s con el de 4.0 bpw. La linea base sin borrador es de 51,88 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw (este) | 1,5 B (borrador) | 2,8 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw (borrador) | 1,5 B (borrador) | 1,6 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw (borrador) | 1,5 B (borrador) | 1,3 GB | no disponible | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant BF16 (modelo base) | 30 B | 5,2 GB (repo citado) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros borradores de decodificacion especulativa comparables (por ejemplo, drafters para llama.cpp o para vLLM) en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Muse-Glimmer-1.5-30B no puede generar texto. Requiere cargarse junto a una cuantizacion compatible del modelo objetivo.
- Dependencia de version: exige ExLlamaV3 1.7.5 o superior; versiones anteriores pueden no soportar el formato DFlash2DraftModel.
- Longitud de contexto e idiomas soportados: no disponibles en la informacion proporcionada.
- Los benchmarks publicados solo cubren velocidad y tasa de aceptacion (tau) del borrador; no hay evaluaciones de calidad del modelo base en la documentacion disponible.
- Sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada; aplican los del modelo base, cuya documentacion de seguridad remite el autor al repositorio original.
- Licencia: Apache 2.0 heredada del modelo base; la cuantizacion no anade restricciones, pero se recomienda revisar los terminos de uso del modelo original.
- El repositorio tiene 58 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion pack-llama: https://github.com/Honkware/pack-llama
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion Uncensored SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Borrador 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Borrador 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Borrador 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
