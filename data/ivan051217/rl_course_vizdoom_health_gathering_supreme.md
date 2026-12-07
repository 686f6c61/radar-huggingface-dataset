# Ivan051217/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Ivan051217 en Hugging Face como artefacto de un curso de RL, y está pensado para cargarse con la librería Sample-Factory 2.0, el framework de entrenamiento distribuido desarrollado por Alex Petrenko.

El problema que resuelve es el de un agente que debe navegar un escenario 3D de Doom en primera persona, recoger frascos de salud para mantenerse con vida y sobrevivir el máximo tiempo posible. La recompensa media declarada por el autor es de 11,79 ± 4,57, un resultado modesto que sugiere una política funcional pero no convergida al máximo del entorno.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluación, publicación en el Hub y reanudación del entrenamiento) más que como componente listo para producción. No es un modelo de lenguaje ni procesa texto: consume observaciones visuales del juego y emite acciones discretas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para RL (detalles no disponibles); algoritmo APPO sobre Sample-Factory 2.0 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint del framework); no se especifica safetensors ni GGUF |
| Tamaño del repositorio | 0,2 GB |
| Entorno de entrenamiento | doom_health_gathering_supreme (ViZDoom) |
| Algoritmo | APPO |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que combina workers de entorno en paralelo con un learner central y aplica truncated importance sampling para corregir el desfase entre políticas. La política consume observaciones del entorno ViZDoom (típicamente imágenes en primera persona) y produce acciones discretas de movimiento y disparo.

No se dispone de información sobre el número de pasos de entrenamiento, la composición del dataset (en RL no hay dataset en el sentido supervisado, sino experiencia generada por interacción), ni sobre técnicas de regularización o currículo. La model card únicamente documenta los comandos de descarga, evaluación (`enjoy`) y reanudación del entrenamiento (`train` con `--restart_behavior=resume`), lo que confirma que el checkpoint permite continuar el entrenamiento desde el estado guardado.

## Capacidades

- Control de agente en un entorno 3D de ViZDoom: navegación y recogida de objetos (frascos de salud).
- Toma de decisiones en tiempo real a partir de observaciones visuales del juego.
- Política entrenada específicamente para `doom_health_gathering_supreme`; no es transferible sin reentrenamiento a otros escenarios.
- Reanudación del entrenamiento desde el checkpoint publicado (compatible con `--restart_behavior=resume`).
- Evaluación reproducible mediante el script `enjoy` de Sample-Factory.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni procesamiento de audio o texto.

## Casos de uso

- Docencia y cursos de RL: sirve como checkpoint de referencia para que los alumnos comparen sus propias políticas con una ya entrenada sobre el mismo entorno.
- Reproducción de experimentos: permite verificar la instalación de Sample-Factory y ViZDoom ejecutando el script `enjoy` con este experimento.
- Entrenamiento incremental: el checkpoint se puede reanudar con `--restart_behavior=resume` para continuar la optimización desde el estado actual, útil para estudiar curvas de aprendizaje.
- Punto de partida para fine-tuning: iniciar desde esta política en lugar de desde cero para acelerar la convergencia en variantes del entorno.
- Evaluación comparativa de algoritmos: usar la recompensa media declarada (11,79 ± 4,57) como línea base frente a otras configuraciones de APPO o PPO.
- Integración en pipelines de investigación: cargar el modelo con `sample_factory.huggingface.load_from_hub` dentro de scripts automatizados de experimentación.
- Demostraciones de agentes en vivo: ejecutar el agente en ViZDoom para visualizar el comportamiento aprendido en charlas o clases.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 11,79 ± 4,57 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al tratarse de una política de RL de tamaño reducido (repositorio de 0,2 GB), la inferencia es ligera y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA (por ejemplo, RTX 3060, RTX 4090) es suficiente para evaluación; para reentrenamiento se recomienda al menos una GPU dedicada, ya que Sample-Factory paraleliza workers de entorno en CPU y el learner en GPU.
- Despliegue: exclusivamente mediante Sample-Factory 2.0 (`load_from_hub`, scripts `enjoy` y `train`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. Dependen del número de workers de entorno y de la GPU utilizada.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ivan051217/rl_course_vizdoom_health_gathering_supreme | doom_health_gathering_supreme | APPO | 11,79 ± 4,57 | no disponible | Hugging Face |
| Otros checkpoints de Sample-Factory para ViZDoom | doom_health_gathering_supreme | APPO | no disponible | según autor | Hugging Face (búsqueda por tag `sample-factory`) |
| Políticas de referencia del paper de Sample-Factory | distintos entornos ViZDoom | APPO | no disponible en esta ficha | MIT (framework) | GitHub de Sample-Factory |

No se dispone de datos verificables de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial es incierto y requiere contactar con el autor.
- El resultado declarado (11,79 ± 4,57) no está verificado (`verified: false`) y presenta una varianza alta, lo que indica una política inestable.
- El agente está sobreajustado al entorno `doom_health_gathering_supreme`; no generaliza a otros escenarios sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente ni soporta instrucciones en lenguaje natural.
- No hay información sobre sesgos, alucinaciones ni comportamiento en producción; los riesgos típicos de un LLM no aplican, pero sí los de una política de RL con recompensa baja y alta varianza.
- El repositorio fue creado en 2026 según los metadatos, lo que puede indicar una fecha errónea o un artefacto de curso; conviene verificar la integridad antes de usarlo.
- Requiere la versión 2.0 de Sample-Factory y ViZDoom instalados; la compatibilidad con versiones posteriores no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivan051217/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- ViZDoom (entorno de entrenamiento): https://vizdoom.cs.put.edu.pl/
