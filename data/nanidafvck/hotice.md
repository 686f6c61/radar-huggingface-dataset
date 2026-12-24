# nanidafvck/HOTICE

## Resumen

HOTICE (Whole-Body Humanoid Object Transportation in Cluttered Environments) es un conjunto de checkpoints y escenas para el entrenamiento por refuerzo de politicas de control de cuerpo completo en robots humanoides, orientado al transporte de objetos en entornos con obstaculos. Lo publica el autor `nanidafvck` en Hugging Face, aunque el paper asociado (arXiv:2609.25363) esta firmado por Toan Nguyen, Weiduo Yuan, Siheng Zhao, Yue Wang y Daniel Seita, con codigo en el repositorio GitHub de Toan Nguyen.

No es un modelo de lenguaje: el pipeline declarado es `reinforcement-learning` y el contenido del repositorio son artefactos de simulacion (politica estudiante generalista, 75 politicas profesor y 75 escenas de entrenamiento con campos potenciales) para MuJoCo. Su relevancia radica en que aborda una tarea de locomanipulacion compleja (transporte de objetos con todo el cuerpo en entornos congestionados) mediante destilacion de politicas profesor-especialista en una unica politica estudiante generalista.

El repositorio ocupa 0,6 GB y se distribuye en dos archivos comprimidos (`hotice_checkpoints.zip` y `hotice_scenes.zip`) que deben descomprimirse en la raiz del repositorio de codigo. No se proporciona informacion sobre arquitectura de red, numero de parametros ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de control para RL; tipo de red no especificado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos ZIP con checkpoints de RL y escenas MuJoCo (extension concreta de los checkpoints no disponible) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal de las politicas. Lo que si se deduce del contenido del repositorio es un esquema de entrenamiento por refuerzo con destilacion profesor-estudiante: se entrenan 75 politicas profesor, una por cada escena de entrenamiento, y a partir de ellas se obtiene una politica estudiante generalista. Las 75 escenas incluyen campos potenciales (potential fields) definidos en `data/assets/`, lo que sugiere que la recompensa o la guia de navegacion se apoya en campos de potencial para sortear obstaculos.

El repositorio tambien incluye estados de pre-recorrido (`data/logs/` y `data/warmstart/`), es decir, datos de inicializacion o calentamiento para arrancar el entrenamiento o la evaluacion desde configuraciones ya validas. El simulador empleado es MuJoCo, segun las etiquetas del repositorio. No se especifica el numero de pasos de entrenamiento, el algoritmo de RL concreto (PPO, SAC, etc.), ni la composicion de los datos.

## Capacidades

- Control de locomanipulacion de cuerpo completo en un robot humanoide simulado en MuJoCo.
- Transporte de objetos en entornos con obstaculos (cluttered environments), segun el titulo del trabajo.
- Politica estudiante generalista que agrega el comportamiento de 75 politicas profesor especializadas por escena.
- Navegacion guiada por campos potenciales en las 75 escenas de entrenamiento.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision ni capacidades multilingues: no es un modelo de lenguaje.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Investigacion en locomanipulacion humanoide: usar los checkpoints como linea base reproducible para comparar nuevos algoritmos de RL en la tarea de transporte de objetos con cuerpo completo, aprovechando las 75 escenas y sus campos potenciales.
- Destilacion profesor-estudiante: reutilizar las 75 politicas profesor como oraculo para entrenar o evaluar politicas generalistas propias, midiendo la brecha entre especialista y generalista.
- Evaluacion de robustez en entornos congestionados: ejecutar la politica estudiante en las escenas provistas para medir tasas de exito y colisiones antes de transferir a otro simulador o a hardware.
- Desarrollo de planificadores jerarquicos: combinar la politica de bajo nivel con un planificador de alto nivel que module los campos potenciales para tareas de transporte especificas.
- Generacion de datos sinteticos de demostracion: los estados de pre-recorrido (`data/warmstart/`) y los logs pueden servir para inicializar rollouts y construir datasets de imitacion.
- Benchmark interno de simulacion: emplear el conjunto como suite de evaluacion estandarizada para politicas humanoides de terceros, dado que las escenas y los profesores estan publicados bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,6 GB) incluye 76 politicas y 75 escenas, por lo que el checkpoint individual de la politica estudiante es previsiblemente pequeno, pero no se especifica.
- GPU recomendadas: no disponible. Al tratarse de inferencia de politicas de RL en MuJoCo, la evaluacion suele ejecutarse en CPU o en GPU consumer, pero la model card no lo confirma.
- Cabe en GPU consumer: no disponible de forma explicita; el entrenamiento de RL con MuJoCo suele requerir GPU para el simulador vectorizado, pero no se detalla.
- Opciones de despliegue: el flujo indicado es descomprimir los ZIP en la raiz del repositorio de codigo (https://github.com/toannguyen1904/HOTICE) y ejecutar los scripts alli incluidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas humanoides de cuerpo completo para transporte de objetos en entornos congestionados). No disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal: no debe evaluarse con criterios de LLM (contexto, idiomas, cuantizacion).
- La model card no documenta arquitectura de red, numero de parametros, algoritmo de RL ni hiperparametros, lo que dificulta la reproducibilidad del entrenamiento.
- El rendimiento solo esta validado, segun la informacion disponible, en simulacion MuJoCo; no hay evidencia de transferencia a hardware real.
- La politica estudiante generalista puede degradarse respecto a las politicas profesor en escenas fuera de la distribucion de las 75 escenas de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no obstante, el codigo y los datos asociados pueden tener terminos adicionales que deben revisarse en el repositorio GitHub.
- El paper asociado tiene fecha de 2026 y el repositorio se creo en diciembre de 2026; conviene verificar la vigencia de los enlaces y la disponibilidad del codigo antes de depender de ellos.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/nanidafvck/HOTICE
- Paper (arXiv): https://arxiv.org/abs/2609.25363
- Website del proyecto: https://toannguyen1904.github.io/hotice
- Codigo: https://github.com/toannguyen1904/HOTICE
