# bulltech-sarl/Qwen3.5-2B-makenessai-mlx-4bit

## Resumen

Qwen3.5-2B-makenessai-mlx-4bit es una cuantizacion en 4 bits en formato MLX del modelo Qwen/Qwen3.5-2B de Alibaba Cloud (equipo Qwen), publicada por bulltech-sarl (MakeNess AI) como copia fija de la conversion realizada por mlx-community en la revision `674aaa7`. No se ha entrenado ni modificado nada respecto a esa conversion: es una replica byte a byte destinada a que la aplicacion MakeNess AI encuentre siempre los mismos archivos con los que fue probada en iPhone, iPad y Mac.

El modelo base es un modelo multimodal de 2.000 millones de parametros con pipeline `image-text-to-text`, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion a 4 bits reduce el peso del repositorio a 1,7 GB, lo que lo hace viable en memoria unificada de dispositivos Apple y en GPUs de consumo con poca VRAM.

Su relevancia practica es acotada: al ser una copia sin cambios tecnicos y con 0 descargas y 0 likes en el momento de la consulta, no aporta mejoras de rendimiento ni de calidad frente a la conversion original de mlx-community. Se distribuye bajo licencia Apache 2.0, igual que el modelo original. Los datos de arquitectura interna, contexto e idiomas no estan detallados en la informacion disponible y deben consultarse en la model card de Qwen/Qwen3.5-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-2B, multimodal image-text-to-text) |
| Parametros totales | 2B (segun el identificador del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. El modelo es una derivacion cuantizada del modelo base Qwen/Qwen3.5-2B, cuyo pipeline declarado es `image-text-to-text`, lo que implica soporte de entrada multimodal (imagen y texto).

La unica transformacion aplicada es la cuantizacion a 4 bits en formato MLX, realizada por mlx-community en la revision `674aaa7` y copiada sin cambios por bulltech-sarl. La model card del repositorio indica explicitamente que "nothing in the model" cambio y que esta copia "no es mejor ni mas rapida" que la conversion de origen. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags del repositorio).
- Procesamiento de imagenes y texto (`image-text-to-text`), segun el pipeline declarado.
- Ejecucion en el framework MLX, orientado a silicio Apple (Apple Silicon).
- El resto de capacidades (razonamiento, codigo, matematicas, tool calling, agentes, thinking mode, multilingue) no estan documentadas en la informacion disponible y deben consultarse en la model card de Qwen/Qwen3.5-2B.

## Casos de uso

- Aplicaciones nativas en Apple Silicon: el formato MLX y la cuantizacion de 4 bits permiten ejecutar inferencia local en iPhone, iPad y Mac con un consumo de memoria bajo (repositorio de 1,7 GB), sin depender de servicios en la nube.
- Integracion en la app MakeNess AI: el proposito declarado de esta copia es garantizar que la aplicacion disponga sempre de los archivos exactos con los que fue validada, evitando que una actualizacion del repositorio de origen rompa la compatibilidad.
- Prototipado de asistentes de voz/vision de bajo coste: al ser un modelo multimodal de 2B, permite experimentar con tareas de descripcion de imagenes y dialogo en un entorno local con memoria unificada.
- Pipelines de procesamiento de documentos escaneados: el modelo puede recibir imagenes y texto para extraer informacion o resumir contenido, siempre que se valide su calidad frente al modelo base, ya que la cuantizacion puede introducir degradacion.
- Evaluacion comparativa de cuantizaciones: util como referencia fija (revision inmutable) para reproducir experimentos de calidad frente a otras cuantizaciones del mismo modelo base.
- Despliegue en entornos restringidos sin GPU dedicada: en Macs con chip M-series se puede ejecutar en memoria unificada con poca huella, aunque el rendimiento y la latencia no estan medidos en la informacion disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 1,7 GB, lo que da una cota inferior aproximada del espacio de pesos en disco, pero no se documenta el pico de memoria en ejecucion.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (chips M-series en Mac, y dispositivos iPhone/iPad segun la model card). Para GPUs NVIDIA no aplica el runtime MLX en su forma habitual; se requeriria otra conversion.
- Compatibilidad con GPU de consumo: el tamano de pesos (1,7 GB) sugiere que el modelo cabe en memoria unificada de equipos Apple con al menos 8 GB, aunque esto no esta confirmado en la documentacion proporcionada.
- Opciones de despliegue: libreria `mlx` (framework de Apple). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-makenessai-mlx-4bit (este) | 2B (sin verificar) | no disponible | no disponible | Apache 2.0 | HF, copia fija de la conversion de mlx-community |
| mlx-community/Qwen3.5-2B-4bit | 2B (sin verificar) | no disponible | no disponible | Apache 2.0 (segun modelo base) | HF, conversion de origen (revision `674aaa7`) |
| Qwen/Qwen3.5-2B | 2B (sin verificar) | no disponible | no disponible | Apache 2.0 | HF, modelo base oficial |

Diferencias clave: el modelo de este repositorio es identico en pesos a la conversion de mlx-community; la unica diferencia es que se congela en una revision para uso interno de MakeNess AI. Para cualquier otro uso, la model card recomienda acudir al original o a la conversion de origen.

## Limitaciones y advertencias

- Copia sin cambios: no aporta ninguna mejora de rendimiento ni de calidad respecto a mlx-community/Qwen3.5-2B-4bit (la propia model card lo indica).
- No oficial: no es un lanzamiento oficial de Qwen/Alibaba y sus autores no patrocinan ni respaldan esta publicacion.
- Cuantizacion a 4 bits: es previsible cierta perdida de calidad respecto al modelo en precision completa, aunque no se publican mediciones en la informacion disponible.
- Sesgos y alucinaciones: no documentados; al heredarse del modelo base, deben asumirse los riesgos habituales de modelos generativos de 2B, con mayor propension a errores factuales que modelos de mayor tamano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las marcas y nombres pertenecen a sus propietarios y deben respetarse las condiciones del modelo base.
- Idiomas, contexto y arquitectura interna no documentados en este repositorio: hay que revisar la model card de Qwen/Qwen3.5-2B para usarlo en produccion.
- Adopcion practica nula: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso fuera de la aplicacion para la que se creo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bulltech-sarl/Qwen3.5-2B-makenessai-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conversion de origen: https://huggingface.co/mlx-community/Qwen3.5-2B-4bit/tree/674aaa7240b91e8012fcad5d791b7dfe5ba90207
- Aplicacion MakeNess AI: https://makenessai.com
