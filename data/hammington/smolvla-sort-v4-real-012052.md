# Hammington/smolvla-sort-v4-real-012052

## Resumen

SmolVLA for SO-101 bimanual color sorting es un checkpoint de política robótica basado en SmolVLA, desarrollado por el usuario Hammington, que ejecuta la instrucción "sort the cubes by color" sobre un robot bimanual SO-101. Se trata de un ajuste fino (fine-tuning) de `lerobot/smolvla_base` mediante aprendizaje por imitación, entrenado primero con 10 épocas sobre el dataset de simulación `Hammington/eai_sim_sort_v4_500` (500 episodios) y después con demostraciones reales del dataset `Hammington/eai_real_sort`.

El checkpoint corresponde al paso 12.052 del ajuste fino con datos reales (época 23), capturado durante el entrenamiento. El modelo pesa unos 450 millones de parámetros en formato safetensors y se distribuye a través de la librería LeRobot. Es relevante como ejemplo de transferencia sim-to-real en robótica de manipulación con un modelo de visión-lenguaje-acción (VLA) compacto, aunque no cuenta con evaluación hardware publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (política visión-lenguaje-acción sobre backbone SmolVLM2-500M-Video-Instruct) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción en inglés: "sort the cubes by color") |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot, una política de visión-lenguaje-acción que combina un backbone VLM (SmolVLM2-500M-Video-Instruct, según los metadatos del autor) con un cabezal de acciones. La entrada consiste en tres cámaras RGB de 640 × 480 (frontal, muñeca derecha y muñeca izquierda, mapeadas a cámaras 1, 2 y 3), un estado normalizado de 12 dimensiones y la instrucción textual. El estado y las acciones absolutas se ordenan primero brazo izquierdo y luego brazo derecho; cada brazo tiene cinco articulaciones revolutas seguidas de su pinza. La política predice 50 pasos por chunk de acción.

El entrenamiento se realizó en dos fases: 10 épocas sobre el dataset de simulación Sort-v4 de 500 episodios (hasta el paso 24.670) y posteriormente ajuste fino con demostraciones reales, del que este checkpoint es el paso 12.052 (época 23). El export contiene únicamente el checkpoint de inferencia; se excluyen estado del optimizador, estado del generador aleatorio y datos de entrenamiento. No se reporta evaluación en hardware real.

## Capacidades

- Generación de trayectorias de acción robótica bimanual a partir de observaciones visuales y estado propioceptivo.
- Ejecución de una instrucción textual concreta: "sort the cubes by color".
- Control de dos brazos SO-101 con cinco articulaciones y pinza cada uno (12 dimensiones de estado/acción).
- Predicción de chunks de 50 pasos de acción.
- Procesamiento de tres vistas RGB simultáneas (frontal y dos muñecas).
- Aprendizaje por imitación (imitation learning) a partir de demostraciones simuladas y reales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Clasificación de cubos por color en laboratorio: el modelo ejecuta directamente la tarea de ordenar cubos por color sobre el robot SO-101 bimanual, usando las tres cámaras como entrada y emitiendo chunks de 50 acciones.
- Investigación en transferencia sim-to-real: sirve como punto de partida para estudiar cómo un ajuste fino con demostraciones reales tras preentrenamiento en simulación afecta al comportamiento de la política.
- Reproducción de pipelines LeRobot: el checkpoint incluye configuración local, tokenizer, preprocesador y postprocesador de acciones, lo que permite integrarlo en flujos de evaluación offline de LeRobot.
- Benchmark de políticas VLA compactas: con 450 millones de parámetros, es un candidato para comparar coste computacional frente a políticas VLA de mayor tamaño en tareas de manipulación.
- Desarrollo de tareas de ordenación ampliadas: puede servir de base para fine-tuning adicional con nuevos colores, objetos o configuraciones de mesa.
- Docencia y prototipado en robótica: ejemplo reproducible de entrenamiento por imitación con datasets públicos de simulación y reales en el ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que este snapshot no tiene evaluación hardware reportada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 450 millones de parámetros en safetensors, el peso del modelo ocupa aproximadamente 0,9 GB en precisión de 16 bits, pero no se detallan requisitos de memoria para el pipeline completo (tres cámaras de 640 × 480 más el backbone).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga offline mediante LeRobot, descargando el repositorio completo, apuntando `cfg.vlm_model_name` a la ruta absoluta de `smolvlm2_backbone` y configurando `cfg.load_vlm_weights = False` antes de cargar la política. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hammington/smolvla-sort-v4-real-012052 | 450.046.176 | no disponible | sin evaluación hardware reportada | no disponible | Hugging Face (lerobot) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| SmolVLM2-500M-Video-Instruct | no disponible | no disponible | no disponible | no disponible | Hugging Face (backbone) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint se capturó durante el entrenamiento (paso 12.052 de la fase real), por lo que no representa necesariamente el estado final del ajuste fino.
- No hay evaluación en hardware real publicada; el rendimiento en el robot físico es desconocido.
- La tarea está restringida a la instrucción "sort the cubes by color" y a la configuración SO-101 bimanual descrita; no se documenta generalización a otras instrucciones u objetos.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- Los idiomas soportados no están documentados; la única instrucción conocida está en inglés.
- El export excluye estado del optimizador, estado del generador aleatorio y datos de entrenamiento, lo que impide reanudar el entrenamiento desde este snapshot.
- La carga requiere descargar el repositorio completo y configurar rutas locales del backbone y del tokenizer; no es una carga estándar de un único archivo de pesos.
- Riesgo de sobreajuste a las condiciones de los datasets de simulación y reales utilizados, no cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Hammington/smolvla-sort-v4-real-012052
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Backbone: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/tree/4cde9d208e19519c36917aa170fffc7e381aa0ad
- Dataset de simulación: https://huggingface.co/datasets/Hammington/eai_sim_sort_v4_500
- Dataset real: https://huggingface.co/datasets/Hammington/eai_real_sort
