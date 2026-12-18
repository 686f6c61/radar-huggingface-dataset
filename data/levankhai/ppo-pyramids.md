# levankhai/ppo-Pyramids

## Resumen

`levankhai/ppo-Pyramids` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) combinado con RND (Random Network Distillation) sobre el entorno Pyramids de Unity ML-Agents. Lo publica el usuario `levankhai` en Hugging Face como un artefacto derivado de un ejercicio del curso Deep Reinforcement Learning de Hugging Face, no como un modelo de lenguaje ni un sistema de IA generativa.

El repositorio contiene el export en ONNX del agente, la configuracion del entrenador y el recuento de pasos (52035 pasos, semilla 42, ML-Agents 1.1.0). El propio autor indica explicitamente que no se reclama ninguna puntuacion de evaluacion separada, por lo que se trata de un checkpoint de entrenamiento reproducible mas que de un modelo con rendimiento validado.

Su relevancia es limitada fuera del ambito educativo: sirve como ejemplo de pipeline completo de RL con ML-Agents (entrenamiento, export a ONNX y despliegue en un Space de Unity) y como referencia para reproducir el ejercicio de la unidad 5 del curso. No es un modelo de proposito general ni compite con modelos de lenguaje o de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica/valor para PPO con modulo RND (Random Network Distillation), exportada a ONNX; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX sin cuantizacion documentada) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (export de ML-Agents) |

## Arquitectura y entrenamiento

El agente se entrena con Unity ML-Agents 1.1.0 usando PPO, un algoritmo de gradiente de politica con recorte de la relacion de probabilidades para limitar la actualizacion. Se anade RND, un mecanismo de recompensa intrinseca que entrena una red predictora para estimar la novedad de los estados y fomentar la exploracion en entornos con recompensa dispersa. El entorno es Pyramids, un escenario de ML-Agents en el que el agente debe recoger la recompensa de la piramide dorada.

El entrenamiento consta de 52035 pasos con semilla 42. El repositorio incluye el export ONNX, la configuracion del entrenador y el recuento de pasos, lo que permite reproducir la ejecucion. No se documentan hiperparametros concretos (learning rate, batch size, numero de capas, tamano de las redes) ni la composicion del dataset, ya que en RL no hay dataset de entrenamiento en el sentido habitual: los datos provienen de la interaccion con el entorno. El autor no reporta metricas de evaluacion.

## Capacidades

- Control de politica en el entorno Pyramids de Unity ML-Agents: el agente genera acciones a partir de observaciones del entorno.
- Export a ONNX para inferencia en Unity o en un Space de Hugging Face.
- Exploracion guiada por recompensa intrinseca mediante RND.
- Reproducibilidad del entrenamiento con semilla fija (42) y configuracion incluida.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle de decision del entorno.
- No tiene capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion del ejercicio de la unidad 5 del curso Deep RL de Hugging Face: el repositorio incluye configuracion y recuento de pasos, por lo que un estudiante puede reentrenar el agente y comparar resultados con la semilla 42.
- Despliegue de demostracion en un Space de Unity: el export ONNX se carga en el Space `unity/ML-Agents-Pyramids` para ejecutar el agente en el navegador sin infraestructura propia.
- Referencia de integracion ML-Agents a ONNX: sirve como plantilla para exportar agentes PPO entrenados en Unity a un formato portable para inferencia en produccion.
- Estudio de RND en entornos con recompensa dispersa: el agente permite analizar el efecto de la recompensa intrinseca en Pyramids frente a PPO sin RND.
- Base para experimentos de curriculum o comparativas de algoritmos: al tener configuracion y semilla documentadas, se puede usar como linea base en pruebas de PPO, SAC o PPO+RND.
- Docencia y talleres de RL: el artefacto es pequeno y autocontenido, adecuado para demostrar el ciclo completo entrenamiento-export-despliegue en una sesion practica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reclama ninguna puntuacion de evaluacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un export ONNX de un agente de RL para Pyramids, previsiblemente de pocos MB, ejecutable en CPU.
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento con ML-Agents 1.1.0 puede ejecutarse en CPU o en cualquier GPU consumer.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: Unity ML-Agents (runtime de inferencia), ONNX Runtime, y el Space de Hugging Face `unity/ML-Agents-Pyramids`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes PPO+RND para Pyramids en ML-Agents) con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general: solo opera en el entorno Pyramids de ML-Agents.
- No se ha publicado ninguna puntuacion de evaluacion; el rendimiento real del agente en Pyramids no esta validado en la informacion disponible.
- La licencia no esta disponible, por lo que no se puede confirmar si el uso comercial esta permitido.
- El entrenamiento es corto (52035 pasos) y con una unica semilla (42), lo que limita la robustez y la generalizacion de los resultados.
- No se documentan hiperparametros ni arquitectura de red, lo que dificulta la auditoria tecnica.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, coherente con un artefacto educativo sin traccion.
- No aplica riesgo de alucinacion en el sentido de modelos generativos, pero si hay riesgo de sobreinterpretar el comportamiento del agente fuera del entorno para el que fue entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/levankhai/ppo-Pyramids
- Entorno Pyramids (Space): https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- Curso Deep RL, unidad 5 (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
