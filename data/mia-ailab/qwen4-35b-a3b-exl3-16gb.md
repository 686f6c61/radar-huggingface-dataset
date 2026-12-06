# Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB

## Resumen

Qwen4-35B-A3B-EXL3-16GB es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen y publicado bajo licencia Apache 2.0. La cuantizacion la firma Mia-AiLab y utiliza el formato EXL3 (exllamav3) con codebook `mcg` y escalas de salida en modo `always`. El objetivo es claro: meter un modelo MoE de aproximadamente 28.000 millones de parametros reales en una GPU de 16 GB de VRAM sin renunciar al contexto largo de 256K tokens, a la vision en BF16 ni al modulo MTP.

El checkpoint ocupa 55,93 GB en disco repartidos en 128.641 tensores y 13 shards, pero solo 13,95 GB (12,99 GiB) residen en GPU. El resto se sirve desde RAM del host mediante memmap: la tabla de embeddings (1,02 GB) y la tabla n-gram Engram de la capa 1 PLE (40,96 GB en 128 shards). Los expertos enrutados de las 40 capas MoE se cuantizan a 2,67 bpw, mientras que las proyecciones densas (linear_attn, self_attn, indexador QSA, shared_expert, PLE) se mantienen a 6 bpw, las hyper-connections a 8 bpw y la torre de vision, routers, norms y conv1d permanecen en BF16 byte-exacto.

La relevancia de esta publicacion esta en la relacion entre calidad y huella de memoria. Frente al BF16 exacto, la evaluacion held-out sobre 128.266 tokens en 11 dominios reporta un KL agregado de 0,04855, un Top-1 del 93,38% y un incremento de perplejidad de solo +0,24%. Eso lo situa como una opcion practica para desplegar un modelo multimodal con tool calling en hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion lineal hibrida, indexador QSA, hyper-connections, MTP y torre de vision |
| Parametros totales | 27.966.244.371 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | 256K tokens (con KV en INT4) |
| Tipos de cuantizacion | EXL3 2,67 bpw en expertos enrutados; 6 bpw en densas; 8 bpw en hyper-connections; BF16 en vision, routers, norms y conv1d |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 13 shards, 128.641 tensores) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas principales y 30.720 proyecciones enrutadas, complementado con atencion lineal, atencion estandar, un indexador QSA, un shared expert y proyecciones PLE. Incorpora ademas hyper-connections, un modulo MTP (multi-token prediction) para decodificacion especulativa y una torre de vision que en esta cuantizacion se conserva en BF16 byte-exacto, lo que permite mantener la pipeline image-text-to-text sin degradacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es la estrategia de cuantizacion. Mia-AiLab aplica EXL3 con codebook `mcg` y `out_scales=always`, asignando precision de forma diferenciada: 2,67 bpw a los expertos enrutados con cero fallbacks, 6 bpw a las proyecciones densas y al lm_head, 8 bpw a las hyper-connections (considerado lossless) y BF16 a los componentes sensibles. El modulo MTP se cuantiza con un esquema mixto (2,2,3 en rutados y 6 bpw en densas). Ademas, la tabla Engram PLE de la capa 1 se externaliza a RAM del host como memmap de 40,96 GB en 128 shards, lo que permite mantener el contexto de 256K sin inflar la VRAM. La verificacion reporta paridad GPU empaquetada de 0,000000e+00.

## Capacidades

- Generacion de texto conversacional en modalidad chat, chat multi-turno y chat corto.
- Razonamiento matematico y resolucion de problemas (dominio `math` evaluado en la model card).
- Generacion de codigo, edicion de codigo y codigo agentico (dominios `code`, `code_edit`, `code_agentic`).
- Tool calling y function calling, incluido tool calling en paralelo y multi-step.
- Deteccion de no-llamada de herramientas (dominio `tools_nocall`), util para agentes que deben decidir cuando no invocar una funcion.
- Procesamiento de imagen y texto (pipeline image-text-to-text) con torre de vision en BF16.
- Soporte de contexto largo de hasta 256K tokens con KV cache en INT4.
- Decodificacion especulativa mediante el modulo MTP incluido en el checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de tool calling en produccion: el modelo mantiene un Top-1 del 97,91% en el dominio `tools` y 98,32% en `tools_parallel` frente al BF16, por lo que puede orquestar APIs externas con una tasa de acierto practicamente identica al modelo sin cuantizar.
- Asistentes de codigo en IDE: con 92,85% de Top-1 en `code` y 95,58% en `code_edit`, es adecuado para autocompletado, refactorizacion y generacion de parches dentro de un editor o pipeline de CI/CD.
- Analisis de documentos largos con imagen: la ventana de 256K tokens combinada con la torre de vision permite procesar informes escaneados, capturas de pantalla y PDFs extensos en una sola pasada.
- Razonamiento matematico asistido: el 94,55% de Top-1 en `math` lo hace viable para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Despliegue en estacion de trabajo con GPU de 16 GB: al residir solo 12,99 GiB en VRAM, encaja en tarjetas consumer de gama alta y permite inferencia local de un MoE multimodal sin servidores dedicados.
- Agentes multi-paso con memoria larga: el soporte de `tools_multistep` (92,79% Top-1) y el contexto de 256K habilitan flujos de automatizacion que encadenan varias llamadas a herramientas conservando el historial.
- Servicio de atencion al cliente multimodal: conversaciones multi-turno con contexto largo, imagenes adjuntas y decision de cuando escalar a una herramienta o a un humano.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools | 0,01727 | 97,91% | 1,3926 → 1,3802 | -0,89% |
| tools_parallel | 0,01730 | 98,32% | 1,3341 → 1,3355 | +0,11% |
| math | 0,03244 | 94,55% | 1,6826 → 1,7002 | +1,04% |
| code | 0,04376 | 92,85% | 2,4327 → 2,4814 | +2,00% |
| tools_multistep | 0,04842 | 92,79% | 2,4300 → 2,4123 | -0,73% |
| chat | 0,05182 | 92,07% | 2,8810 → 2,8909 | +0,35% |
| code_edit | 0,05587 | 95,58% | 1,8587 → 1,8397 | -1,02% |
| chat_multi | 0,05892 | 91,93% | 2,7967 → 2,8166 | +0,71% |
| chat_short | 0,06373 | 90,89% | 2,9523 → 2,9750 | +0,77% |
| tools_nocall | 0,06421 | 91,28% | 2,7948 → 2,8299 | +1,26% |
| code_agentic | 0,07440 | 94,74% | 2,4278 → 2,2697 | -6,51% |
| Overall | 0,04855 | 93,38% | 2,2999 → 2,3055 | +0,24% |

Comparativa interna de la serie EXL3 sobre el mismo conjunto:

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| EXL3-16GB (esta ficha) | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 13,95 GB (12,99 GiB) de pesos en GPU, mas KV cache INT4 para el contexto de hasta 256K y activaciones; presupuesto objetivo de 16 GB.
- RAM del host: aproximadamente 42 GB adicionales para `embed_tokens` (1,02 GB) y la tabla Engram PLE de la capa 1 (40,96 GB en 128 shards) servida por memmap.
- Almacenamiento: 55,93 GB para el checkpoint completo en disco.
- GPU recomendadas: tarjetas de 16 GB como RTX 4080, RTX 5070 Ti o RTX 4090 (24 GB, con margen para KV y contexto extendido); en datacenter, A100 o H100 permiten contextos mayores y mayor concurrencia.
- Cabe en GPU consumer de 16 GB, que es precisamente el objetivo de diseno de esta variante.
- Opciones de despliegue: el formato EXL3 requiere exllamav3; la model card cita TensorFold como motor de serving. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa dentro de la propia serie EXL3 del mismo modelo base, que es la referencia directa disponible:

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 | Licencia |
|---|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% | Apache 2.0 |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% | Apache 2.0 |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% | Apache 2.0 |
| EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% | Apache 2.0 |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% | Apache 2.0 |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% | Apache 2.0 |

Frente a alternativas de otros autores (mismo tamano o misma tarea): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion medible: KL agregado de 0,04855 y Top-1 del 93,38% frente al BF16 exacto, con un aumento de perplejidad del +0,24%. En `code_agentic` el delta de PPL llega a -6,51%, aunque el Top-1 se mantiene en 94,74%.
- La variante de 2,67 bpw es superada por las de 3,0, 3,5 y 4,0 bpw en KL y Top-1; si el presupuesto de VRAM lo permite, conviene evaluar esas alternativas.
- El checkpoint depende de exllamav3 y del formato EXL3; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- Requiere aproximadamente 42 GB de RAM del host para el memmap de embeddings y la tabla Engram; sin esa RAM el modelo no funciona correctamente.
- El contexto de 256K asume KV cache en INT4, lo que puede degradar la fidelidad en recuperacion de informacion dentro de ventanas muy largas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; aplican los riesgos habituales de un modelo generativo sin datos especificos.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla de lo que ofrezca el modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; conviene verificar los terminos del modelo original Qwen/Qwen4-35B-A3B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre esta cuantizacion concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante 3.0 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB (4.0 bpw): https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Formato y conversor exllamav3: https://github.com/turboderp-org/exllamav3
- Acelerador exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
