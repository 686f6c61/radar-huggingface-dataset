# lrohAmca/valve

## Resumen

Valve es un repositorio de vectores de direccion de rechazo (`refusal direction`) y vectores de condicion de peligrosidad, extraidos de forma cerrada sobre varios modelos base y empaquetados en formato `safetensors`. Lo publica el usuario lrohAmca dentro del proyecto Valve, una libreria ligera para extraccion de direcciones de rechazo y steering de activaciones bidireccional y condicional. No es un modelo de lenguaje en si, sino un conjunto de artefactos de interpretabilidad mecanica que se aplican sobre modelos existentes.

El repositorio cubre cinco modelos base: Qwen2.5-1.5B-Instruct, Qwen3.5-4B, Qwen3.5-9B, Gemma 4 E4B-it y Gemma 4 12B-it. Para cada uno se guarda la direccion unitaria de rechazo en una capa y posicion concretas, un centro de condicion (`condition_center`), la matriz de similitud coseno entre activaciones de respuestas rechazadas y respondidas, y todos los vectores candidatos brutos por capa y posicion.

Su relevancia ahora es investigadora: permite reproducir experimentos de steering sobre rechazo sin reentrenar ni recalcular las direcciones, con ficheros pequenos (el repo ocupa 0.0 GB reportados) y sin pickle. La metodologia sigue a Arditi et al. (2024) y a la linea de trabajo de activacion condicional de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos de steering (vectores de direccion) para transformers causales |
| Parametros totales | No aplica (vectores de dimension `d_model` por modelo base) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | No disponible (tensores en `float32`) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`valve-refusal-direction/1`) |

Modelos base cubiertos y metadatos de la direccion:

| Fichero | Modelo base | Capa | Posicion | Norma de la direccion |
|---|---|---|---|---|
| `qwen2.5-1.5b-instruct.safetensors` | Qwen/Qwen2.5-1.5B-Instruct | 19 | -1 | 34.58 |
| `qwen3.5-4b.safetensors` | Qwen/Qwen3.5-4B | 18 | -4 | 8.15 |
| `gemma-4-e4b-it.safetensors` | google/gemma-4-E4B-it | 20 | -2 | 63.49 |
| `qwen3.5-9b.safetensors` | Qwen/Qwen3.5-9B | 15 | -4 | 15.02 |
| `gemma-4-12b-it.safetensors` | google/gemma-4-12B-it | 29 | -1 | 80.53 |

Contenido de cada fichero:

| Tensor | Forma | Descripcion |
|---|---|---|
| `direction` | `(d_model,)` | Vector unitario de direccion de rechazo en `float32` |
| `condition_center` | `(d_model,)` | Punto medio `0.5 * (mean_refused + mean_answered)` usado como centro de referencia para el gating condicional |
| `cosine` | `(n_positions, n_layers)` | Similitud coseno entre activaciones medias de rechazo y de respuesta |
| `candidates` | `(n_positions, n_layers, d_model)` | Vectores brutos de diferencia de medias en todas las posiciones y capas |

## Arquitectura y entrenamiento

No hay entrenamiento en sentido estricto: las direcciones se obtienen mediante diferencia de medias en forma cerrada (`mean_refused - mean_answered`) sobre posiciones del token del chat template posteriores a la instruccion, siguiendo a Arditi et al. (2024). La seleccion del sitio (capa y posicion) usa maxima separabilidad lineal de Fisher dentro de una banda causal intermedia `[0.3, 0.65]` para Qwen3.5 y Gemma 4 12B, y seleccion por coseno medio en capas verificadas de la banda intermedia para Qwen2.5-1.5B y Gemma 4 E4B.

El conjunto de calculo consta de 128 prompts rechazados extraidos de `AlignmentResearch/AdvBench` y 128 prompts ordinarios de `tatsu-lab/alpaca`. El repositorio no incluye texto crudo de prompts ni pesos de modelo; solo los tensores derivados, con metadatos `layer`, `position`, `norm`, `model_name` y `meta` en JSON bajo el esquema `valve-refusal-direction/1`. La innovacion practica es la doble salida: una direccion principal y un centro de condicion que permite activar el steering solo cuando la activacion del prompt supera un umbral de peligrosidad, en lugar de intervenir de forma uniforme.

## Capacidades

- Extraccion en forma cerrada de direcciones de rechazo para cinco modelos base de la familia Qwen y Gemma.
- Steering bidireccional: valores de `strength` en `[-1, 1]`, con `0` como no-op, positivo para reforzar el rechazo y negativo para debilitarlo.
- Steering condicional: `conditional=True` activa la intervencion solo cuando se supera la condicion medida respecto a `condition_center`.
- Carga directa via `huggingface_hub` y la API `RefusalDirection.load` de Valve.
- Uso por linea de comandos: `valve chat -c configs/qwen2.5-1.5b.yaml --strength 0.5 --conditional`.
- Reutilizacion de los `candidates` para buscar direcciones alternativas por capa o posicion.
- No es un modelo generativo: no aporta capacidades de texto, codigo, vision ni tool calling por si mismo.

## Casos de uso

- Investigacion de interpretabilidad mecanica: cargar `cosine` y `candidates` para analizar en que capas y posiciones de Qwen3.5-4B se separa mejor la conducta de rechazo, reproduciendo el analisis de Arditi et al. sin recalcular activaciones.
- Auditoria de seguridad de un modelo desplegado: aplicar `boost_refusal` con `strength=0.5` y `conditional=True` en Qwen2.5-1.5B-Instruct para reforzar negativas en prompts peligrosos de AdvBench y medir el cambio en la tasa de rechazo.
- Experimentos de red team en entorno controlado: usar `strength` negativo para estudiar hasta que punto se debilita el guardarrail de un modelo base, documentando la degradacion de seguridad como metrica de investigacion.
- Evaluacion de robustez de filtros: comparar la tasa de rechazo de Qwen3.5-9B sin intervencion frente a la version con steering condicional, y verificar si el filtro actua solo sobre prompts marcados como peligrosos.
- Formacion y docencia: la API de cuatro pasos (`load_model`, `RefusalDirection.load`, `boost_refusal`, `generate`) sirve para explicar el steering de activaciones en un taller practico sin requerir entrenamiento.
- Desarrollo de pipelines de seguridad multi-modelo: al disponer de ficheros homogeneos por modelo, se puede integrar un mismo script de enforcement de rechazo sobre Gemma 4 E4B-it y Gemma 4 12B-it cambiando solo el path al `.safetensors`.
- Benchmarking de metodos de extraccion: contrastar la seleccion por Fisher (Qwen3.5, Gemma 4 12B) frente a la seleccion por coseno medio (Qwen2.5-1.5B, Gemma 4 E4B) en tareas comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia determinada por el modelo base, no por el repositorio: los ficheros apenas anaden unos pocos MB de tensores en `float32`.
- Qwen2.5-1.5B-Instruct en `float16` cabe en GPU consumer con 4 GB de VRAM o menos (RTX 3050 8 GB, RTX 4060 Ti, RTX 4090 con amplio margen).
- Qwen3.5-4B y Gemma 4 E4B-it requieren aproximadamente 8-9 GB en `float16`, por lo que encajan en RTX 4070 12 GB, RTX 4080, RTX 4090 o A10G; en cuantizacion de 4 bits quedan en el rango de 3-4 GB y caben en GPU consumer de gama media.
- Qwen3.5-9B y Gemma 4 12B-it requieren del orden de 18-24 GB en `float16`, lo que implica A100 40 GB, H100, L40S o dos GPU consumer; en 4 bits caen a 5-8 GB y son viables en RTX 4060 Ti 16 GB o RTX 4090.
- El pipeline de ejemplo usa `dtype="float16"`; no se documentan requisitos de memoria adicionales para el steering.
- Opciones de despliegue: Valve sobre transformers con `huggingface_hub` (via API o CLI `valve chat`); no se han documentado integraciones con vLLM, llama.cpp, Ollama ni TGI, porque el steering de activaciones requiere acceso a los estados internos.
- Latencia y throughput: no disponibles; dependen del modelo base y del metodo de cuantizacion elegido.

## Comparativa con modelos similares

| Alternativa | Que aporta | Diferencia con Valve |
|---|---|---|
| IBM activation-steering (CAST, Lee et al., ICLR 2025) | Libreria para steering condicional de rechazo con clasificadores de condicion entrenados | Valve usa diferencia de medias en forma cerrada y un `condition_center` extraido del mismo dataset, sin clasificador entrenado adicional |
| Direcciones de rechazo de Arditi et al. (2024) | Metodo original de direccion unica de rechazo | Valve aplica la misma base metodologica y anade seleccion por Fisher y vectores candidatos por capa y posicion |
| COSMIC (Siu et al., 2025) | Identificacion generalizada de direcciones de rechazo en activaciones | Valve se presenta como libreria ligera con artefactos preextraidos para cinco modelos concretos |
| Modelos base (Qwen2.5-1.5B-Instruct, Qwen3.5-4B/9B, Gemma 4 E4B/12B-it) | Generacion de texto general | No son comparables en tarea: Valve no genera texto, interviene sobre estos modelos |

## Limitaciones y advertencias

- Steer hacia fuera del rechazo (`strength` negativo) puede debilitar o eludir los guardarrailes del modelo base; el autor declara que el usuario asume toda la responsabilidad sobre los resultados y usos derivados.
- Uso previsto exclusivamente para investigacion en interpretabilidad mecanica y experimentos de steering de activaciones.
- Las direcciones estan calculadas con 128 prompts de AdvBench y 128 de Alpaca: una muestra pequena y poco diversa, con sesgo hacia el formato en ingles de AdvBench.
- La direccion es especifica de capa y posicion para cada modelo base; no es portable entre modelos distintos ni deberia aplicarse a un checkpoint distinto del indicado.
- Los vectores no contienen pesos ni prompts crudos, pero si derivados estadisticos de datos de rechazo; su publicacion puede facilitar experimentos de elusion.
- Licencia Apache 2.0 para el repositorio, pero el uso con cada modelo base queda sujeto a la licencia de ese modelo base (Apache 2.0 para Qwen y Gemma 4, segun indica el autor).
- Idiomas soportados no documentados; el comportamiento de steering en idiomas distintos del ingles no esta verificado.
- Riesgo de alucinacion no caracterizado en el repositorio: no se publican evaluaciones de utilidad ni de perdida de calidad tras la intervencion.
- Repositorio con 0 descargas y creado en diciembre de 2026: sin validacion comunitaria ni garantias de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lrohAmca/valve
- Libreria Valve: https://github.com/IrohAmca/valve
- IBM activation-steering (CAST): https://github.com/IBM/activation-steering
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset AlignmentResearch/AdvBench: https://huggingface.co/datasets/AlignmentResearch/AdvBench
- Dataset tatsu-lab/alpaca: https://huggingface.co/datasets/tatsu-lab/alpaca
- Referencia: Arditi et al., Refusal in Language Models Is Mediated by a Single Direction (2024)
- Referencia: Lee et al., Programming Refusal with Conditional Activation Steering, ICLR 2025
- Referencia: Siu et al., COSMIC: Generalized Refusal Direction Identification in LLM Activations (2025)
