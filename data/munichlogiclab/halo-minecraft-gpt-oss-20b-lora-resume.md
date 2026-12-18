# munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume

## Resumen

`munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume` es un paquete de reanudacion (resume bundle) para un entrenamiento de refuerzo con GRPO sobre el modelo base `unsloth/gpt-oss-20b-BF16`. No es un modelo de chat ni un modelo listo para inferencia: contiene el adaptador LoRA sin fusionar del paso 15, el estado del optimizador, el estado del scheduler, el estado del generador aleatorio y los rollouts pendientes de entrenar, todo extraido del checkpoint `checkpoint-15` de la campana `minecraft-train-run-002426`.

El objetivo del proyecto es entrenar al modelo de 20.000 millones de parametros (arquitectura MoE de la familia gpt-oss) en tareas de Minecraft dentro de un entorno con recompensa, usando 64 entornos en paralelo y 24 episodios por paso. El adaptador combina LoRA de atencion (r=64, alpha=128) con LoRA de expertos sobre las proyecciones MoE, ademas de `embed_tokens` y `lm_head`. El tipo de adaptador es `LORA_WITH_EP_EXPERT_LORA`, que PEFT estandar no puede reconstruir por si solo, lo que obliga a usar el trainer de Halo para restaurarlo.

Su relevancia es practica para quien reproduzca o continue entrenamientos RL de gran escala: documenta el estado exacto de una campana interrumpida por limite de tiempo (el primer intento se corto a los 30 pasos en una ventana de 9 horas) y permite reanudar sin perder progreso. El repositorio ocupa 12,2 GB, esta bajo licencia Apache 2.0 y se publico el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base gpt-oss-20b (transformer MoE); este repo es un adaptador LoRA PEFT sobre el |
| Parametros totales | No disponible (el modelo base gpt-oss-20b tiene ~20.000 millones; el adaptador no declara su recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base referenciado es BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) mas `optimizer.pt`, `scheduler.pt`, `rng_state.pth` y `prefetch_pending-00000-of-00001.pt` |

## Arquitectura y entrenamiento

El paquete no contiene pesos completos, sino el estado de entrenamiento de un adaptador LoRA sobre `unsloth/gpt-oss-20b-BF16`. El adaptador es de tipo `LORA_WITH_EP_EXPERT_LORA`: aplica LoRA de atencion con rango 64 y alpha 128 sobre las proyecciones q, k, v, o, gate_up y down, y ademas LoRA sobre las proyecciones de expertos del bloque MoE, junto con `embed_tokens` y `lm_head`. Esta combinacion no se puede reensamblar con PEFT estandar: `PeftModel.from_pretrained` carga la atencion y los modulos guardados, pero no los deltas de expertos, por lo que es necesario el trainer de Halo.

El entrenamiento usa GRPO (Group Relative Policy Optimization) con un optimizador de learning rate coseno de 3e-6, 10 pasos de warmup y 300 pasos planificados. La campana `minecraft-train-run-002426` ejecuto 64 entornos con 24 episodios por paso, acumulando 696 episodios en 29 pasos. El hardware fue Modal con 2 GPU H200, un rango de entrenador y un servidor vLLM. El guardado del paso 15 tardo 787 segundos y la ventana de 9 horas termino la primera ejecucion en el paso 30. El repositorio incluye `trainer_state.json` con el contador de pasos y el historial de perdida, `resume_adapter.json` como marcador de que los pesos de este paso ya estan fusionados y el adaptador debe restaurarse, y los rollouts enviados pero aun no entrenados con sus contadores de halting.

## Capacidades

- No es un modelo de inferencia ni de chat: es un paquete de reanudacion de entrenamiento.
- Restauracion de estado completo de optimizador, scheduler coseno, RNG y rollouts pendientes para continuar una campana GRPO.
- Carga de adaptador LoRA con delta de expertos MoE, algo que PEFT estandar no soporta.
- Integracion con el trainer de Halo y con el flujo de Modal (`modal volume put`, `modal run`).
- El modelo base subyacente (gpt-oss-20b) es un modelo de lenguaje de la familia gpt-oss; sus capacidades concretas no se detallan en la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion proporcionada.

## Casos de uso

- Reanudar una campana GRPO interrumpida: copiar `optimizer.pt`, `scheduler.pt`, `rng_state.pth` y `prefetch_pending-00000-of-00001.pt` al directorio `checkpoint-15` del volumen `halo-mc-campaign-scratch` y relanzar con `RESUME_FROM=002426`, recuperando el paso 15 sin repetir los 29 pasos ya ejecutados.
- Reproducir experimentos de RL sobre Minecraft: el bundle fija el estado exacto de una ejecucion con 64 entornos y 24 episodios por paso, lo que permite auditar o replicar la campana.
- Continuar el entrenamiento de un adaptador LoRA con delta de expertos MoE: al ser `LORA_WITH_EP_EXPERT_LORA`, solo el trainer de Halo puede restaurar los deltas de expertos, por lo que el bundle sirve como referencia de formato para integraciones propias.
- Ajustar la planificacion de recursos en Modal: el historial de perdida y el tiempo de guardado (787 s en el paso 15) permiten dimensionar ventanas de tiempo y timeouts antes de relanzar.
- Depurar el pipeline de rollouts: los rollouts pendientes con contadores de halting permiten inspeccionar que episodios quedaron sin entrenar y por que.
- Base para experimentos de RL con recompensa en entornos de juego: el adaptador y su configuracion sirven de punto de partida para nuevas campanas sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no ejecuta inferencia por si mismo; requiere cargar el adaptador sobre `unsloth/gpt-oss-20b-BF16` y usar el trainer de Halo.
- Hardware documentado para el entrenamiento: Modal con 2 GPU H200, un rango de entrenador y un servidor vLLM.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles; el unico dato es el uso de H200 para entrenamiento.
- No se documenta si cabe en GPU de consumo.
- Opciones de despliegue: trainer de Halo sobre Modal; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; el unico dato temporal es que el guardado del paso 15 tardo 787 segundos y la ventana de 9 horas cubrio 30 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume` | Paquete de reanudacion LoRA (paso 15) | No disponible (base ~20.000 M) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| `munichlogiclab/halo-minecraft-gpt-oss-20b-lora` | Pesos fusionados del mismo paso 15 | No disponible (base ~20.000 M) | No disponible | No disponible en la informacion | Hugging Face |
| `unsloth/gpt-oss-20b-BF16` | Modelo base en BF16 | ~20.000 M | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de chat: cargarlo con `PeftModel.from_pretrained` no restaura los deltas de expertos MoE, por lo que la inferencia resultante seria incompleta.
- Requiere el trainer de Halo y el marcador `resume_adapter.json`; Halo rechaza un checkpoint marcado que no incluya adaptador.
- El estado del optimizador ocupa 8,2 GB y el repositorio completo 12,2 GB, lo que exige espacio y ancho de banda considerables para reanudar.
- El primer intento se corto a los 30 pasos en una ventana de 9 horas; es necesario ampliar el timeout del runner antes de relanzar.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia Apache 2.0 cubre el repositorio, pero no se detallan restricciones adicionales del modelo base ni de los datos de entrenamiento.
- Los idiomas soportados no estan disponibles, por lo que no se puede garantizar cobertura multilingue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora-resume
- Pesos fusionados del mismo paso: https://huggingface.co/munichlogiclab/halo-minecraft-gpt-oss-20b-lora
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
