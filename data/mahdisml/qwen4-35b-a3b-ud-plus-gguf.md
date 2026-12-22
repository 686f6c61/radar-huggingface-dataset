# mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF

## Resumen

Qwen4-35B-A3B UD-PLUS GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B del identificador; no se dispone de ficha tecnica detallada del modelo base en la informacion proporcionada). El repositorio lo publica el usuario mahdisml como derivado de las cuantizaciones UD (Unsloth Dynamic) de Unsloth, con una modificacion concreta: sustituir determinados tensores por versiones de mayor precision.

La modificacion consiste en reasignar el tensor de embedding de entrada (`input-embd`) y la capa de salida (`output.weight`) a Q8_0, y en algunas variantes tambien `attn_qkv_gate.weight` y los expertos compartidos. El autor sostiene que la cuantizacion IQ4_NL o Q5_K en la capa de entrada degrada la calidad de salida y que mantener la primera y la ultima capa en Q8_0 reduce errores y alucinaciones, siguiendo la practica habitual de bartowski. No se re-cuantiza ningun tensor: se intercambian tensores ya existentes de cuantizaciones mayores de Unsloth.

El interes practico del repositorio es que ofrece variantes ligeramente mas grandes que las de Unsloth (por ejemplo, UD-PLUS-Q4_K_XL ocupa 25,1 GB frente a 24,7 GB) con capas criticas en mayor precision, manteniendo compatibilidad con llama.cpp y con el resto de ficheros de la cuantizacion original. La licencia es Apache 2.0 y el repositorio acumula 5.304 descargas y 6 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), segun la nomenclatura A3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-PLUS-Q2_K_XL, UD-PLUS-IQ4_XS, UD-PLUS-Q4_K_XL, Q8_K_XL (con embedding y output en BF16) |
| Idiomas soportados | no disponible (el autor menciona tareas en persian y traduccion, pero no hay lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros partidos; el repo pesa 104,6 GB en total |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamanos por variante | Q2_K_XL: 16,9 GB; IQ4_XS: 21,1 GB; Q4_K_XL: 25,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35.000 millones de parametros totales y unos 3.000 millones activos por token. La informacion proporcionada no incluye detalles sobre el numero de capas, dimensiones, numero de expertos, datos de entrenamiento, numero de tokens vistos ni si hubo RLHF o DPO. El identificador del modelo base y la nomenclatura A3B son los unicos datos disponibles sobre su arquitectura.

Este repositorio no entrena ni ajusta el modelo: es un trabajo de cuantizacion post-entrenamiento. El autor parte de las cuantizaciones dinamicas UD de Unsloth y sustituye tensores concretos por versiones de cuantizaciones mayores del mismo modelo. En concreto, UD-PLUS-Q4_K_XL cambia `input-embd` de IQ4_NL a Q8_0 y `output.weight` de Q6_K a Q8_0 (24,7 GB a 25,1 GB); UD-PLUS-IQ4_XS cambia `input-embd` de Q5_K a Q8_0, `output.weight` de Q6_K a Q8_0 y `attn_qkv_gate.weight` de Q5_K a Q8_0 (20,5 GB a 21,1 GB); UD-PLUS-Q2_K_XL cambia ademas los expertos compartidos de Q5_K a Q8_0 (16,2 GB a 16,9 GB). Tambien se publica una variante Q8_K_XL que intercambia embedding de entrada y `output.weight` en BF16, con la advertencia explicita de que introduce una penalizacion de velocidad.

La justificacion tecnica del autor es que la cuantizacion agresiva en la capa de entrada y en la proyeccion de salida degrada la calidad de forma desproporcionada respecto a su coste en bytes, y que las metricas de divergencia KL empleadas habitualmente para evaluar cuantizaciones son ruidosas. Frente a la cuantizacion GSQ-RCO IQ3_S, el autor senala que esta contiene tensores "muertos" (varios IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S en expertos, y atencion en Q4_K/Q5_K), mientras que UD-PLUS-Q2_K_XL mantiene los expertos gate/up en IQ3_XXS o superior, los down en IQ3_S o superior, y atencion y salida en Q8_0.

## Capacidades

- Generacion de texto en formato GGUF compatible con llama.cpp.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, sin detalle en la informacion disponible.
- Capacidad multilingue: el autor menciona explicitamente tareas en persian y traduccion como casos donde la retencion de conocimiento se degrada con cuantizaciones agresivas, pero no hay lista oficial de idiomas.
- Compatibilidad con el ecosistema llama.cpp: los ficheros de la cuantizacion de Unsloth (parte 2 o "engram") son compatibles con estas variantes.
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento extendido en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Despliegue local en equipos con 24 GB de VRAM: la variante UD-PLUS-Q4_K_XL (25,1 GB) esta pensada para ejecutarse en GPUs consumer de gama alta como la RTX 4090, donde la mejora de precision en embedding y capa de salida reduce errores sin salir del presupuesto de memoria.
- Inferencia en CPU con llama.cpp: la variante UD-PLUS-Q2_K_XL (16,9 GB) permite ejecutar el modelo en estaciones de trabajo sin GPU dedicada, manteniendo los tensores de atencion y salida en Q8_0 para limitar la degradacion.
- Traduccion y procesamiento de idiomas con pocos recursos: el autor senala que las cuantizaciones agresivas perjudican la retencion de conocimiento en idiomas raros como el persian; estas variantes, con capas criticas en mayor precision, son adecuadas para tareas de traduccion en produccion donde la fidelidad es prioritaria.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de mantener embedding y output en Q8_0 frente a las cuantizaciones UD estandar de Unsloth, con variantes de distinto tamano (16,9, 21,1 y 25,1 GB).
- Generacion de texto en pipelines de documentacion tecnica: el modelo base de 35B con 3B activos ofrece un equilibrio entre calidad y coste de inferencia adecuado para resumenes, redaccion y extraccion de informacion en lotes.
- Servidores de inferencia con llama.cpp o Ollama: al ser GGUF compatible con el fichero de Unsloth, se puede integrar en despliegues existentes de llama.cpp sin cambiar el resto de la configuracion.
- Aplicaciones de razonamiento y codigo en entornos con restricciones de licencia: la licencia Apache 2.0 del modelo base permite uso comercial sin las restricciones de licencias tipo Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor critica explicitamente el uso de benchmarks ruidosos como la divergencia KL y no incluye tablas de MMLU, HumanEval, GSM8K ni similares. Las unicas comparaciones cuantitativas son de tamano de fichero y de tipos de cuantizacion por tensor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17 GB para UD-PLUS-Q2_K_XL (16,9 GB de pesos), 21 GB para UD-PLUS-IQ4_XS (21,1 GB) y 25 GB para UD-PLUS-Q4_K_XL (25,1 GB), mas el margen para la cache KV, que depende del contexto y no se documenta.
- GPU recomendadas: RTX 4090 (24 GB) para Q2_K_XL e IQ4_XS; Q4_K_XL requiere 25,1 GB de pesos, por lo que en una RTX 4090 de 24 GB habria que descargar capas a RAM o usar una GPU de 32 GB o superior (A100 40 GB, H100, RTX 5090). No hay datos oficiales de requisitos.
- Cabe en GPU consumer: si, las variantes Q2_K_XL e IQ4_XS caben en una RTX 4090 de 24 GB; Q4_K_XL queda al limite y probablemente requiera offload parcial.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF; el autor indica compatibilidad con los ficheros de la cuantizacion de Unsloth.
- Latencia y throughput estimados: no disponibles. El autor advierte que la variante Q8_K_XL con embedding y output en BF16 introduce una penalizacion de velocidad ("BF16 Slowdown").
- Al ser un MoE con 3B parametros activos, el coste computacional por token es mucho menor que el de un modelo denso de 35B, aunque la memoria necesaria para cargar los pesos sigue siendo la del total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B UD-PLUS (este repo) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Embedding y output en Q8_0; variantes de 16,9 a 25,1 GB |
| Qwen4-35B-A3B UD (Unsloth) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizaciones originales; Q4_K_XL con embedding en IQ4_NL (24,7 GB) |
| GSQ-RCO IQ3_S (Qwen4-35B-A3B) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Cuantizacion agresiva no uniforme; segun el autor contiene tensores IQ1_M/IQ2_XXS en expertos |
| Qwen4-35B-A3B base | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (no confirmado) | Pesos originales en el repo Qwen/Qwen4-35B-A3B |

La comparativa se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de Q4 pueden degradar la retencion de conocimiento, especialmente en idiomas con pocos recursos y en tareas de traduccion, segun el propio autor.
- La variante Q8_K_XL con embedding y output en BF16 introduce una penalizacion de velocidad que el autor advierte explicitamente.
- El repositorio no es un modelo entrenado por mahdisml: es una modificacion de las cuantizaciones de Unsloth, y todo el trabajo de cuantizacion original corresponde a Unsloth.
- No hay lista oficial de idiomas soportados ni datos de contexto; las capacidades de tool calling, agentes o razonamiento extendido no estan documentadas.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar los terminos del modelo base Qwen/Qwen4-35B-A3B en su ficha oficial, no incluida en la informacion disponible.
- Los tamanos de fichero son aproximados y el repositorio completo ocupa 104,6 GB, por lo que hay que descargar solo la variante deseada y, en su caso, los ficheros complementarios de Unsloth.
- Riesgo de alucinacion: no cuantificado; el autor afirma que mantener embedding y output en Q8_0 reduce errores y alucinaciones, pero no aporta mediciones.
- Algunas variantes requieren descargar ficheros adicionales del repo de Unsloth ("part 2 o engram") para funcionar correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mahdisml/Qwen4-35B-A3B-UD-PLUS-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones originales de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil de bartowski (referencia citada por el autor): https://huggingface.co/bartowski
