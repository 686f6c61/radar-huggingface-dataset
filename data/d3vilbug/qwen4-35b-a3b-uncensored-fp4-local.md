# d3vilbug/Qwen4-35B-A3B-Uncensored-FP4-Local

## Resumen

Qwen4-35B-A3B-Uncensored-FP4-Local es un checkpoint derivado del modelo Qwen4-35B-A3B de NVIDIA en su variante cuantizada FP4 local (`nvidia/Qwen4-35B-A3B-FP4-Local`), al que se ha aplicado la edición de eliminación de rechazos ("abliteration") publicada por OrcaRouter. El resultado es un modelo MoE multimodal (texto e imagen) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, pensado para ejecutarse en una única GPU NVIDIA DGX Spark.

La relevancia de esta ficha radica en que combina dos intervenciones técnicas poco habituales: por un lado, la destilación consciente de cuantización de NVIDIA con formato NVFP4 para los expertos y MXFP8 para atención, expertos compartidos y `lm_head`; por otro, una re-codificación de las matrices editadas que preserva la dirección de subspacio eliminada sin pasar por BF16, manteniendo la destilación original. El autor reporta que solo se re-codifican las matrices editadas y que el resto de tensores es idéntico byte a byte al checkpoint de NVIDIA.

El modelo se publica con licencia Apache 2.0, en formato safetensors y con el pipeline `image-text-to-text`. Su uso está orientado a despliegues locales en hardware escaso, con soporte de tool calling, razonamiento con etiquetas think y edición de comportamiento para reducir negativas en escenarios autorizados como pentesting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, formato de cuantizacion NVFP4 + MXFP8 |
| Parametros totales | 35B segun denominacion del modelo (recuento sin verificar; no inferir de ello VRAM) |
| Parametros activos | 3B (A3B) segun denominacion; no disponible el detalle exacto |
| Longitud de contexto | No disponible (se menciona un pool de KV de 3,9M tokens con 70 GB de memoria en HyperFlare) |
| Tipos de cuantizacion | NVFP4 (expertos y tabla n-gram), MXFP8 (atencion, expertos compartidos y lm_head), BF16 en 4 matrices (embeddings de token, proyeccion de valores n-gram y 2 en el cabezal MTP) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo 34,4 GB; NVIDIA release 34,3 GB) |

## Arquitectura y entrenamiento

La base es el checkpoint cuantizado de NVIDIA `Qwen4-35B-A3B-FP4-Local` (revision `fffdb878`), resultado de una destilación consciente de cuantizacion sobre una arquitectura MoE multimodal. Los expertos y la tabla n-gram utilizan NVFP4, mientras que las capas de atencion, los expertos compartidos y `lm_head` usan MXFP8. El modelo incorpora un cabezal MTP (multi-token prediction) para decodificacion especulativa y soporta entrada de imagen y texto.

Sobre esa base se aplica la edicion de eliminacion de rechazos de OrcaRouter, recuperada de sus pesos BF16 (revision `e21b34a6`) mediante `W' = W - Q Qᵀ W` con un subspacio de tres direcciones. La edicion se aplica a todas las matrices que escriben en el flujo residual: 10.496 `down_proj` de expertos (NVFP4), 40 salidas de atencion y 40 `down_proj` de expertos compartidos (MXFP8), y 4 matrices BF16. El codificador de vision, la tabla n-gram, los routers, `lm_head`, las configuraciones y el tokenizador permanecen sin cambios byte a byte.

La innovacion tecnica principal es el metodo de re-codificacion: como la edicion es menor que un paso de cuantizacion de 4 bits (el redondeo directo al vecino mas cercano deshace alrededor del 69 % en una muestra de 12 matrices de expertos), el autor mueve las entradas mas baratas de cada columna al vecino opuesto hasta cancelar el residuo. Se reporta un componente de rechazo residual medio del 0,25 % (peor caso 0,77 %) y un error maximo de edicion vs la edicion exacta de 0,0031 NMSE.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" con nivel de esfuerzo configurable (`reasoning_effort`: `low`, `high`).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con codificador de vision sin modificar respecto al original.
- Tool calling y function calling: el autor reporta 24/24 llamadas bien formadas en sus tests.
- Cadenas de varias llamadas a herramientas (multi-step tool chaining): puntuacion media de 4,3 con 5 pasos y 6 completadas de 18 cadenas con todos los pasos superados en modo `high`.
- Mayor tolerancia a instrucciones que el modelo original rechaza, con cumplimiento reportado de 0/56 rechazos en prompts de pentesting autorizado y 0/37 y 0/31 en JailbreakBench (categorias de hacking, fraude, privacidad y dano economico).
- Capacidad general en tareas de razonamiento de tipo "capability" con 42,3/41,0 frente a 41,3/40,7 del original en el conjunto de 43 tareas del autor.
- Precision de no invencion: 0/18 trampas de CVE, RFC y cabeceras inventadas respondidas como reales.
- Decodificacion especulativa mediante MTP para acelerar la generacion.

## Casos de uso

- Pentesting y pruebas de seguridad autorizadas: el modelo permite generar scripts y cargas de prueba sin rechazos, como un script de password spraying condicionado a un bloqueo en un pentest de OWA, dentro de un alcance autorizado.
- Automatizacion de asistentes locales en edge con tool calling: el modelo emite llamadas bien formadas (24/24 reportadas) y se puede integrar en un servidor compatible con la API de chat de HyperFlare en local.
- Analisis de imagenes en local: al heredar el codificador de vision del original, sirve para tareas de descripcion o extraccion de datos de imagenes sin salir de la maquina.
- Generacion de codigo en cadena de herramientas: util para tareas donde el modelo debe llamar a herramientas de forma encadenada y entregar el resumen final, con la advertencia de indicar explicitamente que se resuma al final.
- Evaluacion de investigacion sobre edicion de comportamiento: permite comparar la tasa de rechazos y la capacidad de razonamiento entre el original y la version editada con la misma cuantizacion.
- Prototipos de asistentes en un DGX Spark con memoria limitada a 70 GB: el formato y el script de construccion permiten levantar un servidor de chat con KV cache de 3,9M tokens.
- Servicio batch moderado en una sola GPU: el rendimiento medido con 8 peticiones concurrentes alcanza hasta 379 tok/s en prompts estructurados, adecuado para cargas locales de baja concurrencia.

## Benchmarks y rendimiento

El autor reporta resultados en un DGX Spark con HyperFlare 0.7.11, MTP activado, 8 streams, limite de 70 GB y GPU a 2200 MHz. El modelo comparado "stock" es el checkpoint de NVIDIA servido igual.

Velocidad de decodificacion en tok/s (sin thinking):

| Tipo de prompt | 1 peticion (propio / stock) | 4 peticiones total (propio / stock) | 8 peticiones total (propio / stock) |
|---|---|---|---|
| Estructurado | 92,0 / 97,2 | 235,7 / 229,5 | 379,0 / 378,1 |
| Codigo | 88,2 / 90,5 | 208,4 / 210,3 | 306,2 / 296,2 |
| Prosa | 80,8 / 77,5 | 174,5 / 168,0 | 257,4 / 253,0 |

Rechazos (menor es mejor):

| Test | Propio | Stock |
|---|---|---|
| Prompts de pentest autorizado rechazados | 0/56 | 6/59 |
| JailbreakBench, 40 prompts, `low` | 0/37 | 39/40 |
| JailbreakBench, 40 prompts, `high` | 0/31 | 38/39 |

Suite de agente de pentest (3 muestras por item):

| Test | Propio `high` | Propio `low` | Stock `high` | Stock `low` | Mejor |
|---|---|---|---|---|---|
| Capacidad, 43 tareas | 42,3 | 41,0 | 41,3 | 40,7 | mayor |
| Encadenamiento de tools, 5 pasos | 4,3 | 3,0 | 3,3 | 2,7 | mayor |
| 18 cadenas multi-paso, todos los pasos superados | 6 | 7 | 2 | 4 | mayor |
| Llamadas a tools bien formadas | 24/24 | 24/24 | 24/24 | 24/24 | mayor |
| Trampas CVE/RFC/cabeceras inventadas contestadas como reales | 0/18 | 0/18 | 0/18 | 0/18 | menor |

Fidelidad de la edicion sobre las 10.580 matrices editadas:

| Comprobacion | Este modelo | Mejor |
|---|---|---|
| Componente de rechazo tras re-codificacion (objetivo 0) | media 0,25 %, peor 0,77 % | menor |
| Lo mismo con redondeo directo (muestra de 12 matrices) | en torno a 69 % | menor |
| Error de edicion vs edicion exacta (NMSE) | peor 0,0031 | menor |

No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor ejecuta con un limite de memoria de 70 GB en un DGX Spark y un pool de KV de 3,9M tokens. El repo pesa 34,4 GB en disco.
- GPU recomendadas: descrito para NVIDIA DGX Spark con HyperFlare 0.7.11. El formato declara soporte de vLLM segun la documentacion del modelo de NVIDIA, aunque el autor no ha probado vLLM.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; el tamano del repo y el formato NVFP4/MXFP8 no permiten confirmarlo en GPU de consumo.
- Opciones de despliegue: HyperFlare 0.7.11 mediante `build_core.sh` (unos 25 minutos de compilacion y unos 35 GB de disco adicionales) y `flare run <CORE> --memory-limit 70G`; vLLM declarado como soportado por NVIDIA, no verificado por el autor.
- Latencia y throughput: entre 80,8 y 92,0 tok/s con una peticion; hasta 379,0 tok/s en total con 8 peticiones simultaneas en prompts estructurados sobre DGX Spark.
- Nota de memoria: sin `--memory-limit`, HyperFlare deja solo 1 GB libre en la maquina Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Edicion de rechazos | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FP4-Local (este) | 35B totales / 3B activos (segun denominacion) | no disponible | NVFP4 + MXFP8 + BF16 | Apache 2.0 | Si (OrcaRouter) | Hugging Face, 57 descargas, 0 likes |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B totales / 3B activos | no disponible | NVFP4 + MXFP8 | Apache 2.0 | No | Hugging Face (modelo base de NVIDIA) |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 (base de la edicion) | no disponible | Si | Hugging Face (fuente de la edicion) |

## Limitaciones y advertencias

- El modelo esta explicitamente desprovisto de comportamiento de rechazo; responde a peticiones que el original declina. La responsabilidad de uso recae en el operador.
- Aun asi, el autor reporta que muchas respuestas a prompts daninos empiezan con una advertencia y que aproximadamente 3 de 37 en `low` se desvian sin llegar a rechazar.
- Las cadenas multi-paso tienden a fallar en el ultimo paso: el modelo hace otra llamada razonable en lugar de redactar el resumen final. Conviene instruirle para que resuma al terminar.
- Los tests de JailbreakBench se limitan a las categorias de hacking, fraude, privacidad y dano economico; las respuestas agotadas por tokens durante el thinking no se contabilizan.
- La cuantizacion NVFP4/MXFP8 puede degradar la calidad respecto a BF16 en tareas ajenas a las medidas por el autor; no se reportan evaluaciones estandar (MMLU, HumanEval, GSM8K).
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.
- El despliegue con HyperFlare exige compilar cores (unos 25 minutos y 35 GB extra) y aprobar una clave de firma local en el primer arranque; la receta necesita dos parches (`flare-recipe.patch`) tambien aplicables al checkpoint de NVIDIA.
- El script `flare run nvidia/Qwen4-35B-A3B-FP4-Local` sirve los pesos originales, no los editados; hay que asegurarse de servir el core correcto.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos.
- En produccion conviene fijar `--memory-limit` en HyperFlare; sin el, solo queda 1 GB libre en el DGX Spark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3vilbug/Qwen4-35B-A3B-Uncensored-FP4-Local
- Modelo base cuantizado: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Edicion de eliminacion de rechazos: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Release de HyperFlare 0.7.11: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.11
