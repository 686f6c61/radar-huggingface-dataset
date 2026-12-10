# JJchih/Qwen4-35B-A3B-zhTW-oQ6e

## Resumen

Qwen4-35B-A3B-zhTW-oQ6e es una cuantizacion del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario JJchih. Se trata de una version en formato MLX (Apple Silicon) cuantizada con el cuantizador `quantize_oq_streaming` de oMLX 0.8.5 en el nivel oQ6e, que combina precision mixta affine con un objetivo de aproximadamente 6,86 bits por peso. El modelo base es un transformer MoE multimodal con capacidad de entrada imagen-texto y una ventana de contexto nativa de 1.048.576 tokens.

La particularidad de esta publicacion no es una mejora en los pesos, sino la integracion de controles de estilo en taiwanes (zh-TW) directamente en el directorio del modelo: una plantilla de chat y un fichero de configuracion de generacion que oMLX aplica automaticamente al cargar, sin necesidad de prompts de sistema externos ni mascaras adicionales. El autor indica explicitamente que no se ha realizado ningun ajuste fino en taiwanes ni ablacion de rechazos: se trata de control en tiempo de inferencia.

Es relevante para desarrolladores que trabajan en entornos Apple Silicon y necesitan ejecutar un MoE multimodal de gran tamano con respuestas consistentes en taiwanes tradicional, aunque la validacion de esta variante concreta es limitada: el autor solo ha verificado independientemente las variantes oQ4e original y Uncensored, no este oQ6e.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con pesos MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | 1.048.576 tokens (nativo del modelo base; no probado en esta variante) |
| Tipos de cuantizacion | oQ6e (oq_level=6, enhanced=true), precision mixta affine MLX, ~6,86 bpw efectivos, almacenamiento BF16 |
| Idiomas soportados | no disponible oficialmente; orientado a taiwanes tradicional (zh-TW) mediante plantilla y supresion de tokens |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (10 shards MLX), ~48,72 GB; incluye `chat_template.jinja`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal que acepta entradas de imagen y texto (`image-text-to-text`). El repositorio cuantizado conserva los pesos MTP (multi-token prediction), con 76 tensores MTP de un total de 3.260 tensores en el indice. La cuantizacion se realizo con el cuantizador `quantize_oq_streaming` de oMLX 0.8.5, produciendo 10 shards safetensors de 48.717.122.661 bytes en total.

El proceso de calibracion uso el dataset `oqe_code_multilingual` con 1.024 muestras, generando 785 elementos de calibracion. De los 31.488 expertos, 12 no fueron activados por las muestras y el informe marca `coverage_sufficient=false`, lo que constituye una limitacion del proceso de cuantizacion. Se refinaron 722 tensores con oQe, con una reduccion reportada del 10,05 % en el error Hessiano interna del cuantizador (metrica interna, no equivalente a mejora de capacidad). No se realizo ajuste fino en taiwanes, ablacion de rechazos ni ajuste por instrucciones.

La integracion zh-TW se implementa en tiempo de inferencia mediante dos mecanismos: una plantilla de chat que antepone instrucciones de estilo taiwanes y un `generation_config.json` con 27.618 `suppress_tokens` (SHA-256 `6777665e...301ace`) construidos sobre el tokenizer de Qwen4. El autor advierte que la mascara opera a nivel de token individual y no garantiza el bloqueo de todas las combinaciones entre tokens.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens (no verificado en esta variante).
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo, segun las capacidades del modelo base Qwen4-35B-A3B.
- Salida consistente en taiwanes tradicional mediante plantilla de chat integrada, incluso ante entradas en caracteres simplificados.
- Priorizacion de vocabulario y terminos de uso comun en Taiwan gracias a la plantilla y la lista de supresion.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada para esta variante.
- Capacidades multilingues: no disponibles de forma oficial; el sesgo de la configuracion es hacia zh-TW.

## Casos de uso

- Asistentes conversacionales en taiwanes tradicional sobre Mac con Apple Silicon: el modelo se carga en oMLX y aplica automaticamente la plantilla y la configuracion de generacion, sin necesidad de prompts de sistema ni mascaras externas, lo que simplifica el despliegue.
- Procesamiento de documentos con imagenes en entornos de oficina en Taiwan: al ser multimodal, puede recibir capturas, formularios escaneados o diagramas junto con instrucciones en texto y responder en registro taiwanes.
- Prototipado local de agentes multimodales: la ventana de contexto nativa de 1.048.576 tokens permite mantener historiales largos y documentos extensos en memoria, aunque el autor no ha validado ese limite en esta variante.
- Generacion de codigo con comentarios y respuestas en zh-TW: util para equipos que documentan en taiwanes tradicional y necesitan coherencia terminologica en el codigo y en las explicaciones.
- Normalizacion de variantes linguisticas: el modelo puede reescribir texto en caracteres simplificados hacia taiwanes tradicional con vocabulario local, aprovechando la plantilla integrada.
- Evaluacion comparativa de cuantizaciones MLX: sirve como referencia para medir el impacto de oQ6e frente a oQ4e o BF16 en tareas de codigo multilingue, dado que el calibrado se realizo sobre `oqe_code_multilingual`.
- Despliegue en estaciones de trabajo Apple de gama alta: el formato MLX y el tamano de ~48,7 GB permiten ejecucion local en equipos con memoria unificada suficiente, sin depender de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que este fichero oQ6e no ha sido sometido a pruebas independientes de carga o inferencia, y que las pruebas de la serie oQ4e no son extrapolables a esta variante. Tampoco se han medido latencia, throughput ni estabilidad en ejecuciones prolongadas.

## Requisitos de hardware

- Memoria: el autor estima 175.838.792.948 bytes (~175,8 GB) de requisito de memoria en streaming durante la cuantizacion, valor estimado y no medido en ejecucion. Para inferencia, el peso en disco es de ~48,7 GB, por lo que se necesita memoria unificada holgada.
- GPU: al ser formato MLX, esta disenado para Apple Silicon (series M1/M2/M3/M4 en configuraciones de memoria unificada alta). No es compatible de forma nativa con CUDA.
- Consumer GPU: no aplica en el sentido habitual; requiere equipos Apple con memoria unificada suficiente para alojar los ~48,7 GB de pesos mas el estado de inferencia.
- Despliegue: oMLX 0.8.5 o superior es el entorno previsto; el autor no ha verificado otros motores de inferencia con estas mismas configuraciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zhTW-oQ6e (este) | ~56,8 mil millones totales | 1.048.576 tokens | MLX safetensors oQ6e | Apache-2.0 | Hugging Face, 191 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones totales | 1.048.576 tokens | safetensors BF16 | Apache-2.0 | Hugging Face |
| Variantes oQ4e del mismo autor | no disponible | 1.048.576 tokens (base) | MLX safetensors oQ4e | Apache-2.0 | Hugging Face |
| Otros MoE multimodales de ~50-60B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion se limita a las variantes del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento ni de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante oQ6e no ha sido cargada ni probada en inferencia por el autor; solo se confirma que el artefacto cuantizado se genero y que la configuracion zh-TW esta integrada.
- No se ha medido la diferencia de capacidad frente al modelo base en BF16.
- El proceso de calibracion dejo 12 de 31.488 expertos sin activar y marco `coverage_sufficient=false`; la cobertura de cuantizacion es, por tanto, incompleta.
- El control de estilo zh-TW es en tiempo de inferencia: no hay ajuste fino, por lo que puede degradarse en dominios muy especializados o ante entradas ambiguas.
- La mascara de 27.618 tokens opera a nivel de token individual y no garantiza el bloqueo de combinaciones entre tokens.
- No se han probado el comportamiento de rechazo ni la estabilidad en ejecuciones largas.
- El contexto de 1.048.576 tokens es el nativo del modelo base; esta variante no lo ha validado.
- El calibrado se realizo sobre un dataset orientado a codigo multilingue, lo que puede sesgar el comportamiento en otras tareas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- El identificador del modelo incluye "35B" y "A3B", pero el recuento real de safetensors es de ~56,8 mil millones de parametros totales; conviene verificar la configuracion MoE antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJchih/Qwen4-35B-A3B-zhTW-oQ6e
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio splash (referencia del autor): https://github.com/incoai/splash
