# gdaudy123/smolvla_so101_ablate_trimonly

## Resumen

SmolVLA para SO-101 es un modelo de política visomotora (vision-language-action) obtenido mediante ajuste fino de `lerobot/smolvla_base` para una tarea concreta de robótica manipulativa: recoger un cubo rojo y depositarlo en una caja con un brazo seguidor SO-101 y una única cámara de muñeca. Lo publica el usuario `gdaudy123` como parte de una serie de ablaciones experimentales, y esta variante concreta (etiquetada "B: trim only") aísla el efecto de recortar las pausas de inactividad de las 60 demostraciones de entrenamiento, separándolo del efecto de las correcciones DAgger aplicadas en otras variantes de la serie.

El modelo se distribuye en formato `safetensors` a través de la librería LeRobot, con un repositorio de 3,6 GB, y hereda la licencia Apache 2.0 del modelo base. No es un modelo de propósito general: es un artefacto de investigación reproducible orientado a evaluar decisiones de curación de datos (recorte de pausas frente a correcciones humanas) en el ajuste fino de políticas VLA pequeñas.

Su relevancia es metodológica más que de producto: sirve como referencia para quienes trabajan con SmolVLA y LeRobot y quieren entender cuánto aporta limpiar los tiempos muertos de un dataset de demostraciones teleoperadas antes de añadir datos correctivos. Al tener cero descargas y cero likes, debe tratarse como un checkpoint experimental sin validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (política vision-language-action de LeRobot); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política VLA de la familia SmolVLA integrada en LeRobot, y se ajusta de forma supervisada sobre el dataset `gdaudy123/so101_red_cube`. La entrada es una imagen de cámara de muñeca, expuesta al modelo como `camera1`, junto con el estado articular del brazo SO-101; la salida es la acción de control. El encoder de visión se entrena (no se congela), según indica la model card.

El entrenamiento se realizó con batch de 64 y aumentación de ruido articular de 2 grados, durante 10 000 pasos adicionales sobre el modelo A, con checkpoints cada 2 500 pasos almacenados en carpetas numeradas (el último es el modelo final). Se reservaron para validación los episodios 5, 15, 25, 35, 45 y 55. La particularidad de esta variante es que las 60 demostraciones se han procesado recortando las pausas de inactividad, sin aplicar las correcciones DAgger presentes en otras variantes de la serie, lo que permite atribuir las diferencias de rendimiento exclusivamente al recorte. No se especifican en la información disponible el número de tokens, la composición del dataset más allá de las 60 demostraciones, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control visomotor para una tarea de pick-and-place: recoger un cubo rojo y colocarlo en una caja con el brazo SO-101.
- Política de acción continua a partir de una única vista de cámara de muñeca y del estado articular.
- Generalización limitada al entorno y a la iluminación del dataset de entrenamiento; no se documentan capacidades fuera de la tarea.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta razonamiento multi-paso ni comportamiento de agente más allá de la ejecución de la política.
- Capacidades multilingües no aplicables (modelo de robótica, no de texto).
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Reproducción de experimentos de ablación: usar este checkpoint como referencia "trim only" para comparar contra variantes con DAgger y medir la contribución del recorte de pausas en el éxito de la tarea.
- Base para ajuste fino en brazos SO-101 propios: sirve como inicialización para tareas de pick-and-place similares cuando se dispone de un dataset pequeño de demostraciones teleoperadas.
- Docencia e investigación en VLA: ejemplo completo y ligero de pipeline LeRobot con dataset, script de entrenamiento y evaluación publicados en el repositorio del autor.
- Validación de infraestructura de evaluación: útil para comprobar que un montaje físico (cámara de muñeca, brazo seguidor) y los scripts de evaluación funcionan antes de entrenar modelos propios.
- Estudio de curación de datos: analizar cómo afecta eliminar tiempos muertos a la distribución de acciones y a la estabilidad de la política entrenada.
- Prototipado de automatización de laboratorio: recogida y colocación de objetos de color conocido en un entorno controlado, siempre con supervisión y sin asumir robustez fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, curvas de aprendizaje ni comparaciones numéricas con las otras variantes de la serie de ablación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,6 GB, lo que da una cota superior grosera del tamaño de los pesos, pero no se especifica el número de parámetros ni la precisión de almacenamiento.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que quepa en GPUs de consumo recientes, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (librería declarada), con los scripts de control y evaluación del repositorio del autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gdaudy123/smolvla_so101_ablate_trimonly` | no disponible | no disponible | Pick-and-place SO-101, cámara de muñeca | Apache 2.0 | Hugging Face, 0 descargas |
| `lerobot/smolvla_base` | no disponible | no disponible | Política VLA base de LeRobot | no disponible en la información proporcionada | Hugging Face (modelo base) |
| Otras variantes de la serie de ablación del mismo autor | no disponible | no disponible | Misma tarea, con DAgger u otras condiciones | Apache 2.0 (presumible por la serie) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo se ha entrenado para "recoger el cubo rojo y colocarlo en la caja" con un SO-101 y una cámara de muñeca; fuera de ese montaje no hay garantía de comportamiento.
- Sesgos de dominio: el dataset procede de un único entorno, iluminación y disposición de objetos; la política puede fallar ante cambios de color, posición de la caja o condiciones de luz.
- Riesgo de sobreajuste a las 60 demostraciones, incluso con aumentación de ruido articular de 2 grados y validación en seis episodios reservados.
- Sin métricas publicadas: no hay tasas de éxito ni comparaciones numéricas que permitan evaluar su calidad frente a alternativas.
- Cero descargas y cero likes: no existe validación por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset deben verificarse por separado antes de un despliegue en producción.
- No apto para operación autónoma sin supervisión: cualquier uso físico del brazo requiere medidas de seguridad y parada de emergencia.
- No se documentan limitaciones de contexto o idioma porque el modelo no procesa texto de usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gdaudy123/smolvla_so101_ablate_trimonly
- Dataset de entrenamiento: https://huggingface.co/datasets/gdaudy123/so101_red_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Código (aplicación de control, entrenamiento y evaluación): https://github.com/gdaud123/so101-smolvla
- Página del proyecto: https://gabrieldaudy.netlify.app/projects
