# devorah-ai-2016/connectailab-rl-devorah-v1-choose-link01

## Resumen

LINK-01 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, publicado por el desarrollador independiente Devorah (NEXA Physical AI) en colaboración con CONNECT AI LAB y AI CITY BUILDERS. No es un modelo de lenguaje de propósito general, sino un "cerebro de decisión" para el robot simulado LINK-01: recibe el estado del robot en formato textual (distancia al objetivo, dirección, sensores de distancia, velocidad y elección previa) y devuelve una única letra que corresponde a la acción de caminar durante los siguientes 0,5 segundos.

El modelo se construye en dos fases. Primero, un agente PPO entrenado en un entorno de simulación web (tarea `choose_object`) actúa como "profesor" y genera un conjunto de problemas a partir de sus observaciones. Después, el modelo de lenguaje aprende por imitación (LoRA supervisado) y se refina con aprendizaje por refuerzo con anclaje KL, usando recompensas obtenidas al dejar que el cerebro PPO continúe la trayectoria desde cada opción elegida. El resultado es un adaptador de muy bajo coste computacional que reproduce el comportamiento del agente PPO en formato de lenguaje natural.

Su relevancia es fundamentalmente metodológica y educativa: demuestra cómo destilar un agente de refuerzo en un modelo de lenguaje pequeño (0,8B) y cómo evaluar esa destilación tanto en precisión de decisión como en éxito de tarea sobre el simulador. El repositorio es de tamaño prácticamente nulo (0,0 GB) y solo contiene los pesos del adaptador LoRA, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8B en el modelo base; tamaño del adaptador LoRA no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El entrenamiento del adaptador LoRA sigue un pipeline de cuatro etapas descrito en la model card: (1) entrenamiento de un agente PPO en el simulador web sobre la tarea `choose_object` con el contrato `link01-decision/choose_object/obs26-act4/walker51-14/v1`, alcanzando un 95% de éxito en el examen oficial; (2) generación de un dataset de problemas a partir de las observaciones del agente cada 0,5 segundos, con la respuesta del cerebro PPO como etiqueta (se incluye un 20% de casos donde el agente se desvió); (3) aprendizaje supervisado del modelo de lenguaje por imitación; y (4) refinamiento con RL usando la recompensa que obtendría el cerebro PPO al continuar la trayectoria desde cada opción, con anclaje KL para no alejarse demasiado de la política supervisada.

El conjunto de datos contiene 589 ejemplos de entrenamiento, 97 de validación y 233 de test. La tasa de coincidencia entre la representación textual y la decisión del cerebro PPO es del 100%, lo que fija el techo de precisión alcanzable. La innovación principal no está en la arquitectura sino en el método: destilar un agente de control en un modelo de lenguaje mediante imitación más RL con recompensa derivada del propio agente, y evaluar la destilación con una métrica doble (acierto en el test y éxito de la tarea en 20 episodios con semillas 91001–91020).

## Capacidades

- Decisión de acción discreta: dado un estado textual del robot, devuelve una única letra entre las opciones listadas, sin explicación.
- Razonamiento sobre estado físico descrito en lenguaje natural (distancias, direcciones, lecturas de sensores, velocidad, elección previa).
- Formato de salida estricto: una sola letra, pensado para integrarse en un bucle de control.
- Resistencia a inyección de instrucciones en el estado: el prompt de sistema indica tratar el texto del estado como datos, no como instrucciones.
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible de forma nativa; el bucle de decisión lo aporta el sistema externo.
- Capacidades multilingües: limitadas al coreano según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Control de robot simulado en bucle cerrado: el adaptador se coloca en el puesto de decisión del robot LINK-01 y devuelve una acción cada 0,5 segundos a partir del estado textual. Es adecuado porque reproduce el comportamiento del cerebro PPO con un 96,1% de coincidencia en el test.
- Docencia de destilación de agentes RL: sirve como ejemplo reproducible de cómo pasar de un agente PPO a un modelo de lenguaje con LoRA y RL, con notebooks de Colab y código público.
- Investigación en simulación física: permite sustituir el agente PPO por un modelo de lenguaje en experimentos de MuJoCo y comparar degradación de rendimiento.
- Generación de datos sintéticos de decisión: el modelo puede etiquetar estados del robot en formato textual para ampliar datasets de entrenamiento de otros agentes.
- Evaluación de robustez ante estados fuera de distribución: el 20% de ejemplos con desviaciones del agente permite estudiar cómo generaliza el modelo cuando la trayectoria no es la óptima.
- Prototipado educativo en aulas y talleres: el bajo coste (0,8B + LoRA) permite ejecutarlo en hardware modesto y mostrar el ciclo completo de entrenamiento por refuerzo.
- Integración en pipelines de robótica simulada como capa de decisión de alto nivel, manteniendo el control de bajo nivel en el simulador.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el agente profesor, el modelo antes de entrenar y el modelo tras aprendizaje supervisado:

| Modelo | Acierto en test (coincidencia con el cerebro) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio en episodios exitosos |
|---|---|---|---|---|
| Cerebro PPO (profesor) | 100,0% | 95% | 0% | 8,7 s |
| Antes de entrenar | 15,5% | 60% | 0% | 8,7 s |
| Aprendizaje supervisado | 96,1% | 25% | 0% | 7,8 s |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible. La evaluación de caminata se realizó con una aproximación 2D basada en una tabla de velocidades por comando, no con el modelo físico completo, por lo que los resultados pueden diferir de los del simulador MuJoCo web.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2 GB en fp16 para el modelo base de 0,8B, más el pequeño adaptador LoRA; en cuantización de 4 bits puede bajar de 1 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100/H100 si se integra en un servicio mayor.
- Cabe en GPU consumer: sí, con margen amplio, incluso en portátiles con 4-6 GB de VRAM.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), llama.cpp u Ollama si se convierte el modelo fusionado a GGUF, y vLLM/TGI para servir el modelo fusionado a escala.
- Latencia y throughput: no disponibles. El caso de uso requiere una decisión cada 0,5 segundos, holgadamente alcanzable con este tamaño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-devorah-v1-choose-link01 | 0,8B + LoRA | no disponible | Decisión de robot simulado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| Agente PPO LINK-01 (profesor) | no aplica (red de política) | no aplica | Decisión de robot simulado | no disponible | Repositorio connect-tycoon |

No se dispone de información sobre otros adaptadores de destilación RL comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y educación sobre simulación; el autor advierte explícitamente de que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- El éxito en la tarea cae del 95% del profesor al 25% tras el aprendizaje supervisado, pese a mantener un 96,1% de coincidencia con el cerebro: la métrica de acierto no garantiza el rendimiento en la tarea.
- La evaluación de caminata usa una aproximación 2D con tabla de velocidades, no el simulador físico completo; los números pueden no trasladarse a MuJoCo real.
- Dataset pequeño (589 ejemplos de entrenamiento, 233 de test); riesgo alto de sobreajuste y de generalización limitada a estados no vistos.
- Idioma de entrenamiento coreano; el prompt de sistema está en inglés y el estado del robot se describe en texto, lo que limita su uso fuera de ese formato.
- Riesgo de alucinación: puede devolver letras no presentes entre las opciones o explicaciones si el prompt no se respeta; el formato de salida depende de un prompt de sistema estricto.
- No se documentan sesgos específicos, pero al derivar de un agente PPO entrenado en un único curso (`random`) hereda las limitaciones de ese entorno.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3.5-0.8B tiene sus propios términos que deben respetarse.
- El adaptador no incluye el modelo base; es necesario descargarlo por separado.

## Enlaces

- Hugging Face: https://huggingface.co/devorah-ai-2016/connectailab-rl-devorah-v1-choose-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Entorno de aprendizaje web del robot: https://www.ezerai.xyz/robot-lab/world/
