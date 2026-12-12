# freeman27/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo (deep reinforcement learning, DRL) entrenada para el entorno `doom_health_gathering_supreme` de ViZDoom. El agente ha sido entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) mediante la librería Sample-Factory 2.0, desarrollada por Alex Petrenko y el equipo de Sample-Factory. El autor del repositorio es el usuario `freeman27`, que lo publica como parte de un curso de RL, según indica el nombre del experimento (`rl_course_vizdoom_health_gathering_supreme`).

El problema que resuelve es un escenario clásico de control en primera persona: el agente debe navegar por un mapa de Doom recogiendo botiquines (health packs) para maximizar la recompensa acumulada. Es un entorno de referencia habitual en la literatura de RL por su mezcla de percepción visual, navegación y toma de decisiones secuencial bajo incertidumbre parcial.

Su relevancia ahora es fundamentalmente didáctica y de reproducibilidad: sirve como ejemplo mínimo de cómo publicar políticas entrenadas con Sample-Factory en Hugging Face, cómo reanudar entrenamiento y cómo evaluar el rendimiento declarado. No es un modelo de propósito general ni compite con LLMs; su utilidad está acotada al ecosistema Sample-Factory y al benchmark ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + política/crítica (actor-critic) propia de APPO en Sample-Factory; detalles exactos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Sample-Factory) |
| Idiomas soportados | no aplica (entrada visual del entorno ViZDoom) |
| Licencia | no disponible |
| Formato de pesos | formato de checkpoint de Sample-Factory (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory. La arquitectura típica de Sample-Factory para entornos visuales combina un extractor convolucional sobre observaciones de píxeles con cabezas separadas de política y valor, aunque los detalles concretos de capas, canales y tamaño del estado latente no se especifican en la información disponible. El algoritmo emplea múltiples workers de entorno en paralelo, ventaja generalizada (GAE) y recorte de la ratio de política para estabilizar el entrenamiento.

No se dispone de información sobre el número total de pasos de entorno, la composición del dataset (en RL no hay dataset supervisado, sino experiencia recolectada por interacción), ni sobre fases de ajuste fino con preferencias humanas (no aplica). La innovación técnica relevante es el uso de Sample-Factory 2.0 como framework de entrenamiento asíncrono y distribuido, con integración directa con el Hub de Hugging Face para carga y reanudación de experimentos.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación y recogida de botiquines.
- Procesamiento de observaciones visuales (píxeles) del entorno de juego.
- Toma de decisiones secuenciales en tiempo real bajo incertidumbre parcial.
- Reanudación de entrenamiento desde el checkpoint publicado (`--restart_behavior=resume`).
- Evaluación mediante el script `enjoy` de Sample-Factory.
- No dispone de tool calling, function calling, capacidades de agente multi-paso en el sentido de LLMs, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general fuera del entorno, ni audio.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `load_from_hub` y ejecutar `enjoy` para verificar el rendimiento declarado en el entorno.
- Material didáctico en cursos de RL: el nombre del experimento sugiere su uso como ejemplo de referencia para enseñar APPO y ViZDoom.
- Punto de partida para ajuste fino: reanudar el entrenamiento con `--restart_behavior=resume` y aumentar `--train_for_env_steps` para mejorar la política.
- Comparación de algoritmos: usar esta política APPO como línea base frente a otros algoritmos (PPO, DQN) en el mismo entorno.
- Investigación en percepción visual para RL: analizar cómo la red convolucional procesa las observaciones de píxeles de Doom.
- Integración en pipelines de Sample-Factory: servir como plantilla para publicar y versionar políticas en Hugging Face.
- Docencia sobre evaluación de agentes: medir la recompensa media con el script de evaluación y contrastarla con el valor declarado (15,92 ± 5,26).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 15,92 ± 5,26 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere un checkpoint pequeño que probablemente cabe en cualquier GPU consumer.
- GPU recomendadas: no especificadas. Por el tamaño del checkpoint, una GPU consumer (p. ej. RTX 3060 o superior) debería ser suficiente para inferencia y para reanudar entrenamiento.
- Cabe en GPU consumer: muy probablemente sí, dado el tamaño del repositorio (0,1 GB), aunque no se confirma en la información disponible.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de RL.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| freeman27/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no aplica | no disponible | Hugging Face |
| Políticas APPO de referencia de Sample-Factory | APPO | ViZDoom (varios) | no aplica | según repositorio | GitHub / Hub |
| Políticas PPO/DQN en ViZDoom | PPO / DQN | ViZDoom | no aplica | según repositorio | literatura y repos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a categoría, algoritmo y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; en RL, la política puede explotar particularidades del entorno y no generalizar a variantes del mapa.
- Riesgo de alucinación: no aplica en el sentido de LLMs, pero la política puede comportarse de forma subóptima fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el agente solo opera en el entorno `doom_health_gathering_supreme`.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El resultado de `mean_reward` está marcado como no verificado (`verified: false`); conviene reproducirlo antes de usarlo como referencia.
- El repositorio tiene 0 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- Dependencia estricta de Sample-Factory 2.0 y de la versión del entorno ViZDoom; cambios de versión pueden romper la compatibilidad del checkpoint.
- No es un modelo de lenguaje ni un modelo multimodal de propósito general; no debe evaluarse con benchmarks tipo MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freeman27/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
