# dcostenco/prism-coder-9b-vision-mlx-8bit

## Resumen

`prism-coder-9b-vision-mlx-8bit` es una conversión multimodal (texto e imagen a texto) del modelo base `dcostenco/prism-coder-9b`, publicada por el usuario dcostenco en formato MLX con cuantización de 8 bits, pensada para ejecutarse en Apple Silicon. Combina los pesos de texto ya cuantizados del modelo `prism-coder-9b-mlx-8bit` con la torre de visión original en bfloat16, de modo que el modelo puede recibir imágenes y prompts de texto y devolver respuestas textuales.

El modelo hereda la arquitectura Qwen3.5 (etiquetado como `qwen3_5` en los tags del repositorio) y la licencia Apache 2.0 del modelo original Qwen3.5-9B. Su orientación declarada por el autor no es la generación de código, sino la lectura de imágenes y capturas de pantalla, las respuestas breves y la selección de herramientas (tool calling), con una huella de memoria de unos 10,2 GB en el entorno oMLX de referencia.

Es relevante ahora porque permite disponer de un modelo multimodal de 9 mil millones de parámetros en cuantización de 8 bits sobre hardware Apple, con un repositorio de 10,4 GB, lo que facilita el despliegue local de tareas de visión y agente sin depender de GPUs de centro de datos. Hay que señalar que el recuento de parámetros del repositorio está marcado como no verificado y que no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiquetado como `qwen3_5`), transformer multimodal con torre de visión; el número de capas, cabezas y dimensión oculta no está disponible |
| Parametros totales | 9 mil millones, según el nombre del modelo; recuento de parámetros sin verificar y no se debe inferir el tamaño de los pesos a partir de dicho recuento |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits para los pesos de texto; la torre de visión se mantiene en bfloat16 |
| Idiomas soportados | No disponibles (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (dos ficheros de texto cuantizados de 8 bits y `model-vision.safetensors` con 333 tensores de visión en bfloat16) |

## Arquitectura y entrenamiento

El modelo es una conversión de precisión más que un entrenamiento nuevo. Los dos ficheros de pesos de texto provienen sin cambios de `dcostenco/prism-coder-9b-mlx-8bit` (revisión `923f646aca17cfce6b96084ab1608e1c142655a1`), mientras que la parte de visión está tomada de `dcostenco/prism-coder-9b` (revisión `926f129a0ba1818bd69f8d32c2917c84609ab665`) y contiene los 333 tensores de visión del modelo original en su precisión bfloat16. La única adaptación aplicada a la visión consiste en reordenar los ejes de la primera capa de visión para ajustarlos al orden que usa MLX. El repositorio también incluye `config.json`, `model.safetensors.index.json` y los dos ficheros de preprocesador que describen ambas partes.

No se documentan en la información disponible detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, existencia de RLHF o DPO), ni innovaciones técnicas de atención o decodificación. Tampoco se especifica si la torre de visión estaba ya alineada en el modelo base o cómo se realizó esa alineación. El pipeline declarado es `image-text-to-text` y el modelo se etiqueta como conversacional.

## Capacidades

- Generación de texto conversacional a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Lectura de imágenes y capturas de pantalla, según el autor.
- Respuestas breves, conforme a la orientación declarada por el autor.
- Selección de herramientas (tool calling), indicada como una de sus fortalezas.
- Capacidades multivisión: la torre de visión se mantiene en bfloat16 frente al texto cuantizado en 8 bits.
- Generación de código: el autor indica explícitamente que no es su punto fuerte y recomienda un modelo mayor para esa tarea.
- Capacidades agénticas y de razonamiento multis paso: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modos especiales (razonamiento extendido, audio, vídeo): no disponibles.

## Casos de uso

- Extracción de información de capturas de pantalla: el modelo recibe una captura de una interfaz o de un diálogo y devuelve el texto o los campos relevantes, aprovechando la torre de visión en bfloat16 para no perder detalle en la parte visual.
- Asistentes locales en macOS para revisión de imágenes: al ejecutarse en MLX sobre Apple Silicon, permite contestar preguntas sobre fotos o diagramas sin enviar datos a servicios externos, con un pico de memoria de unos 10,2 GB en oMLX.
- Selección de herramientas en un agente: el modelo puede decidir qué función o herramienta invocar a partir de una instrucción de texto y de una imagen de contexto, como un diagrama de flujo o una pantalla de aplicación.
- Respuestas breves en aplicaciones de diccionario visual o accesibilidad: la orientación a respuestas cortas encaja con interfaces donde el usuario apunta a una imagen y espera una descripción o etiqueta concisa.
- Clasificación y enrutamiento de tickets con captura de error: ante una captura de pantalla de un error, el modelo genera una descripción corta que luego un sistema de reglas puede usar para asignar el ticket a un equipo.
- Prototipado rápido en portátiles Apple: los desarrolladores pueden integrar el pipeline `image-text-to-text` mediante la librería MLX y oMLX en local para validar demostraciones de visión sin GPUs dedicadas.
- Revisión de documentación técnica con imágenes: consultas sobre diagramas de arquitectura o tablas escaneadas con respuestas textuales cortas, cuando no se requiere generación de código ni razonamiento extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM equivalente: el autor reporta unos 10,2 GB de memoria con el modelo cargado en oMLX 0.8.9; el repositorio ocupa 10,4 GB.
- Hardware objetivo: Apple Silicon con memoria unificada. No se indica un mínimo concreto de memoria unificada en la información disponible.
- GPU compatibles: no disponibles. El formato es MLX y está pensado para Apple Silicon; no se declara compatibilidad con GPUs NVIDIA, AMD o CUDA.
- Opciones de despliegue: mlx a través de oMLX, con el modelo colocado en `~/.omlx/models` (por defecto) y posterior reinicio del servidor. Descarga mediante `hf download dcostenco/prism-coder-9b-vision-mlx-8bit --local-dir ~/.omlx/models/prism-coder-9b-vision-mlx-8bit`.
- Otros servidores (vLLM, llama.cpp, Ollama, TGI): no disponibles ni declarados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Cuantización | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| prism-coder-9b-vision-mlx-8bit | 9 mil millones (recuento sin verificar) | No disponible | Sí | 8 bits (texto), bfloat16 (visión) | safetensors MLX | Apache-2.0 | Hugging Face |
| prism-coder-9b-mlx-8bit | 9 mil millones (recuento sin verificar) | No disponible | No | 8 bits | safetensors MLX | Apache-2.0 (según base) | Hugging Face |
| prism-coder-9b | No disponible | No disponible | Sí | Precisión original, incluida visión en bfloat16 | safetensors | Apache-2.0 (según base) | Hugging Face |
| Qwen3.5-9B | 9 mil millones | No disponible | No disponible | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Generación de código limitada: el autor advierte de que escribir código no es una fortaleza del modelo y recomienda un modelo mayor para esa tarea.
- El recuento de parámetros del repositorio está marcado como no verificado; no hay que derivar de él el tamaño de los pesos ni la memoria necesaria.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluación de riesgos de alucinación; el modelo base tampoco los detalla en la información disponible.
- No se declaran idiomas soportados, por lo que su comportamiento multilingüe no está garantizado.
- No se indica la longitud de contexto máxima; no se debe asumir un valor concreto para planificar conversaciones largas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una conversión no oficial de Qwen3.5-9B según la model card; hay que revisar los términos del modelo base antes de un despliegue en producción.
- Restricción de plataforma: la cuantización 8-bit y la disposición de ejes de la primera capa de visión están adaptadas a MLX, por lo que no se garantiza su funcionamiento en otros runtimes.
- La conversión mantiene la visión en bfloat16 sin cuantizar, de modo que el ahorro de memoria frente al modelo original es parcial.
- Al ser una conversión de terceros, el autor no documenta validación de calidad frente al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dcostenco/prism-coder-9b-vision-mlx-8bit
- Modelo base: https://huggingface.co/dcostenco/prism-coder-9b
- Versión sin visión: https://huggingface.co/dcostenco/prism-coder-9b-mlx-8bit
- Modelo Qwen3.5-9B mencionado en la licencia: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código Prism: https://github.com/dcostenco/prism-coder
