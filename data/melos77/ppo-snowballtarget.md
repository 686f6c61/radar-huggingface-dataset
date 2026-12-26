# melos77/ppo-SnowballTarget

## Resumen

PPO-SnowballTarget es un agente de aprendizaje por refuerzo profundo entrenado con Unity ML-Agents para el entorno SnowballTarget, en el que un oso debe acertar objetivos lanzando bolas de nieve (un punto por impacto). Lo publica el usuario melos77 en Hugging Face como artefacto derivado del curso Deep RL de Hugging Face (Unidad 5) y se distribuye como politica PPO en formato ONNX lista para cargar en un entorno Unity o en el Space de demostracion.

El modelo resuelve una tarea de control discreto con recompensa escasa y episodica: el agente observa el estado del entorno (posicion, direccion y caracteristicas del objetivo) y emite una accion discreta de apuntado/lanzamiento. Es relevante como referencia reproducible de entrenamiento PPO con hiperparametros concretos y como ejemplo minimo de despliegue de politicas de ML-Agents en el navegador mediante ONNX.

No es un modelo de lenguaje ni de proposito general: no dispone de parametros de transformer, ventana de contexto, tokenizador ni capacidades de generacion de texto. Toda la informacion disponible se limita a la configuracion de entrenamiento y a la metrica de recompensa media declarada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica PPO con red MLP (hidden_units = 256) sobre observaciones y acciones discretas de Unity ML-Agents |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; agente de RL) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX sin cuantizacion declarada) |
| Idiomas soportados | no aplicable (agente de RL; no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (SnowballTarget.onnx) |
| Libreria / framework | ml-agents (Unity ML-Agents) |
| Entorno de entrenamiento | SnowballTarget |
| Algoritmo | PPO |

## Arquitectura y entrenamiento

El agente utiliza el algoritmo PPO (Proximal Policy Optimization) implementado en Unity ML-Agents, con una red neuronal de politicas y valores de tipo perceptron multicapa de 256 unidades ocultas (hidden_units = 256). La politica mapea observaciones del entorno SnowballTarget a acciones discretas de lanzamiento y apuntado, y se exporta a ONNX para su ejecucion en inference sin depender de PyTorch.

Los hiperparametros declarados por el autor son: max_steps = 200000, learning_rate = 0.0003, gamma = 0.99, epsilon = 0.2, beta = 0.005 y hidden_units = 256. La evaluacion se realizo sobre 100 rondas tomando siempre la accion mas probable (politica determinista), obteniendo una recompensa media de 25.89 +/- 3.52. No se documentan detalles sobre composicion de episodios, tecnicas de recompensa (reward shaping), curriculum, ni si se aplico entrenamiento adicional o ajuste fino tras el bucle PPO estandar.

## Capacidades

- Control discreto de un agente en el entorno Unity SnowballTarget: apuntar y lanzar bolas de nieve para impactar objetivos.
- Inferencia determinista tomando la accion de mayor probabilidad, con recompensa media medida de 25.89 +/- 3.52 sobre 100 rondas.
- Exportacion a ONNX, lo que permite ejecutar la politica en Unity con Barracuda/Sentis, en el Space de demostracion de Hugging Face o con el runtime de ONNX.
- Compatibilidad con el ecosistema Unity ML-Agents (carga como modelo entrenado dentro de un proyecto Unity).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, soporte de agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Demostracion reproducible de PPO: sirve como ejemplo practico de entrenamiento y evaluacion de PPO en un entorno de Unity, con hiperparametros y metrica declarados, para comparar con otros agentes del curso Deep RL.
- Despliegue interactivo en navegador: el ONNX se puede cargar en el Space ThomasSimonini/ML-Agents-SnowballTarget seleccionando melos77/ppo-SnowballTarget, lo que permite visualizar la politica sin levantar infraestructura local.
- Linea base en investigacion de RL: util como baseline de recompensa media (25.89 +/- 3.52) frente a otros algoritmos (SAC, A2C, PPO con otras redes) sobre el mismo entorno SnowballTarget.
- Integracion en proyectos Unity: el ONNX se puede incorporar como modelo entrenado en un proyecto ML-Agents para reproducir el comportamiento del oso en el entorno original.
- Docencia y formacion: ejemplo minimo de pipeline completo (configuracion PPO, entrenamiento con max_steps = 200000, exportacion ONNX y evaluacion determinista sobre 100 rondas) para explicar el ciclo de vida de un agente de RL.
- Pruebas de inferencia ONNX: el archivo permite validar cargadores ONNX y runtimes (onnxruntime, Barracuda/Sentis) con un modelo pequeno y sin dependencias de red de lenguaje.
- Comparacion de politicas deterministas frente a estocasticas: la evaluacion tomando la accion mas probable permite estudiar la diferencia entre muestreo y argmax en PPO.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados):

| Algoritmo | Tarea | Entorno | Metrica | Valor |
|---|---|---|---|---|
| PPO | reinforcement-learning | SnowballTarget | mean_reward | 25.89 +/- 3.52 |

No se han publicado resultados de benchmarks en la informacion disponible para otros modelos comparables sobre este entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la red es un MLP con 256 unidades ocultas, por lo que los requisitos son muy bajos (del orden de kilobytes a pocos megabytes de pesos).
- GPU recomendadas: no es necesaria GPU; la inferencia ONNX puede ejecutarse en CPU sin problemas de latencia.
- Cabe en cualquier GPU consumer (y en CPU), dado el tamano reducido de la red.
- Opciones de despliegue: Unity ML-Agents con el modelo ONNX exportado, Barracuda/Sentis en Unity, onnxruntime en Python/CPU, y el Space de Hugging Face ThomasSimonini/ML-Agents-SnowballTarget para ejecucion en navegador.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos suficientes para una comparativa cuantitativa. La informacion disponible solo incluye el resultado del propio agente (mean_reward = 25.89 +/- 3.52 en SnowballTarget) y no hay resultados de otros agentes PPO, SAC o A2C sobre el mismo entorno.

| Modelo | Algoritmo | Entorno | mean_reward | Licencia |
|---|---|---|---|---|
| melos77/ppo-SnowballTarget | PPO (MLP 256) | SnowballTarget | 25.89 +/- 3.52 | no disponible |
| Otros agentes comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en el entorno SnowballTarget; no generaliza a otras tareas ni entornos fuera de esa configuracion.
- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial ni la redistribucion sin consultar al autor.
- El resultado de mean_reward (25.89 +/- 3.52) esta marcado como no verificado; los valores provienen de la model card del autor.
- No se documenta el numero de episodios de evaluacion, la semilla ni la varianza entre ejecuciones mas alla del +/- 3.52 reportado.
- No dispone de capacidades de lenguaje, vision general ni multilingues; no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- El repo tiene tamano 0.0 GB reportado y descargas 0; no hay evidencia de mantenimiento posterior a la creacion (2026-12-26).
- Riesgo de sobreajuste al entorno de entrenamiento y de dependencia de los hiperparametros documentados; no se indica curriculum ni reward shaping.

## Enlaces

- Hugging Face: https://huggingface.co/melos77/ppo-SnowballTarget
- Space de demostracion: https://huggingface.co/spaces/ThomasSimonini/ML-Agents-SnowballTarget
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
