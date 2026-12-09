# bigeye35/connectailab-rl-healmu-v1-link01

## Resumen

connectailab-rl-healmu-v1-link01 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por bigeye35 (Jinhyung Jo, "healmu") en el marco de CONNECT AI LAB y AI CITY BUILDERS. No es un modelo de propósito general: es un "cerebro de decisión" para el robot simulado LINK-01, entrenado para leer el estado del robot en texto (distancia al objetivo, dirección, sensores de distancia, velocidad y última acción) y responder con una única letra que indica cómo caminar durante los siguientes 0,5 segundos. El problema que resuelve es el de destilar una política de aprendizaje por refuerzo (PPO) en un modelo de lenguaje, de forma que este pueda ocupar el puesto de decisión del robot en tareas de evitación de obstáculos.

El pipeline es explícito en la model card: primero se entrena una política PPO en un entorno web de aprendizaje (tarea `avoid_obstacles`, curso `a35fc98f`, 75 % en el examen oficial); después se genera un "cuaderno de problemas" convirtiendo cada observación del robot en texto con opciones de respuesta y la acción del cerebro como etiqueta (añadiendo un 20 % de situaciones con desviaciones); a continuación se hace aprendizaje supervisado con LoRA y, finalmente, un ajuste por refuerzo con recompensas derivadas de la simulación y una penalización KL que mantiene el modelo cerca de la política supervisada. El resultado es un adaptador de muy pequeño tamaño (el repositorio ocupa aproximadamente 0,0 GB) que mejora la tasa de éxito del 60 % (solo SFT) al 85 % (tras RL) en 20 episodios de evaluación.

La relevancia actual es doble: por un lado, demuestra que un modelo de lenguaje de 0,8 mil millones de parámetros puede sustituir a una política RL especializada en un dominio acotado; por otro, sirve como ejemplo reproducible de cómo convertir observaciones de un agente en problemas de elección múltiple y aplicarles PPO con recompensa de entorno. Es un modelo de investigación y educación, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones en el modelo base; el adaptador añade un conjunto reducido de parámetros LoRA (no disponible el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-0.8B, sin dato explícito) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors del adaptador; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | coreano (ko); el prompt de sistema y las opciones están en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de Qwen (Qwen3.5-0.8B) sobre el que se aplica un adaptador LoRA. El entrenamiento se divide en dos fases. La primera es un ajuste supervisado sobre 1.275 ejemplos de entrenamiento (258 de validación y 374 de test), generados a partir de las trayectorias de la política PPO en el curso `a35fc98f`: cada 0,5 segundos se convierte la observación del robot en un problema textual con opciones y la acción del cerebro como respuesta correcta, incluyendo un 20 % de ejemplos en los que el cerebro se desvió. La segunda fase es un ajuste por refuerzo tipo PPO donde la recompensa de cada opción se estima como el retorno que habría obtenido el cerebro si hubiera ejecutado esa opción y el resto de la trayectoria la hubiera completado la política original; se aplica una penalización KL para mantener al modelo cerca de la distribución supervisada.

La innovación destacable no está en la arquitectura, sino en el método de destilación: se transforma una política RL en un problema de clasificación textual con letras como salida, lo que permite sustituir el cerebro por un LLM sin cambiar la interfaz de decisión del robot. La model card reporta que la tasa de coincidencia entre el texto y la decisión del cerebro original (el techo de acierto) es del 99 %, lo que acota el error irreducible del enfoque. La evaluación de caminata se hizo con una aproximación 2D de la marcha (tabla de velocidades por comando del MuJoCo web), no con el simulador físico completo, lo que introduce una fuente de discrepancia reconocida por el autor.

## Capacidades

- Decisión de acciones discretas: dado un estado del robot en texto y un conjunto de opciones etiquetadas con letras, devuelve exactamente una letra.
- Evitación de obstáculos en el dominio `avoid_obstacles` del robot LINK-01.
- Razonamiento de un solo paso con horizonte de 0,5 segundos por decisión.
- Seguimiento de instrucciones de formato estricto (solo la letra, sin explicación) gracias al prompt de sistema.
- Robustez parcial ante estados con desviaciones respecto a la política del cerebro (entrenado con un 20 % de ejemplos de ese tipo).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada: el modelo está etiquetado solo para coreano; el prompt y las opciones de la model card están en inglés.

## Casos de uso

- Sustitución del cerebro RL en el simulador LINK-01: colocar el adaptador en el puesto de decisión del robot y comprobar si reproduce el comportamiento del cerebro PPO en el curso de entrenamiento; la model card reporta un 85 % de éxito en 20 episodios (semillas 91001–91020).
- Docencia de destilación RL a LLM: usar el repositorio y el cuaderno de Colab para mostrar el pipeline completo (PPO, generación de problemas, SFT con LoRA, RL con KL) en un curso de aprendizaje por refuerzo aplicado.
- Investigación sobre políticas textuales: comparar la tasa de acierto del adaptador (76,2 %) con el techo del 99 % para estudiar la pérdida de información al serializar observaciones continuas en texto.
- Evaluación de robustez ante desviaciones: alimentar al modelo con estados fuera de distribución (los que el cerebro original no visitó) y medir si la decisión sigue siendo válida, aprovechando el 20 % de ejemplos de desviación del entrenamiento.
- Prototipado de agentes de decisión de bajo coste: emplear un modelo de 0,8 B en lugar de un LLM grande para tareas de elección entre opciones acotadas, con la ventaja de que el adaptador ocupa muy poco espacio en disco.
- Reproducción de experimentos: reentrenar el adaptador con el código de CONNECT TYCOON y comparar curvas de SFT frente a RL en un dominio con recompensa medible.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación propia del autor, no benchmarks estándar):

| Modelo | Acierto en test (coincide con el cerebro) | Éxito en 20 episodios del mismo curso | Episodios con colisión | Tiempo medio en episodios exitosos |
|---|---|---|---|---|
| Cerebro (profesor PPO) | 100,0 % | 95 % | 10 % | 24,4 s |
| Antes del entrenamiento | 39,8 % | 0 % | 5 % | — |
| Solo SFT (LoRA) | 78,3 % | 60 % | 55 % | 26,7 s |
| SFT + RL (modelo publicado) | 76,2 % | 85 % | 30 % | 26,1 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,8 B en FP16 requiere alrededor de 1,6 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits o 4 bits cabría holgadamente en GPUs de 4–6 GB. El adaptador LoRA añade un consumo marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; para lotes grandes o despliegue concurrente, A100 o H100 sobran.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers + peft (el método documentado en la model card), vLLM o TGI fusionando previamente el adaptador LoRA en el modelo base, y llama.cpp/Ollama tras convertir los pesos a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una decisión de una sola letra, la generación es de un token por paso, lo que mantiene la latencia baja en cualquier backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-healmu-v1-link01 | 0,8 B (base) + LoRA | no disponible | Destilación de política PPO en LLM para LINK-01 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Política PPO original (brain.json) | no disponible | no aplica | Política RL tabular/neuronal en el simulador | no disponible | CONNECT AI WORLD |

No se dispone de comparativas con otros adaptadores de destilación RL→LLM en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve la tarea `avoid_obstacles` del robot LINK-01 en el curso de entrenamiento; no generaliza a otros robots, mapas o tareas sin reentrenamiento.
- Evaluación aproximada: la caminata se midió con una tabla de velocidades 2D derivada del MuJoCo web, no con el simulador físico completo; los resultados pueden diferir del entorno real.
- El propio autor advierte que es un modelo de investigación y educación y que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- Techo de acierto del 99 %: incluso en el mejor caso, el 1 % de las decisiones textuales no coinciden con el cerebro original, lo que puede acumular error en trayectorias largas.
- El RL mejora el éxito en episodios (85 %) pero reduce ligeramente el acierto en test respecto al SFT (76,2 % frente a 78,3 %), lo que indica un compromiso entre imitación y rendimiento en el entorno.
- Idiomas: etiquetado solo para coreano; el prompt de sistema y las opciones están en inglés, por lo que el uso en castellano no está validado.
- Riesgo de alucinación: aunque el formato de salida es de una letra, el modelo podría devolver una opción no listada o texto adicional si se sale del prompt de sistema; conviene validar la salida.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del robot recae en el integrador.
- No se documentan sesgos, pero al entrenarse sobre un único curso y una única política, el adaptador hereda los sesgos de comportamiento de esa política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bigeye35/connectailab-rl-healmu-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuaderno de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Repositorio de código CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Laboratorio web de aprendizaje del robot: https://www.ezerai.xyz/robot-lab/world/
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- YouTube Healmu: https://www.youtube.com/@healingmusic35
- Instagram 4topresso: https://www.instagram.com/4topresso
- Tadak Run: https://tadakrun.com/home
