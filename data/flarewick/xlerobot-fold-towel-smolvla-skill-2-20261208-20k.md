# flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-20k

## Resumen

El modelo `flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-20k` es un checkpoint de política robótica (visuomotor policy) obtenido mediante fine-tuning de SmolVLA, la arquitectura de visión-lenguaje-acción ligera de Hugging Face integrada en la librería LeRobot. Lo desarrolla el usuario flarewick y está diseñado para una única tarea concreta: doblar por la mitad una toalla que ya estaba doblada, sobre el robot bimanual XLeRobot.

El modelo parte de `lerobot/smolvla_base` y se ha afinado durante 20.000 pasos sobre 50 demostraciones bimanuales. Recibe como entrada una instrucción de tarea en lenguaje natural (en las demostraciones, la frase en chino que indica volver a doblar la toalla), tres flujos RGB (cámara superior y una por muñeca) y un estado articular de 12 dimensiones; produce como salida una acción de 12 dimensiones.

Es relevante como ejemplo de especialización de un VLA pequeño (unos 450 millones de parámetros) para una habilidad manipulativa concreta, un patrón habitual en robótica de imitación: un backbone generalista preentrenado y un fine-tuning corto y barato por tarea. El repositorio incluye pesos, tokenizador y ficheros de procesador para inferencia con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción sobre backbone SmolVLM2-500M-Video-Instruct) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (la instrucción de entrenamiento está en chino) |
| Licencia | no disponible en la model card; los pesos upstream (SmolVLA y SmolVLM2) son Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una política visuomotora que combina un codificador visual-lenguaje (SmolVLM2 de 500M) con un experto de acción. En este caso el modelo consume tres cámaras RGB (superior, muñeca izquierda y muñeca derecha), una instrucción textual de tarea y un vector de estado articular de 12 dimensiones, y emite vectores de acción de 12 dimensiones, adecuados para el robot bimanual XLeRobot.

El entrenamiento consiste en un fine-tuning supervisado de 20.000 pasos sobre 50 demostraciones bimanuales de la habilidad "doblar de nuevo la toalla ya doblada", registradas en el dataset `sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208`. No se documenta en la información disponible si hubo RLHF, DPO ni otras fases de alineamiento; se trata de aprendizaje por imitación puro sobre el checkpoint base. No se especifican hiperparámetros, composición del dataset ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones motoras de 12 dimensiones para control bimanual del robot XLeRobot.
- Condicionamiento por instrucción en lenguaje natural (la demostración usa una frase en chino para la tarea de doblado).
- Percepción multimodal: procesa simultáneamente tres vistas RGB (superior y dos muñecas).
- Fusión de estado propioceptivo (12 dimensiones de estado articular) con percepción visual.
- Ejecución de una habilidad manipulativa concreta: doblar por la mitad una toalla previamente doblada.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo ni otras tareas fuera de la habilidad entrenada.

## Casos de uso

- Automatización de doblado de ropa en entornos domésticos o de laboratorio: el modelo ejecuta el segundo doblado de una toalla sobre XLeRobot, adecuado para cadenas de manipulación textil donde ya existe un primer doblado previo.
- Investigación en aprendizaje por imitación: sirve como referencia de fine-tuning corto (20.000 pasos, 50 demostraciones) sobre SmolVLA para comparar curvas de aprendizaje por habilidad.
- Evaluación de políticas bimanuales: al usar tres cámaras y estado de 12 articulaciones, es útil para estudiar la contribución de cada vista al control bimanual.
- Prototipado de pipelines LeRobot: el repositorio incluye tokenizador y procesador, por lo que se puede desplegar como ejemplo reproducible de inferencia con LeRobot.
- Benchmark interno de habilidades: punto de comparación para otras "skills" del mismo autor o de la misma familia XLeRobot.
- Docencia y demos de VLA en robótica: modelo pequeño (450M) que cabe en hardware modesto y permite demostrar el ciclo instrucción-percepción-acción en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en fp32 rondaría 1,8 GB de pesos, y en fp16/bf16 unos 0,9 GB, a lo que hay que sumar activaciones y buffers de las tres cámaras.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia, aunque no se documenta.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del checkpoint (0,9 GB de repositorio), pero no está confirmado en la información disponible.
- Opciones de despliegue: inferencia mediante la librería LeRobot (checkpoint, tokenizador y procesador incluidos); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que además no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-20k | 450M | no disponible | Doblar toalla (XLeRobot) | no disponible (upstream Apache 2.0) | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista base | Apache 2.0 | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | ~500M | no disponible | VLM generalista (backbone) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo ejecuta la habilidad de volver a doblar una toalla ya doblada; no generaliza a otras tareas sin nuevo fine-tuning.
- Dependencia de la instrucción de entrenamiento: las demostraciones usan una frase concreta en chino; el comportamiento con otras formulaciones no está documentado.
- Entrenado con solo 50 demostraciones, lo que limita la robustez ante variaciones de posición, iluminación o tipo de toalla.
- Sin datos de benchmarks ni de evaluación cuantitativa publicados: no se puede afirmar su tasa de éxito.
- Licencia del checkpoint no especificada en la model card; los pesos upstream son Apache 2.0, pero conviene verificar el fichero `LICENSE.upstream.txt` antes de uso comercial.
- Riesgo de sobreajuste al entorno y al robot concretos de las demostraciones (XLeRobot con configuración específica de cámaras y 12 articulaciones).
- No se documentan sesgos ni comportamientos de alucinación en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras en manipulación real; requiere supervisión y paradas de seguridad.
- Idiomas soportados no disponibles; la comprensión de instrucciones fuera del chino de entrenamiento no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flarewick/xlerobot-fold-towel-smolvla-skill-2-20261208-20k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sdjohnoi32109hjnsoikan/xlerobot-fold-towel-skill-2-20261208
