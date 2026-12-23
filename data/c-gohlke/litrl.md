# c-gohlke/LitRL

## Resumen

LitRL es un repositorio de modelos de aprendizaje por refuerzo (reinforcement learning) entrenados con LitRL, una implementación de algoritmos de RL sobre PyTorch Lightning y TorchRL. Lo mantiene el usuario c-gohlke y no se trata de un modelo de lenguaje, sino de una colección de agentes entrenados para entornos concretos de control y juegos: CartPole-v1, LunarLander-v2 y ConnectFour-v3.

El repositorio agrupa los resultados de cada ejecución de entrenamiento en carpetas organizadas por entorno, algoritmo y run id, e incluye los pesos en formato ONNX (y en algún caso PyTorch `.pt`), la configuración de entrenamiento, grabaciones del agente (`demo.gif`, `demo.mp4`) y los logs de MLflow. Su relevancia es práctica para quien quiera reproducir o reutilizar agentes de RL ya entrenados y comparar algoritmos (SAC, MaSac, AlphaGo) en entornos estándar.

El tamaño del repositorio es de aproximadamente 0,1 GB, la licencia es MIT y la librería declarada es `litrl`. No hay información sobre idiomas, arquitectura de red detallada ni parámetros, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agentes de aprendizaje por refuerzo; redes neuronales implementadas con PyTorch Lightning y TorchRL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) y PyTorch (`model.pt`) |

## Arquitectura y entrenamiento

Los agentes se entrenan con LitRL, una implementación de algoritmos de reinforcement learning construida sobre PyTorch Lightning y TorchRL. El repositorio documenta cuatro combinaciones de entorno y algoritmo: CartPole-v1 con SAC (`model.onnx`), LunarLander-v2 con SAC (`model.onnx`), ConnectFour-v3 con MaSac (`model.onnx`) y ConnectFour-v3 con AlphaGo (`model.pt`).

Cada ejecución de entrenamiento se almacena en `models/<environment>/<algorithm>/<run id>/` e incluye el fichero del modelo, la configuración usada durante el entrenamiento y, en la mayoría de los casos, una grabación del agente (`demo.gif`, `demo.mp4`) y los logs de MLflow (`mlruns/`). Los ficheros `results.yaml` a nivel de entorno y de algoritmo registran la mejor puntuación de cada algoritmo y de cada run, respectivamente. No se dispone de detalles sobre hiperparámetros, número de pasos de entrenamiento, composición de datos ni técnicas de optimización adicionales.

## Capacidades

- Control de entornos clásicos de RL: CartPole-v1 y LunarLander-v2 mediante el algoritmo SAC.
- Juego de Connect Four (ConnectFour-v3) mediante los algoritmos MaSac y AlphaGo.
- Exportación de políticas a ONNX para inferencia portable, además de pesos en PyTorch.
- Reproducción y comparación de ejecuciones mediante ficheros `results.yaml` y logs de MLflow.
- Grabación de demostraciones del agente en vídeo/GIF para inspección cualitativa.
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de algoritmos de RL: comparar SAC, MaSac y AlphaGo en los entornos incluidos usando los `results.yaml` para seleccionar la mejor ejecución por algoritmo y entorno.
- Integración de políticas entrenadas en aplicaciones externas: cargar `model.onnx` con ONNX Runtime para ejecutar la política de CartPole o LunarLander sin dependencia de PyTorch.
- Demostraciones interactivas de Connect Four: el repositorio enlaza una demo en Hugging Face Spaces donde se puede jugar contra los agentes entrenados.
- Reproducción de experimentos: reentrenar con `pip install "litrl[torchrl]"` y comparar los nuevos resultados con los runs existentes mediante MLflow.
- Docencia y prototipado en RL: usar los agentes y sus configuraciones como referencia para entender la implementación de SAC y AlphaGo sobre PyTorch Lightning.
- Análisis cualitativo de políticas: revisar los `demo.gif`/`demo.mp4` para inspeccionar el comportamiento del agente antes de desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio almacena las mejores puntuaciones por algoritmo y por ejecución en ficheros `results.yaml`, pero no se proporcionan los valores concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los entornos (CartPole, LunarLander, Connect Four) y los modelos asociados son pequeños y previsiblemente ejecutables en CPU, pero no se especifican requisitos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tipo de tarea y el tamaño del repositorio (0,1 GB), es esperable que funcione en hardware modesto, aunque no se confirma en la documentación.
- Opciones de despliegue: ONNX Runtime para los ficheros `model.onnx`; PyTorch para `model.pt`; el propio paquete `litrl` para entrenamiento e inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto, generación ni tareas lingüísticas.
- Las políticas están especializadas en entornos concretos (CartPole-v1, LunarLander-v2, ConnectFour-v3) y no generalizan a otros dominios sin reentrenamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo.
- La licencia MIT permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright y la licencia.
- El repositorio agrupa múltiples runs de entrenamiento; es necesario seleccionar explícitamente el algoritmo y el run id adecuados, ya que no existe un único modelo "principal".
- No se especifican métricas de rendimiento ni requisitos de hardware, por lo que la idoneidad para producción debe validarse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/c-gohlke/LitRL
- Paquete LitRL en PyPI: https://pypi.org/project/litrl/
- Demo de Connect Four: https://c-gohlke-litrl-demo-frontend.hf.space/folder/ConnectFour
