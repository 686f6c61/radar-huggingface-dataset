# Janechen525/dualsys-vla-qwen35-4b-robocasa-grpo30

## Resumen

DualSys-VLA Qwen3.5-4B es un checkpoint de un modelo vision-lenguaje de 4.539 millones de parametros (4B) afinado por el usuario Janechen525 sobre la base Qwen/Qwen3.5-4B. Su funcion concreta es actuar como planificador de alto nivel ("planner") para el agente robotico H1 dentro del entorno de simulacion RoboCasa365, recibiendo observaciones y retroalimentacion de herramientas para elegir entre las acciones `sam`, `move_to`, `vla` y `stop`.

El modelo se ha entrenado en dos fases: un ajuste supervisado sobre 179 trayectorias de RoboCasa durante 12 epocas y, posteriormente, una ronda de aprendizaje por refuerzo con GRPO sobre 446 pares tarea-estado inicial filtrados por pass@4. El checkpoint publicado corresponde al paso 30 de la primera ronda de GRPO (338 actualizaciones del optimizador) y se distribuye en formato safetensors con el procesador, tokenizador y plantilla de chat completos.

Su relevancia es acotada pero tecnica: es un ejemplo de aplicacion de un LLM multimodal de 4B como capa de decision en un pipeline de robotica (VLA, vision-language-action) combinado con politicas externas (SAM y RLDX-1-FT-RC365), y no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5), pipeline image-text-to-text |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 9.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con capacidad de procesar imagen y texto (pipeline `image-text-to-text`). Sobre esa base se realizo un ajuste supervisado con 179 trayectorias de RoboCasa durante 12 epocas, seguido de una primera ronda de GRPO (Group Relative Policy Optimization) con 446 pares de tarea y estado inicial seleccionados mediante filtrado pass@4.

La fase de GRPO consto de 30 pasos externos, cada uno con 32 grupos y 8 rollouts por grupo, con un micro-batch por GPU de 4. El checkpoint publicado corresponde a 338 actualizaciones del optimizador. El autor indica que la reanudacion exacta del entrenamiento requiere los estados del optimizador distribuido, el scheduler, el RNG y el sampler, que no se incluyen en la exportacion.

La innovacion destacable no esta en la arquitectura del modelo base sino en su uso: el LLM actua como planificador que selecciona entre cuatro acciones (`sam`, `move_to`, `vla`, `stop`) a partir de observaciones y feedback de herramientas, delegando la ejecucion motora en politicas externas (SAM y RLDX-1-FT-RC365).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada imagen-texto, salida texto).
- Seleccion de acciones discretas para control de agente robotico: `sam`, `move_to`, `vla` y `stop`.
- Interpretacion de retroalimentacion de herramientas (tool feedback) dentro del bucle del agente H1.
- Capacidad conversacional segun los tags del repositorio.
- Soporte de plantilla de chat incluida en la exportacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling generico, modo thinking ni audio.

## Casos de uso

- Planificacion de tareas roboticas en simulacion RoboCasa365: el modelo recibe observaciones del entorno y feedback de herramientas y decide la siguiente accion entre `sam`, `move_to`, `vla` y `stop`, integrado en el agente H1.
- Investigacion en aprendizaje por refuerzo para robotica: sirve como pesos de partida para nuevas rondas de GRPO o para reproducir el pipeline de entrenamiento descrito.
- Evaluacion de planificadores LLM en entornos simulados: permite comparar tasas de exito por tipo de tarea (atomicas frente a compuestas) bajo condiciones controladas de semilla.
- Desarrollo de arquitecturas DualSys (planner LLM + politicas de bajo nivel): el checkpoint ejemplifica la separacion entre decision simbolica de alto nivel y ejecucion motora mediante SAM y RLDX-1-FT-RC365.
- Experimentos de generalizacion a tareas no vistas: el modelo incluye evaluacion en Composite-Unseen, util para estudiar transferencia en planificacion robotica.
- Base para ajuste fino en dominios roboticos similares: al exportarse con procesador, tokenizador y plantilla de chat, puede reentrenarse sobre nuevas trayectorias.

## Benchmarks y rendimiento

Evaluacion RoboCasa365 Target50 (episodio exitoso requiere estado correcto del entorno en el `stop` explicito del planificador; tareas atomicas con semillas 1-10 y compuestas con semillas 1-5):

| Split | Tareas | Exitos | Tasa de exito |
|---|---:|---:|---:|
| Atomic-Seen | 18 | 80 / 180 | 44,44% |
| Composite-Seen | 16 | 9 / 80 | 11,25% |
| Composite-Unseen | 16 | 2 / 80 | 2,50% |
| Total | 50 | 91 / 340 | 26,76% |

El autor advierte que estos resultados requieren el entorno H1, politicas separadas SAM y RLDX-1-FT-RC365, y los mismos estados iniciales. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4.539 millones de parametros), mas memoria para el procesador multimodal y el contexto; el repo ocupa 9.1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090) en BF16, y en GPUs de 8-12 GB con cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 o superiores en BF16; en GPUs menores requeriria cuantizacion, no documentada.
- Opciones de despliegue: transformers (libreria indicada en el repo); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: la evaluacion completa requiere ademas el entorno H1 y las politicas SAM y RLDX-1-FT-RC365, cuyo coste de hardware no se detalla.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo base es Qwen/Qwen3.5-4B (4B, multimodal, licencia no disponible en esta ficha), y este checkpoint anade el ajuste especifico para RoboCasa365 con GRPO. No se han encontrado modelos comparables con metricas equivalentes en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualSys-VLA Qwen3.5-4B (este) | 4.539 M | no disponible | 26,76% en RoboCasa365 Target50 | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de robotica VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en el entorno RoboCasa365 y el agente H1; fuera de ese contexto su utilidad no esta documentada.
- Los resultados de evaluacion dependen de politicas externas (SAM y RLDX-1-FT-RC365) y de los mismos estados iniciales, por lo que no son directamente reproducibles de forma aislada.
- La tasa de exito en tareas compuestas no vistas es muy baja (2,50%), lo que indica poca generalizacion.
- Licencia no disponible: no puede asumirse uso comercial sin verificarla.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada, pero aplicables al tratarse de un LLM multimodal de proposito general ajustado.
- La exportacion no incluye estados de optimizador, scheduler, RNG ni sampler, por lo que la reanudacion exacta del entrenamiento no es posible.
- El checkpoint corresponde al paso 30 de la primera ronda de GRPO; no se indica si es el mejor checkpoint ni hay comparativa con otros pasos.

## Enlaces

- Hugging Face: https://huggingface.co/Janechen525/dualsys-vla-qwen35-4b-robocasa-grpo30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
