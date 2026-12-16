# Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA

## Resumen

Qwen4-35B-A3B-Blender-MCP-LoRA es un adaptador PEFT (LoRA) experimental publicado por el usuario Asilarkness sobre el modelo base Qwen/Qwen4-35B-A3B. Su proposito es especializar al modelo en la generacion de una unica llamada a la herramienta `execute_blender_code` del servidor MCP de Blender, a partir de una instruccion en ingles o ruso. No incluye pesos del modelo base ni el servidor MCP: solo contiene los pesos del adaptador (1,2 GB en el repositorio).

El adaptador se entrena con datos SFT propios (dataset `Asilarkness/blender-agent-sft`) y se distribuye en varias rondas: la ronda 01 (checkpoint step-046) con 368 soluciones de referencia verificadas en Blender, la ronda 02 (step-024, pesos por defecto en la raiz) centrada en movimiento y rigging, y la ronda 03 experimental con 33,42M de parametros entrenables orientada a funciones auxiliares. Es relevante como ejemplo de especializacion muy acotada de un modelo MoE de 35B parametros totales y 3B activos mediante LoRA, con evaluacion de ejecucion real en bpy 5.3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen4-35B-A3B (transformer MoE, pesos solo en capas de atencion del modelo de lenguaje) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 35B (A3B indica 3B activos) |
| Parametros activos | 3B en el modelo base (MoE); adaptador ronda 03: 33,42M entrenables |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base INT8/BF16 usada en la ronda 03; no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT aplicado sobre las capas de atencion del modelo de lenguaje del base Qwen4-35B-A3B. La ronda 01 se entreno con 368 soluciones de referencia verificadas en Blender procedentes de 46 familias de tareas, generadas con el harness `blender-agent-sft`. La ronda 02 parte del checkpoint step-046 de la ronda 01 con un optimizador AdamW nuevo y 100 referencias nuevas de Blender (rodadura de ruedas, animacion de luces, pendulos, trayectorias de rebote y skinning de tubos), mas 20 referencias de validacion y 92 ejemplos de replay (dos por familia original). El conjunto de entrenamiento de la ronda 02 tiene 192 ejemplos: 90 en ruso y 102 en ingles, con 130.541 tokens totales y 68.172 tokens supervisados. Se uso batch size 8, 24 pasos, cuatro pasos de warmup, learning rate coseno de 2,5e-5 a 3,75e-6, semilla 286 y un pico de memoria GPU asignada de 75,35 GiB.

La ronda 03 amplia el adaptador a 33,42M de parametros entrenables y usa una base INT8/BF16 con 128 ejemplos de 3DCodeFactory; la perdida de validacion bajo de 0,578 a 0,556 en 24 funciones auxiliares. Las metricas de seleccion son negative log likelihood teacher-forced en nats por token objetivo. No se menciona RLHF ni DPO; el entrenamiento es SFT supervisado. Una salvedad importante del autor: los ejemplos sinteticos comparten plantillas entre entrenamiento y validacion, por lo que las mejoras en esas referencias deben interpretarse con cautela.

## Capacidades

- Generacion de una llamada a la herramienta `execute_blender_code` del servidor MCP de Blender a partir de un prompt en ingles o ruso.
- Generacion de scripts Python para la API `bpy` de Blender (escena asumida vacia).
- Tareas cubiertas por los datos de entrenamiento: rodadura de ruedas, animacion de luces, pendulos, trayectorias de rebote, skinning de tubos, bevel y funciones auxiliares (ronda 03).
- Soporte de tool calling acotado a una unica herramienta MCP.
- Capacidades multilingues limitadas a ingles y ruso.
- No se documentan capacidades de vision, audio, razonamiento multi-paso general ni agentes autonomos mas alla de la llamada unica.

## Casos de uso

- Automatizacion de modelado en Blender: el adaptador genera el script `bpy` para crear geometria, aplicar bevels o ajustar materiales a partir de una instruccion en lenguaje natural, eliminando la necesidad de escribir codigo de la API manualmente.
- Animacion de objetos y luces: la ronda 02 esta entrenada especificamente en animacion de luces, pendulos y trayectorias de rebote, por lo que puede producir scripts de keyframes para escenas simples.
- Rigging y skinning basico: los ejemplos de skinning de tubos permiten generar codigo de armaduras y grupos de vertices para objetos tubulares, aunque con fiabilidad limitada (ver limitaciones).
- Pipelines de agentes MCP: al emitir exactamente una llamada `execute_blender_code`, el adaptador encaja en un orquestador que recibe la accion del modelo y la ejecuta en un servidor MCP de Blender sin postprocesado.
- Evaluacion de tecnicas de especializacion LoRA: sirve como caso de estudio reproducible de SFT sobre un MoE de 35B con evaluacion de ejecucion real en bpy 5.3.1.
- Prototipado en entornos de habla rusa: al incluir 90 ejemplos en ruso, permite instrucciones en ruso para tareas de modelado, un nicho poco cubierto por adaptadores similares.
- Generacion de funciones auxiliares de Blender (ronda 03): util para producir helpers reutilizables en scripts de escena, con una tasa de exito del 4/7 en las comprobaciones de seguimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica evaluaciones de ejecucion propias en bpy 5.3.1 con decodificacion greedy, un intento y 1.024 tokens nuevos por prompt:

| Suite | Adaptador | Parseados y compilados | Ejecutados | Pasados completos |
|---|---|---:|---:|---:|
| 12 repetidos | Ronda 01 | 12 | 9 | 7 |
| 12 repetidos | Ronda 02 | 12 | 11 | 7 |
| 5 adicionales | Ronda 01 | 5 | 1 | 0 |
| 5 adicionales | Ronda 02 | 5 | 2 | 0 |

Con guia adicional de la API de Blender (experimento post-hoc, no aislado del entrenamiento): ronda 01 ejecuto 17/17 scripts y paso 9/17; ronda 02 ejecuto 17/17 y paso 10/17. En la ronda 03, las pruebas de humo originales se mantuvieron en 5/7 y las comprobaciones de seguimiento mejoraron de 1/7 a 4/7. El autor advierte que ninguna de estas suites constituye un benchmark independiente amplio de Blender.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El adaptador pesa 1,2 GB, pero requiere cargar el modelo base Qwen4-35B-A3B (35B parametros totales, 3B activos). Con cuantizacion INT8/BF16 el entrenamiento de la ronda 03 alcanzo 75,35 GiB de pico de memoria GPU asignada.
- GPU recomendadas: para entrenamiento, GPUs de 80 GB (A100/H100) segun el pico de 75,35 GiB. Para inferencia con el base en cuantizacion reducida, se necesitan GPUs de gama alta; no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; con 35B parametros totales no es esperable que quepa en GPUs consumer de 24 GB sin cuantizacion agresiva y offloading, dato no confirmado.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor menciona un servidor MCP de Blender externo no incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado adaptadores LoRA comparables de Blender MCP en la informacion proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Blender-MCP-LoRA (este) | Base 35B (3B activos) + LoRA | No disponible | Apache-2.0 | Hugging Face, 145 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores Blender MCP | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo emite una llamada a `execute_blender_code`; no gestiona conversaciones multi-turno ni otras herramientas MCP.
- Fiabilidad baja: en las pruebas del autor solo 7 de 12 scripts repetidos pasaron completos con la ronda 02, y 0 de 5 en el conjunto adicional.
- Fallos recurrentes documentados: uso de la propiedad no disponible `Action.fcurves`, acceso a grupos de vertices antes de crearlos, signo incorrecto en el giro de ruedas, rango de frames y frame rate erroneos en pendulos y altura incorrecta del rig de tubo.
- El prompt guiado con la API de Blender puede causar regresiones (el orbit de camara paso con el prompt original pero no con el guiado).
- Los ejemplos sinteticos comparten plantillas entre entrenamiento y validacion, por lo que las metricas de perdida sobreestiman la generalizacion.
- El codigo Python generado debe tratarse como no confiable: revisarlo y ejecutarlo en un entorno Blender aislado y desechable, sin secretos ni acceso a red.
- La escena asumida es vacia; no se ha entrenado para escenas con contenido previo.
- Idiomas limitados a ingles y ruso; no hay datos de rendimiento en castellano.
- Licencia Apache-2.0 en el adaptador; la licencia del modelo base debe verificarse por separado.
- Solo se publican pesos del adaptador; es obligatorio descargar el base Qwen4-35B-A3B en la revision indicada.

## Enlaces

- Hugging Face: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Dataset de entrenamiento: https://huggingface.co/datasets/Asilarkness/blender-agent-sft/tree/92c65c644d2b7d2bcb69e8428dbbc3dc9a94dabe/harness_v2
- Dataset 3DCodeFactory: https://huggingface.co/datasets/3DCodeFactory/3DCodeFactory
- README ronda 03: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/blob/main/round03/README.md
- Checkpoint ronda 01: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/tree/main/checkpoints/step-046
- Checkpoints ronda 02: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/tree/main/round02/step-024
- Checkpoints ronda 03: https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/tree/main/round03/trained/step-008 y https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/tree/main/round03/trained/step-016
- Receta guiada (system prompt y schema): https://huggingface.co/Asilarkness/Qwen4-35B-A3B-Blender-MCP-LoRA/blob/main/round02/guided/recipe.json
