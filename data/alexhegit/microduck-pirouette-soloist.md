# alexhegit/microduck-pirouette-soloist

## Resumen
Microduck-pirouette-soloist es una política de control para robots caminantes microduck, un modelo de aprendizaje por refuerzo que traduce 61 observaciones en 14 objetivos de posición articular a 50 Hz. Lo desarrolla alexhegit y forma parte de la entrada `got-a-talent` de la Microduck Arena de Pollen Robotics. El modelo permite que un microduck ejecute una coreografía compuesta: tres giros completos en 20 s, un triple spin final mirando al público, respuesta coordinada de dos flancos, caída en ola de tres patos y levantamiento de dos más.

El modelo se ha entrenado con PPO en el entorno UniLab sobre MuJoCo, empleando parámetros de servo HD1910 durante el entrenamiento y ejecutándose sobre servos XL330, únicamente en simulación. Se distribuye en formato ONNX con licencia Apache 2.0 y está etiquetado como política de robótica (`microduck-policy`).

Su relevancia radica en que muestra el despliegue de comportamientos multiagente y coreografiados en un robot de bajo coste con una política ligera, replicable en entornos de simulación y potencialmente transferible a hardware real. El repositorio principal mantenido se encuentra en `alexhegit/microduck-policies`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica entrenada con PPO (reinforcement learning); arquitectura de red neuronal no especificada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; interfaz de 61 observaciones por paso) |
| Tipos de cuantizacion | No disponible (formato ONNX, cuantización no indicada) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada | 61 observaciones por paso |
| Salida | 14 objetivos de posición articular |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | UniLab sobre MuJoCo |

## Arquitectura y entrenamiento
El modelo es una política de control robótico entrenada mediante PPO (Proximal Policy Optimization) en el framework `microduck_rl_unilab` sobre el simulador MuJoCo. La interfaz del modelo procesa 61 observaciones del estado del robot y emite 14 objetivos de posición articular a una frecuencia de control de 50 Hz, lo que corresponde a un lazo de control de alta frecuencia apto para marcha y maniobras dinámicas.

La habilidad entrenada combina varios comportamientos sincronizados: el pato frontal ejecuta tres círculos completos en 20 s y termina con un triple spin mirando al público, dos patos de flanco responden, tres patos desequilibrados caen en secuencia de ola y dos patos adicionales se levantan de sentado. Los ciclos `DancePirouette360` y `DancePirouette180` se entrenaron con parámetros de servo HD1910 y se ejecutan en esta versión sobre servos XL330, solo en simulación. No se detallan en la información disponible el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO (no aplicable al estar orientado a control robótico).

## Capacidades
- Control de locomoción de robot caminante microduck a 50 Hz.
- Ejecución de coreografía multiagente coordinada con varios patos (front, flanks, tumbling, sit-stand).
- Maniobras dinámicas: giros completos (360°), giros parciales (180°) y triple spin final.
- Transiciones entre estados: levantarse de sentado (`get-up stand`), caída en ola y levantamiento posterior.
- Interfaz de política de bajo nivel: 61 observaciones de entrada y 14 objetivos de posición articular de salida.
- Ejecución en formato ONNX, adecuada para inferencia embebida.
- No dispone de capacidades de generación de texto, visión, audio o tool calling: es una política de robótica.

## Casos de uso
- Coreografía robótica de exhibición: la política ejecuta una secuencia completa de giros y caídas sincronizadas entre varios microducks, adecuada para demostraciones en ferias o competiciones como la Microduck Arena.
- Benchmark de aprendizaje por refuerzo: sirve como referencia para comparar algoritmos PPO, estrategias de recompensa y configuraciones de entrenamiento en UniLab y MuJoCo.
- Transferencia sim-a-real en robótica de bajo coste: entrenada con parámetros HD1910 y ejecutada en XL330 en simulación, permite evaluar las diferencias de dinámica entre servos y planificar el ajuste para hardware real.
- Investigación en políticas multiagente: ofrece un caso de coordinación entre varios robots con comportamientos reactivos de flanco y caída en ola, útil para estudiar sincronización y recompensas multiagente.
- Desarrollo de controladores para robótica educativa: al tratarse de una política ONNX ligera y con licencia Apache 2.0, puede integrarse en plataformas de aprendizaje de control robótico.
- Inferencia embebida de bajo coste: su interfaz compacta (61→14) y formato ONNX facilitan el despliegue en sistemas con recursos limitados para control en tiempo real a 50 Hz.
- Base para entrenamiento de nuevas coreografías: la estructura del repositorio `microduck-policies` y la cadena PPO/UniLab permiten reentrenar la política para nuevas secuencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros de la red.
- GPU recomendadas: no disponibles. Dado el perfil de una política de control ONNX con entrada de 61 observaciones y salida de 14, es esperable que la inferencia se ejecute en CPU, pero no se confirma en la información proporcionada.
- Cabeza en GPU de consumo: no disponible; por el tamaño y la interfaz del modelo es probable que funcione en CPU y en GPUs de gama baja, aunque no se especifica.
- Opciones de despliegue: formato ONNX, ejecutable mediante runtime ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: la frecuencia de control es de 50 Hz (periodo de 20 ms), lo que implica que la inferencia debe completarse dentro de ese ciclo para operar en tiempo real; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares
| Modelo | Tipo | Entrada/Salida | Frecuencia | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alexhegit/microduck-pirouette-soloist | Política RL (PPO, UniLab/MuJoCo) | 61 obs / 14 targets | 50 Hz | ONNX | Apache 2.0 | Hugging Face |
| pirouette-soloist-xl330-unilab-v1 (mirror mantenido) | Política RL | No disponible | No disponible | No disponible | No disponible | Repositorio `alexhegit/microduck-policies` |
| Otros modelos comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos públicos de modelos alternativos directamente comparables en la información proporcionada.

## Limitaciones y advertencias
- El modelo está etiquetado como simulación únicamente; no se ha validado en hardware real.
- La transferencia entre entrenamiento con servos HD1910 y ejecución con XL330 introduce diferencias de dinámica que pueden degradar el rendimiento en un robot físico.
- Es una política específica para la coreografía `pirouette-soloist`; no generaliza a otras tareas de control sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no tiene capacidades de texto, visión, audio ni idiomas.
- No se publican detalles de la arquitectura de red, número de parámetros, dataset de entrenamiento ni recompensas empleadas, lo que limita la reproducibilidad y la auditoría técnica.
- No hay benchmarks ni métricas de éxito publicadas (por ejemplo, tasa de caída o precisión de los giros) en la información disponible.
- Riesgo de sobreajuste a las condiciones de simulación (fricción, masas, rigidez de actuadores) no caracterizado.
- La licencia Apache 2.0 permite uso comercial y modificación, pero obliga a mantener el aviso de licencia y no ofrece garantías.
- Advertencia de seguridad en robótica: cualquier despliegue en hardware real debe ir acompañado de límites de par, paradas de emergencia y supervisión, ya que los objetivos articulares a 50 Hz pueden producir movimientos bruscos.

## Enlaces
- Hugging Face: https://huggingface.co/alexhegit/microduck-pirouette-soloist
- Repositorio de políticas mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/pirouette-soloist-xl330-unilab-v1
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
