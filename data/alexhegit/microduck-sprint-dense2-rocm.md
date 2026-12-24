# alexhegit/microduck-sprint-dense2-rocm

## Resumen

`sprint-dense2-rocm` es una politica de control para el robot caminante Microduck, un cuadrupedo miniaturizado, desarrollada por el usuario `alexhegit` y presentada en el evento `sprint-2m` de la Microduck Arena. El modelo resuelve el problema de locomocion: recibe un vector de 61 observaciones y produce 14 objetivos de posicion articular a 50 Hz, lo que permite controlar las articulaciones del robot en tiempo real.

La politica se ha entrenado con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo usando el framework `microduck_rl_unilab`, y se ha ejecutado el entrenamiento en una GPU AMD con ROCm. Es relevante porque demuestra que el entrenamiento de politicas de robotica con RL es viable fuera del ecosistema NVIDIA, y porque expone el modelo en formato ONNX para despliegue directo sobre el robot.

La ficha se basa unicamente en la informacion publicada en el repositorio de Hugging Face: no hay pesos visibles en el repo (tamano 0,0 GB), ni datos de arquitectura, parametros o benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

Datos adicionales de interfaz: 61 entradas de observacion, 14 salidas de objetivos de posicion articular, frecuencia de control de 50 Hz.

## Arquitectura y entrenamiento

El modelo es una politica de control para robotica, entrenada mediante aprendizaje por refuerzo con el algoritmo PPO en el simulador MuJoCo, a traves del framework `microduck_rl_unilab`. La interfaz con el entorno es fija: 61 observaciones de entrada y 14 objetivos de posicion articular de salida, evaluados a 50 Hz. La arquitectura concreta de la red (numero de capas, dimensiones, si es de tipo MLP o recurrente) no se detalla en la model card.

El entrenamiento se ejecuto en una GPU AMD con ROCm, lo que constituye la caracteristica diferencial declarada en el nombre del modelo (`rocm`). No se especifica el numero de pasos de entrenamiento, la composicion del dataset (al ser RL, no hay dataset supervisado), ni si se aplicaron tecnicas de regularizacion o dominios de aleatorizacion. El modelo se exporta en ONNX, lo que permite inferencia portable en el robot.

## Capacidades

- Control de locomocion de un robot caminante cuadrupedo: genera 14 comandos de posicion articular a partir de 61 observaciones.
- Ejecucion a 50 Hz, compatible con bucles de control de bajo nivel en tiempo real.
- Inferencia mediante ONNX, portable a distintos runtimes (ONNX Runtime, etc.).
- Participacion en el evento `sprint-2m` de la Microduck Arena, orientado a por ejemplo.

## Casos de uso

- Locomocion autonoma del robot Microduck en simulacion y en hardware real: la politica se ejecuta a 50 Hz y traduce observaciones del estado del robot en objetivos articulares, adecuada para bucles de control de bajo nivel.
- Validacion de pipelines de entrenamiento en GPU AMD ROCm: el modelo sirve como referencia reproducible de un flujo PPO + MuJoCo sobre ROCm, util para equipos que no disponen de GPU NVIDIA.
- Integracion en el evento Microduck Arena (`sprint-2m`): la politica esta disenada para cumplir la interfaz del evento (61 observaciones, 14 salidas, 50 Hz) y puede desplegarse como participante.
- Despliegue embebido con ONNX: al exportarse en ONNX, puede cargarse en runtimes ligeros dentro del ordenador a bordo del robot sin dependencias de PyTorch.
- Baseline para comparacion de politicas: sirve como referencia para comparar variantes (por ejemplo, la variante `dense2`) en cuanto a comportamiento de marcha y velocidad.
- Investigacion en sim-a-real para robotica de bajo coste: permite estudiar transferencia de politicas entrenadas en MuJoCo a un robot fisico de reducidas dimensiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de recompensa, velocidad alcanzada, tasa de exito por ejemplo ni comparativas frente a otras politicas del evento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una politica de control con 61 entradas y 14 salidas, el consumo esperado es minimo (unos pocos MB), aunque no hay datos publicados de arquitectura para confirmarlo.
- GPU recomendadas: no disponible; el entrenamiento se realizo en GPU AMD ROCm, pero no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: probable (red de control muy pequena), aunque no confirmado por datos publicados.
- Opciones de despliegue: ONNX Runtime; no consta soporte oficial de vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de robotica).
- Latencia y throughput: el modelo debe operar a 50 Hz (20 ms por ciclo); no hay mediciones publicadas de latencia real en el robot.

## Comparativa con modelos similares

No disponible. No se han publicado comparativas con otras politicas del mismo evento `sprint-2m` ni con alternativas del framework `microduck_rl_unilab`.

## Limitaciones y advertencias

- El repositorio declara un tamano de 0,0 GB; no hay pesos ONNX descargables en la informacion disponible, por lo que el modelo no es ejecutable tal cual esta publicado.
- No se documenta la arquitectura de la red ni el numero de parametros, lo que impide reproducir o auditar la politica.
- Entrenado y evaluado en simulacion (MuJoCo); no hay evidencia publicada de transferencia al robot fisico.
- Al ser una politica entrenada para el evento `sprint-2m`, su comportamiento puede no generalizar a otras tareas de locomocion ni a variaciones del robot.
- No es un modelo de lenguaje: no soporta texto, codigo, vision, tool calling ni agentes; cualquier uso fuera del control de Microduck carece de sentido.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- Tasa de descargas y likes cero en el momento de la consulta: no hay evidencia de uso por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-dense2-rocm
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
