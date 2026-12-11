# KL-PHD/rl-test

## Resumen

rl-test es un repositorio de checkpoints experimentales de aprendizaje por refuerzo (RL) publicados por el usuario KL-PHD sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo terminado ni evaluado, sino de una colección de iteraciones de un entrenamiento en curso cuyo objetivo es que el modelo escriba prompts fundamentados (grounded) para vídeos comerciales cortos. Cada iteración se publica aproximadamente cada 1,5 a 3,5 horas y nunca se sobrescribe, por lo que el repositorio funciona como un registro histórico del proceso de entrenamiento.

El modelo hereda la arquitectura y el tokenizador del checkpoint supervisado (SFT) de partida, Qwen3.5-9B, con capacidades multimodales (procesador de imagen-texto) y una ventana de contexto total de 65.536 tokens. El autor advierte explícitamente de que la calidad no ha sido evaluada y de que los pesos deben considerarse trabajo en curso.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de RL aplicado a la generación de prompts con uso de herramientas (tool calling) y búsqueda de imágenes; por otro, sirve de ejemplo de publicación de checkpoints intermedios con instrucciones de inferencia y reanudación de entrenamiento muy detalladas. El tamaño del repositorio (unos 3.948 GB) se explica porque contiene tanto pesos de inferencia (~18 GB por iteración) como checkpoints completos de Megatron con estado del optimizador (~136 GB por iteración).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de Qwen3.5-9B; detalles no disponibles) |
| Parametros totales | 9B (según el nombre del modelo base Qwen3.5-9B; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (contexto total según la model card) |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `hf/iter_XXXXXXX/`); checkpoints Megatron `torch_dist` para entrenamiento |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de tipo imagen-texto (la model card usa `AutoModelForImageTextToText` y menciona un procesador de imágenes). Sobre ese checkpoint SFT se ha aplicado un proceso de aprendizaje por refuerzo del que no se detallan el algoritmo, la composición del dataset ni el número de tokens utilizados. El repositorio conserva el estado completo del optimizador en formato Megatron `torch_dist`, lo que permite reanudar el entrenamiento con la herramienta slime (commit `540ea91`) y 4 GPUs con tamaño de paralelismo tensorial 2.

La innovación destacable no está en la arquitectura, sino en el pipeline de entrenamiento y despliegue: el modelo está entrenado para operar como agente con herramientas (tool calling), con un bucle que admite hasta 8 llamadas a herramientas y 2 llamadas a `image_search` por turno, y con un formato estricto de mensajes (`<tool_response>` como mensaje de usuario, etiquetas `IMG_###:` para las imágenes). El entrenamiento usa decodificación por muestreo con temperatura 0,7, top_p 1,0 y top_k desactivado, y el autor insiste en replicar exactamente estos ajustes en inferencia para no degradar la calidad.

## Capacidades

- Generación de prompts fundamentados para vídeos comerciales cortos, con integración de resultados de búsqueda de imágenes.
- Tool calling: el modelo emite etiquetas `<tool_call>` y `<answer>`, y espera las respuestas de las herramientas envueltas en `<tool_response>`.
- Razonamiento multi-paso dentro de un bucle de agente con límite de 8 llamadas a herramientas y 2 búsquedas de imágenes por turno.
- Procesamiento de imágenes: acepta imágenes de hasta 4.194.304 píxeles (4.096 tokens de imagen), con reducción de escala manteniendo la relación de aspecto.
- Modo de razonamiento (etiquetas think) activado por defecto; el autor desaconseja desactivarlo.
- Capacidades multilingües: no disponible.
- Generación de código, matemáticas o visión general: no documentadas específicamente para este checkpoint.

## Casos de uso

- Generación de briefs creativos para vídeo comercial: el modelo transforma un brief de entrada en prompts detallados y fundamentados, apoyándose en búsquedas de imágenes para anclar las referencias visuales.
- Investigación en RL aplicado a agentes: los checkpoints intermedios permiten estudiar la evolución del comportamiento del modelo a lo largo de las iteraciones y comparar políticas en distintos puntos del entrenamiento.
- Evaluación de pipelines de tool calling: el formato estricto de `<tool_call>`, `<tool_response>` e `IMG_###:` sirve para probar implementaciones de agentes que deban respetar contratos de mensajes complejos.
- Reproducción de entrenamientos con Megatron y slime: los checkpoints `torch_dist` con estado del optimizador y el fichero `rollout/global_dataset_state_dict_N.pt` permiten reanudar el entrenamiento exactamente donde se dejó.
- Prototipado de asistentes de preproducción audiovisual: el modelo puede generar descripciones de escenas y referencias visuales que alimenten herramientas de storyboard o generación de vídeo.
- Docencia y experimentación con modelos multimodales de 9B: al ser un checkpoint abierto con instrucciones de inferencia detalladas, sirve para prácticas de despliegue con transformers, accelerate y huggingface_hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la calidad no ha sido evaluada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en bfloat16 (~18 GB por iteración), por lo que se necesitan al menos ~20 GB de VRAM para cargar el modelo, más el espacio para el contexto de hasta 65.536 tokens y las imágenes (hasta 4.096 tokens por imagen).
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs consumer de gama alta con 24 GB o más (RTX 3090, RTX 4090) para bfloat16; no se documentan cuantizaciones oficiales.
- Cabe en GPU consumer: sí, en tarjetas de 24 GB o más, siempre que se gestione con cuidado el contexto largo y las imágenes.
- Opciones de despliegue: transformers (>=5.12), torch, accelerate y huggingface_hub según el ejemplo del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entrenamiento: se requieren 4 GPUs con paralelismo tensorial 2 y slime en el commit `540ea91` para reanudar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KL-PHD/rl-test | 9B (base Qwen3.5-9B) | 65.536 | no disponible | Hugging Face (checkpoints experimentales) | RL en curso, sin evaluación |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | Hugging Face | Modelo base SFT del que parte rl-test |
| Alternativas de 9B con RL | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental y no evaluado: el propio autor indica que la calidad no ha sido medida y que los checkpoints son trabajo en curso.
- Requiere un system prompt específico (`system_prompt.txt`) que no está incluido en el repositorio, sino en un dataset privado del proyecto; sin él, el comportamiento puede ser incorrecto.
- El formato de conversación es estricto: no se debe pasar el argumento `tools=`, no se debe desactivar el pensamiento y las respuestas de herramientas deben ir como mensaje de usuario dentro de `<tool_response>`.
- Los ajustes de muestreo deben replicar los del entrenamiento (temperatura 0,7, top_p 1,0, top_k 0); otros valores pueden degradar la salida.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación: no evaluado, y el modelo depende de búsquedas de imágenes para fundamentar sus prompts.
- El repositorio es muy pesado (~3.948 GB) por acumular iteraciones y checkpoints completos; conviene descargar solo la carpeta `hf/iter_XXXXXXX/` necesaria mediante `allow_patterns`.
- El bucle de agente completo (`VideoSearcherEnv`) está implementado en código privado; el repositorio solo incluye los pesos y parte de la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KL-PHD/rl-test
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta de entrenamiento slime: https://github.com/THUDM/slime
