# georgesung/Muse-Glimmer-30B-Habitat-PARTNR-Lora

## Resumen

Muse Glimmer 30B + Habitat PARTNR es un adaptador LoRA sobre el modelo base Muse Glimmer 30B de Meta, entrenado mediante aprendizaje por refuerzo (GRPO en linea) para la planificación de tareas colaborativas entre humano y robot en el entorno embodied Habitat 3.0. Lo desarrolla el autor independiente georgesung en el marco del Meta Global AI Developer Hackathon (octubre-noviembre de 2026). El adaptador resuelve el problema de planificación de alto nivel en el benchmark PARTNR: dado un objetivo doméstico en lenguaje natural, el modelo decide la secuencia de habilidades (Navigate, Pick, Place, Open, etc.) que ejecutan un robot Spot y un humano simulado.

La relevancia de esta ficha es doble: por un lado, demuestra una receta completa de RL con recompensa de éxito de tarea (sin demostraciones humanas) aplicada a un LLM de 30B en un entorno embodied; por otro, documenta de forma transparente los resultados y las salvedades estadísticas de la mejora. El adaptador tiene rango LoRA 32 sobre las proyecciones de atención y MLP del modelo base, ocupa 0,8 GB en safetensors y se sirve en vLLM con carga en caliente sobre Muse Glimmer 30B.

No se dispone de información sobre la arquitectura interna del modelo base (Muse Glimmer 30B) más allá de lo citado en la model card del adaptador; los datos de esta ficha se refieren al adaptador y a su uso con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Muse Glimmer 30B; atención y MLP con rango 32 |
| Parametros totales | Adaptador LoRA: no disponible (repo de 0,8 GB); modelo base: 30B (según nombre) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configuración de servicio `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en fp32; base servido en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); base en formato nativo de Hugging Face |

## Arquitectura y entrenamiento

El adaptador se entrena con GRPO en linea (200 actualizaciones) sobre el modelo base Muse Glimmer 30B. Cada tarea genera 8 rollouts a temperatura 1; la recompensa es el éxito de la tarea compartido por ambos agentes, y la ventaja se normaliza dentro del grupo. Se usa pérdida de gradiente de política con recorte (eps 0,2 / 0,28, "clip-higher" de DAPO) contra los log-probabilidades muestreados por el servidor, sin término KL ni modelo de referencia. Los rollouts corren de forma continua en Habitat mientras vLLM sirve el adaptador actual, que se recarga en vivo en cada actualización.

Detalles técnicos destacables: LoRA de rango 32, alpha 64, sin dropout, aplicado a las proyecciones q, k, v, o y gate, up, down; tasa de aprendizaje 1e-5; pesos del adaptador en fp32; revisión base `cec94fcfd6512f2cfe708138c32533b346ea4f69` y PEFT 0.21.2. Todos los turnos de un episodio se empaquetan en una sola secuencia que comparte el historial (12,7 veces más rápido que una secuencia por turno). El entrenador es propio (PyTorch, PEFT, Triton). El modelo juega ambos agentes en self-play, cada uno en su propia conversación, y en cada turno lee la descripción de la tarea, la casa y los objetos, razona y llama a una habilidad.

## Capacidades

- Planificación de alto nivel en tareas domésticas colaborativas humano-robot dentro de PARTNR y Habitat 3.0.
- Uso nativo de tool calling: invoca habilidades (Navigate, Explore, Pick, Place, Rearrange, Open, Close, Wait, Done; el humano además PowerOn, PowerOff, Clean, Fill, Pour).
- Self-play: interpreta simultáneamente el rol del robot Spot y del humano simulado, cada uno en su conversación.
- Razonamiento de múltiples pasos con historial de observaciones y resultados de habilidades.
- Modo de razonamiento con "etiquetas think" (fuerza de razonamiento baja en la configuración de evaluación).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Planificación de tareas domésticas en simulación: dado un objetivo en lenguaje natural ("recoge la taza y llévala a la cocina"), el modelo genera la secuencia de habilidades que ejecutan robot y humano en Habitat 3.0, aprovechando el contexto de 32.768 tokens para mantener el historial del episodio.
- Investigación en aprendizaje por refuerzo embodied: sirve como referencia reproducible de GRPO en linea con recompensa de éxito de tarea y sin demostraciones, útil para comparar recetas de RL en entornos simulados.
- Evaluación de benchmarks de colaboración humano-robot: se integra en el planificador nativo de PARTNR (`NativeToolsPlanner`) para reproducir las métricas publicadas sobre el split de validación.
- Desarrollo de agentes con tool calling restringido: el adaptador demuestra cómo un LLM puede emitir llamadas a un conjunto cerrado de habilidades con esquemas documentados, patrón reutilizable en otros dominios con API de acciones acotada.
- Self-play para generación de datos: el modelo puede generar trayectorias de ambos agentes en simulación, útiles para análisis de políticas o como datos sintéticos de planificación.
- Prototipado de asistentes robóticos de alto nivel: aunque no controla motores, el adaptador ejemplifica la capa de decisión que se conectaría a un stack de movimiento real, útil para validar arquitecturas antes de desplegar hardware.

## Benchmarks y rendimiento

PARTNR val: 1000 tareas en 12 casas no vistas en entrenamiento; decodificación greedy, una ejecución por tarea.

| Planificador | Éxito (de 1000) | Proporción de condiciones de tarea completadas | Episodios en el límite de 20.000 pasos |
|---|---|---|---|
| Muse Glimmer 30B | 782 | 0,871 | 193 |
| + este adaptador | 810 | 0,893 | 109 |

- Emparejado en las mismas 1000 tareas: +2,8 puntos (EE 1,1), mejor en 76 tareas y peor en 48; test de signos p = 0,015.
- Las ejecuciones greedy no son exactamente reproducibles; al repetir las tareas con discrepancia, el adaptador gana en 25 y pierde en 9 (p = 0,009).
- El checkpoint se eligió sobre un split de desarrollo de PARTNR train y se evaluó una vez en val. Un checkpoint posterior (300 actualizaciones) obtuvo 793 en val; se publica el de 200 actualizaciones. Esa última elección usó val, por lo que 810 no es una cifra de test completamente virgen; de haber publicado el de 300 actualizaciones, la ganancia sería de 11 tareas (p = 0,41).
- Curvas de entrenamiento: el éxito en rollouts de entrenamiento subió de ~0,80 a ~0,88 entre las actualizaciones 150 y 199, con ruido posterior; la entropía de política aumentó a lo largo del entrenamiento.

## Requisitos de hardware

- VRAM estimada: el adaptador añade 0,8 GB en fp32; el modelo base de 30B en bfloat16 requiere aproximadamente 60 GB de VRAM para pesos, más caché KV para 32.768 tokens de contexto.
- GPU recomendadas: A100 80 GB o H100 para servicio en bfloat16 con contexto completo; configuraciones multi-GPU o cuantización para GPUs de menor memoria.
- GPU de consumo: el modelo base de 30B no cabe en GPUs de consumo de 24 GB en bfloat16; requeriría cuantización (no documentada en la información disponible).
- Despliegue: vLLM con `--enable-lora --max-lora-rank 64` y carga en caliente vía `VLLM_ALLOW_RUNTIME_LORA_UPDATING=1`; también funciona con decodificación especulativa DFlash usando `meta-models/Muse-Glimmer-30B-assistant`. Scripts de referencia: `scripts/glimmer_serve_lora.sh` y `scripts/dev_eval.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 30B + este adaptador | 30B + LoRA r32 | 32.768 | Planificación embodied con RL (GRPO) | Apache 2.0 | Hugging Face (adaptador) |
| Muse Glimmer 30B (base) | 30B | 32.768 | LLM general con tool calling | No disponible | Hugging Face |
| Alternativas de planificación embodied comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos de planificación embodied comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en PARTNR; no hay mediciones de capacidad general ni de otras tareas.
- Solo socio simulado: el modelo juega ambos agentes y todos los resultados son del equipo; no se ha medido el rendimiento del robot por separado ni con personas reales.
- Solo simulación con las habilidades de movimiento idealizadas de PARTNR: el modelo hace el plan de alto nivel y no controla motores; nada se ha probado en un robot real.
- La ganancia es modesta y las ejecuciones tienen ruido: hay tareas en las que el modelo base rinde mejor.
- La cifra de 810 en val no es un test completamente intacto, ya que la selección final de checkpoint usó val.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no documentado; en un entorno de habilidades cerradas el riesgo se manifiesta como llamadas a habilidades inválidas o planes incoherentes, no medido en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Muse Glimmer 30B, no indicada en la información proporcionada.
- Para reproducir las métricas hay que usar el planificador `NativeToolsPlanner` con fuerza de razonamiento baja y el formato de prompt documentado.

## Enlaces

- Hugging Face: https://huggingface.co/georgesung/Muse-Glimmer-30B-Habitat-PARTNR-Lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Modelo asistente para decodificación especulativa: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- Página del proyecto: https://muse-habitat.georgesung.com/
- Vídeo de demostración: https://youtu.be/yy8IwvziNfA
- GitHub (código, método y evaluación): https://github.com/georgesung/muse-habitat
- Acciones y observaciones: https://muse-habitat.georgesung.com/environment.html
- Detalles de ingeniería: https://muse-habitat.georgesung.com/engineering.html
- Repositorio PARTNR: https://github.com/facebookresearch/partnr-planner
- Hackathon Meta Global AI Developer: https://dev.meta.ai/events/global-hackathon
- Papers citados: arXiv:2411.00081, arXiv:2310.13724, arXiv:2402.03300, arXiv:2503.14476, arXiv:1707.06347
