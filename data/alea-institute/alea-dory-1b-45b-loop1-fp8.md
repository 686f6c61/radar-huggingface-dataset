# alea-institute/alea-dory-1b-45b-loop1-fp8

## Resumen

ALEA Dory 1.16B (checkpoint `alea-dory-1b-45b-loop1-fp8`) es una research preview de un modelo de lenguaje recurrente publicado por Alea Institute. El modelo combina una arquitectura de bloques compartidos con un unico pase ("one pass through the shared middle blocks") sobre un tokenizador propio denominado SW64K, entrenado con un curriculum de 45.000 millones de posiciones. Los pesos completos ocupan 1.158.184.960 parametros y el repositorio pesa 4,6 GB en formato safetensors.

El checkpoint corresponde al paso 17.298, tras 9.050.277.192 posiciones de entrada procesadas, y es la continuacion "one-loop" de un checkpoint anterior de la misma familia (`alea-dory-1b-phase0-one-loop-replay`). El punto de interes tecnico es que se trata de un modelo recurrente de 1,16B parametros con proyecciones de bloque cuantizadas en FP8, lo que reduce el coste de memoria frente a la ventana de 45B posiciones del curriculum completo. La mezcla de datos incluye material fundacional, texto natural y ejemplos de tareas, con enmascaramiento de respuestas (response masking) en los casos especificados.

Es relevante ahora por ser un ejemplo temprano y publico de modelo recurrente con pesos FP8 cargable con Transformers estandar (`trust_remote_code=False`), lo que facilita reproducir y auditar la receta de entrenamiento. No obstante, se trata de un checkpoint de investigacion sin licencia declarada ni evaluaciones publicadas, por lo que su uso en produccion no esta recomendado sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bloques intermedios compartidos (un solo pase); tag `dory`; proyecciones de bloque en FP8 |
| Parametros totales | 1.158.184.960 (1,16B) |
| Parametros activos | No aplica (no es MoE); los bloques intermedios se comparten entre pasos |
| Longitud de contexto | No disponible (el entrenamiento cubre 45.000 millones de posiciones de curriculum; no se especifica la ventana de inferencia) |
| Tipos de cuantizacion | FP8 en proyecciones de bloque (preentrenamiento en precision mixta); no se listan formatos GGUF o int4/int8 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (cargable con Transformers estandar, `trust_remote_code=False`) |

Datos adicionales del Hub: tokenizador SW64K, pipeline `text-generation`, tags `conversational`, `endpoints_compatible` y `region:us`. Checkpoint en el paso 17.298 tras 9.050.277.192 posiciones de entrada.

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente de la familia Dory: los bloques intermedios se comparten y se recorren en un unico pase ("one pass through the shared middle blocks"), en lugar de apilar capas independientes. El checkpoint parte de la continuacion one-loop del modelo `alea-dory-1b-phase0-one-loop-replay` y llega al paso 17.298. Las proyecciones de bloque se convierten a FP8 a partir de ese paso; los pasos posteriores se entrenan en precision mixta, y los pesos guardados cargan directamente con Transformers estandar.

El entrenamiento sigue un curriculum de 45.000 millones de posiciones con el tokenizador SW64K. La mezcla de datos incluye material fundacional, texto natural y ejemplos de tareas, con response masking en los casos especificados. El repositorio incluye un fichero `training_progress.json` con el manifiesto de datos y los hiperparametros de entrenamiento. No se documenta en la model card el uso de RLHF, DPO u otras tecnicas de alineacion, ni el numero exacto de tokens de cada componente del dataset.

## Capacidades

- Generacion de texto autoregresiva en modo conversacional (tag `conversational` en el Hub).
- Aprendizaje con ejemplos de tareas y response masking, orientado a seguir instrucciones sencillas.
- Compatibilidad con el pipeline `text-generation` de Transformers y con endpoints compatibles (`endpoints_compatible`).
- Carga con `trust_remote_code=False`, sin codigo remoto personalizado.
- No se documentan capacidades de razonamiento extendido, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingues ni lista de idiomas soportados.

## Casos de uso

- Investigacion sobre modelos recurrentes: usar el checkpoint para reproducir y comparar el comportamiento de bloques compartidos frente a transformers apilados de tamano similar, cargandolo con Transformers estandar y sin codigo remoto.
- Estudio de cuantizacion FP8 en inferencia: evaluar la degradacion de calidad al convertir las proyecciones de bloque a FP8 y medir el ahorro de memoria frente a pesos en BF16.
- Experimentos academicos de curriculum de entrenamiento: el fichero `training_progress.json` y el hito de 9.050.277.192 posiciones permiten analizar el efecto del curriculum de 45B posiciones y del response masking.
- Base para fine-tuning ligero en tareas concretas: al ser un modelo de 1,16B y 4,6 GB, cabe en una GPU consumer y sirve de punto de partida para LoRA sobre dominios especificos (clasificacion, extraccion de entidades, resumen).
- Evaluacion de tokenizadores no estandar: permite medir la eficiencia de compresion del tokenizador SW64K frente a tokenizadores BPE convencionales sobre corpus propios.
- Demostraciones internas de generacion de texto: prototipos en local con llama.cpp o Transformers para pruebas de concepto, siempre que se valide antes la licencia y la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan aproximadamente 1,16 GB en disco; en memoria, con overhead de activaciones y cache KV, se estima un rango de 2 a 4 GB en FP8. El repositorio completo pesa 4,6 GB.
- GPU recomendadas: cualquier GPU con soporte FP8 (H100, L40S, A100 con kernels compatibles). En GPU consumer, las series RTX 40 y superiores soportan FP8 a traves de librerias de inferencia; en RTX 30 o anteriores habria que usar los pesos en BF16/FP16.
- Cabe en GPU consumer: si, un modelo de 1,16B con pesos extraidos del repo de 4,6 GB es apto para RTX 4090, RTX 4080 y tarjetas con 8 GB o mas, siempre que se cargue el checkpoint completo.
- Opciones de despliegue: Transformers (via indicada en la model card), endpoints compatibles de Hugging Face; vLLM, TGI, llama.cpp u Ollama no estan documentados para esta arquitectura recurrente y requeriran conversion o soporte especifico del tag `dory`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ALEA Dory 1.16B (este) | 1,16B | No disponible | No disponible | Hub HF, research preview |
| ALEA Dory 1.16B phase0 one-loop replay | 1,16B (estimado por la familia) | No disponible | No disponible | Hub HF |
| Transformers de ~1B convencionales (p. ej. familias de 1B abiertas) | ~1B | Variable | Variable | Amplia |

La comparativa con alternativas no recurrentes no es posible con datos publicados en la informacion proporcionada: no hay benchmarks ni ficha de licencia del modelo, y el autor no publica comparaciones frente a terceros. La unica referencia directa es el checkpoint previo de la misma familia, `alea-dory-1b-phase0-one-loop-replay`, del que este modelo es continuacion one-loop.

## Limitaciones y advertencias

- Licencia no disponible: no hay permiso explicito para uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni tareas similares.
- Checkpoint de investigacion: es una research preview en el paso 17.298, no un modelo final; su comportamiento puede cambiar en iteraciones posteriores.
- Idiomas no disponibles: no se declara que idiomas cubre; la mezcla de datos no se detalla.
- Arquitectura recurrente: la adopcion en stacks de inferencia (vLLM, llama.cpp, Ollama) no esta garantizada y puede requerir implementacion propia del bloque compartido.
- Riesgo de alucinacion: al no haber documentado alineacion (RLHF/DPO), no hay control de calidad verificado de las respuestas.
- Sesgos: no hay informacion sobre composicion del dataset ni analisis de sesgos; no se ha documentado evaluacion de seguridad.
- Precaucion de licencia y FP8: los pesos se guardan en FP8 en proyecciones de bloque; la precision efectiva de la inferencia puede diferir de la reportada en entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/alea-institute/alea-dory-1b-45b-loop1-fp8
- Checkpoint previo de la familia (referenciado en la model card): https://huggingface.co/alea-institute/alea-dory-1b-phase0-one-loop-replay
- Resultados de busqueda web no relacionados (descartados): aleaoffice.com, mathalea.fr, aleaonline.com, alea.univ-lille.fr.
