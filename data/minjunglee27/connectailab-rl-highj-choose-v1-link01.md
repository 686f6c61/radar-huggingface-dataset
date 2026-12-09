# minjunglee27/connectailab-rl-highj-choose-v1-link01

## Resumen

`connectailab-rl-highj-choose-v1-link01` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.5-0.8B`, desarrollado por Minjung Lee (Highj) en el marco de los proyectos CONNECT AI LAB y CONNECT TYCOON. No es un modelo de lenguaje de propósito general, sino una política cognitiva especializada para robótica encarnada (embodied AI): concretamente, resuelve la tarea `choose_object` del robot autónomo LINK-01 dentro del entorno de simulación CONNECT AI WORLD.

El modelo recibe observaciones estructuradas de 26 dimensiones (una codificación one-hot de la señal objetivo, el estado espacial de cuatro objetos candidatos, las decisiones previas y dos componentes de velocidad) convertidas a texto estructurado cada 0,5 segundos, y emite una elección discreta entre cuatro objetos (taza, manzana, linterna y maceta). La política se destila desde un "cerebro profesor" entrenado con PPO y almacenado en `brain.json`, de modo que el adaptador reproduce en lenguaje natural las decisiones del agente de refuerzo.

Su relevancia es doble: por un lado, demuestra una técnica de destilación de políticas RL hacia modelos lingüísticos pequeños (0,8B parámetros) para control de agentes; por otro, es un ejemplo reproducible de cómo un adaptador LoRA de tamaño mínimo (repo de 0,0 GB) puede operar como política de decisión en un bucle de simulación a 2 Hz. La licencia Apache 2.0 y su naturaleza ligera lo hacen adecuado para experimentación local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base de 0,8B; el adaptador LoRA añade un número no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (formato de pesos safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Espacio de observacion | 26 dimensiones (cue one-hot [4], estados de 4 objetos [16], decisiones previas [4], velocidades [2]) |
| Espacio de accion | 4 elecciones discretas (머그컵, 사과, 랜턴, 화분) |
| Frecuencia de decision | 0,5 s por paso (2 Hz) |
| Tarea | choose_object sobre curso personalizado (9814f10c) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3.5-0.8B`, un transformer decoder-only de la familia Qwen3.5, mediante LoRA con la librería PEFT. La innovación principal no reside en la arquitectura del modelo lingüístico, sino en el pipeline de destilación: un agente profesor entrenado con PPO en el entorno CONNECT AI WORLD genera un `brain.json` que encapsula la política de decisión; a partir de ahí se generan trayectorias de decisión sensorial (observaciones de 26 dimensiones serializadas como texto estructurado) y se ajusta el LoRA para imitar la elección del profesor. La model card etiqueta el método como "Reinforcement Learning (RL / DPO)", lo que sugiere un ajuste por preferencias o por imitación de la política RL, aunque no se detalla el volumen de datos ni la composición exacta del dataset.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo una fase adicional de RLHF. La frecuencia de decisión de 0,5 s (2 Hz) y el formato de observación fijo indican un diseño de bucle cerrado típico de control robótico simulado, donde el modelo lingüístico actúa como función de política que mapea estado textual a acción discreta.

## Capacidades

- Selección de objeto guiada por señal (cue): identifica el objeto correcto entre cuatro candidatos (taza, manzana, linterna, maceta) a partir de una señal one-hot codificada en texto.
- Lectura de observaciones espaciales estructuradas: interpreta coordenadas de cuatro objetos, velocidades y decisiones previas serializadas en el prompt.
- Decisión discreta a 2 Hz: emite una acción por paso en un bucle de control de 0,5 s.
- Discriminación frente a distractores (decoys): la model card reporta 0% de selecciones erróneas en las pruebas realizadas.
- Razonamiento de política imitada: reproduce el comportamiento de un profesor PPO destilado, no razonamiento general de propósito abierto.
- Soporte multilingüe limitado a coreano e inglés, en el contexto de las etiquetas de objetos en coreano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso generales, visión, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Control de robot simulado en tareas de pick-and-place: el modelo actúa como política de selección de objeto dentro del bucle de simulación LINK-01, leyendo el estado textual cada 0,5 s y emitiendo la elección; su latencia y formato fijo lo hacen adecuado para control en tiempo real simulado.
- Investigación en destilación de políticas RL: sirve como caso de estudio reproducible para comparar una política PPO destilada en un LLM pequeño frente al profesor original, con métricas de acuerdo (100% en 173 muestras).
- Docencia y experimentación con embodied AI: al ser un LoRA de tamaño mínimo sobre un modelo de 0,8B, permite ejecutar el pipeline completo en hardware de consumo y estudiar el flujo observación-texto-acción.
- Pruebas de robustez frente a distractores: el escenario de cuatro objetos con señales de confusión permite evaluar la tasa de error de selección en condiciones controladas.
- Prototipado de agentes cognitivos para robótica: integrable como módulo de decisión de alto nivel que delega el control de bajo nivel en el simulador, útil para validar arquitecturas de "cerebro lingüístico + controlador".
- Benchmark interno de políticas discretas: la métrica de tasa de éxito en 20 ejecuciones (100%, 0 colisiones, 12,95 s de media) sirve como referencia para comparar nuevas variantes de la suite LINK-01 (goto, avoid, follow).

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Acuerdo con el cerebro profesor | 100,0% (173/173 muestras) | Conjunto de test de decisión |
| Tasa de éxito en curso | 100% (20/20 ejecuciones) | Curso personalizado 9814f10c |
| Colisiones | 0 | 20 ejecuciones |
| Selecciones erróneas | 0 | 20 ejecuciones |
| Tiempo medio de finalización | 12,95 s | 20 ejecuciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de selección de objeto en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo base de 0,8B, la huella es reducida y cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño del modelo base, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente en precisión reducida (dato no confirmado).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del modelo base (no verificado por el autor).
- Opciones de despliegue: PEFT con transformers; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI, y al ser un adaptador LoRA requiere cargar el modelo base junto con el adaptador.
- Latencia y throughput: no disponibles; la frecuencia de decisión de 2 Hz es la del bucle de simulación, no una medición de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-choose-v1-link01 | Base 0,8B + LoRA | No disponible | Selección de objeto (LINK-01) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-goto-v1-link01 | Base 0,8B + LoRA | No disponible | Navegación a objetivo (LINK-01) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-avoid-v1-link01 | Base 0,8B + LoRA | No disponible | Evasión de obstáculos (LINK-01) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-follow-v1-link01 | Base 0,8B + LoRA | No disponible | Seguimiento de ruta (LINK-01) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada, salvo la tasa de éxito del 95% reportada para la variante follow.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un LLM de propósito general; su uso fuera de la tarea `choose_object` y del formato de observación de 26 dimensiones no está validado.
- Dependencia del formato de entrada: espera observaciones serializadas en un formato concreto; cualquier variación en el esquema puede degradar las decisiones.
- Idiomas limitados a coreano e inglés, con etiquetas de acción en coreano (머그컵, 사과, 랜턴, 화분); no soporta castellano.
- Riesgo de alucinación: como modelo lingüístico, podría generar salidas no válidas fuera del espacio de cuatro acciones si el prompt se desvía del formato esperado.
- Métricas de éxito obtenidas en simulación (20 ejecuciones, 173 muestras de test); no hay evidencia de transferencia a robot físico ni de robustez ante condiciones no vistas.
- No se documentan sesgos específicos, pero al derivarse de un profesor PPO entrenado en un entorno concreto, hereda las limitaciones de la política original.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propios términos que deben respetarse.
- No se detallan requisitos de hardware ni latencias de inferencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-choose-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de entrenamiento en Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Entorno de simulación Robot Lab: https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS (robótica): https://www.aicitybuilders.com/robot
- Variante goto: https://huggingface.co/minjunglee27/connectailab-rl-highj-goto-v1-link01
- Variante avoid: https://huggingface.co/minjunglee27/connectailab-rl-highj-avoid-v1-link01
- Variante follow: https://huggingface.co/minjunglee27/connectailab-rl-highj-follow-v1-link01
