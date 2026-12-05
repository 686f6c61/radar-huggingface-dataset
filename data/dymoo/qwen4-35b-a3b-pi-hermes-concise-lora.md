# dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA

## Resumen

Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA es un adaptador QLoRA publicado por el usuario dymoo sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. El adaptador no es un modelo completo: es un conjunto de pesos PEFT de rango 32 (alpha 64, dropout 0,05) que se aplica sobre el modelo base para especializarlo en dos tareas concretas: el uso disciplinado de herramientas en el harness de codigo Pi y en el agente Hermes, y la reduccion de la longitud de las cadenas de razonamiento (etiquetas think) manteniendo la precision.

El problema que aborda es el coste en tokens de los modelos con modo de razonamiento explicito: cadenas de pensamiento largas encarecen la inferencia y ralentizan a los agentes. El autor entrena sobre trayectorias verificadas de longitud minima para acortar esas cadenas sin degradar el Pass@1, y anade trazas de disciplina de parada, cumplimiento de esquema y recuperacion ante herramientas muertas. Es relevante ahora porque demuestra que un adaptador pequeno (146 MB en safetensors) puede mejorar metricas de agente y eficiencia de tokens sobre un modelo MoE grande sin reentrenar el modelo base.

El adaptador se distribuye tanto en formato PEFT para transformers y vLLM como en dos variantes GGUF LoRA para llama.cpp, lo que facilita su despliegue en distintos motores de inferencia. La licencia es Apache 2.0 y el repositorio ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador QLoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B con atencion hibrida (QSA full-attention + GatedDeltaNet linear-attention) |
| Parametros totales | 50.135.040 parametros en el adaptador (modelo base Qwen4-35B-A3B: no disponible el desglose exacto) |
| Parametros activos | no disponible (el modelo base es MoE con 35B totales y 3B activos segun su nombre, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se ofrece en safetensors (PEFT) y GGUF f16; el modelo base admite GGUF BF16 y FP8 derivados segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) y GGUF LoRA (f16, variantes fused y unmerged) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE con dos tipos de capas de atencion: 10 capas de atencion completa QSA y 30 capas de atencion lineal GatedDeltaNet, mas un MLP de experto compartido en las 40 capas. Los modulos objetivo del LoRA son `q_proj`, `k_proj`, `v_proj`, `o_proj` (atencion completa), `in_proj_qkv`, `in_proj_z`, `out_proj` (atencion lineal) y `shared_expert.gate_proj`, `shared_expert.up_proj`, `shared_expert.down_proj` (experto compartido). El rango es 32, alpha 64 y dropout 0,05.

El entrenamiento se realizo estrictamente sobre el protocolo de chat nativo de Qwen4 (Qwen4ChatEncoder: XML `<tool_call><function=...>`, turnos de herramienta sin etiquetas de respuesta, cadenas think compactas y los cuatro modos nativos de `reasoning_effort`: xhigh, high, low y off). El corpus combina trayectorias verificadas de longitud minima del harness Pi (SWE-rebench v2 y sesiones reales de agente de codigo), trayectorias multiherramienta de Hermes limpiadas, y trayectorias on-policy del propio modelo base reetiquetadas para reducir la longitud del razonamiento, con un ancla KL opcional sobre el modelo base (deshabilitando el adaptador) para preservar precision. Se normalizaron todas las trazas de edicion de un solo hunk al formato canonico `edits[]` multi-hunk.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (xhigh, high, low, off).
- Uso de herramientas en el harness de codigo Pi: lectura, bash, escritura y edicion multi-hunk con el esquema canonico `edit({path, edits: [{oldText, newText}]})`.
- Uso de herramientas en el agente Hermes: trayectorias multiherramienta, cumplimiento de esquema y disciplina de parada.
- Recuperacion ante herramientas muertas y restriccion de no invocar herramientas cuando no procede.
- Razonamiento reducido en tokens: cadenas think mas cortas con precision mantenida (hasta 97,1% de reduccion en HumanEval low).
- Soporte de function calling mediante el protocolo XML nativo de Qwen4.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el adaptador esta entrenado sobre trayectorias Pi verificadas y normaliza la edicion multi-hunk, por lo que encaja en pipelines que aplican parches a repositorios reales con el esquema `edits[]`.
- Reduccion de coste en produccion con modo thinking: al acortar las cadenas think (hasta 97% en HumanEval low), disminuye el gasto en tokens de salida en tareas de razonamiento sin perder Pass@1 en GSM8K y MATH-500.
- Orquestacion multiherramienta: las mejoras en disciplina de parada (100% frente a 88,2% del base) y en precision de nombre de herramienta (89,8% frente a 83,7%) lo hacen adecuado para agentes que encadenan varias llamadas.
- Integracion en vLLM con LoRA dinamico: se puede servir junto al modelo base con `--enable-lora` y `--max-lora-rank 32`, permitiendo alternar entre el modelo base y el especializado sin recargar pesos.
- Despliegue en llama.cpp para entornos con recursos limitados: las variantes GGUF LoRA (95,7 MB y 73,2 MB) permiten aplicar el adaptador sobre GGUFs BF16 o FP8 sin infraestructura GPU dedicada.
- Evaluacion de agentes en sandbox: util para reproducir el benchmark Pi Live Sandbox (100% de tasa de exito en 25 tareas) y comparar configuraciones de agente.

## Benchmarks y rendimiento

Resultados publicados por el autor (base frente a adaptador):

| Suite | Metrica | Base | QLoRA | Delta |
|---|---|---:|---:|---:|
| Pi Live Sandbox (25 tareas) | Pass Rate | 92,0% | 100,0% | +8,0 pp |
| Pi Live Sandbox (25 tareas) | Canonical edits[] Rate | 100,0% | 100,0% | +0,0 pp |
| Pi Held-Out (eval_pi) | Tool-Name Acc | 92,1% | 92,1% | +0,0 pp |
| Pi Held-Out (eval_pi) | Schema Valid | 100,0% | 100,0% | +0,0 pp |
| Hermes Held-Out (eval_hermes) | Tool-Name Acc | 83,7% | 89,8% | +6,1 pp |
| Hermes Held-Out (eval_hermes) | Schema Valid | 98,0% | 95,9% | -2,0 pp |
| Hermes Held-Out (eval_hermes) | Stop Discipline | 88,2% | 100,0% | +11,8 pp |
| Hermes Held-Out (eval_hermes) | Zero-Loop Rate | 100,0% | 100,0% | +0,0 pp |

| Benchmark | Effort | Base Pass@1 | LoRA Pass@1 | Delta Pass@1 | Base think (tok) | LoRA think (tok) | Reduccion |
|---|---|---:|---:|---:|---:|---:|---:|
| gsm8k | low | 99,0% | 98,0% | -1,0 pp | 32 | 24 | +25,1% |
| math500 | low | 75,0% | 75,0% | +0,0 pp | 136 | 191 | -40,5% |
| humaneval | low | 91,7% | 90,0% | -1,7 pp | 91 | 3 | +97,1% |
| gsm8k | high | 98,0% | 98,0% | +0,0 pp | 49 | 30 | +39,5% |
| math500 | high | 78,3% | 78,3% | +0,0 pp | 161 | 178 | -11,2% |
| humaneval | high | 95,0% | 90,0% | -5,0 pp | 236 | 43 | +81,6% |

## Requisitos de hardware

- VRAM para inferencia: depende del modelo base Qwen4-35B-A3B (no disponible el desglose exacto); el adaptador en si ocupa 146,3 MB en safetensors y 95,7 MB o 73,2 MB en GGUF f16.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base MoE de 35B totales requiere probablemente GPUs de datacenter (A100, H100) o multiples consumer GPU.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora`), vLLM (`--enable-lora --max-lora-rank 32`), HuggingFace transformers + peft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de agente y razonamiento reducido sobre Qwen4).

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el modelo base Qwen/Qwen4-35B-A3B para funcionar.
- No hay datos publicados sobre sesgos, idiomas soportados ni rendimiento fuera de los benchmarks reportados por el autor.
- El benchmark Pi Live Sandbox solo cubre 25 tareas, muestra pequena que limita la significancia estadistica de las mejoras.
- Se observan degradaciones en algunas metricas: -5,0 pp en HumanEval high, -2,0 pp en Schema Valid de Hermes y un aumento del 40,5% en tokens think en MATH-500 low.
- El formato GGUF LoRA tiene dos variantes (fused y unmerged) que deben coincidir con el tipo de GGUF del modelo base; una eleccion incorrecta puede impedir la carga.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base por separado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dymoo/Qwen4-35B-A3B-Pi-Hermes-Concise-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base mencionado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset de trayectorias Pi: https://huggingface.co/datasets/whitecircle/swe-rebench-v2-glm-5.1-pi-agent-successful-traces
- Dataset de sesiones Pi: https://huggingface.co/datasets/MaxDevv/real-pi-coding-agent-traces-sessions
