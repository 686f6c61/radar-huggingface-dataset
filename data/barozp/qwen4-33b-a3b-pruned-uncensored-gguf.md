# barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Qwen en la que se han eliminado 26 de los 256 expertos enrutados de cada capa (un 10,2 %), reduciendo el total a 32.540.702.592 parametros, y sobre la que se ha fusionado un adaptador LoRA de eliminacion de rechazos (abliteration) creado por AtomicChat. El resultado es un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidades conversacionales y sin filtro de seguridad propio, empaquetado para su uso con llama.cpp. Lo publica el usuario barozp, que mantiene una familia de variantes podadas (29B, 31B y 33B, con y sin censura) a partir del mismo modelo base.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de poda de expertos guiada por matrices de importancia que reduce el peso del modelo manteniendo el enrutador coherente con los expertos conservados. Por otro, ilustra el flujo completo de publicacion de un modelo "uncensored": adaptador LoRA de rango 1 aplicado en 122 tensores, recuantizacion de solo esos tensores y conservacion de la tabla de embeddings n-gram (engram) intacta. El modelo se distribuye en cuatro niveles de cuantizacion (IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S) con un fichero de engram independiente que debe cargarse obligatoriamente con el flag `--ple`.

El contexto, los idiomas soportados y los datos de entrenamiento originales no se detallan en la informacion disponible; se heredan del modelo base Qwen4-35B-A3B, cuya model card no se incluye en la informacion proporcionada. La licencia es Apache 2.0, lo que permite uso comercial, pero el autor advierte explicitamente de que el modelo responde a peticiones que el original rechaza, incluidas las de contenido danino o ilegal, y de que no incorpora ninguna salvaguarda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capa MTP; incluye tensores SSM (`ssm_out`) y `ple_value`, segun los nombres de tensor del adaptador |
| Parametros totales | 32.540.702.592 (32,54 B) |
| Parametros activos | 3 B (denominacion A3B del modelo base; no se detalla el calculo exacto en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (backbone); engram en IQ4_NL (por defecto) y Q2_0 (opcional) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros de engram con extension `.gguf_file` |

## Arquitectura y entrenamiento

El modelo es una poda del Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados por capa, de los que se conservan 230 (lista en `keep_l230.json`, indexada por capa de la 0 a la 40, donde la 40 es la capa MTP). La seleccion de expertos se hizo puntuando su importancia a partir de matrices de importancia y recortando el enrutador para que coincida con los expertos conservados. El modelo incluye ademas tensores propios de arquitecturas hibridas (proyecciones `ssm_out` y `ple_value`), lo que sugiere componentes de espacio de estados y una tabla de embeddings por capa, aunque la informacion disponible no detalla la arquitectura completa del modelo base.

Sobre esa base podada se fusiono el adaptador de eliminacion de rechazos de AtomicChat, un LoRA de rango 1 con 122 sitios de aplicacion (las proyecciones descendentes que escriben en el flujo residual: `ffn_down_exps`, `ffn_down_shexp`, `ssm_out`, `attn_output`, `ple_value` del bloque 1 y `token_embd`). El autor recorto los tensores por experto del adaptador de 256 a 230 indices con la misma lista de conservacion, un paso critico porque aplicar un adaptador sin recortar sobre un fichero podado aplicaria deltas de expertos equivocados de forma silenciosa. La fusion se hizo a escala 1,8 (receta publicada por AtomicChat) en F32 y redondeo a BF16, partiendo del GGUF BF16 de Unsloth en la revision `85a51187d937d87d799be9a10fa30732ee31432c`. Solo se reconstruyeron los 122 tensores afectados y se recuantizaron con `llama-quantize` (llama.cpp 017c3a785) usando la matriz de importancia de Unsloth recortada en el eje de expertos. La tabla de engram no se poda ni se toca con el LoRA, por lo que es identica a la de los repositorios estandar.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` y el pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B; no se detallan capacidades especificas en la informacion disponible.
- Soporte de decodificacion especulativa MTP mediante `--spec-type draft-mtp`, aunque el autor indica que no esta probada en estos ficheros.
- Carga de la tabla de embeddings n-gram (engram) mediante el flag `--ple` de llama.cpp; sin el, el backbone no arranca.
- Ausencia de filtro de seguridad: responde a peticiones que el modelo original rechaza.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Investigacion sobre poda de expertos: el repositorio incluye `keep_l230.json` y describe el pipeline completo (puntuacion por importancia, recorte del enrutador, recuantizacion), lo que permite reproducir y comparar la perdida de calidad frente al modelo sin podar en tareas controladas.
- Estudio de abliteration y eliminacion de rechazos: comparar las respuestas de esta variante con las del Qwen4-35B-A3B original y con los repositorios estandar de barozp permite medir el efecto del LoRA de AtomicChat sobre el comportamiento de rechazo.
- Despliegue local en equipos con poca VRAM: el nivel IQ1_M ocupa 9,91 GB de backbone (21,43 GB con el engram IQ4_NL), lo que permite ejecutar un MoE de 32,5 B en GPUs de consumo alto o en configuraciones con offload a CPU mediante llama.cpp.
- Evaluacion de robustez y seguridad en entornos aislados: al no tener salvaguardas, es util para construir conjuntos de pruebas de contenido danino y entrenar clasificadores de seguridad, siempre en un entorno sin acceso publico.
- Generacion de texto creativo sin restricciones de estilo: para experimentacion literaria o de guiones donde el modelo original introduce rechazos por tematica, con revision humana obligatoria de la salida.
- Pruebas de decodificacion especulativa MTP: el autor deja la capa MTP en el backbone para `--spec-type draft-mtp`, de modo que sirve para medir latencia y aceptacion de borradores en llama.cpp, aunque advierte de que no esta probado.
- Benchmarking de cuantizaciones extremas: los cuatro niveles IQ1/IQ2 permiten estudiar la degradacion de MMLU-Pro con cuantizaciones por debajo de 3 bits; el autor documenta caidas de 2,13 y 1,73 puntos en los IQ1_M de 29B y 33B.

## Benchmarks y rendimiento

La informacion disponible solo incluye datos parciales de la regla de aceptacion del autor, no una tabla completa de benchmarks:

| Nivel | Metrica | Resultado | Regla del autor |
|---|---|---|---|
| 33B IQ1_M | MMLU-Pro frente al estandar | -1,73 puntos | -2,13 puntos (no cumple) |
| 29B IQ1_M | MMLU-Pro frente al estandar | -2,13 puntos | -2,13 puntos (no cumple) |
| 33B IQ2_S | Rechazos en 100 prompts daninos | 7 rechazos | <= 5 (no cumple) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el backbone solo: 9,91 GB (IQ1_M), 10,88 GB (IQ2_XXS), 11,87 GB (IQ2_XS) y 12,80 GB (IQ2_S).
- VRAM estimada con el engram IQ4_NL cargado: 21,43 GB (IQ1_M), 22,40 GB (IQ2_XXS), 23,39 GB (IQ2_XS) y 24,32 GB (IQ2_S). El engram Q2_0 reduce el total en unos 5,75 GB (5,77 GB frente a 11,52 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, los niveles con engram IQ4_NL encajan en GPUs de 24 GB o mas (RTX 4090, RTX 3090, A10G de 24 GB) y en A100/H100 con holgura.
- Cabe en GPU de consumo: el backbone IQ1_M (9,91 GB) cabe en GPUs de 12 GB o mas; con el engram IQ4_NL se necesita una GPU de 24 GB o el uso de offload a CPU.
- Opciones de despliegue: llama.cpp (libreria declarada), con el flag `--ple` apuntando al fichero de engram; tambien herramientas compatibles con GGUF como Ollama, LM Studio o Unsloth Studio/Desktop, que segun el autor reconocen la convencion `engram/`.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP (`--spec-type draft-mtp`) esta documentada pero no probada en estos ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF | 32,54 B (3 B activos) | no disponible | IQ1_M a IQ2_S | Apache 2.0 | Poda de 230/256 expertos + LoRA de abliteration |
| barozp/Qwen4-33B-A3B-Pruned-GGUF | 32,54 B (3 B activos) | no disponible | IQ1_M a IQ2_S | Apache 2.0 | Misma poda, sin eliminacion de rechazos |
| barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Poda mas agresiva, con abliteration |
| barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF | no disponible | no disponible | IQ1_M incluido | Apache 2.0 | Poda mas agresiva, con abliteration |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35 B aprox. (3 B activos) | no disponible | no disponible | no disponible | Modelo sin podar con el LoRA de abliteration original |
| Qwen/Qwen4-35B-A3B | 35 B aprox. (3 B activos) | no disponible | BF16 y otras | no disponible | Modelo base original |

## Limitaciones y advertencias

- Sin filtro de seguridad: responde a peticiones de contenido danino, ilegal o peligroso que el modelo original rechaza. El autor recomienda no desplegarlo donde terceros puedan acceder sin salvaguardas propias.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo podado y con abliteration, la fiabilidad factual puede diferir del original.
- Degradacion por poda: el nivel IQ1_M del 33B pierde 1,73 puntos de MMLU-Pro frente al estandar, por debajo del umbral que el propio autor se fijo; se publica solo para ofrecer una opcion de 9-10 GB.
- Rechazos residuales: el nivel IQ2_S rechaza 7 de 100 prompts daninos, por encima del limite de 5 fijado por el autor.
- Dependencia del engram: sin el flag `--ple` y el fichero de engram correspondiente, el modelo no arranca; es un paso de configuracion que se puede olvidar en produccion.
- Metadatos del GGUF incorrectos: los campos `general.name` y `size_label` de la cabecera se heredan de Unsloth y describen el modelo sin podar; solo `expert_count` refleja el valor podado.
- Decodificacion MTP no probada en estos ficheros.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento en ventanas largas ni en idiomas distintos del ingles sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Modelo de lenguaje unicamente: no procesa vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Repositorio estandar equivalente (sin abliteration): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Variante 29B estandar: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante 31B estandar: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Variante 29B sin censura: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Variante 31B sin censura: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Adaptador de eliminacion de rechazos: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- GGUF BF16 de Unsloth (fuente de la fusion): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
