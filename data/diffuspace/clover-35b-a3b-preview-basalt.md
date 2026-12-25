# Diffuspace/Clover-35B-A3B-Preview-Basalt

## Resumen

Clover-35B-A3B-Preview-Basalt es una cuantizacion en 4 bits NVFP4 del modelo Diffuspace/Clover-35B-A3B-Preview, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo desarrolla DiffuSpace y esta empaquetado en el formato propietario `.basalt` para el motor de inferencia Basalt, disenado especificamente para GPU NVIDIA Blackwell.

El modelo combina una arquitectura MoE con pesos de difusion por bloques que le permiten actuar como su propio modelo borrador: propone siete tokens a la vez y los verifica con su ruta de decodificacion ordinaria, sin necesidad de un draft model separado. Esta tecnica de self-speculative decoding acelera la generacion hasta casi triplicar el rendimiento en salida estructurada respecto a la decodificacion plana.

Su relevancia radica en que ofrece una ventana de contexto de 128.000 tokens en un modelo de 35B que cabe en una sola GPU Blackwell de gama alta, con licencia Apache-2.0 y una API compatible con OpenAI a traves de Basalt. El archivo cuantizado ocupa 19,77 GiB (21,23 GB) y esta derivado de Qwen3.6-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con pesos de difusion por bloques y self-speculative decoding |
| Parametros totales | 35B (aproximadamente 35.000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 128K (131.072 tokens); 32.768 por defecto en la configuracion de ejemplo |
| Tipos de cuantizacion | NVFP4 en expertos, capas densas en 8 bits, cabeza de salida en FP8; KV cache en fp16 o int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (NVFP4); el modelo base dispone tambien de BF16 y GGUF |

## Arquitectura y entrenamiento

Clover es un transformer de tipo mixture-of-experts con 35B de parametros totales y unos 3B activos por token, derivado de Qwen3.6-35B-A3B. La innovacion principal es la incorporacion de pesos de difusion por bloques que permiten al modelo generar borradores de siete tokens de forma simultanea y validarlos mediante su ruta de decodificacion habitual. Este mecanismo de self-speculative decoding elimina la necesidad de mantener un modelo borrador independiente en memoria.

La cuantizacion NVFP4 aplica 4 bits a los expertos, 8 bits a las capas densas y FP8 a la cabeza de salida. Segun la model card, casi toda la perdida de fidelidad respecto al modelo BF16 original proviene de los expertos en 4 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo texto unicamente (el modelo es text-only).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.6-35B-A3B.
- Self-speculative decoding integrado: propone siete tokens por paso y los verifica, con drafting activado por defecto en Basalt.
- Ventana de contexto de 128.000 tokens, configurable hasta 131.072 en Basalt si la memoria lo permite.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) a traves de Basalt.
- Decodificacion greedy por defecto, con soporte de `presence_penalty` y `repetition_penalty` enviados en la peticion.
- No dispone de controles de longitud ni de modo de razonamiento propios del modelo original (`dllm_length_penalty`, `dllm_think_end_bias` no estan disponibles en Basalt).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Generacion de salida estructurada de alta velocidad: con drafting activado, el modelo alcanza 175,3 tokens/s en salida estructurada en una DGX Spark (GB10), frente a 61,9 tokens/s en decodificacion plana, lo que lo hace adecuado para extraccion de JSON, clasificacion y llenado de formularios en pipelines de produccion.
- Asistentes conversacionales de contexto largo: la ventana de 128K tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos sin truncar, con un rendimiento de 76,8 tokens/s en conversacion en la misma plataforma.
- Generacion de prosa y redaccion asistida: 73,6 tokens/s en prosa con drafting, adecuado para resumenes, borradores y generacion de contenido donde la latencia importa.
- Procesamiento por lotes en una sola GPU Blackwell: el archivo de 19,77 GiB cabe en una GPU Blackwell de gama alta, lo que permite desplegar el modelo en un unico nodo para tareas de inferencia por lotes.
- Servicio local con API compatible con OpenAI: Basalt expone `/v1/chat/completions`, lo que facilita integrar Clover en aplicaciones existentes que ya consumen la API de OpenAI sin reescribir el cliente.
- Experimentacion con decodificacion especulativa y difusion: al incluir los pesos de difusion por bloques, el modelo sirve como banco de pruebas para investigar self-speculative decoding y metodos de difusion en modelos MoE.
- Generacion de codigo en entornos controlados: al derivar de Qwen3.6-35B-A3B, conserva capacidades de codigo del modelo base, aunque no se han publicado benchmarks especificos en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de velocidad y de fidelidad de la cuantizacion:

Velocidad de decodificacion en tokens por segundo, una peticion, DGX Spark (GB10), KV en int8:

| Test | Plano | Con drafting |
|---|---:|---:|
| Salida estructurada | 61,9 | 175,3 |
| Conversacion | 63,0 | 76,8 |
| Prosa | 63,0 | 73,6 |
| 28 prompts mixtos, greedy | 62,8 | 114,1 |
| 28 prompts mixtos, con las dos penalizaciones | 60,7 | 93,4 |

Calidad de la cuantizacion frente al modelo BF16 original (417 conversaciones, 158.913 tokens):

| KV cache | Divergencia KL | Mismo token top | Ratio de perplejidad |
|---|---:|---:|---:|
| fp16 | 0,0253 ± 0,0010 | 95,52% | 1,020 |
| int8 | 0,0254 ± 0,0010 | 95,51% | 1,021 |

El drafting no altera el texto: los 28 prompts produjeron los mismos tokens que la decodificacion plana en ambas configuraciones. La ganancia se reduce al aumentar las peticiones concurrentes y el drafting se desactiva por encima de 8 peticiones simultaneas.

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria; el motor Basalt esta disenado para estas GPU. No funciona en arquitecturas anteriores.
- VRAM estimada: el archivo de pesos ocupa 19,77 GiB (21,23 GB); hay que anadir memoria para el contexto y los buffers de trabajo. La model card recomienda dejar margen adicional.
- GPU recomendadas: DGX Spark (GB10) es la plataforma donde se midieron los datos de velocidad; GPU Blackwell discretas de gama alta son el objetivo del motor. No se han publicado mediciones en A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencionales (RTX 4090 con 24 GB) por el requisito de arquitectura Blackwell y el tamano de los pesos mas los buffers.
- Software: CUDA 13, GCC 13 o superior, CMake 3.24 o superior y Ninja.
- Opciones de despliegue: Basalt (servidor con API compatible con OpenAI); el modelo base dispone de BF16 y GGUF, pero esta cuantizacion NVFP4 solo se ejecuta en Basalt.
- Latencia y throughput: 114,1 tokens/s de media en 28 prompts mixtos con drafting en DGX Spark; 175,3 tokens/s en salida estructurada.
- El drafting requiere el PR #4206 de Basalt (commit `d38e7834a`) compilado con `qwen35moe`; las versiones 0.11.0 y main en `345aee0ee` ejecutan el archivo pero sin self-drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview-Basalt | 35B totales, ~3B activos | 128K | Apache-2.0 | `.basalt` NVFP4, solo Basalt en Blackwell | Self-drafting integrado; 114,1 tok/s en DGX Spark |
| Diffuspace/Clover-35B-A3B-Preview | 35B totales, ~3B activos | 128K | Apache-2.0 | BF16 | Modelo original sin cuantizar; permite GGUF |
| Qwen/Qwen3.6-35B-A3B | 35B totales, ~3B activos | no disponible en la informacion | no disponible en la informacion | BF16 | Modelo base del que deriva Clover |
| Diffuspace/Clover-35B-A3B-Preview-GGUF | 35B totales, ~3B activos | 128K | Apache-2.0 | GGUF | Variante para llama.cpp y motores compatibles |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell y CUDA 13; no es portable a GPU Ampere, Hopper ni a CPU.
- El formato `.basalt` solo se ejecuta en el motor Basalt; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El self-drafting necesita el PR #4206 sin fusionar; las builds posteriores a 0.11.0 excluyen esta familia de modelos por defecto y hay que activarla con `BASALT_MODELS=qwen35moe`.
- El drafting se desactiva automaticamente por encima de 8 peticiones concurrentes y su ganancia se reduce con la concurrencia.
- Las penalizaciones `presence_penalty` (0,9) y `repetition_penalty` (1,05) que usa Clover por defecto no se aplican automaticamente en este archivo; hay que enviarlas en la peticion.
- Basalt cuenta los ultimos tokens del prompt para las penalizaciones, mientras que el codigo original de Clover solo cuenta la respuesta, por lo que las respuestas pueden diferir del modelo original.
- Los controles `dllm_length_penalty` y `dllm_think_end_bias` del modelo original no estan disponibles en Basalt.
- La cuantizacion NVFP4 introduce una divergencia KL de 0,0253 frente al BF16 y reduce el ratio de perplejidad a 1,020; casi toda la perdida proviene de los expertos en 4 bits.
- Modelo solo texto; no soporta vision ni audio.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible; al derivar de Qwen3.6-35B-A3B hereda las caracteristicas del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el archivo LICENSE preserva la licencia y copyright upstream de Qwen; Basalt es un proyecto separado con su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-Basalt
- Modelo base BF16: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Variante GGUF: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview-GGUF
- Modelo upstream Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.24636
- Blog de lanzamiento: https://diffuspace.ai/blog/clover-35b/
- Web de DiffuSpace: https://diffuspace.ai/
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de Basalt con self-drafting: https://github.com/jesdga95/basalt/pull/4206
- Commit de Basalt main: https://github.com/jesdga95/basalt/commit/345aee0ee
