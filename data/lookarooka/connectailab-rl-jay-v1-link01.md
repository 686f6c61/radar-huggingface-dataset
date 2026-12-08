# lookarooka/connectailab-rl-jay-v1-link01

## Resumen

connectailab-rl-jay-v1-link01 es un adaptador LoRA publicado por el usuario lookarooka (CONNECT AI LAB) sobre el modelo base Qwen/Qwen3.5-0.8B. No es un modelo de lenguaje de propósito general, sino un "modelo de decisión" entrenado para el robot simulado LINK-01: recibe una descripción textual del estado del robot (distancia al objetivo, dirección, sensores de distancia, velocidad y elección anterior) y devuelve una única letra que corresponde a la acción de caminar durante los siguientes 0,5 segundos.

El interés técnico está en el pipeline de destilación y ajuste: primero se entrena una política PPO en un simulador web (el "cerebro" o brain.json), después se generan pares observación-texto → acción a partir de las trayectorias de esa política (con un 20 % de ejemplos de desvío), se hace un ajuste supervisado con LoRA sobre el modelo base y finalmente un ajuste por refuerzo con anclaje KL para acercar la distribución del modelo a la recompensa de la política profesora.

El modelo es relevante como ejemplo reproducible de cómo convertir una política de refuerzo en un componente que razona en lenguaje natural y puede integrarse en un agente mayor mediante una interfaz de texto. Su tamaño es mínimo (0,8B parámetros en el base, adaptador de ~0,1 GB) y su licencia Apache 2.0 facilita la experimentación. Está declarado únicamente para coreano y para la tarea `choose_object` del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | ~0,8B en el modelo base; adaptador LoRA de ~0,1 GB (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-0.8B, sin especificar en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan GGUF ni cuantizaciones del adaptador) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base Qwen/Qwen3.5-0.8B |
| Pipeline | reinforcement-learning |
| Tarea declarada | `choose_object` (selección de objeto entre opciones) |
| Tamaño del repo | 0,1 GB |
| Descargas / likes | 22 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 0,8B parámetros (Qwen3.5-0.8B). Sobre él se aplica un adaptador LoRA entrenado en cuatro fases documentadas en la model card: (1) entrenamiento de una política PPO en el simulador web CONNECT AI WORLD con la tarea `choose_object`, contrato `link01-decision/choose_object/obs26-act4/walker51-14/v1`, curso `random` y una tasa de éxito del 95 % en el examen oficial; (2) generación de un corpus de preguntas a partir de las observaciones del robot cada 0,5 s, con la acción del cerebro como etiqueta y un 20 % de ejemplos de desvío; (3) ajuste supervisado con LoRA para imitar al cerebro; y (4) ajuste por refuerzo con recompensa por opción (recompensa que se obtendría si el cerebro continuara desde esa elección) y anclaje KL para no alejarse de la distribución del modelo supervisado.

El conjunto de datos resultante tiene 427 ejemplos de entrenamiento, 75 de validación y 139 de test. La evaluación se hace sentando al modelo de decisión en el puesto de mando del robot y recorriendo el mismo curso 20 veces (semillas 91001–91020). La métrica de "caminar" es una aproximación 2D basada en una tabla de velocidades por comando, no una simulación MuJoCo completa, lo que el propio autor advierte que puede diferir de los resultados en el simulador web. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá de estas cifras.

## Capacidades

- Selección de una opción entre varias (acción de 4 posibles) a partir de una descripción textual del estado del robot.
- Formato de salida restringido a una única letra, sin explicación, según el system prompt recomendado.
- Tratamiento del contenido del campo `state` como datos y no como instrucciones (defensa básica frente a inyección de prompt en la observación).
- Decisión de caminata a 0,5 s por paso, alineada con la frecuencia de control de la política profesora.
- Ajuste por refuerzo con anclaje KL para mantener la fidelidad al comportamiento del cerebro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad general; el modelo está pensado para un único paso de decisión.
- Capacidades multilingües: limitadas al coreano declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en destilación de políticas RL a modelos de lenguaje: usar el pipeline (PPO → dataset textual → SFT LoRA → RL con KL) como plantilla reproducible para convertir un controlador en un componente que razona en texto.
- Educación en aprendizaje por refuerzo: el notebook de Colab y el repositorio CONNECT TYCOON permiten a estudiantes reproducir el entrenamiento del cerebro y del adaptador paso a paso.
- Agente jerárquico en simulación: integrar el modelo como "capa de decisión" de un agente mayor que recibe observaciones en lenguaje natural y delega la elección de acción en este adaptador.
- Evaluación de robustez frente a instrucciones maliciosas: el system prompt recomendado y el tratamiento del estado como datos permiten probar defensas de inyección de prompt en un entorno controlado.
- Prototipado rápido de interfaces texto-acción: al devolver una sola letra, el modelo encaja en pipelines donde la latencia y el formato de salida son críticos.
- Docencia sobre PEFT y LoRA: el adaptador de ~0,1 GB sobre un base de 0,8B es un caso práctico de bajo coste para enseñar carga con `PeftModel` y evaluación de adaptadores.
- Comparación de métodos de ajuste (SFT frente a RL) en una tarea concreta: la model card reporta resultados de ambos, lo que permite reproducir la comparación.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de test (139 ejemplos) y sobre 20 episodios de caminata con semillas 91001–91020:

| Modelo | Acierto en test (misma respuesta que el cerebro) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio en episodios exitosos |
|---|---|---|---|---|
| Cerebro (profesor PPO) | 100,0 % | 100 % | 0 % | 8,5 s |
| Antes del entrenamiento | 72,7 % | 60 % | 0 % | 8,7 s |
| Ajuste supervisado (SFT) | 99,3 % | 100 % | 0 % | 8,5 s |
| Ajuste por refuerzo (RL) | 99,3 % | 100 % | 0 % | 8,5 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La evaluación de caminata es una aproximación 2D basada en tablas de velocidad, según advierte el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade muy poca memoria sobre el base de 0,8B; en fp16 el base ocupa aproximadamente 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para entrenamiento del adaptador, una RTX 4090 o superior es suficiente dado el tamaño del dataset (427 ejemplos).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían conversión previa.
- Latencia y throughput estimados: no disponible. Al tratarse de un modelo de 0,8B y salidas de un solo token, la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-jay-v1-link01 | ~0,8B (base) + LoRA | no disponible | Decisión `choose_object` en simulador LINK-01 | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Lenguaje general | Apache 2.0 (según el base) | Hugging Face |
| Política PPO "cerebro" (brain.json) | no disponible (red de control) | no aplica | Decisión `choose_object` | no disponible | Simulador web CONNECT AI WORLD |

No se dispone de información sobre otros adaptadores comparables de la misma familia ni sobre modelos de decisión texto-acción de tamaño similar. Los datos de la política PPO profesora no se detallan en la model card más allá de su tasa de éxito del 95 % en el examen oficial.

## Limitaciones y advertencias

- Entrenado exclusivamente para la tarea `choose_object` del simulador LINK-01; no es un modelo de propósito general y no debe usarse fuera de ese dominio sin reentrenamiento.
- Idioma declarado únicamente coreano; el rendimiento en castellano u otros idiomas no está evaluado.
- La evaluación de caminata usa una aproximación 2D con tablas de velocidad, no una simulación física completa; los resultados pueden diferir de los obtenidos en MuJoCo u otro simulador.
- El autor advierte explícitamente que es un modelo de investigación y educación sobre simulador y que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- Riesgo de alucinación: al ser un modelo de lenguaje, puede devolver una letra no listada o una explicación si no se aplica el system prompt recomendado; la model card insiste en restringir la salida a una sola letra.
- Sesgos: no documentados; el dataset se genera a partir de una única política PPO y un único curso (`random`), lo que limita la diversidad de situaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe respetarse; el adaptador no exime de cumplirla.
- El adaptador requiere cargar el modelo base; no es autónomo y no se distribuyen pesos fusionados.
- El número de descargas (22) y la ausencia de likes indican una adopción muy limitada; no hay validación externa independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lookarooka/connectailab-rl-jay-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Simulador web CONNECT AI WORLD: https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de refuerzo en AI CITY BUILDERS: https://www.aicitybuilders.com/robot
