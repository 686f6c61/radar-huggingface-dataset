# alexhegit/microduck-heist-stopgo-rocm

## Resumen

`microduck-heist-stopgo-rocm` es una politica de control para el robot caminante Microduck, desarrollada por el usuario alexhegit y publicada en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje: es un controlador neuronal entrenado con aprendizaje por refuerzo (PPO) que traduce 61 observaciones del entorno en 14 objetivos de posicion articular, ejecutandose a 50 Hz. Su proposito es resolver la prueba `sock-heist-6m` de la Microduck Arena, una competicion de robots caminantes organizada por Pollen Robotics.

La variante `heist-stopgo-rocm` corresponde a la configuracion `heist_race_v4` sobre ROCm: reanuda la marcha `race_v2` dentro de su propia tarea de carrera e incorpora comandos de parada y avance (stop/go). Segun la model card, registra un tiempo local de 9,670 s con una tasa de exito de 5 sobre 5 en dicha tarea. El modelo se distribuye en formato ONNX y fue entrenado con MuJoCo mediante el framework `microduck_rl_unilab` sobre una GPU AMD con ROCm.

Es relevante en el nicho de robotica de bajo coste y aprendizaje por refuerzo reproducible: demuestra un flujo de entrenamiento completo en hardware AMD (ROCm) en lugar de CUDA, y publica el artefacto de inferencia listo para desplegar en el simulador o en el robot fisico. El repositorio es de tamano practicamente nulo (0,0 GB registrados) y no cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para control robotico (entrenada con PPO); topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 valores por paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica (modelo de control robotico, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red (numero de capas, unidades ocultas ni funcion de activacion). Lo que si se especifica es el contrato de entrada/salida: 61 observaciones de entrada y 14 objetivos de posicion articular de salida, evaluados a 50 Hz. El entrenamiento se realizo con Proximal Policy Optimization (PPO) en el simulador fisico MuJoCo, usando el repositorio `microduck_rl_unilab` de rocPAI-Forge, y se ejecuto sobre una GPU AMD con ROCm.

La variante `heist_race_v4` parte de la marcha `race_v2` y la reanuda dentro de su propia tarea de carrera, anadiendo comandos de parada y avance (stop/go). No se documentan en la informacion disponible el numero de pasos de entrenamiento, el volumen de datos de simulacion, el uso de recompensas especificas ni tecnicas de curriculum o domain randomization. Tampoco se indica si hubo destilacion o ajuste posterior.

## Capacidades

- Locomocion bípeda/robotica del Microduck: genera 14 objetivos de posicion articular a partir de 61 observaciones a 50 Hz.
- Ejecucion de la tarea `sock-heist-6m` de la Microduck Arena (carrera con obstaculos y objetivos tipo heist).
- Soporte de comandos de parada y avance (stop/go) integrados en la politica.
- Reanudacion de la marcha `race_v2` dentro de la tarea de carrera.
- Inferencia en formato ONNX, apta para ejecucion en tiempo real fuera de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un controlador de bajo nivel.

## Casos de uso

- Competicion en la Microduck Arena: la politica esta disenada especificamente para el evento `sock-heist-6m`; se cargaria el ONNX en el entorno de evaluacion y se ejecutaria a 50 Hz para completar el recorrido con paradas y reanudaciones.
- Despliegue en el robot fisico Microduck: al ser un artefacto ONNX de inferencia, puede ejecutarse en el ordenador de control o en un companion computer conectado al robot para generar consignas articulares en tiempo real.
- Investigacion en aprendizaje por refuerzo con ROCm: sirve como referencia reproducible de un pipeline PPO-MuJoCo entrenado en GPU AMD, util para validar toolchains ROCm frente a CUDA.
- Benchmark de controladores de locomotion: permite comparar tiempos y tasas de exito (9,670 s, 5/5) frente a otras politicas de la misma arena.
- Base para fine-tuning de nuevas tareas: al estar entrenado sobre `race_v2`, puede reutilizarse como inicializacion para variantes con comandos adicionales o nuevos recorridos.
- Docencia y prototipado en robotica de bajo coste: el modelo y el framework asociado permiten montar un laboratorio de RL robotico con hardware asequible y simulador open source.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tarea | heist_race_v4 (race_v2 con stop/go) |
| Tiempo local | 9,670 s |
| Tasa de exito | 5/5 |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de control robotico.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la red es de baja dimension (61 entradas, 14 salidas), por lo que la huella de memoria es minima.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; el entrenamiento se realizo en una GPU AMD con ROCm, aunque no se especifica el modelo concreto.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el reducido tamano de la politica.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), con posible exportacion a otros runtimes; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la unica referencia temporal es la frecuencia de control de 50 Hz exigida por el entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-heist-stopgo-rocm | Politica RL (PPO) para Microduck | 61 obs / 14 acciones a 50 Hz | Apache 2.0 | Hugging Face (ONNX) |
| Otras politicas de la Microduck Arena | Politicas RL para el mismo robot | Variable segun participante | Variable | Hugging Face Spaces |
| Politicas de locomotion genericas (p. ej. MuJoCo Playground) | Controladores RL | Variable | Variable | Repositorios open source |

No se dispone de datos publicados de modelos comparables concretos (parametros, contexto o rendimiento) en la informacion proporcionada; la comparacion se limita a la categoria y al contrato de entrada/salida.

## Limitaciones y advertencias

- Modelo de control robotico, no de lenguaje: no procesa texto, no razona y no admite prompts.
- Entrenado para una tarea y un robot concretos (`sock-heist-6m` en Microduck); su generalizacion a otros entornos o morfologias no esta documentada.
- La model card no detalla la topologia, el numero de parametros ni el proceso de entrenamiento, lo que dificulta la reproducibilidad y la auditoria tecnica.
- Riesgo de fallo en el robot fisico: al ser una politica entrenada en simulacion, puede sufrir la brecha sim2real; no se documentan tecnicas de domain randomization.
- Sin datos de sesgos, alucinacion o limitaciones de idioma aplicables; esos criterios no corresponden a este tipo de artefacto.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no se ofrece garantia alguna sobre el comportamiento del modelo.
- Repositorio sin descargas ni likes y de creacion reciente (2026-12-06): no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-heist-stopgo-rocm
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento microduck_rl_unilab: https://github.com/rocPAI-Forge/microduck_rl_unilab
