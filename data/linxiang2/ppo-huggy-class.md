# linxiang2/ppo-Huggy-class

## Resumen

`linxiang2/ppo-Huggy-class` es un repositorio de políticas de aprendizaje por refuerzo (RL) entrenadas con PPO (Proximal Policy Optimization) para el entorno Huggy de Unity ML-Agents. No se trata de un modelo de lenguaje ni de un modelo fundacional: es un artefacto de control entrenado para una tarea concreta de locomoción/reaching dentro de la plataforma Unity ML-Agents, exportado en formato ONNX para su ejecución en inferencia.

El autor, `linxiang2`, parte de un checkpoint intermedio del curso AI1112 (alojado en el repositorio `LxRoboticsLab/AI1112-rl-course-assets`) y realiza un ajuste fino de 80.000 pasos de entorno con semilla 42 para cada una de dos variantes de hiperparámetros: una "conservative" (learning rate 0,0003, clip epsilon 0,1) y una "aggressive" (learning rate 0,0005, clip epsilon 0,3). La política seleccionada y exportada en la raíz del repositorio (`Huggy.onnx`) es la agresiva, que obtuvo una recompensa media de episodio de -1,978 frente a -2,687 de la conservadora y -2,932 del checkpoint de partida.

Su relevancia es acotada y de carácter educativo o experimental: sirve como ejemplo reproducible de ajuste fino de políticas PPO en ML-Agents, de comparación de hiperparámetros y de exportación a ONNX para su visualización en el espacio de Huggy. No debe confundirse con un modelo generativo: no procesa lenguaje, no tiene ventana de contexto y no admite cuantización en el sentido habitual de los LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO para Unity ML-Agents (red neuronal de política/valor, detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Huggy.onnx` en la raíz y exportaciones adicionales en `Huggy/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de una política PPO estándar de Unity ML-Agents, que combina una red de política (actor) y una red de valor (crítico) sobre las observaciones del entorno Huggy. El repositorio no documenta el número de capas, el tamaño de las representaciones ni la dimensión del espacio de observación y acción, por lo que esos detalles figuran como no disponibles.

El entrenamiento consistió en un ajuste fino desde un checkpoint intermedio del curso AI1112 durante 80.000 pasos de entorno por variante, con semilla 42. Se compararon dos configuraciones de PPO: conservadora (learning rate 0,0003, clip epsilon 0,1) y agresiva (learning rate 0,0005, clip epsilon 0,3). La evaluación se realizó con acciones deterministas, semilla de Unity 3141 y 24 episodios completados por política. No se documenta composición de datos (al ser RL, la "experiencia" proviene de la interacción con el simulador), ni uso de RLHF, DPO u otras técnicas de alineación, que no aplican en este contexto.

## Capacidades

- Control de política en el entorno Huggy de Unity ML-Agents mediante acciones deterministas.
- Ejecución de inferencia a través de exportación ONNX, integrable en Unity o en runtimes compatibles con ONNX.
- Dos variantes de política con distintos hiperparámetros PPO (conservadora y agresiva), lo que permite comparar comportamiento y estabilidad.
- Reproducibilidad acotada: semilla de entrenamiento 42 y semilla de evaluación 3141 documentadas.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión, audio ni otras capacidades propias de modelos fundacionales.

## Casos de uso

- Docencia y prácticas de RL: sirve como ejemplo reproducible de ajuste fino PPO en ML-Agents, con hiperparámetros y resultados de evaluación documentados, útil en cursos de aprendizaje por refuerzo.
- Comparación de hiperparámetros: las dos variantes (conservadora y agresiva) permiten estudiar el efecto del learning rate y del clip epsilon sobre la recompensa media y su desviación típica en un mismo entorno.
- Visualización e inspección cualitativa: la política `Huggy.onnx` puede cargarse en el espacio de Huggy para observar el comportamiento del agente en tiempo real y compararlo con el checkpoint de partida.
- Integración en pipelines de Unity: al estar en ONNX, la política puede embeberse en un proyecto Unity ML-Agents para pruebas de inferencia determinista sin reentrenamiento.
- Punto de partida para nuevos ajustes: el checkpoint intermedio y las políticas exportadas sirven como base para experimentos posteriores de RL (cambio de recompensa, currículo, dominio aleatorizado).
- Evaluación de estabilidad: la desviación típica de recompensa (1,424 en conservadora frente a 2,758 en agresiva) permite analizar el compromiso entre rendimiento medio y varianza en el despliegue.

## Benchmarks y rendimiento

Los únicos datos publicados son los de evaluación de las dos políticas y el checkpoint de partida, medidos sobre 24 episodios completados con acciones deterministas y semilla de Unity 3141.

| Política | Learning rate | Clip epsilon | Recompensa media | Desviación típica |
|---|---:|---:|---:|---:|
| Conservadora | 0,0003 | 0,1 | -2,687 | 1,424 |
| Agresiva | 0,0005 | 0,3 | -1,978 | 2,758 |
| Checkpoint de partida | no disponible | no disponible | -2,932 | 0,224 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política pequeña exportada a ONNX, la huella de memoria es previsiblemente mínima (órdenes de decenas o pocos cientos de MB), pero no se documenta.
- GPU recomendadas: no disponibles; la inferencia de políticas ML-Agents de este tipo suele ejecutarse en CPU sin problema, aunque no se aportan mediciones.
- Compatibilidad con GPU de consumo: probable en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en CPU, si bien no se confirma en la documentación.
- Opciones de despliegue: Unity ML-Agents con backend ONNX Runtime; también es posible cargar el modelo con ONNX Runtime en Python u otros runtimes compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `linxiang2/ppo-Huggy-class` | Política PPO para Huggy (ML-Agents) | no disponible | no aplica | no disponible | Hugging Face |
| Checkpoint de partida (`huggy-partial-v2`) | Política PPO intermedia del curso AI1112 | no disponible | no aplica | no disponible | GitHub Releases |
| Política Huggy del espacio `ThomasSimonini/Huggy` | Política de referencia para visualización | no disponible | no aplica | no disponible | Hugging Face Spaces |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría; la comparación se limita a procedencia y disponibilidad.

## Limitaciones y advertencias

- Ámbito muy restringido: es una política para un único entorno (Huggy) y no generaliza a otras tareas ni dominios.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro y requiere contactar con el autor.
- Resultados con alta varianza: la política agresiva tiene una desviación típica de recompensa de 2,758, muy superior a la del checkpoint de partida (0,224), lo que indica comportamiento menos estable entre episodios.
- Evaluación limitada: solo 24 episodios por política, con una única semilla de evaluación (3141) y acciones deterministas; no hay intervalos de confianza ni análisis de robustez.
- Ausencia de documentación técnica: no se detallan arquitectura de red, espacio de observación/acción, hiperparámetros completos ni proceso de exportación a ONNX.
- Riesgo de sobreajuste al checkpoint de partida: el ajuste fino parte de un checkpoint del curso, lo que puede limitar la diversidad de comportamientos aprendidos.
- Sin garantías de producción: no hay métricas de latencia, throughput ni pruebas de despliegue en entornos reales.
- No aplica a tareas de lenguaje, visión, audio ni agentes conversacionales; cualquier uso en esos ámbitos sería un error de categoría.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/linxiang2/ppo-Huggy-class
- Checkpoint de partida (GitHub Releases): https://github.com/LxRoboticsLab/AI1112-rl-course-assets/releases/tag/huggy-partial-v2
- Espacio de replay de Huggy: https://huggingface.co/spaces/ThomasSimonini/Huggy
