# KS325/smolvla-skill-set-r6_expt2

## Resumen

SmolVLA es un modelo vision-language-action (VLA) compacto disenado para control robotic, desarrollado en el ecosistema LeRobot de Hugging Face. La ficha corresponde a un fine-tuning concreto del checkpoint base `lerobot/smolvla_base`, entrenado por el usuario KS325 sobre el dataset `KS325/skill-set-r6-train` para una tarea especifica de manipulacion robotica ("skill set r6"). El modelo combina un backbone de lenguaje y vision con una cabeza de accion que produce comandos motores continuos a partir de observaciones visuales e instrucciones en lenguaje natural.

Con aproximadamente 450 millones de parametros totales, SmolVLA apunta a despliegue en hardware de consumo en lugar de clusters de GPU, lo que lo hace relevante para laboratorios con presupuestos limitados y para prototipado rapido de politicas de robot. El paper asociado (arXiv:2506.01844) presenta la arquitectura y los resultados del modelo base; esta ficha documenta una instancia derivada, por lo que las capacidades descritas corresponden a la familia SmolVLA y las especificaciones concretas de este checkpoint a los metadatos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre backbone de lenguaje multimodal con cabeza de accion; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 (aproximadamente 450 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |
| Modelo base | `lerobot/smolvla_base` (fine-tuning) |
| Dataset de entrenamiento | `KS325/skill-set-r6-train` |
| Tamano del repositorio | 0,9 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action: toma observaciones visuales (imagenes de camaras del robot) junto con una instruccion en lenguaje natural y emite una secuencia de acciones motoras. El checkpoint documentado es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `KS325/skill-set-r6-train`, realizado con la libreria LeRobot. No se dispone en la informacion proporcionada del numero de tokens o episodios de entrenamiento, de la composicion del dataset ni de si se aplicaron tecnicas de RLHF o DPO.

El paper de referencia (arXiv:2506.01844) describe SmolVLA como un modelo VLA compacto y eficiente que logra rendimiento competitivo con coste computacional reducido y puede desplegarse en hardware de consumo. No se detallan en la informacion disponible innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal para este checkpoint.

## Capacidades

- Generacion de acciones motoras para robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural.
- Condicionamiento por lenguaje: la politica acepta una instruccion textual que describe la tarea a ejecutar.
- Percepcion visual: procesa imagenes de camaras como entrada para guiar la accion.
- Integracion con LeRobot: entrenamiento e inferencia mediante `lerobot-train` y `lerobot-record`.
- Ejecucion de politicas de imitacion entrenadas sobre datasets de demostraciones.
- Despliegue en hardware de consumo segun la documentacion del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision general, audio: no disponible (la vision se usa como entrada de la politica, no como capacidad de descripcion de imagenes).

## Casos de uso

- Manipulacion robotica en laboratorio: el modelo se carga con `lerobot-record --policy.path=KS325/smolvla-skill-set-r6_expt2` sobre un robot tipo `so100_follower` para ejecutar la politica entrenada en el skill set r6 y registrar episodios de evaluacion.
- Prototipado rapido de politicas de imitacion: al ser un fine-tuning de 450 M de parametros con licencia Apache 2.0, un equipo puede reentrenarlo sobre sus propias demostraciones con `lerobot-train` en una GPU de consumo y validar la tarea en horas en lugar de dias.
- Evaluacion comparativa de checkpoints: el checkpoint puede servir como punto de partida para comparar tecnicas de fine-tuning (por ejemplo, variantes expt1/expt2) sobre el mismo dataset y medir el exito de la tarea con `lerobot-record --episodes=10`.
- Automatizacion de tareas repetitivas de pick-and-place: la politica condicionada por lenguaje permite asignar instrucciones distintas a un mismo brazo robotico sin reentrenar desde cero, siempre que las habilidades esten cubiertas por el dataset de entrenamiento.
- Investigacion en aprendizaje por imitacion: el modelo es adecuado como baseline reproducible en experimentos academicos sobre VLA compactos, dado que el codigo de LeRobot y el paper estan publicados.
- Docencia y formacion en robotica: el bajo requisito de hardware y la integracion con LeRobot permiten montar practicas de entrenamiento e inferencia de politicas VLA en aulas con equipos modestos.
- Despliegue en robots de bajo coste: la combinacion de 450 M de parametros y licencia permisiva facilita integrar la politica en plataformas tipo SO-100/SO-101 sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito de tarea, tasas de acierto ni comparaciones numericas para este checkpoint concreto. El paper asociado (arXiv:2506.01844) contiene resultados del modelo base SmolVLA, pero no se han proporcionado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en safetensors (repo de 0,9 GB), la inferencia en precision completa requiere del orden de 2 GB de VRAM, y en cuantizacion de 8 o 4 bits seria inferior, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible. La documentacion del modelo base indica despliegue en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base ("can be deployed on consumer-grade hardware"); no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA via `--policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KS325/smolvla-skill-set-r6_expt2 | 450 M | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | resultados en arXiv:2506.01844 | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint es un fine-tuning sobre un dataset concreto (`KS325/skill-set-r6-train`); su politica esta especializada en las habilidades de ese dataset y no se garantiza generalizacion a otras tareas o entornos.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre demostraciones de un unico autor, hereda los sesgos de esas trayectorias y condiciones de captura.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre; el riesgo relevante es que la politica ejecute acciones incorrectas o inseguras fuera de la distribucion de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; conviene revisar las obligaciones de la licencia antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia publica de validacion por terceros.
- Para uso en robots reales se recomienda evaluar en entorno simulado o con limites de seguridad antes de exponer el actuador a la politica.
- La model card incluye instrucciones de entrenamiento con `--policy.type=act`, que no corresponde a SmolVLA; conviene verificar la configuracion de politica antes de reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KS325/smolvla-skill-set-r6_expt2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/KS325/skill-set-r6-train
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
