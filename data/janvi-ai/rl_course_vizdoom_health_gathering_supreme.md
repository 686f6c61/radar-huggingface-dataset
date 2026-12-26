# janvi-ai/rl_course_vizdoom_health_gathering_supreme

## Resumen
El modelo `rl_course_vizdoom_health_gathering_supreme` es una política de aprendizaje por refuerzo profundo entrenada mediante el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme`, una tarea basada en la areana VizDoom en la que el agente debe recoger paquetes de salud mientras sobrevive. Lo publica el usuario `janvi-ai` en Hugging Face como experimento formativo de reinforcement learning, empaquetado con la librería Sample-Factory 2.0. No se trata de un modelo de lenguaje: no procesa texto, no tiene parámetros de tipo transformer ni ventana de contexto.

Su relevancia es exclusivamente educativa y de investigación en RL: sirve como checkpoint reproducible para estudiar el entrenamiento de agentes en entornos 3D parcialmente observables y para reanudar entrenamientos con Sample-Factory. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta. Al no publicarse métricas ni ficha técnica detallada, la mayor parte de las especificaciones cuantitativas figuran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de RL profunda con algoritmo APPO (Sample-Factory), red neuronal convolutiva/recurente no especificada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible |
| Formato de pesos | Pesos de Sample-Factory (checkpoint); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento
El modelo es una política entrenada con **APPO**, la variante de PPO asíncrona implementada en Sample-Factory 2.0 (https://github.com/alex-petrenko/sample-factory). La arquitectura concreta de la red (número de capas convolucionales, tamaño de la capa recurrente, dimensiones ocultas) no está documentada en la model card ni en los metadatos del repositorio, por lo que no puede detallarse.

El entorno de entrenamiento es `doom_health_gathering_supreme`, incluido en la suite de VizDoom integrada en Sample-Factory. La model card indica que se puede continuar el entrenamiento con el script `train` y el flag `--restart_behavior=resume`, así como ajustar `--train_for_env_steps` a un número elevado. No se informa del número de pasos de entorno consumidos, de la composición del dataset (en RL no aplica) ni de fases de RLHF/DPO. Tampoco se mencionan innovaciones técnicas adicionales más allá del propio algoritmo APPO.

## Capacidades
- Control de agente en el entorno `doom_health_gathering_supreme` de VizDoom mediante política entrenada con APPO.
- Toma de decisiones paso a paso a partir de observaciones del entorno (sin procesamiento de lenguaje natural).
- Reanudación de entrenamiento con Sample-Factory (`--restart_behavior=resume`).
- Carga y subida al Hub mediante `sample_factory.huggingface.load_from_hub` y el flag `--push_to_hub`.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes multi-paso basados en LLM, capacidades multilingües ni modo de pensamiento.
- No se documentan capacidades de visión más allá de la observación del propio entorno de juego.

## Casos de uso
- Docencia en cursos de reinforcement learning: usar el checkpoint como punto de partida para que el alumnado ejecute el script `enjoy` y observe el comportamiento aprendido en VizDoom sin entrenar desde cero.
- Reproducción de experimentos APPO: cargar el modelo con `load_from_hub` y comparar curvas de recompensa frente a entrenamientos propios en `doom_health_gathering_supreme`.
- Aprendizaje por imitación o fine-tuning: emplear la política como inicialización y reanudar con `--restart_behavior=resume` para explorar variantes del entorno o hiperparámetros.
- Integración en pipelines de investigación de RL: servir el checkpoint dentro de un bucle de evaluación automatizado con TensorBoard para registrar métricas de episodio.
- Estudio de robustez y generalización: evaluar el agente en configuraciones modificadas de VizDoom para analizar su transferencia entre escenarios.
- Base para proyectos de agentes en entornos 3D: utilizar la política como referencia para comparar algoritmos alternativos (PPO, IMPALA) en la misma tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un checkpoint ligero, pero no se especifica la arquitectura ni el consumo real.
- GPU recomendadas: no disponibles. Al tratarse de una política de RL para VizDoom, es plausible que funcione en GPU de gama media o incluso en CPU, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: exclusivamente Sample-Factory 2.0 (`enjoy` y `train`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables publicados por el mismo autor ni sobre checkpoints alternativos para `doom_health_gathering_supreme` en la información proporcionada. La comparativa con otros modelos APPO de Sample-Factory (por ejemplo, políticas para entornos Atari o Mujoco) requeriría datos que no constan en la ficha.

## Limitaciones y advertencias
- El modelo está especializado exclusivamente en el entorno `doom_health_gathering_supreme`; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts, instrucciones en lenguaje natural ni generación de texto.
- La licencia no está declarada, por lo que no puede asumirse su uso comercial sin consultar al autor.
- No se documentan métricas de rendimiento (recompensa media, tasa de éxito), por lo que no es posible validar su calidad sin ejecutarlo.
- La arquitectura de la red es desconocida, lo que dificulta estimar requisitos de hardware o realizar ajustes finos.
- El repositorio no registra descargas ni likes y fue creado recientemente, lo que reduce las garantías de mantenimiento.
- La documentación de uso remite a rutas genéricas (`<path.to.enjoy.module>`), lo que puede requerir ajustes manuales en la ejecución.

## Enlaces
- Hugging Face: https://huggingface.co/janvi-ai/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
