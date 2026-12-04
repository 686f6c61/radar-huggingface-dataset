# leepanic/pi05_kitchen8_sendlam_s43

## Resumen

pi05_kitchen8_sendlam_s43 es un conjunto de checkpoints agregados de un modelo de política robótica (vision-language-action, VLA) derivado de pi0.5, la arquitectura de openpi desarrollada por Physical Intelligence y publicada en formato JAX. El modelo ha sido entrenado mediante aprendizaje federado sobre el conjunto de tareas RoboCasa365, concretamente sobre la variante "kitchen8" (ocho tareas de cocina), por el usuario leepanic. El repositorio no contiene un modelo base entrenado desde cero, sino los tensores entrenables resultantes de la agregación del servidor tras cada ronda de un proceso federado de 100 rondas.

El interés de esta ficha es doble. Por un lado, documenta una variante metodológica concreta de entrenamiento federado (el brazo "sender lambda", en el que el coeficiente de la pérdida del banco de cada fragmento liberado se ajusta al lambda del cliente que lo publicó) que replica el brazo "Ours" del artículo de referencia. Por otro lado, sirve como artefacto reproducible: incluye los checkpoints del servidor cada diez rondas, estadísticas por cliente y por ronda, y resultados de evaluación de las ocho celdas de cocina.

El tamaño del repositorio, 134,1 GB, corresponde a los diez checkpoints del servidor más los artefactos de evaluación, no a un único modelo desplegable. La licencia es MIT según la model card y las etiquetas de Hugging Face. No se declaran idiomas soportados, lo cual es coherente con un modelo de acción robótica cuyo "lenguaje" de entrada son instrucciones de tarea e imágenes de cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) pi0.5 sobre backend openpi (JAX); no se detalla la composición interna en la informacion disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato .pt (checkpoints), no en GGUF ni safetensors |
| Idiomas soportados | No disponible (modelo de robotica; las instrucciones de tarea no se especifican) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (.pt) con los tensores entrenables; requieren el backend openpi de decent-vla para su carga |

## Arquitectura y entrenamiento

El modelo parte de pi05_base, el checkpoint base de pi0.5 en openpi, y se somete a un ajuste fino completo (full fine-tune) en un esquema federado de 8 clientes. Cada ronda consta de 100 rondas en total, con 250 pasos por ronda y un batch compuesto por 32 ventanas propias del cliente más 16 ventanas del banco compartido. El gradiente del banco se aplica únicamente sobre el "action expert", el submódulo de la arquitectura VLA encargado de generar las acciones; el resto de los tensores se actualizan con los datos locales de cada cliente. Se guardó un checkpoint del servidor cada 5 rondas y se publican los de cada 10 rondas (de la 10 a la 100, diez archivos).

La innovación metodológica es el esquema "sender lambda": el coeficiente de la pérdida del banco para cada fragmento liberado se fija al lambda del cliente que lo publicó, con `fl.accord.cotrain.weight: 1.0` y pesos de emisor (`sender_weights`) cuya media es 0,237. Este brazo es el gemelo del brazo "Ours" del artículo de referencia (`..._w010_expert_local`). El repositorio incluye además archivos `accord_cotrain_c*.jsonl` con estadísticas por cliente y por ronda del banco, y directorios `eval_r50/` y `eval_r100/` con evaluaciones de las 8 celdas de kitchen8 a 50 episodios, semilla 42, `clutter_mode` 1 y `replan` 5. No se especifica el número de tokens de entrenamiento, la composición del dataset más allá de las tareas de cocina de RoboCasa365, ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación en tareas de cocina: el modelo genera acciones motoras a partir de observaciones visuales e instrucciones de tarea, entrenado sobre las ocho tareas de la variante kitchen8 de RoboCasa365.
- Aprendizaje federado multi-cliente: los checkpoints publicados son agregaciones del servidor, pensadas para evaluar la contribución de cada cliente y la dinámica del banco compartido.
- Ajuste fino completo sobre un VLA base: al derivar de pi05_base, hereda la arquitectura de política visuomotora de openpi, aunque las capacidades concretas de pi0.5 no se detallan en la información proporcionada.
- Evaluación reproducible: incluye estadísticas por cliente y por ronda y resultados de evaluación a 50 episodios por celda, lo que permite reproducir el protocolo (semilla 42, clutter_mode 1, replan 5).
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, multilingüismo, modo thinking, visión general, audio ni generación de texto libre.

## Casos de uso

- Investigación en aprendizaje federado para robótica: usar los diez checkpoints del servidor para analizar la evolución de la política a lo largo de las 100 rondas y comparar la convergencia del esquema "sender lambda" con el brazo de referencia del artículo.
- Reproducción de experimentos: cargar los checkpoints con decent-vla (backend openpi) y el `config.json` de la ejecución para replicar las evaluaciones de `eval_r50/` y `eval_r100/` sobre las ocho celdas de kitchen8 con semilla 42.
- Estudio de la contribución por cliente: los archivos `accord_cotrain_c*.jsonl` permiten analizar qué clientes aportan más al banco compartido y cómo se relaciona su lambda con el rendimiento final, útil para diseñar esquemas de reparto de peso en federado.
- Benchmark de manipulación en cocina: emplear las ocho tareas de kitchen8 como banco de pruebas para comparar variantes de agregación federada con el mismo protocolo de evaluación (50 episodios, clutter_mode 1, replan 5).
- Ajuste fino posterior: partir de un checkpoint intermedio (por ejemplo, ronda 50 o 100) como inicialización para un fine-tune centralizado en una tarea concreta de cocina, aprovechando que los tensores entrenables están aislados.
- Docencia y divulgación: ilustrar un pipeline completo de federated learning con VLA reales, desde la definición de clientes y banco hasta la evaluación con métricas estandarizadas, usando el código de `examples/sender_lambda/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye directorios de evaluación (`eval_r50/`, `eval_r100/`) con 8 celdas × 50 episodios, pero los valores numéricos no se han proporcionado en la información disponible; no se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de pi05_base, que no se especifica. El repositorio completo ocupa 134,1 GB, pero un checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no disponible en la información proporcionada. Por el tipo de carga (VLA con backend JAX/openpi), se requeriría una GPU con soporte JAX/CUDA, pero no se detalla modelo ni memoria mínima.
- ¿Cabe en GPU de consumo? No disponible; no se puede confirmar sin conocer el número de parámetros y el formato de los tensores.
- Opciones de despliegue: la model card indica explícitamente decent-vla con backend openpi y el `config.json` de la ejecución. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de acciones robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_kitchen8_sendlam_s43 (este) | no disponible | no disponible | eval_r50/eval_r100 sin cifras publicadas | MIT | Hugging Face, 16 descargas |
| pi05_kitchen8_accord_cotrain_w010_expert_local (brazo "Ours" del artículo) | no disponible | no disponible | referencia del artículo, no disponible aquí | no disponible | no disponible en la información proporcionada |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible | checkpoint base citado como origen |
| Otras variantes federadas de kitchen8 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; los modelos citados son variantes del mismo linaje y no se han publicado sus métricas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de propósito general: está especializado en ocho tareas de cocina de RoboCasa365 y no se documentan capacidades de texto, código, matemáticas ni visión general.
- Los checkpoints contienen solo los tensores entrenables; no son autónomos y requieren el backend openpi de decent-vla y el `config.json` de la ejecución para cargarse correctamente.
- El repositorio pesa 134,1 GB y aloja diez checkpoints; el almacenamiento y la gestión de versiones deben planificarse antes de la descarga.
- Riesgo de sobreajuste a la simulación: el entrenamiento y la evaluación se realizan en RoboCasa365, por lo que la transferencia a robots físicos no está validada en la información disponible.
- No se han publicado cifras de benchmarks ni métricas de éxito en la información proporcionada; las evaluaciones existen como artefactos pero sus resultados no se detallan.
- Sesgos conocidos: no documentados. Al ser un modelo de acciones condicionado por instrucciones de tarea, podría heredar sesgos de la distribución de tareas y escenas de RoboCasa365.
- Licencia MIT permite uso comercial, pero la licencia del checkpoint base pi05_base y de openpi debe verificarse por separado antes de un despliegue en producción.
- El esquema "sender lambda" es una variante metodológica concreta; sus resultados no deben extrapolarse a otros regímenes federados sin validación.
- No se especifican idiomas soportados ni el formato de las instrucciones de tarea, lo que limita la interoperabilidad con otros pipelines.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leepanic/pi05_kitchen8_sendlam_s43
- Código decent-vla (rama `feat/sender-lambda-4cell`, directorio `examples/sender_lambda/`): https://github.com/kevinDuan1/decent-vla
- Artículo de referencia del brazo "Ours" (`openpi_pi05_robocasa_kitchen8_accord_cotrain_w010_expert_local`): no disponible como enlace en la información proporcionada
- Repositorio openpi: no disponible como enlace en la información proporcionada
- RoboCasa365: no disponible como enlace en la información proporcionada
