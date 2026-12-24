# ghostai1/ccengine1

## Resumen
`ghostai1/ccengine1` es un repositorio publicado en Hugging Face por el usuario ghostai1 el 12 de marzo de 2025 que, pese a su identificador y a estar alojado como modelo, no contiene pesos de un modelo de lenguaje: la model card describe una demo de agente de IA para un entorno de juego tipo Mario, con etiquetas que la presentan como "Customer Experience Bot Demo" y "CX AI LLM". El autor mezcla dos narrativas incompatibles (un bot de experiencia de cliente y un agente RL para plataformas) y no publica ningun artefacto verificable de IA generativa.

El sistema descrito combina un agente de aprendizaje por refuerzo con PPO entrenado sobre un entorno personalizado de Mario, un planificador A* para navegacion con evitacion dinamica de obstaculos y heuristicas basadas en reglas para el comportamiento enemigo. El tamaño del agente RL se declara en unos 50 MB y se disena para ejecutarse en CPU en el plan gratuito de Hugging Face Spaces, con interfaz Gradio y graficas de metricas en Matplotlib.

Su relevancia es baja para evaluacion tecnica de modelos: no hay arquitectura transformer, ni parametros, ni contexto, ni cuantizaciones, ni benchmarks. Resulta util unicamente como ejemplo de demo interactiva de agentes para videojuegos y como caso de estudio de model cards confusas o inconsistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LLM: agente RL con PPO (Stable-Baselines3) mas heuristicas y planificacion A* sobre entorno Gym |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (la card menciona un agente de ~50 MB, sin formato declarado) |

## Arquitectura y entrenamiento
La documentacion describe un pipeline hibrido de control de juego. Por un lado, un agente de refuerzo con PPO ajustado sobre un entorno propio basado en `gym-super-mario-bros`, con funcion de recompensa personalizada (+10 por moneda, +50 por derrotar enemigos, +1000 por completar el nivel). Por otro, un planificador A* con deteccion de colisiones en tiempo real frente a Goombas y Koopas, y una capa de reglas que ajusta la dificultad de los enemigos con patrones de emboscada, variacion de velocidad y movimiento predictivo.

El preprocesado del estado del juego convierte los pixeles de pantalla en una rejilla de 84x84, normalizada a [0, 1], con apilado de 4 fotogramas consecutivos para capturar velocidad y dinamica temporal; la salida se almacena en `mario_states.csv`. La card cita mejoras de jugabilidad como controles de salto ajustados por fisica, generacion probabilistica de potenciadores (20 % para Super Mushroom) y efectos climaticos adaptativos (lluvia, viento) que afectan al movimiento. No se documentan numero de tokens, composicion de dataset, ni fases de RLHF o DPO, ya que el artefacto no es un modelo de lenguaje.

## Capacidades
- Simulacion de partidas de Mario controladas por un agente, con modos "Exploration" (recoleccion de monedas) y "Speedrun" (completar el nivel lo antes posible).
- Navegacion mediante planificacion A* con evitacion dinamica de obstaculos.
- Comportamiento enemigo basado en reglas con dificultad adaptativa.
- Monitorizacion de latencia por etapa (pathfinding, IA de enemigos, actualizacion de jugabilidad) usando `time.perf_counter()`.
- Visualizacion de metricas con Matplotlib: grafico de barras de latencia y grafico de lineas de tasa de exito.
- Interfaz interactiva en Gradio con tema oscuro personalizado.
- Declaracion de compatibilidad conceptual con Amazon SageMaker, Azure Machine Learning y FastAPI para despliegue.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes multi-paso ni multilingues.

## Casos de uso
- Docencia en IA para videojuegos: usar la demo para mostrar como se combina RL con planificacion clasica y observar el efecto de la recompensa en el comportamiento del agente.
- Prototipado de agentes de control en entornos 2D: reutilizar el patron estado-pixeles 84x84 + apilado de 4 fotogramas + PPO como plantilla para otros juegos de plataformas.
- Docencia sobre planificacion: explicar A* en tiempo real con evidencia visual de la evitacion de obstaculos y el coste en milisegundos por etapa.
- Analisis de comportamiento enemigo: estudiar heuristicas adaptativas (velocidad, emboscadas, movimiento predictivo) en un entorno controlado y reproducible.
- Evaluacion de requisitos de despliegue en CPU: comprobar que un agente de ~50 MB y una demo Gradio funcionan en hardware sin GPU, util como referencia de costes.
- Revision critica de documentacion de modelos: usar el repositorio como ejemplo practico de model card incoherente (etiquetas de bot de CX frente a contenido de agente de juego) para formar a revisores tecnicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento es una tasa de finalizacion de nivel del 90 % "simulada", sin protocolo, numero de episodios ni semillas documentados. Los ejemplos delatencia (pathfinding 5 ms, IA enemiga 3 ms, actualizacion de juego 2 ms) aparecen como salida ilustrativa de la interfaz, no como medicion reproducible.

## Requisitos de hardware
- Inferencia en CPU: el autor indica explicitamente ejecucion con hardware CPU y Python 3.9+ en el plan gratuito de Spaces, sin GPU.
- VRAM: no disponible; al no haber pesos de un modelo de lenguaje, no se requiere VRAM dedicada.
- GPU recomendadas: ninguna; no hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no aplica segun la informacion disponible.
- Opciones de despliegue: Hugging Face Spaces con Gradio (`gradio==4.44.0`), empaquetado con `requirements.txt` y `app.py`; la card menciona compatibilidad conceptual con SageMaker, Azure ML y FastAPI, sin artefactos concretos.
- Latencia y throughput: ejemplos de la interfaz en el rango de milisegundos por etapa; no hay medidas de throughput ni de episodios por segundo.

## Comparativa con modelos similares
No disponible. No se han proporcionado modelos comparables de la misma categoria (agentes RL para juegos de plataformas ni LLMs) con datos verificables; el repositorio no registra descargas ni likes, y sus etiquetas no permiten fijar una categoria tecnica inequivoca.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghostai1/ccengine1 | no disponible | no disponible | 90 % de exito "simulado", sin protocolo | MIT | Hugging Face, 0 descargas, 0 likes |
| Alternativas RL para Mario (PPO/Stable-Baselines3) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas como bot de atencion al cliente | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Incoherencia de la documentacion: las etiquetas hablan de "Customer Experience Bot Demo" y "CX AI LLM", mientras el contenido describe un agente RL para Mario; no hay pruebas de ninguna capacidad de LLM.
- Ausencia de artefactos: no se declaran formatos de pesos, ficheros de modelo, configuracion ni tokenizer; no es posible cargar el repositorio como modelo con `transformers`, vLLM o llama.cpp.
- Metricas no verificables: la tasa del 90 % de finalizacion esta etiquetada como simulada, sin numero de episodios, semillas ni entorno reproducible publicado.
- Riesgo de alucinacion no aplica al no existir componente generativo de texto, pero si existe riesgo de sobreinterpretacion de la documentacion por parte de terceros.
- Licencia MIT sobre el repositorio no aclara derechos de terceros sobre el entorno `gym-super-mario-bros`, sprites o marcas asociadas a Nintendo.
- Idiomas y sesgos: no hay datos; el sistema no procesa lenguaje natural.
- Despliegue en produccion: sin tests, sin control de versiones de dependencias documentado y sin soporte comunitario (0 descargas, 0 likes, sin pipeline declarado).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ghostai1/ccengine1
- Repositorio `gym-super-mario-bros` (referenciado en la card): https://github.com/Kautenja/gym-super-mario-bros
- Stable-Baselines3 (PPO citado en la card): https://stable-baselines3.readthedocs.io/
- Gradio: https://www.gradio.app/
