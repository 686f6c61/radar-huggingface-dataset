# etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF

## Resumen

`etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF` es una coleccion de cuantizaciones GGUF del modelo `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored`, una variante "uncensored" (abliterated) derivada de la familia DeepSeek-V4.1-Flash. El autor de la cuantizacion, `etemiz`, publica el modelo con licencia MIT y lo orienta a inferencia local y despliegue compatible con el pipeline `image-text-to-text`, es decir, entrada multimodal de imagen y texto.

El modelo base cuenta con 748.494.643.824 parametros (unos 748,5 B) segun los metadatos del Hub, lo que lo situa en la categoria de modelos frios de gran escala. El repositorio ocupa 1392,5 GB y contiene ficheros GGUF de entre 9,83 GB y 334,79 GB, divididos en shards en el caso de UD-Q4_K_XL. Las cuantizaciones emplean una matriz de importancia (`imatrix_unsloth.gguf`) generada por Unsloth y reproducen las asignaciones de tipo de tensor de `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`.

El interes de esta publicacion es mixto: por un lado, ofrece variantes muy comprimidas (UD-IQ1_M, UD-IQ2_XXS, UD-Q2_K_XL) para un modelo de casi 750 B de parametros; por otro, dado su tamano y descargas (225.523), es relevante para evaluar la viabilidad de desplegar modelos de escala extrema en hardware de un solo nodo o en configuraciones de memoria agregada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline `image-text-to-text`); no se detalla en la model card la estructura exacta. Los metadatos de cuantizacion indican un componente de mezcla de expertos enrutados ("routed expert tensors"), un componente denso y una tabla "Engram/PLE" |
| Parametros totales | 748.494.643.824 (~748,5 B), segun metadatos del Hub para los pesos completos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (MXFP4 nativo en 120 tensores de expertos, Q8_0 en 352 tensores densos/Engram y F32 en 571 tensores pequenos); UD-Q2_K_XL (120 tensores de expertos con mezcla IQ2/IQ3/MXFP4, 217 Q8_0, 107 Q6_K, 1 Q5_K Engram y 571 F32, 1.043 tensores en total); tambien se listan UD-IQ2_XXS y UD-IQ1_M en el titulo del README, aunque sin fila de tamano en la tabla de ficheros |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (ficheros unicos o divididos en shards; tabla Engram/PLE embebida en Q8_0/Q5_K) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura en detalle; indica unicamente que el modelo deriva de `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored` mediante cuantizacion, que se etiqueta como `abliterated` y `uncensored`, y que pertenece al pipeline `image-text-to-text`. Los detalles de arquitectura deducibles provienen de las asignaciones de tensores de las cuantizaciones: 120 tensores de expertos enrutados en MXFP4 o mezcla IQ2/IQ3, 352 tensores densos/Engram en Q8_0, y 571 tensores pequenos en F32. Esto apunta a una arquitectura con componentes de mezcla de expertos y una tabla Engram/PLE de memoria de contexto, algo coherente con la familia DeepSeek-V4.x.

No se aportan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset, ni sobre metodos de alineacion como RLHF o DPO. El proceso de cuantizacion si esta documentado: se parte de un GGUF de `DeepSeek-V4.1-Flash-1214` "lossless" de 699 GB y 1.043 tensores generado con `llama.cpp` master, y se cuantiza con la matriz `imatrix_unsloth.gguf` de `unsloth/DeepSeek-V4.1-Flash-1214-GGUF`, excluyendo las entradas de `attn_output_a` de dicha matriz por una discrepancia de forma publicada. La etiqueta `abliterated` sugiere que el modelo base se sometio a una tecnica de eliminacion de direcciones de rechazo, pero no se documentan aqui los detalles.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` y el pipeline `image-text-to-text` indican soporte de dialogos multi-turno.
- Entrada multimodal: el pipeline declara entrada de imagen y texto; no se detalla la resolucion ni el preprocesado de imagen.
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la model card, por lo que no se puede confirmar mas alla de lo implicito en la familia DeepSeek.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no lista idiomas.
- Modo "uncensored"/abliterated: el propio identificador y las etiquetas indican que el modelo revisa los filtros de rechazo del modelo original; no se detalla el metodo.
- Modo de pensamiento (etiquetas think): no se menciona en la model card.

## Casos de uso

- Evaluacion local de modelos de escala extrema: con las variantes UD-IQ1_M o UD-IQ2_XXS, el modelo puede montarse en configuraciones con memoria agregada (por ejemplo, varios servidores con `llama.cpp` y offload a RAM/CPU) para investigar su comportamiento sin acceder al modelo completo.
- Pruebas de inferencia multimodal en un entorno controlado: al declararse `image-text-to-text`, es util para benchmark de comprension de imagen y texto en un pipeline de investigacion con memoria escasa, aunque no se documenten metricas.
- Investigacion sobre desalineacion y censura: la etiqueta `abliterated` permite estudiar diferencias de comportamiento entre el modelo y su version original en tareas de red teaming y analisis de seguridad, siempre dentro del marco legal aplicable.
- Despliegue experimental con Unsloth y `llama.cpp`: las cuantizaciones estan disenadas para cargarse en `llama.cpp` (o derivados como Ollama), lo que permite servir un endpoint conversacional en pipelines de investigacion.
- Generacion de datos sinteticos a gran volumen: el equilibrio entre la compresion (UD-Q2_K_XL, 334,79 GB) y la calidad permite generar corpus para fine-tuning de modelos mas pequenos, aunque el coste de inferencia es elevado.
- Comparacion de cuantizaciones ("ablation" de imatrix): al disponer de varias variantes sobre los mismos tensores, es util para medir la degradacion por cuantizacion en un modelo de 748,5 B en tareas de longitud media.
- Evaluacion de requisitos de memoria y latencia: sirve como referencia practica para planificar despliegues de modelos de 700 B+ en hardware propio antes de adquirir infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no hay cifras cerradas en la model card, pero pueden inferirse de los ficheros. UD-Q4_K_XL ocupa 247,64 + 249,38 + 9,83 = ~506,85 GB (en tres shards); UD-Q2_K_XL ocupa 334,79 GB. Las variantes UD-IQ2_XXS y UD-IQ1_M no tienen tamano publicado, aunque por nomenclatura seran menores que UD-Q2_K_XL.
- GPU recomendadas: no disponibles en la model card. Por escala, ningun modelo de 748,5 B en GGUF de calidad media cabe en una GPU individual de 80 GB (H100) sin estrategias de offload a RAM/CPU o sharding multi-nodo.
- Consumer GPU: ninguna variante publicada cabe en una GPU de consumo tipo RTX 4090 (24 GB) sin offload masivo a RAM y penalizacion severa de latencia.
- Despliegue: `llama.cpp` (los ficheros son GGUF; el modelo base se genero con `llama.cpp` master) y, presumiblemente, Ollama u otros frontends compatibles con GGUF. No se documenta soporte para vLLM ni TGI en esta tarjeta.
- Latencia y throughput: no disponibles. Dada la escala, el uso en produccion interactiva es inviable en hardware tipico de investigacion; la cuantizacion UD-Q2_K_XL (334,79 GB) exige al menos varios nodos con memoria agregada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de los modelos comparables en la informacion proporcionada; se compara solo lo que puede verificarse.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF` | 748,5 B | no disponible | MIT | GGUF (UD-Q4_K_XL, UD-Q2_K_XL, UD-IQ2_XXS, UD-IQ1_M) | Cuantizacion del modelo base `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored`, etiqueta abliterated, pipeline image-text-to-text |
| `benthecarman/DeepSeek-V4.1-Flash-1214-uncensored` | no disponible en esta ficha | no disponible | no disponible | no disponible | Modelo base que el autor cuantiza |
| `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` | no disponible en esta ficha | no disponible | no disponible | GGUF | Fuente de la `imatrix_unsloth.gguf` y de las asignaciones de tipos de tensor |
| `spellbreak/DeepSeek-V4.1-Flash-1214-uncensored` | no disponible en esta ficha | no disponible | no disponible | no disponible | Aparece como `base_model` en las etiquetas del Hub; relacion exacta no documentada |

## Limitaciones y advertencias

- Tamano extremo: 748,5 B de parametros y un repo de 1392,5 GB hacen que la descarga, el almacenamiento y la carga requieran infraestructura especializada; no es viable en un portatil ni en una estacion de trabajo aislada.
- Etiqueta `uncensored`/`abliterated`: el modelo no aplica los filtros de seguridad del modelo original; hay que evaluar su comportamiento en produccion y asegurar el cumplimiento con la normativa aplicable (por ejemplo, la Ley de IA de la UE y la normativa interna de la organizacion).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la model card no aporta evaluaciones que permitan cuantificarlo.
- Idiomas no documentados: la model card no lista idiomas soportados, por lo que no se puede asumir un rendimiento concreto en castellano.
- Contexto no documentado: no se indica la longitud de contexto; el componente "Engram/PLE" podria afectar a la gestion de contexto, pero no hay cifras publicadas.
- Imatrix con exclusiones: se excluyeron las entradas de `attn_output_a` de `imatrix_unsloth.gguf` por una discrepancia de forma, lo que puede afectar a la calidad de cuantizacion de esas capas.
- Variantes anunciadas sin fichero documentado: el titulo del README menciona UD-IQ2_XXS y UD-IQ1_M, pero la tabla de ficheros no incluye filas para ellas en la informacion proporcionada; verificar antes de planificar despliegues.
- Licencia MIT: permisiva y compatible con uso comercial segun el texto de la propia licencia; no obstante, el origen "uncensored" debe evaluarse desde el punto de vista de policy y de las condiciones del proveedor de cloud.
- Compatibilidad: se declara `endpoints_compatible`; no se documentan integraciones con vLLM o TGI.
- No hay benchmarks publicados; cualquier afirmacion de calidad o superioridad frente a otros modelos carece de respaldo experimental en esta informacion.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/etemiz/DeepSeek-V4.1-Flash-1214-uncensored-GGUF
- Modelo base segun la model card: https://huggingface.co/benthecarman/DeepSeek-V4.1-Flash-1214-uncensored
- Modelo base en etiquetas del Hub: `spellbreak/DeepSeek-V4.1-Flash-1214-uncensored` (enlace no proporcionado en la informacion disponible)
- Fuente de la imatrix y asignaciones de tensor: `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (enlace no proporcionado en la informacion disponible)
- Repositorio de inferencia: `llama.cpp` (enlace no proporcionado en la informacion disponible)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
