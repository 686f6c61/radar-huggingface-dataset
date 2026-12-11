# krishnah27/smolvla-aegis-ft

## Resumen

smolvla-aegis-ft es un ajuste fino (fine-tune) del modelo SmolVLA-500M, un modelo de visión-lenguaje-acción (VLA) orientado a robótica manipulativa. Lo publica el usuario krishnah27 en Hugging Face y parte del checkpoint `krishnah27/smolvla-aegis-ft-step917`, entrenado sobre el dataset `lerobot/libero`. Con 450 millones de parámetros y un repositorio de 2 GB, se trata de un modelo compacto pensado para control de brazos robóticos a partir de instrucciones en lenguaje natural e imágenes.

El ajuste combina LoRA de rango 16 sobre el backbone de visión-lenguaje con un experto de flujo (flow matching) entrenado de forma completa. La model card describe una condicionación de contexto particular: el identificador de herramienta (tool_id), un desplazamiento SE(3) y una etiqueta de fallo se componen dentro de la cadena de tarea. El entrenamiento mezcla 36 357 fotogramas de éxito con 12 119 fotogramas de fallo condicionado (gated-failure), con un tamaño de lote efectivo de 64.

Es relevante porque ejemplifica el ecosistema de modelos VLA pequeños y abiertos que pueden ejecutarse en una sola GPU, pero conviene tratarlo con cautela: el propio autor lo marca como "validated-candidate-predicted ONLY", sin validación física de 20 semillas y sin ser un modelo campeón. La información pública es muy escasa y no hay licencia, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en SmolVLA-500M; backbone VLM con LoRA r=16 y experto de flujo (flow matching) completo |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el diseño SmolVLA: un backbone de visión-lenguaje que procesa observaciones visuales y la instrucción de tarea, acoplado a un experto de acción entrenado con flow matching. En este fine-tune, el backbone VLM se adapta mediante LoRA con rango 16, mientras que el experto de flujo se entrena por completo. La condicionación de contexto compone tool_id, un offset SE(3) y una etiqueta de fallo dentro de la cadena de tarea, generada de forma sintética.

El entrenamiento usa el dataset `lerobot/libero` con lotes mixtos de 36 357 fotogramas de éxito y 12 119 fotogramas de fallo condicionado (gate_on=False, interception_delta=0). Se empleó un tamaño de lote efectivo de 64, con un pico de VRAM de 14 676,8 MB y un tiempo por paso de 23 725,9 ms. No se detallan el número total de tokens, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico manipulativo a partir de instrucciones en lenguaje natural e imágenes, dentro del paradigma VLA.
- Condicionación por contexto compuesto: tool_id, offset SE(3) y etiqueta de fallo en la cadena de tarea.
- Generación de acciones mediante experto de flow matching.
- Aprendizaje de escenarios de fallo condicionado gracias a los fotogramas gated-failure del entrenamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión como entrada; el resto no disponible.

## Casos de uso

- Manipulación robótica en entornos tipo LIBERO: el modelo recibe la observación visual y la instrucción y genera acciones para tareas de pick-and-place, apilado o apertura de cajones, aprovechando su entrenamiento sobre `lerobot/libero`.
- Investigación en VLA de bajo coste: con 450 M de parámetros y un pico de entrenamiento de unos 14,7 GB de VRAM, sirve como base para experimentos académicos en una sola GPU.
- Estudio de robustez ante fallos: los 12 119 fotogramas de fallo condicionado permiten analizar cómo el modelo reacciona ante estados de error etiquetados.
- Prototipado de condicionación por contexto: útil para probar cómo tool_id y offsets SE(3) inyectados en la tarea afectan a la política de acción.
- Evaluación comparativa de fine-tunes LoRA sobre SmolVLA: el checkpoint base step917 permite reproducir el ajuste y medir el efecto del LoRA r=16.
- Docencia y demostraciones de flow matching en robótica: el experto de flujo entrenado por completo es un ejemplo didáctico de esta familia de modelos generativos de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (450 M de parámetros en safetensors, repo de 2 GB) cabría esperar un consumo moderado, pero no hay cifras publicadas.
- VRAM de entrenamiento documentada: pico de 14 676,8 MB (unos 14,7 GB) con lote efectivo de 64.
- GPU recomendadas: no disponible; el pico de entrenamiento sugiere GPUs de 16 GB o más para replicar el ajuste.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí para inferencia en GPUs de 8-16 GB, pero sin dato oficial.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un modelo VLA, requeriría un stack específico de robótica como LeRobot).
- Latencia y throughput: no disponible; solo se conoce el tiempo por paso de entrenamiento (23 725,9 ms).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| smolvla-aegis-ft | 450 M | no disponible | no disponible | Fine-tune LoRA de SmolVLA-500M sobre LIBERO |
| SmolVLA-500M (base) | ~450 M | no disponible | no disponible | Modelo VLA compacto de referencia |
| Alternativas VLA de mayor tamano | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara el estado "validated-candidate-predicted ONLY": no hay validación física de 20 semillas y no es un modelo campeón.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido.
- No se declaran idiomas soportados ni longitud de contexto.
- Riesgo de alucinación y de generalización limitada fuera de las tareas de LIBERO.
- La condicionación sintética (tool_id, SE(3), etiqueta de fallo) puede no transferir a entornos reales no representados en el dataset.
- Sesgos conocidos: no disponible.
- Solo 5 descargas y 1 like: ecosistema de validación muy reducido.
- No apto para producción sin validación física previa y sin licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/krishnah27/smolvla-aegis-ft
- Checkpoint base citado: https://huggingface.co/krishnah27/smolvla-aegis-ft-step917
- Dataset: https://huggingface.co/datasets/lerobot/libero
