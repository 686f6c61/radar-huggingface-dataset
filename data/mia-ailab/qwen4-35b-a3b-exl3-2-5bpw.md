# Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.5bpw es una cuantizacion EXL3 completa del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen. La publica Mia-AiLab, que aplica su herramienta exl3-fast-quant sobre el convertidor exllamav3 de turboderp. El objetivo es claro: hacer viable un modelo MoE con vision en GPU de 16 GB de VRAM sin sacrificar calidad de forma apreciable.

Se trata de un modelo de arquitectura MoE con 27.630.700.051 parametros totales (el nombre comercial habla de 35B, pero el checkpoint real en safetensors es de 27,63B) y aproximadamente 3B activos por token. Incorpora torre de vision en BF16, prediccion multi-token (MTP) y una tabla Engram en RAM del host, lo que permite mantener un KV cache amplio y capacidades multimodales en un presupuesto de memoria muy ajustado.

La relevancia actual es doble: por un lado, demuestra que la cuantizacion de 2,5 bits por peso en los expertos enrutados es practicamente lossless en tareas de tool calling y codigo (KL de 0,0158 y 0,0394 respectivamente frente a BF16 exacto); por otro, permite desplegar un modelo de clase 27B con vision y contexto largo en tarjetas consumer como la RTX 4080 o la RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear_attn + self_attn), QSA indexer, hyper-connections, torre de vision y MTP |
| Parametros totales | 27.630.700.051 (segun safetensors; el nombre comercial indica 35B) |
| Parametros activos | Aproximadamente 3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3: 2,50 bpw en expertos enrutados; 6 bpw en lineales densos, lm_head y shared_expert; 8 bpw en hyper-connections; BF16 byte-exact en torre de vision, routers, norms y conv1d |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, 128.641 tensores en 13 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas MoE principales y 30.720 proyecciones enrutadas. Combina atencion lineal (linear_attn) con atencion clasica (self_attn) e incorpora un indexador QSA, ademas de hyper-connections y una torre de vision que procesa imagenes en BF16. Tambien incluye un modulo MTP (multi-token prediction) que actua como cabezal de decodificacion especulativa, y una tabla Engram de n-gramas a nivel de capa 1 que se mantiene en RAM del host (40,96 GB en 128 shards) para enriquecer el contexto.

La cuantizacion de Mia-AiLab aplica EXL3 con codebook `mcg` y `out_scales=always`, guiada por sensibilidad: asigna 2, 2 y 3 bits por bloque en 30 grupos y 3, 3 y 3 bits en los 10 restantes, sin ningun fallback. Los pesos GPU-residentes ocupan 13,28 GB (12,37 GiB), y el checkpoint completo en disco son 55,26 GB. La verificacion reporta paridad empaquetada GPU de 0,000000e+00. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno (dominios chat, chat_short y chat_multi evaluados).
- Razonamiento matematico (dominio math con PPL BF16 de 1,68 y Top-1 del 94,73% tras cuantizar).
- Generacion de codigo (dominio code, Top-1 93,64%) y edicion de codigo (code_edit, Top-1 95,70%).
- Flujos agenticos de codigo (code_agentic, Top-1 94,71%).
- Tool calling y function calling en paralelo (tools_parallel, Top-1 98,17%; tools, Top-1 97,81%).
- Razonamiento multi-paso con herramientas (tools_multistep, Top-1 93,49%) y deteccion de no-llamada (tools_nocall, Top-1 91,64%).
- Vision image-text-to-text mediante torre visual en BF16 byte-exact.
- Decodificacion especulativa mediante el modulo MTP incluido en el checkpoint.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE con 16 GB de VRAM: el modelo cubre generacion, edicion y flujos agenticos de codigo con Top-1 superior al 93% frente a BF16, por lo que puede integrarse en un plugin local sin depender de la nube.
- Atencion al cliente automatizada: los dominios chat y chat_multi mantienen una PPL practicamente identica a BF16 (2,88 frente a 2,89), lo que permite conversaciones multi-turno con calidad casi intacta en hardware consumer.
- Agente con tool calling en produccion: la cuantizacion apenas degrada el dominio tools_parallel (KL 0,0158, Top-1 98,17%), asi que es adecuada para orquestar APIs y funciones en pipelines automatizados.
- Analisis de documentos con imagenes: la torre de vision se mantiene en BF16 byte-exact, de modo que tareas de image-text-to-text (facturas, capturas, diagramas) conservan la calidad del modelo original.
- Razonamiento matematico asistido: con Top-1 del 94,73% en math, sirve para tutoria o verificacion de calculos en entornos educativos o de analisis financiero.
- Despliegue en estaciones de trabajo con una sola RTX 4090: los 12,37 GiB de pesos dejan margen para KV cache y la tabla Engram en RAM del host, permitiendo servir el modelo con contexto amplio en una unica GPU.
- Prototipado de agentes multi-paso: el dominio tools_multistep mantiene Top-1 del 93,49%, util para investigacion en sistemas que encadenan varias llamadas a herramientas.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Δ PPL |
|---|---|---|---|---|
| tools_parallel | 0,01579 | 98,17% | 1,3341 → 1,3303 | -0,28% |
| tools | 0,01647 | 97,81% | 1,3926 → 1,3799 | -0,91% |
| math | 0,03116 | 94,73% | 1,6826 → 1,6962 | +0,81% |
| code | 0,03940 | 93,64% | 2,4327 → 2,4781 | +1,86% |
| chat | 0,04758 | 92,41% | 2,8810 → 2,8855 | +0,16% |
| tools_multistep | 0,04762 | 93,49% | 2,4300 → 2,4054 | -1,01% |
| code_edit | 0,05035 | 95,70% | 1,8587 → 1,8526 | -0,33% |
| chat_multi | 0,05639 | 91,90% | 2,7967 → 2,8100 | +0,47% |
| chat_short | 0,05962 | 91,40% | 2,9523 → 2,9768 | +0,83% |
| tools_nocall | 0,06148 | 91,64% | 2,7948 → 2,8216 | +0,96% |
| code_agentic | 0,07452 | 94,71% | 2,4278 → 2,3268 | -4,16% |
| Overall | 0,04569 | 93,66% | 2,2999 → 2,3044 | +0,20% |

Comparativa dentro de la serie EXL3 del mismo autor (mismos 128.266 tokens):

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| Qwen4-35B-A3B-EXL3-2.5bpw (este) | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| Qwen4-35B-A3B-EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| Qwen4-35B-A3B-EXL3-3.0bpw | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| Qwen4-35B-A3B-EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| Qwen4-35B-A3B-EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos GPU-residentes: 13,28 GB (12,37 GiB) en el checkpoint EXL3-2.5bpw.
- RAM del host adicional: aproximadamente 1,02 GB para embed_tokens mas 40,96 GB para la tabla Engram PLE de n-gramas (128 shards, memmap).
- Espacio en disco: 55,26 GB para el checkpoint completo.
- GPU recomendadas: RTX 4080/4090 (16 GB o mas) para el objetivo de diseno; A100, H100 o L40S para mayor throughput y KV cache.
- Cabe en GPU consumer de 16 GB (RTX 4080, RTX 4090, RTX 5070 Ti y equivalentes) siempre que se disponga de RAM del host suficiente para Engram.
- Opciones de despliegue: motor TensorFold (referenciado por el autor); exllamav3 como formato nativo. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.5bpw | 27,63B (≈3B activos) | no disponible | KL 0,04569 / Top-1 93,66% | Apache 2.0 | Hugging Face, 189 descargas |
| Qwen4-35B-A3B-EXL3-2.0bpw | 27,63B (≈3B activos) | no disponible | KL 0,07526 / Top-1 91,79% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-3.0bpw | 27,63B (≈3B activos) | no disponible | KL 0,02743 / Top-1 95,25% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 27,63B (≈3B activos) | no disponible | referencia | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros autores (por ejemplo, alternativas MoE de clase 30B con vision) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint real tiene 27,63B parametros, no 35B como sugiere el nombre comercial; conviene dimensionar el hardware con la cifra real.
- La cuantizacion a 2,5 bpw introduce degradacion medible: KL de 0,0745 en code_agentic y de 0,0615 en tools_nocall, los dominios mas afectados.
- El dominio code es el que mas empeora en perplejidad (+1,86%), por lo que en generacion de codigo de produccion conviene validar con tests automatizados.
- La tabla Engram requiere 40,96 GB de RAM del host; sin ella el modelo no funciona segun lo descrito, lo que descarta entornos con poca memoria del sistema.
- No se especifican los idiomas soportados ni la longitud de contexto; no se puede garantizar cobertura multilingue ni contextos largos sin verificacion empirica.
- Riesgo de alucinacion inherente al modelo base: no disponible en la informacion proporcionada, aunque es esperable en un modelo de esta clase.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El ecosistema de despliegue esta ligado a exllamav3 y TensorFold; la compatibilidad con otros motores no esta confirmada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante 16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante 3.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Variante 3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante 24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Convertidor exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de serving TensorFold: https://github.com/ashhart/TensorFold
- Perfil del autor: https://huggingface.co/Mia-AiLab
