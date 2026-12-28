# c-gohlke/LitRL

## Resumen

LitRL es un repositorio de agentes de aprendizaje por refuerzo (reinforcement learning) entrenados con LitRL, una implementacion de algoritmos de RL sobre PyTorch Lightning y TorchRL. Lo mantiene el usuario c-gohlke y agrupa los resultados de cada ejecucion de entrenamiento en carpetas independientes, de modo que cada run almacena su checkpoint, configuraciones, video de evaluacion y registros de MLflow.

El repositorio no contiene un modelo de lenguaje, sino politicas y funciones de valor entrenadas para entornos de control clasicos y juegos: CartPole-v1 y LunarLander-v3 con el algoritmo SAC, y ConnectFour-v3 con los algoritmos MaSac y AlphaGo. Su interes practico radica en servir como suite reproducible y comparable de agentes de RL, con artefactos listos para inspeccionar y un demo de Connect Four para jugar contra los agentes desde el navegador.

La licencia es MIT, el repositorio ocupa 3,3 GB y se actualiza con regularidad (ultima actualizacion el 28 de diciembre de 2026). No hay informacion de idiomas ni de contextos, porque no aplica a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas y funciones de valor en PyTorch (Lightning + TorchRL); no es un transformer |
| Parametros totales | No disponible (varia por entorno y run) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entornos de RL) |
| Tipos de cuantizacion | No disponible; exportacion a ONNX segun tags del repositorio |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch); `model_config.yaml`, `env_config.yaml`, `video.gif`, `video.mp4`, `mlruns/` |

## Arquitectura y entrenamiento

Cada run de entrenamiento genera una carpeta con el checkpoint (`model.pt`) y las configuraciones de modelo y entorno, lo que permite reconstruir el agente y reproducir la evaluacion. Los algoritmos disponibles segun la tabla del autor son SAC para CartPole-v1 y LunarLander-v3, y MaSac y AlphaGo para ConnectFour-v3. La libreria base es LitRL, publicada en PyPI, que combina PyTorch Lightning para el bucle de entrenamiento con TorchRL para los entornos y utilidades de RL.

El repositorio estructura los resultados en `models/<entorno>/results.yaml` (mejor puntuacion por algoritmo), `models/<entorno>/<algoritmo>/results.yaml` (mejor puntuacion por run) y la carpeta concreta del run. No se detallan en la informacion disponible el numero de pasos de entrenamiento, los hiperparametros ni la composicion de datos, mas alla de la propia configuracion almacenada por run. Los tags mencionan trophy de exportacion ONNX, aunque la model card solo describe checkpoints `.pt`.

## Capacidades

- Control de politicas discretas en entornos Gym/Gymnasium: CartPole-v1, LunarLander-v3 y ConnectFour-v3.
- Algoritmos RL implementados: SAC, MaSac y AlphaGo (segun tabla del autor).
- Reproducibilidad de runs mediante configuraciones `model_config.yaml` y `env_config.yaml`.
- Registro de metricas de entrenamiento en `mlruns/` (compatible con MLflow).
- Evaluacion visual del agente con `video.gif` y `video.mp4` por run.
- Carga programatica del mejor checkpoint con `litrl.common.load` (`best_run_id` y `load`).
- Juego interactivo contra los agentes de Connect Four via demo web.
- No soporta generacion de texto, razonamiento simbolico general, vision, tool calling ni conversacion multilingue.

## Casos de uso

- Reproduccion de experimentos de RL: cada run incluye configuraciones y logs MLflow, lo que permite reproducir un agente SAC en CartPole con la misma configuracion exacta.
- Ensenanza de RL en cursos y talleres: los entornos CartPole y LunarLander son de referencia; el repositorio ofrece checkpoints y videos ya entrenados para ilustrar el comportamiento de SAC.
- Comparacion de algoritmos en Connect Four: los dos algoritmos disponibles (MaSac y AlphaGo) se evaluan sobre el mismo entorno, permitiendo contrastar politicas directamente con las puntuaciones en `results.yaml`.
- Investigacion sobre agentes de juego en tablero: el entorno ConnectFour-v3 sirve como banco de pruebas para variantes de busqueda y self-play.
- Integracion como baseline en pipelines de RL: cargando el mejor run con `load(GymId.CARTPOLE, ModelId.SAC, best_run_id(...))` se obtiene un punto de partida para comparar nuevos entrenamientos.
- Demostracion interactiva en web: el demo de Connect Four en Hugging Face Spaces permite que usuarios no tecnicos jueguen contra los agentes.
- Registro de resultados de entrenamiento en un repositorio de modelos gestionado por carpetas, inmutable por run, util para trazabilidad de experimentos.

## Benchmarks y rendimiento

La model card solo indica que los archivos `results.yaml` contienen la mejor puntuacion de cada algoritmo y de cada run. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Entorno | Algoritmo | Puntuacion |
|---|---|---|
| CartPole-v1 | SAC | No disponible en la model card (consulta `models/CartPole-v1/results.yaml`) |
| LunarLander-v3 | SAC | No disponible en la model card (consulta `models/LunarLander-v3/results.yaml`) |
| ConnectFour-v3 | MaSac | No disponible en la model card (consulta `models/ConnectFour-v3/results.yaml`) |
| ConnectFour-v3 | AlphaGo | No disponible en la model card (consulta `models/ConnectFour-v3/results.yaml`) |

## Requisitos de hardware

- Vram estimada: no disponible. Los agentes para CartPole, LunarLander y Connect Four son pequenos (MLP o CNN ligeras), por lo que la inferencia puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA puede acelerar el entrenamiento con PyTorch Lightning.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los entornos (verificar tamano de `model.pt` por run).
- Opciones de despliegue: PyTorch (checkpoints `.pt`), exportacion a ONNX segun los tags, y ejecucion via la demo web de Hugging Face Spaces.
- Latencia y throughput: no disponibles.
- Espacio en disco: el repositorio completo ocupa 3,3 GB, por lo que conviene descargar runs individuales en lugar del conjunto entero.

## Comparativa con modelos similares

| Modelo / proyecto | Tipo | Entornos | Licencia | Disponibilidad |
|---|---|---|---|---|
| LitRL (este repo) | Suite de agentes RL con PyTorch Lightning y TorchRL | CartPole-v1, LunarLander-v3, ConnectFour-v3 | MIT | Hugging Face + `pip install litrl` |
| Stable-Baselines3 | Libreria de algoritmos RL | Amplio conjunto de entornos Gym | MIT | PyPI, documentacion y zoo de modelos |
| CleanRL | Implementaciones de un solo archivo | Varios entornos Atari/MuJoCo/Gym | MIT | GitHub y Hugging Face (wandb) |
| RL Zoo de SB3 | Checkpoints preentrenados de SB3 | Varios entornos | MIT | Hugging Face |

LitRL se distingue por exponer los runs directamente como carpetas en un repositorio de Hugging Face con videos y logs, mientras que SB3 y CleanRL se centran en el codigo de los algoritmos y los zoo ofrecen checkpoints sin tanto detalle por run.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no acepta prompts, no generara texto y no tiene ventana de contexto; la aplicacion de `Longitud de contexto` no tiene sentido aqui.
- No hay fichas de idioma ni datos de sesgo, porque no se procesa lenguaje natural.
- Riesgo de sobreajuste a los entornos concretos: los checkpoints estan entrenados para CartPole-v1, LunarLander-v3 y ConnectFour-v3 y pueden no transferirse a variantes.
- Tamano del repositorio: 3,3 GB acumulados; descargar la totalidad puede ser costoso si solo se necesita un run.
- Trazabilidad limitada: la model card no incluye metricas ni hiperparametros; hay que bucear en `results.yaml` y `mlruns/` de cada run.
- Licencia MIT: permite uso comercial y modificaciones, pero no ofrece ninguna garantia.
- Los tags afirman exportacion ONNX, aunque la documentacion solo describe checkpoints `.pt`; comprobar el contenido de cada run antes de asumir artefactos ONNX.
- La demo publica de Hugging Face Spaces puede estar caida o limitada por cuotas de la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c-gohlke/LitRL
- Demo de Connect Four: https://c-gohlke-litrl-demo-frontend.hf.space/folder/ConnectFour
- Paquete LitRL en PyPI: https://pypi.org/project/litrl/
- Repositorio de GitHub de LitRL: no disponible en la informacion proporcionada
