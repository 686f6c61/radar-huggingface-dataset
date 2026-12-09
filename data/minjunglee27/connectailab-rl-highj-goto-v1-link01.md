# minjunglee27/connectailab-rl-highj-goto-v1-link01

## Resumen

connectailab-rl-highj-goto-v1-link01 es un adaptador LoRA (PEFT) construido sobre el modelo de lenguaje Qwen/Qwen3.5-0.8B, desarrollado por Minjung Lee (Highj) en el marco de la investigacion CONNECT AI LAB x CONNECT TYCOON. No es un modelo conversacional generalista: se trata de una politica de decision encarnada (embodied AI) que traduce observaciones sensoriales numericas de un robot simulado LINK-01 en acciones discretas de locomocion. El modelo resuelve la tarea `goto_target` (navegar hacia un objetivo evitando obstaculos dinamicos) sobre un mapa personalizado identificado como `057d7cd9`.

La relevancia tecnica reside en el enfoque de destilacion: en lugar de desplegar directamente una politica PPO, se entrena un modelo de lenguaje para imitar las decisiones de un "cerebro profesor" PPO (registrado en `brain.json`), convirtiendo un problema de control continuo en un problema de lectura de texto estructurado y clasificacion de acciones. El modelo consume 21 dimensiones de observacion (vector relativo al objetivo, 11 lecturas de LiDAR, velocidades lineal y angular, e historial de acciones) serializadas como texto cada 0,5 segundos y emite una de cinco acciones discretas a 2 Hz.

Con solo 0,8B parametros en el modelo base, el adaptador es extremadamente ligero (repo de 0,0 GB) y esta pensado para despliegue local. Segun la model card, la variante SFT seleccionada alcanza un 55% de exito en cursos de 20 ejecuciones (frente al 0% del Qwen base) y un 68,3% de concordancia con el profesor PPO (pico del 74,2% durante el RL). La licencia Apache 2.0 facilita su reutilizacion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA (PEFT) para una tarea de clasificacion de acciones en 5 clases (avanzar, girar a la izquierda, girar a la derecha, girar en el sitio y una quinta accion no detallada en la informacion disponible). La entrada es una serializacion textual de 21 valores numericos: distancia y angulo al objetivo, 11 lecturas de sensores de distancia LiDAR, velocidades lineal y angular, e historial de acciones previas. La salida es la accion de locomocion optima a una frecuencia de 2 Hz (un paso cada 0,5 s).

El entrenamiento combina dos fases segun la model card: un profesor PPO entrenado en el entorno CONNECT AI WORLD Robot Lab y un proceso de destilacion hacia el modelo de lenguaje. La variante finalmente desplegada es la de Supervised Fine-Tuning (SFT), seleccionada como mejor politica tras una evaluacion de 20 ejecuciones, por delante de la variante RL. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de trayectorias ni si se aplicaron tecnicas de RLHF o DPO sobre el adaptador. Las etiquetas del repositorio incluyen `ppo` y `reinforcement-learning`, lo que sugiere que el profesor PPO y posibles etapas de RL formaron parte del pipeline.

## Capacidades

- Decision de navegacion autonoma: selecciona entre 5 acciones discretas de locomocion a partir de observaciones sensoriales serializadas.
- Lectura de observaciones estructuradas: interpreta vectores numericos (distancia/angulo al objetivo, 11 sensores LiDAR, velocidades, historial) convertidos a texto.
- Evitacion de obstaculos dinamicos: la tarea `goto_target` incluye 7 obstaculos en el mapa `057d7cd9`.
- Destilacion de politica PPO: reproduce decisiones de un cerebro profesor con un 68,3% de concordancia (pico del 74,2%).
- Operacion a 2 Hz: emite una decision cada 0,5 segundos, adecuada para bucles de control de robot simulado.
- Multilingue limitado: coreano e ingles en la metadata; la tarea es numerica y no requiere comprension linguistica profunda.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Navegacion de robot simulado hacia objetivo: el modelo recibe el vector relativo al objetivo y las lecturas LiDAR cada 0,5 s y emite la accion de locomocion; es adecuado por su entrenamiento especifico en `goto_target` con 7 obstaculos y su tasa de exito del 55% en 20 ejecuciones.
- Prototipado de politicas de control con LLM: sirve como banco de pruebas para investigar si un modelo de lenguaje de 0,8B puede sustituir a una politica PPO en tareas de control discreto, con la ventaja de ser interpretable (entrada y salida en texto).
- Destilacion de profesores RL en produccion: util para equipos que quieran convertir una politica PPO en un artefacto ligero y portable (adaptador LoRA) manteniendo un 68,3% de concordancia con el profesor.
- Investigacion en embodied AI: caso de estudio reproducible sobre como la serializacion de observaciones sensoriales afecta al rendimiento de un LLM como politica.
- Educacion y divulgacion: el repositorio incluye notebook de Colab y enlaces a YouTube, lo que lo hace util para talleres sobre RL y modelos de lenguaje aplicados a robotica.
- Despliegue local de bajo coste: al ser un adaptador sobre un modelo de 0,8B, puede ejecutarse en hardware modesto para experimentacion, aunque no se documentan requisitos oficiales.
- Evaluacion comparativa de variantes SFT vs RL: el autor reporta la seleccion de SFT sobre RL tras 20 ejecuciones, lo que permite estudiar el trade-off entre ambos enfoques en tareas de decision.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| Tasa de exito en curso (20 ejecuciones) | 55% | Qwen base: 0% |
| Concordancia con profesor PPO | 68,3% | Pico RL: 74,2% |
| Frecuencia de decision | 2 Hz (0,5 s/paso) | - |
| Tarea | `goto_target`, mapa `057d7cd9` | 7 obstaculos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son especificos de la tarea de navegacion y no comparables con benchmarks de lenguaje general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del modelo base (0,8B) y el adaptador LoRA, la inferencia en FP16 requeriria del orden de 2 GB, y en cuantizacion de 4 bits menos de 1 GB, aunque estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no documentadas; por tamano, cualquier GPU consumer moderna (RTX 3060 en adelante) deberia poder ejecutar el modelo base.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 0,8B, aunque no hay confirmacion oficial.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen3.5, se puede cargar con la libreria `peft` y `transformers`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la frecuencia de decision de 2 Hz es una restriccion de la tarea, no una medida de latencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-goto-v1-link01 | 0,8B (base) + LoRA | no disponible | Navegacion `goto_target` | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-avoid-v1-link01 | 0,8B (base) + LoRA | no disponible | Evitacion de obstaculos | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-follow-v1-link01 | 0,8B (base) + LoRA | no disponible | Seguimiento de ruta (95% exito) | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-choose-v1-link01 | 0,8B (base) + LoRA | no disponible | Seleccion de objeto | Apache 2.0 | Hugging Face |

Las alternativas mas directas son los otros adaptadores de la misma suite LINK-01 del mismo autor, cada uno especializado en una tarea distinta del mismo robot simulado. No se dispone de comparacion con politicas PPO puras ni con otros LLM usados como politicas de control en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo resuelve la tarea `goto_target` en el mapa `057d7cd9`; no es un modelo de proposito general ni un chatbot.
- Tasa de exito limitada: 55% en 20 ejecuciones implica que casi la mitad de los episodios fallan; no es adecuado para despliegue en robotica real sin validacion adicional.
- Concordancia con el profesor del 68,3%: la politica destilada no reproduce fielmente al PPO original, con un 31,7% de divergencia.
- Dependencia de la serializacion: el rendimiento depende criticamente del formato exacto de conversion de las 21 observaciones a texto; cambios en el formato pueden degradar la politica.
- Idiomas limitados a coreano e ingles; no se garantiza comportamiento en castellano.
- Sin datos de sesgos, alucinacion o robustez fuera del entorno simulado; el modelo no ha sido evaluado en condiciones reales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene sus propios terminos que deben verificarse.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni latencias, lo que dificulta la planificacion de produccion.
- El repositorio tiene 30 descargas y 0 likes, con lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-goto-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook Colab de entrenamiento: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Canal YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS (robot): https://www.aicitybuilders.com/robot
- Entorno Robot Lab: https://www.ezerai.xyz/robot-lab/world/
- Modelo hermano `avoid`: https://huggingface.co/minjunglee27/connectailab-rl-highj-avoid-v1-link01
- Modelo hermano `follow`: https://huggingface.co/minjunglee27/connectailab-rl-highj-follow-v1-link01
- Modelo hermano `choose`: https://huggingface.co/minjunglee27/connectailab-rl-highj-choose-v1-link01
