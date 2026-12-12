# eorikun/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene una política entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de aprendizaje por refuerzo profundo en el que un agente debe recoger frascos de salud en un mapa 3D mientras sobrevive. El modelo ha sido desarrollado por el usuario eorikun como parte de un curso de aprendizaje por refuerzo, utilizando la librería Sample-Factory 2.0 de Alex Petrenko.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red neuronal convolucional de política (policy network) entrenada mediante RL para controlar a un agente en un videojuego. El repositorio pesa 0,1 GB e incluye los pesos del agente y los logs de TensorBoard asociados al entrenamiento.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de entrenamiento con Sample-Factory, permite reanudar el entrenamiento o evaluar la política, y demuestra el flujo de trabajo completo desde el entrenamiento hasta la publicación en Hugging Face Hub. No está pensado para uso en producción ni para tareas fuera del entorno ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de política (actor-crítico) entrenada con APPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de RL, observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample-Factory (checkpoint propio de la librería, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla la recolección de experiencia de la actualización de la política mediante workers paralelos. La política es una red convolucional que procesa las observaciones visuales del entorno ViZDoom (`doom_health_gathering_supreme`), un escenario de navegación en primera persona donde el agente debe localizar y recoger objetos de salud mientras gestiona su supervivencia.

El entrenamiento se realizó con Sample-Factory 2.0 sobre el entorno mencionado. No se especifican en la información disponible el número total de pasos de entrenamiento, la composición del dataset (en RL se genera por interacción con el entorno, no por un corpus fijo), ni si se aplicaron técnicas adicionales como reward shaping o curricula. El repositorio incluye logs de TensorBoard para inspeccionar la evolución del entrenamiento.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación y recogida de objetos de salud.
- Toma de decisiones secuenciales basada en observaciones visuales (píxeles del juego).
- Política entrenada con APPO, reanudable para continuar el entrenamiento desde el checkpoint publicado.
- Evaluación mediante el script `enjoy` de Sample-Factory.
- No soporta tool calling, function calling, agentes multi-paso genéricos ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Docencia en aprendizaje por refuerzo: reproducir el flujo completo de entrenamiento con Sample-Factory y comparar curvas de recompensa en TensorBoard.
- Investigación en RL visual: usar el checkpoint como línea base para experimentar con variantes de APPO, reward shaping o aumentación de observaciones en ViZDoom.
- Reanudación de entrenamiento: continuar el entrenamiento desde el checkpoint con `--restart_behavior=resume` para estudiar la estabilidad de la política a largo plazo.
- Evaluación comparativa de algoritmos: confrontar la política APPO con otras políticas (PPO, IMPALA) sobre el mismo entorno para medir la recompensa media.
- Reproducibilidad de experimentos: servir como artefacto versionado en el Hub para replicar resultados de un curso o artículo.
- Demostración de integración Hugging Face + Sample-Factory: ejemplo práctico de descarga, carga y ejecución de modelos de RL desde el Hub.
- Generación de datos de demostración: usar la política para recolectar trayectorias que sirvan como datos de imitación en experimentos posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 13.59 +/- 4.99 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio pesa 0,1 GB y la red convolucional es pequeña, por lo que cabe holgadamente en cualquier GPU consumer (por ejemplo, GTX 1060 o superior).
- GPU recomendadas: cualquier GPU con soporte CUDA; para entrenamiento se recomienda al menos una RTX 3060 o superior para paralelizar workers.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU modernas e incluso en CPU para inferencia.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`), con soporte de ejecución en CPU o GPU; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del número de workers y del hardware.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eorikun/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | Observaciones visuales por frame | no disponible | Hugging Face Hub |
| Políticas APPO de referencia de Sample-Factory | APPO | Varios entornos ViZDoom | Observaciones visuales por frame | MIT (Sample-Factory) | GitHub / Hub |
| Políticas PPO/IMPALA en ViZDoom | PPO / IMPALA | doom_health_gathering_supreme | Observaciones visuales por frame | variable | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas ni entornos.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling.
- Licencia no especificada: se desconoce si permite uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Resultados de benchmark no verificados (`verified: false`); la recompensa media de 13.59 +/- 4.99 tiene alta varianza y debe interpretarse con cautela.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no aplican a este tipo de modelo.
- El checkpoint está ligado a la versión de Sample-Factory 2.0; cambios de versión pueden romper la compatibilidad de carga.
- Uso previsto didáctico y de investigación; no apto para despliegue en producción sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/eorikun/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
