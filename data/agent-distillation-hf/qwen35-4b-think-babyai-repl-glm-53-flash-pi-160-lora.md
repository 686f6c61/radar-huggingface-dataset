# agent-distillation-hf/qwen35-4b-think-babyai-repl-glm-53-flash-pi-160-lora

## Resumen

El modelo `qwen35-4b-think-babyai-repl-glm-53-flash-pi-160-lora` es un adaptador LoRA (r16, alpha 32) desarrollado por el colectivo agent-distillation-hf sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo fundacional, sino de un ajuste fino orientado a una tarea muy concreta: resolver niveles del entorno BabyAI (gridworld de instrucciones en lenguaje natural) escribiendo código Python en una sesión persistente tipo REPL. El adaptador se ha destilado a partir de trazas generadas por el modelo profesor GLM-5.3-Flash dentro del harness `pi@1.6.0`.

La relevancia de esta ficha es metodológica más que de producto: documenta una receta de destilación de agentes (agent-distill) con solo las llamadas a herramientas como objetivo supervisado, bloque de razonamiento vacío y regularización KL contra el modelo base sobre generaciones fuera de dominio. El resultado es una mejora medible y estadísticamente significativa en la tasa de resolución de niveles, tanto en los niveles vistos durante el entrenamiento como en los reservados para evaluación.

El adaptador ocupa 0,1 GB, se distribuye en formato safetensors compatible con PEFT y está pensado para servirse con vLLM 0.34.0 usando el perfil de estudiante `qwen3.5-4b-think` con el modo thinking activado. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre transformer decoder-only Qwen3.5-4B |
| Parametros totales | no disponible (adaptador de 0,1 GB; el modelo base Qwen3.5-4B no detalla su conteo exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Dataset de entrenamiento | agent-distillation-hf/babyai-repl-glm-53-flash-traces |
| Profesor | GLM-5.3-Flash (zai-org/GLM-5.3-Flash) |
| Harness | pi@1.6.0 |
| Servido recomendado | vLLM 0.34.0, perfil `qwen3.5-4b-think` (thinking on) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder-only del que la información disponible no detalla la arquitectura interna (número de capas, atención, etc.). El ajuste es un LoRA de rango 16 y alpha 32 entrenado con la herramienta agent-distill sobre el ejemplo `babyai-repl`, en el que el agente debe resolver niveles de BabyAI escribiendo Python en una sesión REPL persistente. El profesor es GLM-5.3-Flash y el corpus de destilación son 674 trazas aceptadas sobre siete niveles completos de BabyAI con vista completa.

La receta concreta es la variante (a) "actions only": solo las llamadas a herramientas son objetivos supervisados, con el bloque de razonamiento (etiquetas think) vacío y la prosa visible eliminada. Se añade una regularización KL de replay contra el modelo base sobre sus propias generaciones fuera de dominio (dataset `agent-distillation-hf/qwen35-4b-think-replay-openr1-oasst`). El entrenamiento consistió en 8 pasadas, learning rate 3e-5, 318 actualizaciones y 1.131.606 tokens supervisados, con una deriva de replay en held-out de 0,0019 nats/token. El log completo está en `kl_replay_report.json`.

## Capacidades

- Generación de texto y razonamiento en modo thinking (perfil `qwen3.5-4b-think` con thinking activado).
- Generación de código Python dentro de una sesión REPL persistente, con estado entre llamadas.
- Uso de herramientas (tool calling / function calling) como única salida supervisada durante el entrenamiento.
- Razonamiento agéntico multi-paso: planificación, ejecución de comandos y corrección a partir de la observación del entorno.
- Resolución de tareas de gridworld con instrucciones en lenguaje natural (BabyAI).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en destilación de agentes: usar el adaptador como referencia reproducible para estudiar cómo la supervisión exclusiva de llamadas a herramientas afecta al comportamiento agéntico, comparando con el modelo base y con el profesor.
- Evaluación de entornos gridworld: servir el modelo con vLLM y el perfil `qwen3.5-4b-think` para medir tasas de resolución en niveles BabyAI vistos y reservados, con el protocolo de 40 llamadas y 1200 s por episodio.
- Generación de código en sesión persistente: el adaptador está entrenado para mantener estado entre llamadas REPL, lo que lo hace útil como banco de pruebas para pipelines que ejecutan código generado de forma iterativa.
- Estudio de regularización KL en ajuste fino: el log `kl_replay_report.json` y la receta de replay contra el modelo base permiten analizar la deriva de distribución y el olvido catastrófico en adaptadores pequeños.
- Prototipado de agentes con tool calling en local: al ser un adaptador de 0,1 GB sobre un modelo de 4B, puede desplegarse en entornos de investigación con recursos limitados para experimentar con bucles de acción-observación.
- Comparación profesor-estudiante: útil para analizar la brecha de rendimiento entre un profesor grande (GLM-5.3-Flash) y un estudiante de 4B destilado, con métricas pareadas McNemar ya publicadas.
- Docencia y reproducción de experimentos: los comandos de reproducción de trazas, entrenamiento y evaluación están documentados en `examples/babyai-repl`, lo que facilita replicar el pipeline en cursos o talleres.

## Benchmarks y rendimiento

Resultados publicados en la model card: partidas resueltas sobre 100 semillas de test por nivel, con 40 llamadas a herramientas y 1200 s por episodio.

| Niveles | Qwen3.5-4B (base) | Este adaptador | GLM-5.3-Flash |
|---|---:|---:|---:|
| Entrenados: GoToLocal, PickupLoc, PutNextLocal, BossLevel (400) | 107 | 176 | 363 |
| Reservados: ActionObjDoor, OpenDoorsOrderN4, PutNextS6N3, BlockedUnlockPickup (400) | 80 | 134 | 399 |

Prueba exacta de McNemar emparejada contra el modelo base: p = 2,9e-10 en niveles entrenados y p = 1,6e-6 en niveles reservados. Los resultados provienen de una única semilla de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 4B, los requisitos son los del modelo base más el adaptador (0,1 GB). En fp16 el modelo base de 4B requiere del orden de 8-9 GB, aunque esta cifra no está confirmada en la información disponible.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 4B puede servirse en GPUs de consumo con suficiente VRAM, pero la model card no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente sí con cuantización, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: vLLM 0.34.0 con el perfil `qwen3.5-4b-think` (thinking on), tal como indica el autor. Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento BabyAI (entrenados / reservados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-4B) | Adaptador LoRA | 4B (base) | no disponible | 176 / 400 y 134 / 400 | no disponible | Hugging Face |
| Qwen3.5-4B (base) | Modelo fundacional | 4B | no disponible | 107 / 400 y 80 / 400 | no disponible | Hugging Face |
| GLM-5.3-Flash (profesor) | Modelo fundacional | no disponible | no disponible | 363 / 400 y 399 / 400 | no disponible | Hugging Face |

No se dispone de información sobre otros adaptadores o modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para el entorno BabyAI con REPL Python; su rendimiento fuera de esa tarea no está evaluado y probablemente sea limitado.
- El bloque de razonamiento (etiquetas think) se deja vacío durante el entrenamiento, por lo que el modo thinking no aporta contenido supervisado en esta receta.
- Resultados obtenidos con una única semilla de entrenamiento, lo que limita la generalización estadística de las conclusiones.
- Brecha considerable frente al profesor GLM-5.3-Flash: 176 frente a 363 en niveles entrenados y 134 frente a 399 en reservados.
- Licencia no declarada: no se puede confirmar el uso comercial del adaptador ni del modelo base.
- Idiomas soportados no declarados; el entrenamiento se centra en instrucciones del entorno BabyAI, presumiblemente en inglés.
- Riesgo de alucinación en la generación de código fuera de la distribución de entrenamiento; la regularización KL mitiga la deriva pero no la elimina (0,0019 nats/token en held-out).
- No hay datos publicados sobre sesgos, cuantización o latencia en producción.
- El adaptador depende del harness `pi@1.6.0` y del perfil de servido `qwen3.5-4b-think`; usarlo con otras configuraciones puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-think-babyai-repl-glm-53-flash-pi-160-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de trazas: https://huggingface.co/datasets/agent-distillation-hf/babyai-repl-glm-53-flash-traces
- Dataset de evaluaciones: https://huggingface.co/datasets/agent-distillation-hf/babyai-repl-evals
- Dataset de replay: https://huggingface.co/datasets/agent-distillation-hf/qwen35-4b-think-replay-openr1-oasst
- Repositorio agent-distill: https://github.com/NielsRogge/agent-distill
- Profesor GLM-5.3-Flash: referencia `zai-org/GLM-5.3-Flash` (sin URL directa en la información disponible)
