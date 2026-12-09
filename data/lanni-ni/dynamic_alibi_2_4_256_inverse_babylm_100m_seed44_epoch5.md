# Lanni-ni/dynamic_alibi_2_4_256_inverse_babylm_100m_seed44_epoch5

## Resumen

El modelo `Lanni-ni/dynamic_alibi_2_4_256_inverse_babylm_100m_seed44_epoch5` es un checkpoint de generacion de texto publicado en Hugging Face por el usuario Lanni-ni. Por su identificador y sus etiquetas, se trata de un experimento academico de investigacion sobre mecanismos de atencion con sesgo ALiBi dinamico, entrenado sobre el corpus BabyLM con una configuracion de aproximadamente 100 millones de parametros y 5 epocas. El nombre sugiere ademas el uso de una variante "inverse" (probablemente una inversion del sesgo de distancia) y una semilla concreta (seed44) dentro de una bateria de experimentos reproducibles.

El modelo pertenece a la familia de transformers con implementacion de codigo personalizado (`custom_code`), lo que implica que no funciona con una instalacion estandar de transformers sin cargar el codigo remoto del repositorio. Su tamano real en safetensors es de 27.447.040 parametros (unos 27,4 millones), muy por debajo de lo que sugiere el "100m" del identificador, lo que indica que el nombre hace referencia a la configuracion del experimento (posiblemente el presupuesto de entrenamiento o el tamano del corpus) y no al numero de parametros del checkpoint.

La relevancia de este modelo es fundamentalmente investigadora: sirve para estudiar como variantes del sesgo posicional (ALiBi dinamico, con factores 2, 4 y 256) afectan al aprendizaje en regimenes de datos limitados como BabyLM. No es un modelo orientado a produccion ni a uso general, y su model card es la plantilla autogenerada por Hugging Face sin informacion sustantiva sobre entrenamiento, datos o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion de sesgo ALiBi dinamico (etiqueta `dynamic_alibi`), implementacion de codigo personalizado |
| Parametros totales | 27.447.040 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el identificador sugiere factores de sesgo 2, 4 y 256, no una longitud de contexto) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Descargas | 24 |
| Likes | 0 |
| Creado | 2026-09-05 |
| Actualizado | 2026-09-24 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo decoder para generacion de texto, con una modificacion en el mecanismo de atencion: un sesgo ALiBi dinamico parametrizado con factores 2, 4 y 256, segun se deduce del identificador del modelo. ALiBi (Attention with Linear Biases) introduce un sesgo lineal dependiente de la distancia entre posiciones en lugar de embeddings posicionales aprendidos, y la variante "dinamica" suele implicar que la pendiente o el factor del sesgo se ajusta durante el entrenamiento o por capa. El sufijo "inverse" apunta a una inversion del signo o de la direccion del sesgo respecto a la formulacion original, un tipo de ablacion habitual en estudios sobre extrapolacion de longitud de contexto.

El entrenamiento se realizo sobre el corpus BabyLM, un conjunto de datos de escala reducida disenado para estudiar el aprendizaje del lenguaje con presupuestos de datos comparables a la exposicion linguistica infantil. El identificador indica 5 epocas y una semilla concreta (seed44), lo que sugiere que forma parte de una matriz de experimentos con multiples semillas y configuraciones. No hay informacion publicada sobre el numero exacto de tokens procesados, la composicion del dataset, el uso de RLHF o DPO, ni los hiperparametros de entrenamiento. La model card no aporta detalles adicionales: es la plantilla autogenerada sin rellenar.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el tamano reducido del modelo (27,4 millones de parametros).
- Modelado del lenguaje a nivel de token y continuacion de secuencias cortas, propio de un modelo entrenado con el corpus BabyLM.
- Estudio experimental de sesgos posicionales: la variante ALiBi dinamica e inversa permite analizar el comportamiento de la atencion a distintas distancias.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el corpus BabyLM es predominantemente en ingles.
- No se ha documentado modo thinking, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion sobre sesgos posicionales: el modelo sirve como punto de comparacion en estudios que analizan como distintas formulaciones de ALiBi (dinamica, inversa, con factores 2, 4 y 256) afectan a la perplejidad y a la extrapolacion a secuencias mas largas que las vistas en entrenamiento.
- Reproducibilidad de experimentos BabyLM: al incluir semilla y numero de epocas en el identificador, permite replicar resultados concretos de una matriz experimental y comparar con otros checkpoints del mismo autor.
- Ablaciones controladas de arquitectura: util como baseline de bajo coste computacional para medir el impacto de cambios en el sesgo de atencion sin la variabilidad introducida por modelos de mayor tamano.
- Docencia y formacion: un modelo de 27 millones de parametros se puede cargar y analizar en una GPU de consumo, lo que facilita explicar el funcionamiento interno de la atencion con sesgo lineal en cursos de procesamiento de lenguaje natural.
- Analisis de mecanismos de interpretabilidad: el reducido numero de parametros y la modificacion explicita en la atencion permiten inspeccionar mapas de atencion y estudiar como el sesgo inverso redistribuye el peso entre posiciones cercanas y lejanas.
- Pruebas de infraestructura de inferencia: sirve para validar pipelines de carga de modelos con `custom_code` y `trust_remote_code=True` antes de desplegar modelos mayores con la misma implementacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada ni datos de perplejidad, MMLU, HumanEval, GSM8K u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 110 MB para los pesos (27,4 millones de parametros x 4 bytes), mas overhead de activaciones y del codigo personalizado.
- VRAM estimada en fp16/bf16: aproximadamente 55 MB para los pesos.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: no se requiere hardware especializado; cualquier GPU con al menos 1 GB de VRAM es suficiente. Para experimentos por lotes, una RTX 3090 o A100 acelera el throughput pero no es necesaria.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el `custom_code`), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no se han publicado conversiones oficiales.
- Latencia y throughput: no disponibles. Por el tamano, se espera una latencia de milisegundos por token en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lanni-ni/dynamic_alibi_2_4_256_inverse_babylm_100m_seed44_epoch5 | 27,4 M | no disponible | ALiBi dinamico inverso, BabyLM | no disponible | Hugging Face, 24 descargas |
| Modelos BabyLM baseline (p. ej. GPT-2 small ajustado a BabyLM) | ~124 M | 1024 tokens (tipico) | Transformer estandar con posiciones aprendidas | variable (MIT/Apache en la mayoria) | Hugging Face, amplia disponibilidad |
| Modelos con ALiBi original (p. ej. BLOOM-560M) | 560 M | 2048 tokens | ALiBi estatico | BigScience RAIL | Hugging Face, amplia disponibilidad |

La comparacion directa es limitada porque no hay datos de rendimiento publicados para este checkpoint. Frente a los baselines BabyLM, la diferencia principal es la modificacion del sesgo posicional y el menor numero de parametros del checkpoint publicado. Frente a modelos con ALiBi estatico de mayor tamano, la diferencia es de escala y de proposito: este modelo es una ablacion de investigacion, no un modelo de uso general.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada y no contiene informacion sobre sesgos, datos de entrenamiento ni evaluacion; no se puede evaluar su comportamiento etico o de seguridad.
- Riesgo alto de alucinacion y de generacion incoherente: con 27,4 millones de parametros y entrenamiento sobre BabyLM, la calidad del texto generado sera muy limitada.
- El corpus BabyLM es predominantemente en ingles y de dominio academico; el rendimiento en castellano u otros idiomas es previsiblemente muy bajo o nulo.
- La licencia no esta declarada, lo que impide determinar si el uso comercial esta permitido; en la practica, debe tratarse como no apto para produccion hasta que el autor aclare los terminos.
- Requiere `trust_remote_code=True` para cargar el codigo personalizado, lo que implica ejecutar codigo del repositorio; conviene revisar el codigo antes de usarlo en entornos sensibles.
- El identificador "100m" no coincide con los 27,4 millones de parametros reales del checkpoint; no debe interpretarse como el tamano del modelo.
- No hay garantia de mantenimiento ni soporte por parte del autor; el repositorio tiene 0 likes y 24 descargas, lo que indica un uso muy limitado y poca validacion por la comunidad.
- No se han publicado conversiones a GGUF ni integraciones con vLLM, TGI u Ollama; el despliegue en produccion requeriria trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lanni-ni/dynamic_alibi_2_4_256_inverse_babylm_100m_seed44_epoch5
- Paper de ALiBi (referenciado en las etiquetas del modelo): https://arxiv.org/abs/2108.12409
- Paper de referencia sobre estimacion de emisiones (etiqueta arxiv:1910.09700): https://arxiv.org/abs/1910.09700
- Proyecto BabyLM: https://babylm.github.io/
- Perfil del autor en Hugging Face: https://huggingface.co/Lanni-ni
