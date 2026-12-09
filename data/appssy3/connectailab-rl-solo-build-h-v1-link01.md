# appssy3/connectailab-rl-solo-build-h-v1-link01

## Resumen

LINK-01 es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por el colectivo CONNECT AI LAB en colaboración con AI CITY BUILDERS. No es un modelo de lenguaje de propósito general: es un modelo de decisión para el robot simulado LINK-01, entrenado para leer el estado actual del robot (distancia y dirección al objetivo, sensores de distancia, velocidad y acción previa) y responder con una única letra que representa cómo caminar durante los siguientes 0,5 segundos. La tarea concreta es `goto_target`.

El interés técnico del modelo reside en su método de construcción: primero se entrena una política PPO en un simulador web (el "cerebro" o brain.json), después se generan pares observación-en-texto / acción del cerebro para crear un dataset de decisión (544 ejemplos de entrenamiento, 103 de validación y 163 de test) y finalmente se ajusta el modelo base con LoRA mediante aprendizaje supervisado y una etapa posterior de refuerzo con PPO y anclaje KL. El resultado es un modelo de 0,8 mil millones de parámetros que imita la política de un agente RL en un dominio de robótica de decisión discreta.

Se trata de un artefacto de investigación y educación, con licencia Apache 2.0 y orientado al idioma coreano, que demuestra una técnica de destilación de políticas RL hacia modelos de lenguaje. Su relevancia es metodológica, no de rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantización del base no especificada) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 0,8 mil millones de parámetros (Qwen3.5-0.8B) mediante LoRA. El entrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT) sobre 544 pares de observación textual y acción del cerebro PPO, y después una fase de refuerzo con PPO en la que se asigna recompensa a cada opción según el retorno obtenido al dejar que el cerebro continúe caminando desde esa elección, con un término KL que mantiene al modelo cerca de la política supervisada.

La política "profesor" (brain.json) se entrenó con PPO en un simulador web sobre el curso `0a1dddf1` con la tarea `goto_target` y la convención `link01-decision/goto_target/obs21-act5/walker51-14/v1`, alcanzando un 100 % en el examen oficial. El dataset incluye un 20 % de ejemplos donde el cerebro tomó una acción distinta a la óptima para cubrir situaciones de desviación. La evaluación de la política destilada se realizó sobre 20 episodios con semillas 91001–91020 usando una aproximación 2D de la marcha basada en una tabla de velocidades por comando, no en el simulador MuJoCo real.

## Capacidades

- Decisión discreta de siguiente acción motora (una de cinco opciones, identificadas por letra) a partir de una observación textual del estado del robot.
- Generación de una única letra como salida, sin explicación, siguiendo el formato de instrucción del autor.
- Interpretación de observaciones estructuradas (distancia, dirección, sensores, velocidad, acción previa).
- Capacidad multilingüe limitada al coreano en el dominio de la tarea.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento generalista.
- No dispone de modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Investigación en destilación de políticas RL: el modelo sirve como ejemplo reproducible de cómo convertir una política PPO en un modelo de lenguaje mediante SFT más PPO con anclaje KL.
- Educación en aprendizaje por refuerzo: el notebook de Colab y el repositorio CONNECT TYCOON permiten replicar el pipeline completo (simulador, generación de dataset, LoRA, evaluación).
- Evaluación de imitación de políticas: comparar la tasa de coincidencia con el cerebro profesor (82,2 % en test) para estudiar la fidelidad de la destilación.
- Prototipado de controladores basados en lenguaje para robótica simulada, antes de trasladar la lógica a un controlador clásico.
- Generación de datasets sintéticos de decisión a partir de un profesor RL, reutilizables para entrenar otros modelos.
- Benchmark de métodos de alineación (SFT frente a SFT+PPO) en dominios de acción discreta y horizonte corto.

## Benchmarks y rendimiento

| Modelo | Acierto en test (misma acción que el cerebro) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio de éxito |
|---|---|---|---|---|
| Cerebro (profesor) | 100,0 % | 100 % | 0 % | 13,2 s |
| Antes del entrenamiento | 47,9 % | 0 % | 0 % | — |
| Aprendizaje supervisado (LoRA) | 82,2 % | 100 % | 0 % | 13,5 s |
| Refuerzo (PPO) | 81,6 % | 100 % | 0 % | 13,5 s |

Los datos proceden de la model card del autor. La evaluación de marcha usa una aproximación 2D basada en una tabla de velocidades por comando, no el simulador MuJoCo, por lo que los resultados pueden diferir de la simulación real.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en FP16 para el modelo base de 0,8 mil millones de parámetros, más el adaptador LoRA (tamaño no especificado).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también CPU para inferencia puntual.
- Cabe en GPU consumer sin problemas, e incluso en entornos integrados con cuantización de 4 bits (no documentada por el autor).
- Opciones de despliegue: transformers con PEFT, llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI son viables tras fusionar los pesos.
- Latencia y throughput: no disponibles. Para una tarea de decisión de una letra, la latencia dominante es el preprocesado de la observación, no la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LINK-01 (este modelo) | 0,8 B + LoRA | No disponible | Decisión robótica discreta | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8 B | No disponible | Lenguaje general | No disponible | Hugging Face |
| Política PPO brain.json (profesor) | No disponible | No aplica | Decisión robótica | No disponible | Repositorio del autor |

No se conocen modelos públicos directamente comparables en la misma tarea (decisión robótica destilada en un LLM de 0,8 B); la comparación más cercana es con su propio modelo base y con la política PPO original.

## Limitaciones y advertencias

- Modelo de investigación y educación: el autor advierte explícitamente que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- Dominio muy restringido: solo resuelve la tarea `goto_target` con cinco acciones discretas; no generaliza a otras tareas ni a otros robots.
- Evaluación aproximada: la marcha se puntúa con una tabla de velocidades 2D, no con MuJoCo, por lo que los resultados de éxito pueden no trasladarse al simulador real.
- El refuerzo no mejora al aprendizaje supervisado en acierto (81,6 % frente a 82,2 %), lo que sugiere un margen de mejora limitado en la fase PPO.
- Riesgo de alucinación en la salida: el modelo podría devolver letras fuera del conjunto de opciones o explicaciones no solicitadas si la instrucción no se respeta.
- Idioma coreano y formato de instrucción muy específicos; fuera de ese formato el comportamiento no está caracterizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Sin datos publicados sobre sesgos, robustez ante entradas adversariales ni comportamiento fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Simulador web de aprendizaje: https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- Canal de YouTube SOLO BUILD: https://www.youtube.com/@solobuild.studio
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
