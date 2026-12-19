# farazjanan/bioe70077-lab9-finale

## Resumen

`farazjanan/bioe70077-lab9-finale` es un repositorio de referencia publicado por Faraz Janan (Imperial College London) que agrupa seis agentes entrenados con aprendizaje por refuerzo (RL) para el laboratorio BIOE70077, junto con su código de entrenamiento, entornos, scripts de carga y datos de evaluación. No es un modelo de lenguaje: es un conjunto de políticas entrenadas para tareas de control y juegos (Walker2d, gridworld, guards, crowd, multi-agente y una carrera con cinco algoritmos).

El repositorio actúa como índice de los seis repositorios hermanos (`bioe70077-lab9-walker`, `-escape`, `-heist`, `-rushhour`, `-hideseek` y `-race`), cada uno con su modelo entrenado, un `load_and_run.py` que ejecuta un episodio y una model card con los datos de entrenamiento extraídos de los registros del clúster CX3 de Imperial (4 y 5 de diciembre de 2026). Los algoritmos empleados incluyen PPO en la mayoría de entornos y SAC en la carrera.

Su relevancia es educativa y de reproducibilidad: documenta de forma trazable hardware, tiempos, software y datos de evaluación de cada experimento. El autor advierte que, en el momento de la consulta, los pesos, el código de entrenamiento y los ficheros de datos grandes se suben en una segunda fase, por lo que algunos enlaces pueden no estar disponibles todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo (PPO y SAC) sobre entornos de control y juegos; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC BY 4.0 para los modelos; MIT para el código |
| Formato de pesos | `.zip` (PPO de Stable-Baselines3), `.pt` (PyTorch) y `.npz` (NumPy) según el entorno |

## Arquitectura y entrenamiento

Cada agente se entrena con un algoritmo de RL profundo sobre un entorno concreto: PPO para Walker2d, gridworld, guards, crowd y el escenario multi-agente de Hide and Seek, y SAC (junto con otros algoritmos en la comparativa de la carrera) para The Olympics Race. Las políticas se guardan en los formatos nativos de las librerías empleadas (`.zip` para PPO de Stable-Baselines3, `.pt` para PyTorch y `.npz` para arrays NumPy), lo que permite cargarlas con el script `load_and_run.py` incluido en cada repositorio.

Los datos de entrenamiento (fechas, hardware, tiempo de ejecución, cantidad de pasos y software) provienen de los registros de trabajos del clúster CX3 de Imperial College London los días 4 y 5 de diciembre de 2026, y cada dato está trazado a su fuente en `experiment_cards.json`. No se especifica en la información disponible el número de pasos de entrenamiento, la composición de los entornos ni detalles de las redes neuronales empleadas.

## Capacidades

- Control de políticas entrenadas en entornos de locomoción (Walker2d) mediante PPO.
- Navegación y escape en entornos tipo gridworld.
- Evasión de guardias en el escenario The Heist.
- Navegación entre multitudes en Rush Hour.
- Coordinación multi-agente en Hide and Seek con PPO multi-agente.
- Comparativa de cinco algoritmos de RL en una tarea de carrera (The Olympics Race), con modelo SAC como referencia.
- Ejecución reproducible de un episodio mediante el script `load_and_run.py` de cada repositorio.
- Trazabilidad de experimentos: cada dato de entrenamiento enlaza con su registro de origen en `experiment_cards.json`.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes basados en lenguaje ni multilingüismo.

## Casos de uso

- Docencia y prácticas de RL: el repositorio sirve como material de laboratorio para que estudiantes de BIOE70077 carguen políticas entrenadas y reproduzcan episodios con `load_and_run.py`, comparando resultados entre entornos.
- Reproducibilidad de experimentos: los registros de entrenamiento (hardware, tiempos, software y fechas del clúster CX3) permiten auditar y replicar cada experimento con los mismos parámetros.
- Comparativa de algoritmos de RL: el repositorio `bioe70077-lab9-race` incluye cinco algoritmos sobre la misma tarea, lo que facilita analizar diferencias de convergencia y rendimiento entre PPO, SAC y alternativas.
- Investigación en control continuo: la política PPO de Walker2d puede servir como línea base para experimentos de locomoción y ajuste de hiperparámetros.
- Estudio de sistemas multi-agente: el escenario Hide and Seek con PPO multi-agente permite analizar comportamientos cooperativos y de evasión en entornos simulados.
- Evaluación de entornos personalizados: los datos de evaluación guardados y los entornos incluidos permiten reutilizar los escenarios (gridworld, guards, crowd) como banco de pruebas para nuevos algoritmos.
- Integración en pipelines de evaluación: los scripts de carga y los formatos estándar (`.zip`, `.pt`, `.npz`) permiten incorporar las políticas a baterías de evaluación automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio menciona datos de evaluación guardados empleados en el vídeo de cada experimento, pero no se incluyen métricas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de políticas de RL para entornos de control, el requisito de memoria es reducido y depende del tamaño de la red, que no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se realizó en el clúster CX3 de Imperial College London, pero no se detalla el modelo de GPU en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí para inferencia, dado el tipo de política, aunque no se confirma con datos.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`.zip`), PyTorch (`.pt`) y NumPy (`.npz`) a través de `load_and_run.py`; no se mencionan servidores de inferencia como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `farazjanan/bioe70077-lab9-finale` (índice de 6 agentes RL) | Políticas PPO/SAC para control y juegos | no disponible | no aplica | CC BY 4.0 (modelos), MIT (código) | Pesos en subida progresiva; model cards y loaders online |
| `farazjanan/bioe70077-lab9-walker` | PPO sobre Walker2d | no disponible | no aplica | CC BY 4.0 | Repositorio hermano del mismo autor |
| `farazjanan/bioe70077-lab9-race` | SAC y otros algoritmos sobre carrera | no disponible | no aplica | CC BY 4.0 | Repositorio hermano del mismo autor |
| Políticas de referencia de Stable-Baselines3 (PPO/SAC) | Agentes RL genéricos | no disponible | no aplica | MIT | Públicas en el repositorio de SB3 |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling o agentes basados en LLM.
- Los pesos, el código de entrenamiento y los ficheros de datos grandes se suben en una segunda fase; según la model card, hasta que un enlace abra un fichero, ese contenido no está disponible.
- No se publican métricas de rendimiento ni detalles de la arquitectura de las redes (capas, neuronas, hiperparámetros) en la información disponible.
- Los datos de entrenamiento proceden de un único clúster (CX3 de Imperial) en dos fechas concretas (4 y 5 de diciembre de 2026), lo que limita la generalización de las conclusiones.
- Licencia CC BY 4.0 para los modelos: permite uso comercial con atribución; el código es MIT. Verificar el cumplimiento de atribución en cualquier reutilización.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación externa.
- Al tratarse de material de laboratorio docente, no hay garantías de mantenimiento ni soporte.

## Enlaces

- Repositorio principal: https://huggingface.co/farazjanan/bioe70077-lab9-finale
- The Walker (PPO, Walker2d): https://huggingface.co/farazjanan/bioe70077-lab9-walker
- The Escape (PPO, gridworld): https://huggingface.co/farazjanan/bioe70077-lab9-escape
- The Heist (PPO, guards): https://huggingface.co/farazjanan/bioe70077-lab9-heist
- Rush Hour (PPO, crowd): https://huggingface.co/farazjanan/bioe70077-lab9-rushhour
- Hide and Seek (multi-agent PPO): https://huggingface.co/farazjanan/bioe70077-lab9-hideseek
- The Olympics Race (cinco algoritmos): https://huggingface.co/farazjanan/bioe70077-lab9-race
