# minjunglee27/connectailab-rl-highj-avoid-v1-link01

## Resumen

connectailab-rl-highj-avoid-v1-link01 es un adaptador LoRA (PEFT) sobre el modelo de lenguaje Qwen/Qwen3.5-0.8B, ajustado para actuar como política de decisión en una tarea de evitación de obstáculos dentro de un entorno de simulación de robótica denominado LINK-01. Lo desarrolla Minjung Lee (Highj), en el marco de CONNECT AI LAB y CONNECT TYCOON, y resuelve un problema concreto: convertir observaciones sensoriales numéricas de un robot en acciones de locomoción discretas, sin necesidad de un cerebro PPO separado en tiempo de inferencia.

El modelo destila el comportamiento de un profesor PPO entrenado durante 40.960 pasos que alcanzó una tasa de éxito oficial del 90,0% (18 de 20 ejecuciones) en el entorno CONNECT AI WORLD Robot Lab. Cada 0,5 segundos recibe 21 dimensiones de observación (vector relativo al objetivo, 11 lecturas de distancia tipo LiDAR, velocidades lineal y angular, e historial de acciones) convertidas a texto estructurado, y emite una de cinco acciones discretas: avanzar, girar a la izquierda, girar a la derecha, rotar en el sitio a la izquierda o rotar en el sitio a la derecha.

Es relevante ahora porque ejemplifica una tendencia emergente: usar modelos de lenguaje pequeños como políticas de decisión encarnada (embodied AI) en lugar de redes específicas de RL, lo que facilita la integración con infraestructura de inferencia estándar y abre la puerta a razonamiento simbólico sobre el estado del entorno. Con solo 0,8 mil millones de parámetros, es desplegable en hardware modesto, aunque su alcance está estrictamente limitado a la tarea y el mapa para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | reinforcement-learning |
| Tarea | avoid_obstacles (evitación de obstáculos) |
| Espacio de observación | 21 dimensiones (objetivo [3], LiDAR 11 direcciones [11], velocidades [2], acciones pasadas [5]) |
| Espacio de acción | 5 acciones discretas (avanzar, izquierda, derecha, rotar izquierda, rotar derecha) |
| Frecuencia de decisión | 2 Hz (0,5 s por paso) |
| Mapa / curso | Custom Course eceb627a |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros, sobre el que se aplica un ajuste LoRA mediante PEFT. La innovación principal no reside en la arquitectura del modelo base, sino en el enfoque de destilación: un cerebro profesor PPO, entrenado con 40.960 pasos de refuerzo en el entorno CONNECT AI WORLD Robot Lab y con una tasa de éxito del 90,0% en 20 ejecuciones de prueba, genera trayectorias de decisión sensorial que se convierten en ejemplos de texto estructurado para el ajuste supervisado (SFT) del modelo de lenguaje. La model card indica explícitamente que la política seleccionada es SFT, no RL directo sobre el LLM.

La conversión de observaciones numéricas a texto estructurado es el mecanismo clave que permite al transformer procesar señales sensoriales continuas: el vector relativo al objetivo (3 dimensiones), las 11 lecturas de distancia, las velocidades y el historial de acciones se serializan en un formato legible por el modelo. El entrenamiento se realizó sobre trayectorias del mapa Custom Course eceb627a, con 6 obstáculos y un objetivo tipo planta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Decisión de locomoción discreta: selecciona entre 5 acciones (avanzar, girar izquierda, girar derecha, rotar izquierda, rotar derecha) a 2 Hz.
- Procesamiento de observaciones sensoriales serializadas: interpreta vectores de 21 dimensiones convertidos a texto estructurado.
- Evitación de obstáculos estáticos y dinámicos: navega un entorno con 6 obstáculos hacia un objetivo (planta).
- Destilación de política PPO: reproduce el comportamiento de un profesor con 90,0% de éxito en pruebas oficiales.
- Soporte bilingüe coreano-inglés en las representaciones textuales de entrada.
- Integración como adaptador PEFT sobre Qwen3.5-0.8B, lo que permite cargarlo con la librería PEFT estándar.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Navegación autónoma en simulación robótica: el modelo actúa como política de decisión en el entorno LINK-01, recibiendo observaciones cada 0,5 s y emitiendo acciones de locomoción para rodear 6 obstáculos y alcanzar la planta objetivo. Es adecuado porque fue entrenado específicamente sobre trayectorias de ese mapa y esa tarea.
- Investigación en destilación de políticas RL a LLM: sirve como caso de estudio reproducible para analizar cómo un transformer pequeño puede aproximar el comportamiento de un cerebro PPO entrenado con 40.960 pasos, comparando tasas de éxito y retornos.
- Prototipado de agentes encarnados en entornos simulados: al ser un adaptador PEFT sobre un modelo de 0,8B, permite iterar rápidamente en laboratorios con GPUs modestas, integrando el modelo en bucles de control a 2 Hz.
- Docencia y formación en RL y embodied AI: el repositorio incluye un notebook de Colab para entrenamiento directo, lo que lo hace útil para cursos que combinan PEFT, SFT y simulación robótica.
- Benchmarking de políticas basadas en lenguaje frente a políticas puramente numéricas: permite comparar la latencia y la robustez de un LLM de 0,8B contra el profesor PPO original en el mismo entorno.
- Evaluación de robustez ante ruido sensorial: al recibir lecturas LiDAR serializadas, se puede estudiar cómo degrada el modelo su tasa de éxito al perturbar las 11 direcciones de distancia, un experimento relevante para validar la transferencia de políticas destiladas.
- Integración en pipelines de robótica educativa: el adaptador puede cargarse con PEFT y ejecutarse en local, lo que facilita su uso en plataformas de aprendizaje sin depender de APIs externas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de éxito del profesor PPO (20 ejecuciones oficiales) | 90,0% (18/20) |
| Retorno del profesor PPO | 20,57 |
| Pasos de entrenamiento del profesor PPO | 40.960 |
| Tasa de éxito del modelo LoRA destilado | No disponible |
| MMLU, HumanEval, GSM8K u otros benchmarks de LLM | No disponible |

No se han publicado resultados de benchmarks del adaptador LoRA en la información disponible. El único dato de rendimiento documentado corresponde al profesor PPO, no al modelo de lenguaje destilado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo base de 0,8B en precisión FP16 se estiman en torno a 1,6-2 GB de pesos, más overhead del adaptador LoRA y del contexto, aunque esta cifra no está confirmada en la model card.
- GPU recomendadas: no especificadas. Por el tamaño del modelo base, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,8B, aunque no se documenta oficialmente.
- Opciones de despliegue: PEFT (carga del adaptador), transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: la frecuencia de decisión objetivo es 2 Hz (0,5 s por paso), pero no se proporcionan medidas de latencia real ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-avoid-v1-link01 | 0,8B (base) + LoRA | No disponible | Evitación de obstáculos (LINK-01) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-goto-v1-link01 | 0,8B (base) + LoRA | No disponible | Ir al objetivo (LINK-01) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-choose-v1-link01 | 0,8B (base) + LoRA | No disponible | Selección de objeto (LINK-01) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Lenguaje general | Apache 2.0 | Hugging Face |

Los tres adaptadores de la suite LINK-01 comparten modelo base, licencia y enfoque de destilación, diferenciándose únicamente en la tarea y el mapa de entrenamiento. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el modelo está entrenado exclusivamente para la tarea avoid_obstacles en el mapa Custom Course eceb627a; no se garantiza su comportamiento en otros entornos, mapas o configuraciones de obstáculos.
- Dependencia del formato de observación: espera un vector de 21 dimensiones serializado en un formato concreto; cualquier cambio en la codificación de entrada puede degradar el rendimiento.
- Rendimiento del adaptador no verificado: la tasa de éxito del 90,0% corresponde al profesor PPO, no al modelo LoRA destilado, cuyo rendimiento real no se documenta.
- Idiomas limitados: solo coreano e inglés en las representaciones textuales; no se contemplan otros idiomas.
- Riesgo de alucinación en la salida de acciones: al ser un LLM, podría emitir acciones fuera del espacio discreto esperado si la entrada se desvía del formato de entrenamiento.
- Sesgos: no documentados, pero al derivar de un profesor PPO entrenado en un único mapa, puede heredar sesgos de comportamiento específicos de esa geometría.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propios términos que deben verificarse por separado.
- Sin datos de benchmarks del LLM: no hay evaluación en tareas de lenguaje general, por lo que no debe usarse como modelo conversacional.
- Frecuencia de decisión fija: 2 Hz; no se documenta comportamiento a otras frecuencias ni capacidad de replanificación multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-avoid-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Canal YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS (robot): https://www.aicitybuilders.com/robot
- Entorno CONNECT AI WORLD Robot Lab: https://www.ezerai.xyz/robot-lab/world/
- Modelo relacionado goto: https://huggingface.co/minjunglee27/connectailab-rl-highj-goto-v1-link01
- Modelo relacionado choose: https://huggingface.co/minjunglee27/connectailab-rl-highj-choose-v1-link01
- Modelo relacionado connectailab-rl-highj-v1: https://huggingface.co/minjunglee27/connectailab-rl-highj-v1
- Modelo relacionado connectailab-rl-highj-v2: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2
