# hkeshhk/continuous-line-rl-qwen3-vl-2b

## Resumen

`hkeshhk/continuous-line-rl-qwen3-vl-2b` es un adaptador LoRA (formato PEFT) entrenado sobre el modelo base `Qwen/Qwen3-VL-2B-Instruct` para especializarlo en la generacion de arte de linea continua de un solo trazo y "haiku charms" con acuarela. El autor lo entrena integramente de forma local en una NVIDIA RTX 5060 Ti de 8 GB de VRAM y 32 GB de RAM del sistema, mediante un pipeline de RL con GRPO (Group Relative Policy Optimization) y QLoRA en dos turnos.

El modelo resuelve un problema muy concreto: producir dibujos vectoriales de linea continua (DSL de pluma y acuarela) de forma verificable, con auto-reparacion visual en dos turnos y puntuacion mediante un juez visual SigLIP2. Es relevante porque demuestra que es posible aplicar RL con verificacion visual y regularizacion KL exacta en hardware de consumo, sin GPU de datacenter, combinando paginacion del optimizador en RAM y un juez congelado sin VRAM adicional.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador; el modelo base Qwen3-VL-2B-Instruct (2B parametros, arquitectura vision-language) debe descargarse por separado. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-2B-Instruct (transformer vision-language) |
| Parametros totales | No disponible para el adaptador; modelo base de 2B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 (QLoRA); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen3-VL-2B-Instruct`, un modelo vision-language de 2B parametros. El entrenamiento utiliza LoRA con rango `r=16` y `alpha=32`, con gradient checkpointing, alcanzando un pico de VRAM de aproximadamente 4,7 a 6,1 GB. El pipeline es un GRPO hibrido de dos turnos ejecutado en GPU + RAM: el renderizado paralelo de la DSL de pluma/acuarela con seguridad AST se hace en CPU (12 hilos), el optimizador `PagedAdamW8bit` pagina en RAM, y el juez visual `google/siglip2-so400m-patch14-384` permanece fijado en RAM y se intercambia a GPU solo durante la puntuacion por lotes.

La innovacion tecnica principal es el juez y la referencia KL sin VRAM extra: se usa el modelo base congelado con `disable_adapter()` para un juicio visual de log-probabilidad de token unico con orden intercambiado, y un adaptador SFT congelado (`ref_sft`) para la regularizacion KL exacta de GRPO. Existen checkpoints versionados mediante etiquetas Git: `v0.1-coldstart-sft` (warm-up SFT con 96 ejemplos de auto-reparacion visual en dos turnos), `v0.2-penguin-grpo-260tok` (24 pasos de GRPO, 6/6 victorias H2H frente al base, eval T2 de 0,018 a 0,425), `v0.3-penguin-grpo-1024tok` (presupuesto de 1024 tokens y cadena de parada `</draw>`, SigLIP de 0,449 a 0,645), `v0.4-general-and-trace-rl` (generalizacion a 8 sujetos no vistos y trazado de contorno desde foto de referencia) y `v0.5-watercolor-haiku-charms-rl` (acuarela procedural, cera y haikus verificables 5-7-5).

## Capacidades

- Generacion de arte de linea continua de un solo trazo mediante una DSL de pluma y acuarela con seguridad AST.
- Auto-reparacion visual en dos turnos: el modelo genera, observa el resultado y corrige.
- Trazado de contorno de linea unica a partir de una foto de referencia (checkpoint `v0.4`).
- Generacion de "haiku charms" con acuarela procedural, cera y haikus verificables con metrica 5-7-5 (checkpoint `v0.5`).
- Capacidad vision-language heredada del modelo base Qwen3-VL-2B-Instruct.
- Generalizacion a sujetos no vistos durante el entrenamiento (8 sujetos en `v0.4`).
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion automatizada de ilustraciones de linea continua: el modelo produce trazos vectoriales verificables mediante su DSL, adecuado para pipelines de diseno grafico donde se requiere un unico trazo limpio sin levantamiento de pluma.
- Trazado de contorno desde fotografia: con el checkpoint `v0.4`, se puede convertir una foto de referencia en un contorno de linea unica, util para vectorizacion artistica y merchandising.
- Creacion de tarjetas o "charms" con haiku: el checkpoint `v0.5` genera composiciones con acuarela y haikus 5-7-5 verificables, aplicable a productos personalizados o editoriales.
- Prototipado artistico con auto-reparacion: el bucle de dos turnos permite que el modelo detecte y corrija errores visuales sin intervencion humana, reduciendo el numero de iteraciones manuales.
- Investigacion en RL con verificacion visual en hardware de consumo: sirve como referencia reproducible para entrenar adaptadores con GRPO y juez SigLIP2 en una GPU de 8 GB.
- Generacion de datos sinteticos de arte de linea: el modelo puede producir pares de instruccion y trazo para entrenar otros modelos de dibujo o para aumentar datasets de vision.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA sobre un modelo de 2B, puede ejecutarse en GPUs consumer tras fusionar o cargar el adaptador con PEFT.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la model card son metricas internas del entrenamiento:

| Metrica | Valor |
|---|---|
| Eval T2 (v0.2, 24 pasos GRPO) | 0,018 -> 0,425 (pico 0,497) |
| H2H vs Base (v0.2) | 6/6 victorias |
| SigLIP (v0.3, 1024 tokens) | 0,449 -> 0,645 |
| H2H (v0.3) | 0,030 -> 0,167 (salto de 5,5x) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: pico de 4,7 a 6,1 GB con QLoRA 4-bit NF4, LoRA r=16/alpha=32 y gradient checkpointing.
- Hardware de entrenamiento de referencia: NVIDIA RTX 5060 Ti (8 GB VRAM) + 32 GB de RAM del sistema, con 12 hilos de CPU para renderizado y paginacion del optimizador.
- Inferencia: al ser un adaptador sobre un modelo de 2B, cabe en GPUs consumer de 8 GB o menos segun cuantizacion; no se proporcionan cifras exactas de VRAM de inferencia.
- Opciones de despliegue: PEFT (carga del adaptador), con posible fusion en el modelo base; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. El modelo es un adaptador especializado de nicho (arte de linea continua y haiku con acuarela) sobre Qwen3-VL-2B-Instruct, por lo que la comparativa natural seria frente al propio modelo base sin adaptador, para el cual la model card reporta 6/6 victorias H2H en `v0.2`.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `Qwen/Qwen3-VL-2B-Instruct` como base.
- El entrenamiento se ha realizado con un conjunto muy pequeno (96 ejemplos de cold-start SFT y 24 pasos de GRPO en `v0.2`), lo que limita la generalizacion fuera de los dominios entrenados.
- La evaluacion se basa en metricas internas (SigLIP y H2H) sin benchmarks estandar publicados, por lo que el rendimiento fuera de la tarea de arte de linea es incierto.
- Riesgo de alucinacion visual y de trazos mal formados fuera de los sujetos y estilos entrenados; la verificacion AST de la DSL mitiga errores de sintaxis pero no de calidad artistica.
- No se documentan sesgos, idiomas soportados ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No se documenta soporte de tool calling, agentes ni contexto largo; no debe asumirse para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hkeshhk/continuous-line-rl-qwen3-vl-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Juez visual SigLIP2: https://huggingface.co/google/siglip2-so400m-patch14-384
