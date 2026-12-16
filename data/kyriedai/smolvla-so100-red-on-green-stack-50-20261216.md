# KyrieDai/smolvla-so100-red-on-green-stack-50-20261216

## Resumen

SmolVLA fine-tuned es una política robótica de imitación derivada de `lerobot/smolvla_base`, entrenada por el usuario KyrieDai sobre 50 demostraciones del dataset `KyrieDai/so100_red_on_green_stack_50`. El modelo resuelve una tarea concreta de manipulación con el brazo robótico SO-100: coger un cubo rojo y apilarlo sobre un cubo verde dentro de un cuadrado blanco. La instrucción de tarea en lenguaje natural es "Pick up the red cube and stack it on top of the green cube inside the white square.".

El repositorio no contiene un único modelo, sino cuatro checkpoints independientes (pasos 14.000, 16.000, 18.000 y 20.000) exportados en formato LeRobot, cada uno con su propio prefijo SHA-256. Se trata de un artefacto de evaluación orientado a reproducción de una política de imitación, no de un modelo de propósito general: no hay benchmarks publicados ni un checkpoint designado como mejor modelo. Su relevancia es acotada al ámbito de la robótica de bajo coste con SO-100 y a la evaluación reproducible de políticas SmolVLA.

El tamaño del repositorio es de 3,6 GB, lo que incluye los cuatro checkpoints más ficheros de configuración, preprocesado, postprocesado y estadísticas de normalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política de imitación basada en modelo visión-lenguaje-acción; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (la instrucción de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorio LeRobot `pretrained_model`) |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | KyrieDai/so100_red_on_green_stack_50 (50 demostraciones) |
| Checkpoints incluidos | 014000, 016000, 018000, 020000 |
| Entradas de cámara | observation.images.top, observation.images.wrist |
| Dimensiones de estado y acción | 6 dimensiones cada una |
| Chunk de acción | 50 pasos, horizonte de ejecución configurado de 10 pasos |
| Batch global de entrenamiento | 64 |
| Semilla | 42 |
| Aumento de imagen | sí |
| Tamaño del repositorio | 3,6 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política SmolVLA del ecosistema LeRobot, y se ajusta mediante aprendizaje por imitación supervisada sobre 50 demostraciones del dataset `so100_red_on_green_stack_50`. Las observaciones incluyen dos cámaras (`observation.images.top` y `observation.images.wrist`) y un vector de estado del robot de 6 dimensiones; las acciones también son de 6 dimensiones. Las políticas generan chunks de 50 pasos de acción y se ejecutan con un horizonte configurado de 10 pasos, lo que implica replanificación periódica durante la ejecución.

El entrenamiento usó un batch global de 64, semilla 42 y aumento de imagen. Se exportaron cuatro checkpoints (pasos 14.000, 16.000, 18.000 y 20.000), cada uno como política independiente solo de demostración para evaluación. Los estados de optimizador y scheduler se excluyeron del repositorio. Las rutas del directorio home de la máquina de entrenamiento en los ficheros de configuración exportados aparecen abreviadas como `~`. No se documentan en la información proporcionada detalles sobre el número total de tokens, composición del dataset ni uso de RLHF o DPO, que en cualquier caso no son habituales en políticas de imitación robótica.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones condicionadas por observaciones visuales (cámara superior y de muñeca) y estado del robot.
- Ejecución de una tarea específica de apilamiento de cubos (rojo sobre verde dentro de un cuadrado blanco) descrita mediante instrucción en lenguaje natural.
- Política de imitación entrenada solo con demostraciones (demonstration-only policy), sin refuerzo.
- Producción de chunks de acción de 50 pasos con horizonte de ejecución de 10 pasos.
- Integración con LeRobot mediante el directorio `pretrained_model`, que agrupa modelo, configuración, preprocesador, postprocesador y estadísticas de normalización.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, visión fuera del contexto robótico ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas de imitación con SO-100: los cuatro checkpoints permiten comparar el efecto de distintos pasos de entrenamiento (14.000 a 20.000) sobre la misma tarea de apilamiento, usando la instrucción fija de la model card.
- Reproducción de experimentos de robótica de bajo coste: el modelo sirve como referencia para validar pipelines de entrenamiento con 50 demostraciones y aumento de imagen en un brazo SO-100.
- Investigación en visión-lenguaje-acción (VLA): permite estudiar cómo una política SmolVLA ajustada con pocas demostraciones generaliza en una tarea de manipulación concreta con dos vistas de cámara.
- Integración en pipelines LeRobot: el directorio `pretrained_model` se pasa directamente a LeRobot manteniendo juntos modelo, configuración, preprocesador, postprocesador y estadísticas de normalización, lo que facilita despliegues reproducibles.
- Docencia y formación en aprendizaje por imitación: el repositorio ilustra el flujo completo de descarga selectiva de un checkpoint (patrón `allow_patterns`), calibración de cámaras y verificación de mapeo de joints antes de la evaluación en hardware.
- Prototipado de tareas pick-and-place: la tarea de apilar un cubo rojo sobre uno verde dentro de un cuadrado blanco es un caso canónico de manipulación que puede servir de base para comparar con otras políticas o configuraciones de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que ningún checkpoint está designado como el de mejor rendimiento y que debe verificarse el mapeo de cámaras y la calibración de joints frente al setup de entrenamiento antes de la evaluación en hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,6 GB e incluye cuatro checkpoints; el tamaño de un único checkpoint no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot, cargando el directorio `pretrained_model` seleccionado; la descarga selectiva se realiza con `huggingface_hub.snapshot_download` y `allow_patterns`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KyrieDai/smolvla-so100-red-on-green-stack-50-20261216 | Política SmolVLA fine-tuned (SO-100) | no disponible | no disponible | Sin benchmarks publicados | no disponible | Hugging Face (repo de 3,6 GB, 4 checkpoints) |
| lerobot/smolvla_base | Política SmolVLA base | no disponible | no disponible | No disponible en la información proporcionada | no disponible | Hugging Face (modelo base declarado) |
| Otras políticas LeRobot para SO-100 | Políticas de imitación robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base declarado (`lerobot/smolvla_base`) y a la categoría general de políticas LeRobot para SO-100; no se dispone de datos de parámetros, contexto, rendimiento ni licencia de los alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para apilar el cubo rojo sobre el verde dentro del cuadrado blanco; no debe esperarse generalización a otras tareas ni objetos.
- Entrenado con solo 50 demostraciones, lo que limita la robustez ante variaciones de iluminación, posición inicial, fondo o calibración.
- No hay checkpoint designado como mejor modelo; la selección entre los pasos 14.000, 16.000, 18.000 y 20.000 queda a criterio del evaluador.
- Es obligatorio verificar el mapeo de cámaras (`observation.images.top`, `observation.images.wrist`) y la calibración de joints frente al setup de entrenamiento antes de evaluar en hardware.
- Los ficheros de configuración exportados contienen rutas del home de la máquina de entrenamiento abreviadas como `~`, lo que puede requerir ajuste en el entorno de destino.
- Los estados de optimizador y scheduler no están incluidos, por lo que el repositorio no permite reanudar el entrenamiento desde estos checkpoints.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas no disponibles: la instrucción de tarea está en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos; en políticas de imitación el riesgo se manifiesta como fallos de ejecución ante distribuciones fuera del dataset de demostraciones.
- El repositorio contiene varios checkpoints en la raíz; es necesario descargar y pasar a LeRobot un único directorio `pretrained_model` con todos sus ficheros asociados (modelo, configuración, preprocesador, postprocesador y estadísticas de normalización).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216
- Dataset de entrenamiento: https://huggingface.co/datasets/KyrieDai/so100_red_on_green_stack_50
- Dataset (revisión concreta citada en la model card): https://huggingface.co/datasets/KyrieDai/so100_red_on_green_stack_50/tree/57880fe30a72778dd3a59638ff5a6498c4b6e0f3
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Checkpoint 014000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/0126da157d559b0e0c758392acc84a0259e4b8a8/checkpoints/014000/pretrained_model
- Checkpoint 016000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/0126da157d559b0e0c758392acc84a0259e4b8a8/checkpoints/016000/pretrained_model
- Checkpoint 018000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/0126da157d559b0e0c758392acc84a0259e4b8a8/checkpoints/018000/pretrained_model
- Checkpoint 020000: https://huggingface.co/KyrieDai/smolvla-so100-red-on-green-stack-50-20261216/tree/0126da157d559b0e0c758392acc84a0259e4b8a8/checkpoints/020000/pretrained_model
