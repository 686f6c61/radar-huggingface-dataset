# marcozzxx810/halo-gemma4-e4b-planner-lora

## Resumen

Halo-gemma4-e4b-planner-lora es un adaptador LoRA de tipo language-only construido sobre el modelo base google/gemma-4-E4B-it, desarrollado por el usuario marcozzxx810 como envio oficial a la competicion White Circle Halo (pista ft-gemma y pista asociada modal). El adaptador transforma un modelo de lenguaje multimodal general en un planificador de instrucciones para manipulacion bimanual (dos brazos roboticos), resolviendo el problema de traducir ordenes en lenguaje natural a secuencias de acciones ejecutables por un robot dual-arm en el benchmark TOWER.

El entrenamiento se realizo sobre el contenedor publico White Circle Halo hopper-1.3.0 sin modificar sus ficheros core, durante 210 pasos, sobre 138 episodios simulados de la tarea TOWER 2-2, en 8 GPU NVIDIA H200 en Modal con un tiempo total de 14,3 minutos. No se emplearon demostraciones de robot real. El adaptador tiene rango r=128 y alpha=256, y afecta unicamente a 516 tensores del LLM, sin tocar ningun tensor de vision, proyector ni audio.

La relevancia del modelo es doble: por un lado demuestra que un ajuste LoRA pequeno y barato sobre un LLM multimodal puede convertir un modelo generalista en un planificador robotico competitivo; por otro, sus resultados verificados muestran una mejora drastica frente al modelo base en tareas de planificacion bimanual (de 0/36 a 36/36 en replay de herramientas y de 11,1% a 77,8% en holdouts ciegos), lo que lo convierte en una referencia practica para investigacion en robotica con LLMs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Gemma 4 E4B; adaptador language-only |
| Parametros totales | No disponible (adaptador LoRA: 516 tensores LLM, r=128, alpha=256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it, un transformer multimodal (texto, vision y audio) del que no se detallan en la informacion disponible ni el numero de parametros totales ni la longitud de contexto. El LoRA se configura con r=128 y alpha=256 y afecta exclusivamente a 516 tensores del LLM, dejando intactos los tensores de vision, proyector y audio (0 tensores modificados en esos modulos). Esto implica que el modelo conserva la percepcion visual del base y solo se reentrena la parte de planificacion en lenguaje.

El entrenamiento se ejecuto durante 210 pasos dentro del contenedor publico White Circle Halo hopper-1.3.0 sin editar ficheros core, sobre 8 GPU NVIDIA H200 en Modal, con un coste de 14,3 minutos. El dataset de entrenamiento son 138 episodios simulados de la tarea TOWER 2-2 de manipulacion bimanual, sin ninguna demostracion de robot real. No se especifica en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del dataset mas alla de los episodios simulados. El checkpoint publicado corresponde al paso 210 (checkpoint-210).

## Capacidades

- Planificacion de acciones para manipulacion bimanual: genera secuencias de coordenadas y comandos para dos brazos roboticos a partir de instrucciones en lenguaje natural.
- Integracion con el framework Halo hopper-1.3.0 como planificador de alto nivel.
- Replay de herramientas (tool replay) con precision de coordenadas: 0,000 m de MAE en coordenadas en la evaluacion OFFLINE-8turn-v1.2.
- Razonamiento multi-paso en entornos simulados de 8 turnos.
- Conservacion de las capacidades generales del modelo base: 68/80 (85,0%) en retencion General80, identico al base sin adaptador.
- Capacidades multimodales heredadas del base (vision y audio) aunque el adaptador no las modifica ni las reentrena.
- Soporte de tool calling y function calling heredado de la arquitectura Gemma 4 (no verificado de forma independiente en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Planificacion de tareas bimanuales en simulacion: el adaptador traduce una orden como "apila el bloque sobre la bandeja" en una secuencia de comandos para dos brazos, adecuado porque fue entrenado sobre 138 episodios de la tarea TOWER 2-2 y alcanza 77,8% de validacion en holdouts ciegos.
- Replay y depuracion de politicas roboticas: con 36/36 episodios y 288/288 turnos correctos en OFFLINE-8turn-v1.2, sirve para validar pipelines de planificacion antes de desplegar en hardware.
- Investigacion en robotica con LLMs: permite estudiar como un LoRA language-only sobre un modelo multimodal generalista mejora la planificacion sin reentrenar vision, reduciendo coste computacional (14,3 minutos en 8 H200).
- Benchmarking reproducible: el adaptador y sus datasets de entrenamiento y evaluacion estan publicados, lo que permite reproducir los resultados y comparar recetas de ajuste.
- Prototipado rapido de tareas dual-arm: al no requerir demostraciones reales, se puede iterar sobre nuevas tareas TOWER en simulacion antes de transferir a hardware.
- Transferencia sim-a-real: en 10 layouts fisicos dual-arm emparejados, la misma receta de 210 pasos alcanzo 8/10 (80%) frente a 1/10 del base, lo que lo hace util para validar transferencia antes de un despliegue real.
- Evaluacion de retencion de capacidades: el checkpoint mantiene el 85,0% en General80, por lo que puede usarse como planificador sin degradar el razonamiento general del modelo base en el mismo pipeline.

## Benchmarks y rendimiento

| Prueba | Este adaptador | Gemma 4 E4B base | Diferencia |
|---|---|---|---|
| General80 Local Retention (80 preguntas) | 68/80 (85,0%) | 68/80 (85,0%) | 0/80 discordantes (p = 1,0) |
| 3-Seed Tool Replay (OFFLINE-8turn-v1.2, 36 eps) | 36/36 (100,0%) | 0/36 (0,0%) | +100,0 pp (288/288 turnos, MAE 0,000 m) |
| Sealed Blind Sim Holdouts (Scenes 06-15, 10 escenas) valido | 7/9 (77,8%) | 1/9 (11,1%) | +66,7 pp (6:0, p = 0,03125) |
| Sealed Blind Sim Holdouts asignacion | 8/10 (80,0%) | 1/10 (10,0%) | +70,0 pp (7:0, p = 0,0156) |

En 10 layouts fisicos dual-arm emparejados, la receta identica de 210 pasos (checkpoint de desarrollo a357ccf4) obtuvo 8/10 (80%) frente a 1/10 (10%) del base, 2/10 (20%) del modelo con prompting, 5/10 (50%) de pi0.5 reparado y 6/10 (60%) de OpenWAM. La escena 12 del base agoto el tiempo de simulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Gemma 4 E4B y de la cuantizacion elegida, no del adaptador (0,6 GB de repo).
- GPU recomendadas: el entrenamiento se realizo en 8× NVIDIA H200; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no disponible; el adaptador LoRA en si ocupa muy poco, pero el modelo base condiciona el requisito.
- Opciones de despliegue: PEFT (libreria declarada), integracion con el contenedor White Circle Halo hopper-1.3.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce el tiempo de entrenamiento (14,3 minutos en 8× H200 para 210 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en layouts fisicos dual-arm | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-gemma4-e4b-planner-lora | No disponible (base Gemma 4 E4B) | No disponible | 8/10 (80%) | Apache 2.0 | Hugging Face |
| Gemma 4 E4B base | No disponible | No disponible | 1/10 (10%) | No disponible | Hugging Face |
| pi0.5 reparado | No disponible | No disponible | 5/10 (50%) | No disponible | No disponible |
| OpenWAM | No disponible | No disponible | 6/10 (60%) | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado unicamente sobre la tarea TOWER 2-2 con 138 episodios simulados; la generalizacion a otras tareas bimanuales no esta verificada.
- Sin demostraciones de robot real en el entrenamiento; la transferencia sim-a-real se valido en 10 layouts, un conjunto pequeno.
- El adaptador no modifica vision, proyector ni audio, por lo que la calidad de percepcion depende enteramente del modelo base.
- Los holdouts ciegos muestran 77,8% de validez y 80,0% de asignacion, es decir, entre un 20% y un 22% de fallos en escenarios no vistos.
- Riesgo de alucinacion de coordenadas o secuencias no ejecutables fuera de la distribucion de entrenamiento; el MAE de 0,000 m se midio solo en replay offline.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Gemma 4 E4B puede tener sus propios terminos que deben verificarse por separado.
- El checkpoint corresponde a 210 pasos; no se documenta el comportamiento con otros checkpoints salvo el de desarrollo a357ccf4.
- Resultados con 0 descargas y 0 likes en Hugging Face: no hay validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/marcozzxx810/halo-gemma4-e4b-planner-lora
- Writeup interactivo y rollouts: https://huggingface.co/spaces/marcozzxx810/halo-gemma4-planner-lora-writeup
- Fork publico de Halo (rama work): https://github.com/marcozzxx810/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/marcozzxx810/halo-gemma4-planner-lora-train-data
- Dataset de evaluacion offline: https://huggingface.co/datasets/marcozzxx810/halo-gemma4-planner-lora-eval-data
- Benchmark TOWER: https://tower-benchmark.com/
- Repositorio TOWER: https://github.com/tower-benchmark/TOWER
- Dataset TOWER-SimData: https://huggingface.co/datasets/tower-benchmark/TOWER-SimData
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Contenedor Halo: public.ecr.aws/whitecircle/halo@sha256:aaeab65bf047504335f83964f88e41575e0d7d4b7e3562392b68f297701425c5
