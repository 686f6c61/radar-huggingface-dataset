# euniejeon/comfa

## Resumen

ComFa es una política de vision-language-action (VLA) construida sobre π0.5 y ajustada para el benchmark LIBERO-Goal, desarrollada por euniejeon en el marco del trabajo *Composing from Atoms: Interleaved SFT-RL with Atomic-Length Rollouts for Compositional VLA Manipulation*. El modelo aborda un problema concreto de la robótica manipulativa: las políticas VLA ejecutan habilidades atómicas de forma fiable, pero fallan al encadenarlas en tareas compuestas ordenadas.

La propuesta combina dos etapas: un SFT con rollouts atómicos reetiquetados con instrucciones compuestas, y un RL anclado a SFT (PPO y después GRPO) que explora los estados de transición entre subtareas, consolidando los éxitos descubiertos mediante SFT sobre los propios rollouts de la política. Todo ello sin demostraciones compuestas.

El repositorio ocupa 16,6 GB y contiene `full_weights.pt`, el state dict completo en float32 del modelo RLinf π0.5, incluida la cabeza de valor usada durante RL. Se publica como fine-tune del checkpoint `RLinf/RLinf-Pi05-LIBERO-130-fullshot-SFT`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5 (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch state dict (`full_weights.pt`, float32) |
| Modelo base | RLinf/RLinf-Pi05-LIBERO-130-fullshot-SFT |
| Pipeline | robotics |
| Tamano del repositorio | 16,6 GB |

## Arquitectura y entrenamiento

ComFa parte de π0.5, una política VLA que combina percepción visual, comprensión del lenguaje e instrucciones de acción para control robótico. El entrenamiento se organiza en varias fases sobre tres tareas atómicas de LIBERO-Goal (denominadas A, B y C): SFT con rollouts atómicos reetiquetados con instrucciones compuestas, PPO sobre transiciones construidas entre subtareas, SFT sobre rollouts autogenerados por la política, GRPO con guía de prefijo de éxito y un SFT final sobre transiciones de dos y tres tareas.

La innovación técnica central es el uso exclusivo de rollouts de longitud atómica y la ausencia de demostraciones compuestas: el modelo aprende a cambiar a la siguiente subtarea cuando la anterior está visiblemente completada, y el RL explora los estados de handoff entre subtareas que el SFT por sí solo no cubre. Las instrucciones compuestas unen dos o tres instrucciones atómicas con "and" y se proporcionan como una única instrucción durante todo el episodio. No se dispone de datos sobre el número de tokens, la composición del dataset ni detalles de la arquitectura interna de π0.5 en la información proporcionada.

## Capacidades

- Ejecución de tareas de manipulación robótica en el entorno LIBERO-Goal, tanto atómicas como compuestas.
- Encadenamiento de habilidades atómicas en tareas compuestas de dos y tres subtareas ordenadas.
- Seguimiento de instrucciones en lenguaje natural, incluidas instrucciones compuestas unidas con "and".
- Control guiado por percepción visual (vision-language-action).
- Evaluación reportada en LIBERO-Goal, RoboLab-Blocks, RoboLab-Objects, LIBERO-90 y RoboCasa365.
- No se documentan capacidades de tool calling, agentes de texto, razonamiento multi-paso fuera del entorno robótico ni capacidades multilingües.

## Casos de uso

- Evaluación de investigación en manipulación compositiva: el modelo sirve como referencia para medir la transferencia de habilidades atómicas a tareas compuestas en LIBERO-Goal, comparando tasas de éxito atómicas y compuestas.
- Benchmarking de métodos SFT-RL para VLA: permite reproducir la comparativa del paper frente a políticas entrenadas solo con SFT o solo con RL sobre el mismo modelo base.
- Entrenamiento de políticas robóticas sin demostraciones compuestas: útil en escenarios donde solo se dispone de datos de habilidades atómicas y se necesita que el robot encadene subtareas.
- Estudio de estados de transición (handoff): el modelo y su cabeza de valor permiten analizar cómo se comporta la política en los instantes de cambio entre subtareas.
- Base para fine-tuning en dominios robóticos adicionales: al ser un fine-tune de π0.5, puede reutilizarse como punto de partida en tareas de manipulación con instrucciones compuestas.
- Validación de generalización entre suites: los resultados en RoboLab-Objects, LIBERO-90 y RoboCasa365 permiten usar el modelo para estudiar transferencia fuera de LIBERO-Goal.
- Investigación en RL con guía de prefijo de éxito: el checkpoint con cabeza de valor incluida facilita reproducir las fases de PPO y GRPO del método.

## Benchmarks y rendimiento

La model card indica que el paper reporta tasas de éxito (%) en LIBERO-Goal y RoboLab-Blocks, así como en cuatro suites adicionales (Suite 1 de RoboLab-Objects, Suites 2-3 de LIBERO-90 y Suite 4 de RoboCasa365), y afirma que ComFa obtiene la mayor media de éxito compositivo preservando el rendimiento atómico. Sin embargo, los valores numéricos están únicamente en las figuras `assets/results_main.png` y `assets/results_suites.png`, no en texto extraído, por lo que no se dispone de cifras concretas.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio contiene 16,6 GB de pesos en float32, lo que da una cota inferior aproximada de memoria para cargar el state dict completo; no se especifica el tamaño real del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado es descargar el checkpoint con `hf download` y ejecutar `scripts/evaluate.sh` del repositorio `github.com/euniejeon/comfa-code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComFa (euniejeon/comfa) | no disponible | no disponible | Mejor media compositiva según el paper (sin cifras en texto) | no disponible | Hugging Face, 0 descargas, 0 likes |
| RLinf/RLinf-Pi05-LIBERO-130-fullshot-SFT | no disponible | no disponible | Modelo base de ComFa | no disponible | Hugging Face |
| π0.5 (modelo base original) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado en LIBERO-Goal y en tres tareas atómicas concretas (A, B, C); su generalización fuera de ese conjunto no está cuantificada en la información disponible.
- Las instrucciones compuestas se limitan a unir dos o tres instrucciones atómicas con "and"; no se documenta soporte para composiciones más complejas.
- La licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se especifican sesgos, idiomas soportados ni riesgos de alucinación; al tratarse de una política robótica, el riesgo principal es el fallo de ejecución física en entornos reales.
- El repositorio tiene 0 descargas y 0 likes, y no se ha validado de forma independiente.
- Los pesos se publican en float32 e incluyen la cabeza de valor de RL; no hay versiones cuantizadas ni formatos alternativos.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/euniejeon/comfa
- Modelo base: https://huggingface.co/RLinf/RLinf-Pi05-LIBERO-130-fullshot-SFT
- Código: https://github.com/euniejeon/comfa-code
