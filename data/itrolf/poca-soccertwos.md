# ITRolf/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con la libreria Unity ML-Agents para el entorno SoccerTwos, un escenario de futbol 2 contra 2 con agentes cooperativos y competitivos. Lo publica el usuario ITRolf en Hugging Face dentro del formato estandar de modelos ML-Agents (ficheros `.nn`/`.onnx` acompanados de metadatos y registros de TensorBoard), con un pipeline declarado de `reinforcement-learning`.

No se trata de un modelo de lenguaje: no hay arquitectura transformer, parametros en el sentido habitual ni ventana de contexto. Es una politica entrenada mediante un algoritmo de la familia PPO (el prefijo "poca" sugiere una variante o configuracion concreta, aunque no se documenta en la model card) que mapea observaciones del entorno a acciones discretas de movimiento y disparo dentro de la simulacion de Unity.

Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento multiagente con ML-Agents, como baseline para comparar politicas en SoccerTwos y como artefacto directamente cargable en el visor de agentes de Hugging Face o en el propio entorno de Unity. El repositorio ocupa 0,1 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para ML-Agents (familia PPO, segun el prefijo "poca"); no disponible el detalle de capas |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | `.nn` / `.onnx` (formato de ML-Agents) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los hiperparametros. Por la libreria declarada (`ml-agents`) y el pipeline (`reinforcement-learning`), se trata de una politica de aprendizaje profundo entrenada con el toolkit de Unity ML-Agents, que en su configuracion habitual emplea PPO con redes separadas o compartidas para politica y funcion de valor. El nombre "poca" apunta a una variante o configuracion propia del autor, pero no hay documentacion al respecto en la informacion disponible.

Tampoco se detallan el numero de pasos de entrenamiento, el tamano del dataset de experiencias, la composicion de recompensas ni si hubo tecnicas adicionales como self-play, curricula o imitacion. El repositorio incluye trazas de TensorBoard (tag `tensorboard`), lo que sugiere que el autor registro curvas de entrenamiento, aunque no se aportan cifras en la model card. Se incluye instrucciones para reanudar el entrenamiento con `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (futbol 2v2).
- Toma de decisiones por paso a partir de observaciones vectoriales/visuales del entorno.
- Comportamiento cooperativo y competitivo derivado del entrenamiento multiagente.
- Exportacion a `.onnx` para inferencia fuera del entrenador (Unity Barracuda, ONNX Runtime).
- Visualizacion interactiva en el navegador mediante el visor de agentes de Hugging Face (seccion `unity`).
- No dispone de generacion de texto, codigo, vision general, tool calling ni modo de razonamiento.

## Casos de uso

- Evaluacion de politicas en SoccerTwos: cargar el fichero `.onnx` en el entorno oficial para medir la tasa de victorias frente a agentes heuristicos o frente a otras politicas publicadas.
- Baseline para experimentos de RL multiagente: usar este agente como oponente fijo mientras se entrena una politica nueva con self-play, lo que permite medir progreso de forma consistente.
- Reproduccion de entrenamientos: reanudar el entrenamiento con `mlagents-learn --resume` para estudiar la sensibilidad a hiperparametros o continuar el aprendizaje desde este punto de control.
- Docencia y demos de ML-Agents: el visor web de Hugging Face permite mostrar un agente jugando sin instalar Unity, util en cursos introductorios de refuerzo.
- Integracion en simulaciones Unity propias: exportar la politica a ONNX e integrarla en un proyecto con Unity Inference Engine (Barracuda) para prototipar comportamientos de agentes en escenarios derivados de SoccerTwos.
- Analisis de curvas de entrenamiento: las trazas de TensorBoard del repositorio permiten estudiar convergencia, varianza de recompensa y estabilidad del algoritmo empleado.
- Pruebas de infraestructura de despliegue de agentes: verificar pipelines de carga de modelos ML-Agents desde el Hub, incluyendo resolucion de ficheros `.nn`/`.onnx` y metadatos asociados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasa de victorias, recompensa media por episodio ni comparaciones con otras politicas.

## Requisitos de hardware

- Inferencia en el entorno SoccerTwos: al tratarse de una politica de ML-Agents de tamano reducido (repositorio de 0,1 GB, que incluye pesos y artefactos de entrenamiento), la inferencia cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; para el entrenamiento completo con ML-Agents se suele requerir una GPU con soporte CUDA (por ejemplo, RTX 3060 o superior), aunque no hay datos del autor.
- Cabe en GPU consumer: si, cualquier GPU moderna e incluso CPU para inferencia.
- Opciones de despliegue: Unity ML-Agents (entrenador y runtime), Unity Inference Engine/Barracuda con el `.onnx`, ONNX Runtime y el visor web de agentes de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| ITRolf/poca-SoccerTwos | SoccerTwos (ML-Agents) | `.nn` / `.onnx` | No disponible | Hugging Face |
| Agentes SoccerTwos de la organizacion `unity` en Hugging Face | SoccerTwos (ML-Agents) | `.nn` / `.onnx` | No disponible en la informacion consultada | Hugging Face |
| Politicas PPO de referencia del repositorio ML-Agents | Varios entornos de ejemplo | `.nn` | Licencia del repositorio ML-Agents (no verificada aqui) | GitHub de Unity ML-Agents |

No se dispone de datos de rendimiento comparado entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No hay licencia declarada: no se puede asumir permiso de uso comercial ni redistribucion; conviene contactar con el autor antes de reutilizarlo en productos.
- La model card no documenta arquitectura, hiperparametros ni resultados, por lo que la reproducibilidad es limitada.
- El agente esta especializado exclusivamente en SoccerTwos; no generaliza a otros entornos sin reentrenamiento.
- El algoritmo exacto (el prefijo "poca" no se explica) y el numero de pasos de entrenamiento son desconocidos, lo que impide evaluar si la politica ha convergido.
- Riesgo de sobreajuste a la configuracion concreta del entorno (parametros fisicos, recompensas y version de ML-Agents) usada durante el entrenamiento.
- No se han publicado evaluaciones cuantitativas (tasa de victorias, recompensa media), por lo que su calidad frente a otros agentes es desconocida.
- El repositorio no registra descargas ni "likes", lo que reduce la evidencia externa sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITRolf/poca-SoccerTwos
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto del curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organizacion `unity` en Hugging Face (visor de agentes): https://huggingface.co/unity
