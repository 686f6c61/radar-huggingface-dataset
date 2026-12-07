# hwihwalab/connectailab-rl-CHOCO-BRAIN-v1-link01

## Resumen

connectailab-rl-CHOCO-BRAIN-v1-link01 es un adaptador LoRA (PEFT) publicado por Hwihwa Lab sobre el modelo base Qwen/Qwen3.5-0.8B. Se presenta como una "corteza de razonamiento espacial encarnado" para el robot humanoide bípedo LINK-01, orientada a la evitación dinámica de obstáculos y a la navegación sensorimotora mediante telemetría Lidar de 21 dimensiones. El modelo no es un LLM conversacional al uso, sino un adaptador de política de decisión que transforma observaciones espaciales en comandos discretos de locomoción.

La propuesta técnica se articula en torno al protocolo JEV (Judgment-Evaluation-Verification) y a un ajuste fino con aprendizaje por refuerzo (PPO) sobre un conjunto destilado de 2.530 preguntas (1.770 de entrenamiento) derivadas de decisiones de marcha reales. El autor declara una latencia de inferencia de 50 ms para convertir ventanas sensoriales de 0,5 s en cinco comandos discretos de marcha, con una trayectoria media de recorrido de 25 s en un circuito de slalom con cinco obstáculos y 3,4 m de longitud.

Su relevancia actual reside en la creciente línea de trabajo que reutiliza modelos de lenguaje pequeños como cabezas de política para robótica encarnada en el borde (edge AI), combinando un backbone de 0,8 mil millones de parámetros con un adaptador de bajo rango. La licencia Apache-2.0 y el tamaño del repositorio (0,1 GB) facilitan su experimentación local, aunque la documentación disponible es fundamentalmente descriptiva y no incluye resultados cuantitativos de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA/PEFT |
| Parametros totales | 0,8 mil millones (modelo base); adaptador LoRA de rango bajo, número exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La contribución propia es un módulo LoRA entrenado con PEFT que especializa el backbone para una tarea de política sensorimotora: la entrada es una observación de 21 dimensiones que combina un vector objetivo, once rayos de proximidad Lidar, velocidad bidimensional y cinco elecciones históricas de marcha. La salida son comandos discretos de locomoción (el autor menciona cinco comandos de gait en una ventana de 0,5 s).

El entrenamiento combina ajuste supervisado (SFT) sobre un conjunto destilado de 1.770 decisiones de marcha reales y aprendizaje por refuerzo con PPO, enmarcado en el protocolo JEV (Judgment-Evaluation-Verification) y en un pipeline de sim-a-real apoyado en el simulador CONNECT AI WORLD y, según las etiquetas, MuJoCo. El autor declara que el modelo opera con "cero alucinación" en la tarea de evitación de obstáculos, afirmación que debe interpretarse como una propiedad del espacio de salida discreto y acotado, no como una garantía formal. No se especifican el número de tokens de entrenamiento del backbone, la composición del dataset lingüístico ni detalles del proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de comandos discretos de locomoción (gating de marcha) a partir de telemetría sensorimotora de 21 dimensiones.
- Evitación dinámica de obstáculos en circuitos con múltiples barreras agrupadas (evaluado en un slalom de cinco obstáculos).
- Navegación autónoma y planificación de trayectoria a nivel de política reactiva de baja latencia.
- Razonamiento espacial sobre proximidad Lidar (once rayos) y vector objetivo.
- Integración de memoria corta de decisiones previas (cinco elecciones históricas de marcha) para mantener coherencia de gait.
- Soporte de despliegue en el borde (on-device, edge AI) por su tamaño reducido.
- Capacidades multilingües limitadas a inglés y coreano, heredadas del modelo base y sin función aparente en la tarea robótica.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.

## Casos de uso

- Evitación de obstáculos en humanoides bípedos: el adaptador convierte once rayos Lidar y la velocidad actual en un comando de marcha cada 50 ms, adecuado para bucles de control reactivo en pasillos con obstáculos móviles.
- Gating de locomoción de baja latencia: al sustituir un planificador clásico por una política neuronal de 0,8B parámetros, se puede ejecutar en la computadora de a bordo del robot y reducir la dependencia de un enlace de red.
- Navegación en almacenes y entornos industriales: la ventana de observación de 0,5 s y el historial de cinco decisiones permiten gestionar pasillos estrechos con barreras agrupadas, como el slalom de 3,4 m descrito.
- Investigación en sim-a-real: el adaptador sirve como punto de partida para experimentos de transferencia desde CONNECT AI WORLD o MuJoCo a un robot físico, gracias a la licencia Apache-2.0 y al reducido tamaño del repositorio.
- Robots cuadrúpedos y plataformas legged: aunque el modelo se presenta para LINK-01, la interfaz de 21 dimensiones es reutilizable en otras plataformas con Lidar y odometría similares, previo reentrenamiento del adaptador.
- Docencia y prototipado de políticas encarnadas: un equipo puede cargar el adaptador PEFT sobre Qwen3.5-0.8B en una GPU de consumo y reproducir el pipeline de decisión sin infraestructura de entrenamiento a gran escala.
- Teleoperación asistida: el modelo puede generar comandos candidatos de marcha que un operador supervise, actuando como capa de seguridad reactiva ante obstáculos no previstos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas descriptivas de la tarea propia: latencia de inferencia de 0,05 s (50 ms), ventana sensorial de 0,5 s, cinco comandos discretos por ventana, 2.530 preguntas totales (1.770 de entrenamiento), recorrido medio de 25,0 s y un circuito de slalom de 3,4 m con cinco obstáculos. No se proporcionan valores de MMLU, HumanEval, GSM8K ni de éxito en la tarea comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 0,8B parámetros ocupa aproximadamente 1,6 GB en FP16 y alrededor de 0,5-0,9 GB en cuantizaciones de 4-8 bits, a lo que se suma el adaptador LoRA (repositorio de 0,1 GB). Cifras orientativas, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. Para despliegue en el borde se puede considerar Jetson Orin.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer recientes, dado el tamaño del backbone.
- Opciones de despliegue: PEFT sobre transformers; llama.cpp u Ollama si se convierte el modelo fusionado a GGUF; vLLM o TGI para servir el backbone con el adaptador. El adaptador requiere cargar primero Qwen3.5-0.8B.
- Latencia y throughput: el autor declara 50 ms por inferencia en el escenario de control descrito. No se especifican throughput agregado ni latencia en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-CHOCO-BRAIN-v1-link01 | 0,8B (base) + LoRA | No disponible | Política de navegación y evitación de obstáculos | Apache-2.0 | Hugging Face (63 descargas) |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | LLM generalista | No disponible en la información | Hugging Face |
| connectailab-rl-CHOCO-BRAIN_GUARD-v1 | No disponible | No disponible | Corteza ejecutiva del mismo ecosistema | No disponible en la información | Hugging Face |
| neuro-robo-connectome | No disponible | No disponible | Modelo fundacional del ecosistema Hwihwa Lab | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card es fundamentalmente promocional y no incluye resultados de evaluación independientes; las afirmaciones de "cero alucinación" y latencia de 50 ms no están respaldadas por datos públicos verificables.
- El adaptador está especializado en una tarea muy concreta (evitación de obstáculos con telemetría de 21 dimensiones) y no debe esperarse un comportamiento de LLM generalista tras cargarlo.
- La interfaz de observación de 21 dimensiones está calibrada para LINK-01 y el simulador CONNECT AI WORLD; su transferencia a otras plataformas requiere reentrenamiento y validación.
- Riesgo de sobreajuste al circuito de evaluación (slalom de cinco obstáculos, 3,4 m); no se documenta validación en entornos diversos.
- El rendimiento en el mundo real (sim-a-real) no está cuantificado; pueden aparecer fallos por diferencias de dinámica, ruido de sensores o latencias de actuadores.
- Idiomas limitados a inglés y coreano; la documentación principal está en inglés y la versión coreana en un README separado.
- Aunque la licencia es Apache-2.0 y permite uso comercial, la ausencia de garantías y de evaluación externa desaconseja su despliegue en producción sin una validación propia exhaustiva.
- El número de descargas (63) y de likes (0) sugiere una adopción muy limitada y escasa revisión por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- README en coreano: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN-v1-link01/blob/main/README_KR.md
- Licencia: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN-v1-link01/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Hwihwa-Lab/connectailab-rl-CHOCO-BRAIN-v1-link01
- Laboratorio: https://huggingface.co/hwihwalab
- Demo 3D en Spaces: https://huggingface.co/spaces/hwihwalab/neuro-robo-studio
- Modelo fundacional del ecosistema: https://huggingface.co/hwihwalab/neuro-robo-connectome
- Corteza ejecutiva CHOCO-BRAIN GUARD: https://huggingface.co/hwihwalab/connectailab-rl-CHOCO-BRAIN_GUARD-v1
- Simulador CONNECT AI WORLD: https://www.ezerai.xyz/robot-lab/world/
