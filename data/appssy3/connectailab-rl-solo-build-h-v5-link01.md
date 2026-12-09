# appssy3/connectailab-rl-solo-build-h-v5-link01

## Resumen

LINK-01 es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario appssy3 bajo el paraguas del proyecto CONNECT AI LAB y AI CITY BUILDERS. No es un modelo de lenguaje de propósito general, sino un "cerebro de decisión" para el robot simulado LINK-01: recibe una descripción textual del estado actual del robot (distancia y dirección al objetivo, lecturas de sensores de distancia, velocidad y acción previa) y emite una única letra que corresponde a la acción de locomoción para los siguientes 0,5 segundos.

El modelo se entrena en dos fases: primero imitación supervisada (LoRA) sobre trazas generadas por una política PPO entrenada en un simulador web, y después refinamiento con aprendizaje por refuerzo usando recompensas estimadas por opción y una penalización KL para mantener la política cerca de la referencia. El conjunto de datos es pequeño y específico del dominio: 593 ejemplos de entrenamiento, 127 de validación y 186 de prueba.

Su relevancia es acotada y de carácter educativo/investigador: demuestra cómo destilar una política de RL en un modelo de lenguaje pequeño (0,8B parámetros) para tareas de decisión discretas y de horizonte corto. No está pensado para uso general, producción comercial ni despliegue en robots reales sin una revalidación exhaustiva en el dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (modelo base de 0,8B; el adaptador no reporta recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors del adaptador; cuantizacion del base no documentada) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer decoder-only. La innovación no está en la arquitectura del modelo base, sino en el procedimiento de entrenamiento del adaptador. La política "profesor" es una red PPO entrenada en un simulador web de locomoción 2D (tarea `goto_target`, observaciones de 21 dimensiones, 5 acciones de caminata, curso `85b0bdc7`, 100 % de éxito en el examen oficial). A partir de esa política se generan pares estado textual → acción cada 0,5 segundos, incluyendo un 20 % de episodios con desviaciones del camino para aumentar la cobertura.

Sobre ese corpus se aplica primero aprendizaje supervisado con LoRA (imitación del profesor) y después aprendizaje por refuerzo: para cada opción se calcula la recompensa que se habría obtenido si el profesor hubiera continuado desde esa elección, se impulsan las opciones mejores que la del profesor y se penalizan las peores, con anclaje KL a la política supervisada. La evaluación final coloca el modelo en el asiento de decisión del robot y mide 20 episodios con semillas 91001–91020 sobre una aproximación 2D de la marcha (tabla de velocidades por comando), no sobre MuJoCo real. El techo de acierto respecto al profesor se estima en 98 % por la propia conversión a texto.

## Capacidades

- Clasificación de decisión discreta: dado un estado textual del robot, devuelve exactamente una letra de entre las opciones listadas.
- Razonamiento de horizonte corto (0,5 s) en tareas de navegación hacia objetivo (`goto_target`).
- Seguimiento de instrucciones de formato estricto (salida de un solo carácter, sin explicación) mediante el system prompt indicado.
- Robustez parcial ante estados fuera de distribución, gracias al 20 % de ejemplos con desviaciones del camino.
- Capacidad multilingüe limitada al coreano en los datos de entrenamiento; el prompt de sistema está en inglés.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido: el pipeline declarado es `reinforcement-learning`, no generación de texto libre.

## Casos de uso

- Docencia de RL aplicado a LLM: reproduce el flujo completo (PPO en simulador → destilación LoRA → refinamiento RL) con el cuaderno de Colab enlazado, útil para cursos de aprendizaje por refuerzo.
- Investigación en destilación de políticas: sirve como referencia para medir cuánto de una política PPO se puede recuperar en un modelo de 0,8B con pocos cientos de ejemplos.
- Simulación de agentes en entornos tipo "tycoon" o robótica ligera: el modelo puede ocupar el rol de controlador de alto nivel en simuladores 2D donde la acción se reduce a una de cinco opciones.
- Prototipado rápido de controladores por lenguaje: permite sustituir reglas heurísticas por un modelo que lee el estado en texto y emite una acción, sin necesidad de una red específica.
- Evaluación comparativa de métodos de ajuste: útil para contrastar supervisado frente a RL con KL en una tarea de clasificación con recompensa definida.
- Generación de datos sintéticos de decisión: el modelo puede etiquetar estados nuevos en el mismo dominio para ampliar el conjunto de entrenamiento del profesor o de otros alumnos.
- Pruebas de robustez ante prompts: al ser un modelo pequeño y de dominio cerrado, sirve para estudiar cómo responde un LLM a estados textuales ambiguos o mal formados.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación propia del autor, aproximación 2D de la marcha):

| Modelo | Acierto en test (misma acción que el profesor) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio de éxito |
|---|---|---|---|---|
| Profesor (PPO) | 100,0 % | 100 % | 0 % | 12,7 s |
| Antes del entrenamiento | 39,2 % | 0 % | 0 % | — |
| Supervisado (LoRA) | 60,8 % | 100 % | 0 % | 13,7 s |
| RL (este adaptador) | 65,6 % | 100 % | 0 % | 12,8 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 0,8B, la inferencia en fp16 requiere aproximadamente 2 GB de VRAM para los pesos del base más el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (RTX 3050, RTX 4060, RTX 4090); en A100/H100 el modelo es sobredimensionado para la tarea.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y el adaptador no está publicado en GGUF.
- Latencia y throughput: no disponibles; la tarea exige una decisión cada 0,5 s, pero el autor no reporta tiempos de inferencia del LLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LINK-01 (este adaptador) | 0,8B base + LoRA | no disponible | Decisión discreta en robot simulado | Apache 2.0 | Hugging Face (32 descargas) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Política PPO "profesor" | no disponible | no aplica | Control de locomoción 2D | no disponible | Interna del proyecto CONNECT TYCOON |
| Otros adaptadores LoRA de decisión | variable | variable | variable | variable | no disponible |

No se dispone de comparaciones publicadas con modelos de decisión equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo la tarea `goto_target` con observaciones de 21 dimensiones y 5 acciones; fuera de ese contrato de entrada el modelo no es fiable.
- Evaluación sobre una aproximación 2D de la marcha, no sobre MuJoCo real; el propio autor advierte que los resultados pueden diferir del simulador.
- Conjunto de datos pequeño (593 ejemplos de entrenamiento): riesgo alto de sobreajuste y de degradación ante variaciones del formato del estado.
- Idiomas: los datos están en coreano; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación: puede devolver una letra no incluida en las opciones o una explicación, pese al system prompt; requiere validación de la salida en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No es un modelo de propósito general: no debe usarse para generación de texto, código, matemáticas ni atención al cliente.
- Advertencia explícita del autor: es un modelo de investigación y educación; antes de usarlo en un robot real hay que revalidarlo en ese robot y ese espacio.
- Sesgos: no documentados, pero al derivar de una política entrenada en un simulador concreto puede heredar sesgos del curso y de la tabla de velocidades empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v5-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuaderno de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Simulador web de entrenamiento: https://www.ezerai.xyz/robot-lab/world/
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL: https://www.aicitybuilders.com/robot
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Canal de YouTube SOLO BUILD: https://www.youtube.com/@solobuild.studio
