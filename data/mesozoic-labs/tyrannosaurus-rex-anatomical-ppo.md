# mesozoic-labs/tyrannosaurus-rex-anatomical-ppo

## Resumen

`tyrannosaurus-rex-anatomical-ppo` es un paquete de políticas de aprendizaje por refuerzo entrenadas con Stable-Baselines3 (PPO) para un entorno de simulación de un Tyrannosaurus rex con anatomía articulada. Lo publica la organización `mesozoic-labs` en Hugging Face y su pipeline declarado es `reinforcement-learning`. No es un modelo de lenguaje: no genera texto ni tiene parámetros de red neuronal en el sentido habitual de un LLM, sino pesos de agente (posiblemente junto con estadísticas `VecNormalize`) para controlar un cuerpo simulado.

La model card es mínima: remite a la ficha del animal en el sitio del autor y advierte de que cada comportamiento tiene su propio estado de evaluación y su propio fichero de "planta" registrado, que conviene fijar un commit completo del Hub para reproducir la descarga y que tanto SB3 como `VecNormalize` usan `pickle`. No se declaran idiomas ni licencia.

Su relevancia es acotada pero clara para quien trabaja en locomoción, control motor o entornos de simulación con criaturas: ofrece un agente PPO ya entrenado y reproducible, aunque la documentación disponible no permite verificar métricas ni condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de aprendizaje por refuerzo (PPO) serializado con Stable-Baselines3; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: entorno de simulación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | Ficheros serializados de Stable-Baselines3 y `VecNormalize` (pickle); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Se trata de un agente entrenado con PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3, orientado a un entorno de simulación con anatomía de Tyrannosaurus rex. La model card no describe la política (número de capas, tamaños, función de activación), ni el entorno exacto, ni la observación y la acción, ni el número de pasos de entrenamiento.

Tampoco se detalla la composición del dataset —no aplica, al ser aprendizaje por refuerzo sobre un simulador— ni si hubo procesos de ajuste fino adicionales. El único detalle técnico relevante es operativo: los artefactos se guardan en formato `pickle` (propio de SB3 y de `VecNormalize`), lo que implica que la carga ejecuta deserialización y exige confiar en la revisión descargada.

## Capacidades

- Control motor de un cuerpo simulado con anatomía articulada de Tyrannosaurus rex en un entorno de simulación.
- Política entrenada con PPO para una tarea concreta; la model card indica que cada comportamiento ("behavior") tiene su propio estado de evaluación y su propio fichero de planta registrado.
- Reproducibilidad mediante fijación de un commit completo del Hub.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni capacidades multilingües.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- No se documenta ningún modo especial (thinking mode, decodificación especulativa, atención lineal, etc.).

## Casos de uso

- Investigación en locomoción bípeda: usar el agente como línea base de PPO para comparar con políticas propias en el mismo simulador, aprovechando que el autor registra el estado de evaluación de cada comportamiento.
- Control motor en simulación biomecánica: cargar la política con Stable-Baselines3 y evaluar la marcha o la postura del T. rex anatómico bajo distintas condiciones iniciales.
- Aprendizaje por refuerzo con currículo: emplear el agente preentrenado como punto de partida y continuar el entrenamiento con recompensas modificadas, siempre que se respete la licencia (no disponible).
- Docencia y divulgación: demostraciones reproducibles de PPO aplicado a un entorno con anatomía, fijando un commit del Hub para que el resultado sea idéntico en el aula o en un taller.
- Evaluación de robustez de políticas: perturbar parámetros del simulador (fricción, masa, ruido en observaciones) y medir la degradación del agente, útil para estudiar transferencia sim-a-real.
- Integración en pipelines de investigación reproducibles: descargar una revisión concreta del Hub, almacenar su hash y registrar los resultados junto con la versión del entorno y de SB3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que cada comportamiento tiene su propio estado de evaluación, pero no incluye cifras de recompensa, tasa de éxito ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de RL de tamaño no documentado, es previsible que sea muy inferior a la de un LLM, pero no hay datos para cuantificarla.
- GPU recomendadas: no disponibles. Las políticas PPO pequeñas suelen ejecutarse en CPU; no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante Stable-Baselines3 (con `VecNormalize` si el artefacto lo incluye). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas PPO para simulación anatómica de T. rex) ni datos de rendimiento que permitan una comparación.

## Limitaciones y advertencias

- La model card es mínima: no hay licencia declarada, lo que impide determinar si el uso comercial está permitido. Conviene contactar con el autor antes de cualquier uso productivo.
- Los artefactos usan `pickle` (SB3 y `VecNormalize`): cargar ficheros de revisiones no confiables implica ejecución de código en la deserialización. El propio autor recomienda fijar un commit completo y cargar solo desde revisiones de confianza.
- No hay información sobre sesgos, distribución de entrenamiento ni generalización fuera del entorno de simulación utilizado.
- El agente está especializado en una tarea concreta; no se documenta su comportamiento en escenarios distintos de los entrenados.
- No se publican métricas de evaluación, por lo que no es posible verificar su rendimiento sin reproducir la evaluación.
- Al no ser un modelo de lenguaje, no aplican consideraciones de alucinación, contexto o multilingüismo, pero tampoco debe esperarse ninguna capacidad de ese tipo.

## Enlaces

- Hugging Face: https://huggingface.co/mesozoic-labs/tyrannosaurus-rex-anatomical-ppo
- Ficha del animal en Mesozoic Labs: https://mesozoiclabs.com/animals/tyrannosaurus_rex?version=anatomical
