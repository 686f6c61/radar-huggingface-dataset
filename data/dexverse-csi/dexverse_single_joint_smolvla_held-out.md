# Dexverse-CSI/DexVerse_single_Joint_smolvla_held-out

## Resumen

DexVerse_single_Joint_smolvla_held-out es un checkpoint de política robótica publicado por Dexverse-CSI, entrenado sobre la base del modelo visión-lenguaje-acción SmolVLA. Está orientado a manipulación diestra (dexterous manipulation) en un brazo robótico único y a la generalización composicional entre tareas y manos (cross-embodiment): el modelo se entrena en 54 celdas de la forma (tarea, mano) y se evalúa en 6 celdas retenidas que combinan tareas y manos no vistas conjuntamente.

El checkpoint contiene 450.067.785 parámetros en formato safetensors y ocupa 0,9 GB en el repositorio. Se distribuye como `pretrained_model` de LeRobot, junto con un `settings.json`, un documento `CONVENTION.md` y métricas de evaluación por celda en `eval/metrics.json`.

Su relevancia radica en que cuantifica explícitamente el coste de la generalización composicional: el modelo alcanza un 72,3 % de éxito en las celdas entrenadas (1952/2700 episodios) frente a un 30,7 % en las celdas retenidas (92/300 episodios), con 50 episodios por celda y nuevas configuraciones iniciales. Es un punto de referencia útil para investigar transferencia entre morfologías de mano en políticas VLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA, espacio de acciones conjunto (joint space) |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma SmolVLA: una política de visión-lenguaje-acción que condiciona la generación de acciones sobre observaciones visuales y una instrucción en lenguaje natural. En esta variante concreta, la salida se formula en espacio de articulaciones (joint space), sin espacio de mano intermedio, según indica la model card ("hand space: none (joint space)").

El entrenamiento se realizó sobre el conjunto DexVerse de brazo único, cubriendo 54 celdas de (tarea, mano). Las celdas retenidas para evaluación son FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia formulación VLA y la evaluación de generalización composicional.

## Capacidades

- Control robótico de brazo único en espacio de articulaciones (joint space) a partir de observaciones visuales e instrucciones de tarea.
- Manipulación diestra: las tareas evaluadas incluyen golpeo con martillo (FunctionalHammerStrike), vertido de lata (FunctionalPourCan), agarre de olla (GraspPot), levantamiento de tapa (LiftLid), apertura de microondas (OpenMicrowave) y recogida de cubo (PickCube).
- Generalización composicional entre tareas y morfologías de mano (shadow, allegro, leap, sharpa, wuji, inspire), evaluada en celdas no vistas durante el entrenamiento.
- Política condicionada por lenguaje: las tareas se especifican como instrucciones textuales.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito ni procesamiento de audio.

## Casos de uso

- Evaluación de generalización composicional en investigación: el checkpoint sirve como referencia para medir cuánto degrada el rendimiento al combinar una tarea vista con una mano no vista en el mismo contexto de entrenamiento (30,7 % frente a 72,3 %).
- Benchmark de políticas VLA en robótica diestra: permite comparar arquitecturas alternativas sobre las mismas 6 celdas retenidas con 50 episodios por celda y nuevas configuraciones iniciales.
- Transferencia entre morfologías de mano: útil para estudiar qué manos (shadow, allegro, leap, sharpa, wuji, inspire) generalizan mejor cuando se retienen celdas específicas.
- Prototipado de tareas de manipulación con objetos cotidianos: vertido, apertura de microondas, levantamiento de tapas y agarre de recipientes, con la política cargada como `pretrained_model` de LeRobot.
- Línea base para ajuste fino (fine-tuning) en un brazo concreto: al estar en espacio de articulaciones, puede adaptarse a una configuración de robot específica partiendo de los pesos publicados.
- Análisis de fallos en producción robótica: el archivo `eval/metrics.json` con resultados por celda permite identificar qué combinaciones de tarea y mano fallan más y priorizar datos de entrenamiento adicionales.
- Reproducibilidad de experimentos: el repositorio incluye `settings.json` y `CONVENTION.md`, lo que facilita replicar la configuración de evaluación y las convenciones de espacio de acciones.

## Benchmarks y rendimiento

| Conjunto | Celdas | Episodios | Tasa de éxito |
|---|---|---|---|
| Celdas retenidas (held-out) | 6 | 92/300 | 30,7 % |
| Celdas entrenadas | 54 | 1952/2700 | 72,3 % |

Evaluación con 50 episodios por celda y nuevas configuraciones iniciales. Las celdas retenidas son FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 450.067.785 parámetros, 0,9 GB en el repositorio en safetensors (precisión no especificada).
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros, la inferencia en FP16/BF16 requiere del orden de 1 GB para los pesos, más el coste del codificador visual y los búferes de observación.
- GPU recomendadas: no disponible; al tratarse de una política robótica de 450 M de parámetros, es plausible su ejecución en GPU consumer, aunque no se documenta hardware de referencia.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: LeRobot (`pretrained_model`), según la estructura del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_Joint_smolvla_held-out | 450.067.785 | no disponible | 30,7 % held-out; 72,3 % entrenado | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| Otras variantes DexVerse (single arm) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Caída acusada de rendimiento en generalización composicional: 30,7 % en celdas retenidas frente a 72,3 % en celdas entrenadas, una diferencia de más de 40 puntos porcentuales.
- Evaluación limitada a 6 celdas retenidas y 50 episodios por celda, con 300 episodios totales, lo que implica intervalos de confianza amplios en la tasa de éxito.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Idiomas soportados no disponibles; no se documenta el alcance multilingüe de las instrucciones.
- Longitud de contexto no disponible, lo que impide evaluar el manejo de instrucciones largas o historiales multi-turno.
- Ámbito restringido a un brazo único y a las tareas del conjunto DexVerse; no se documenta transferencia a otros robots, tareas o entornos.
- No se documentan sesgos, riesgos de alucinación ni comportamientos fuera de distribución más allá de las nuevas configuraciones iniciales evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_Joint_smolvla_held-out
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
