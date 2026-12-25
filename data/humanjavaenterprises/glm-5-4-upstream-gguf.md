# HumanjavaEnterprises/GLM-5.4-upstream-GGUF

## Resumen

GLM-5.4 es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 754 mil millones de parametros totales, desarrollado por Z.AI y publicado originalmente en BF16 en `zai-org/GLM-5.4-BF16`. El repositorio `HumanjavaEnterprises/GLM-5.4-upstream-GGUF` es una cuantizacion GGUF experimental pensada para ejecutar el modelo completo (sin podar) en una tarjeta de 96 GB mas la RAM del sistema, usando llama.cpp estandar.

El aspecto diferencial de GLM-5.4 es su arquitectura Loop Transformer: las capas 26 a 53 se ejecutan dos veces por cada token, por lo que la cuantizacion de esa region afecta al rendimiento final de forma doble. Esta build aplica 2,75 bits por peso de media a los expertos enrutados (3,06 bits en las capas que se ejecutan dos veces) y Q8_0 al resto, con una matriz de importancia (imatrix) calculada especificamente sobre el modelo y que cubre los 256 expertos de cada capa MoE.

El modelo solo procesa texto, soporta ingles y chino, y emplea siempre razonamiento previo a la respuesta, con un parametro `reasoning_effort` que acepta `low`, `high` o `max` (por defecto). La build ocupa 279,2 GB en el repositorio y esta pensada para despliegues con mucha memoria: alrededor de 203 GiB de RAM libre junto a una o dos GPU de 96 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Loop Transformer (capas 26-53 ejecutadas dos veces por token) |
| Parametros totales | 743.377.032.194 (metadatos del Hub); la model card cita 754B |
| Parametros activos | no disponible |
| Longitud de contexto | Medicion local de hasta 7k tokens en esta build; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF: IQ2_XS (expertos enrutados a 2,75 bits/peso de media, 3,06 bits en capas 26-53), Q8_0 para el resto, Q4_K para la cabeza draft opcional |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | glm-5.4-license (tag Hub: other) |
| Formato de pesos | GGUF (7 shards: `GLM-5.4-IQ2_XS-onecard-00001-of-00007.gguf`), con `SHA256SUMS` |
| Tamano del repositorio | 279,2 GB |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Cabeza draft (MTP) | `mtp-GLM-5.4-Q4_K.gguf` (opcional, capa 78) |

## Arquitectura y entrenamiento

GLM-5.4 es un modelo MoE de Z.AI descrito por el autor de la cuantizacion como su primer Loop Transformer. La peculiaridad estructural es que las capas 26 a 53 se procesan dos veces por cada token, lo que incrementa la profundidad efectiva sin aumentar el numero de capas almacenadas. La cuantizacion tiene en cuenta este hecho: los expertos de esas capas se conservan a mayor precision (3,06 bits/peso) que los de las capas que se ejecutan una sola vez.

Esta build es exclusivamente una cuantizacion del modelo original: no hay fine-tuning, fusion de pesos ni modificacion de comportamiento. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La matriz de importancia se calculo sobre el propio modelo y cubre los 256 expertos de cada capa MoE. Existe ademas una cabeza de prediccion de tokens MTP (capa 78) que permite decodificacion especulativa con llama.cpp (`--spec-type draft-mtp`).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento previo a la respuesta: la plantilla de chat no permite desactivarlo, pero `reasoning_effort` admite `low`, `high` y `max` (por defecto). En modo `low` respondio directamente tres preguntas sencillas de prueba.
- Razonamiento en varios pasos y tareas de matematicas elementary (se cita una evaluacion GSM8K, aunque los resultados no se muestran completos en la informacion disponible).
- Decodificacion especulativa mediante la cabeza draft MTP, con tasas de aceptacion del 83% (1 token) y 67% (2 tokens) en las pruebas de velocidad, y del 92% y 78% respectivamente en las ejecuciones de evaluacion.
- Capacidad de vision: el modelo original la tiene, pero no esta incluida en estos ficheros GGUF.
- Tool calling / function calling: no probado en esta build.
- Soporte de agentes: no validado en esta build.

## Casos de uso

- Ejecucion local de un modelo de 754B en hardware de estacion de trabajo: una sola GPU de 96 GB mas 256 GB de RAM permiten servir el modelo completo a 10,9 tok/s (11,5 tok/s con la cabeza draft), lo que resulta adecuado para prototipado y evaluacion de modelos de gran escala sin acceso a clusteres multi-nodo.
- Investigacion de cuantizacion de MoE: la build incluye el recipe, las herramientas y los datos de evaluacion en el repositorio GitHub del autor, por lo que sirve como referencia reproducible para estudiar el impacto de imatrix en modelos con capas repetidas.
- Evaluacion comparativa de Loop Transformers: permite medir el comportamiento de un modelo que reutiliza capas 26-53 en entornos donde el BF16 original (1,5 TB) no cabe, con la salvedad de que no hay linea base local de precision completa.
- Procesamiento de texto en ingles y chino con contexto moderado: el build se ha medido hasta 7k tokens, suficiente para tareas de resumen, clasificacion y generacion de documentos individuales en entornos con 203 GiB de RAM libre.
- Servicio de inferencia con llama-server y API compatible con endpoints: el repositorio incluye comandos de arranque concretos con `--jinja`, plantillas de chat de kwargs y gestion de cache MoE, utiles para montar una pasarela de chat local.
- Generacion con razonamiento controlado: usar `reasoning_effort="low"` para reducir latencia en consultas simples y `"high"` o `"max"` en tareas que requieran razonamiento multi-paso, aprovechando que el modo `low` responde sin pensar en preguntas faciles.
- Throughput en dos tarjetas: con dos GPU de 96 GB, la cabeza draft a 2 tokens y `--moe-cache-mib 108000`, el modelo alcanza 26,5 tok/s (30,2 tok/s ponderado sobre el run de evaluacion), una cifra relevante para lotes pequenos de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados completos de benchmarks en la informacion disponible: la model card menciona evaluaciones de GSM8K y MM (el texto queda cortado en "GSM8K, MM"), pero los valores numericos no aparecen. Los unicos datos de rendimiento disponibles son de velocidad de inferencia:

| Configuracion | Tarjetas | Expertos fijados en GPU | `--moe-cache-mib` | Draft head | tok/s |
|---|---|---|---|---|---|
| Primera release | 1 | capas 26-39 | 15500 | - | 9,48*, 9,96, 10,09 |
| Ajustada | 1 | capas 26-35 | 29500 | - | 10,75-10,99 |
| Ajustada + draft | 1 | capas 26-35 | 23000 | 1 token | 11,33-11,62 |
| Dos tarjetas | 2 | capas 26-53 | off | - | 7,95 |
| Dos tarjetas | 2 | capas 26-53 | 54000 | - | 18,91 |
| Dos tarjetas | 2 | capas 26-30, 39-43 | 108000 | - | 19,71 |
| Dos tarjetas + draft | 2 | capas 26-30, 39-43 | 108000 | 2 tokens | 26,40-26,55 |

(*) ejecucion sobre un build anterior de llama.cpp (PR de GLM-5.4); el resto sobre `b13688`.

## Requisitos de hardware

- VRAM: 87.374 MiB en una RTX PRO 6000 Blackwell Max-Q de 96 GB (87.396 MiB con la cabeza draft); 88.494 + 88.264 MiB en dos tarjetas. La cache de expertos (`--moe-cache-mib`) consume el resto de VRAM disponible.
- RAM: aproximadamente 203 GiB libres en las tres configuraciones de referencia (256 GB de DDR5 en la maquina de pruebas). Con capas 26-39 y cache de 15500 MiB se reduce a unos 190 GiB.
- CPU: 16 nucleos Xeon w5-3525 en la maquina de pruebas, con `-t 16`.
- GPU recomendadas: tarjetas con 96 GB (RTX PRO 6000 Blackwell Max-Q en las mediciones; el autor generaliza a "one 96 GB card"). No cabe en GPU de consumo (24 GB o menos) sin sacrificar calidad o RAM adicional masiva.
- Contexto: las mediciones se hicieron a 8k de contexto, aunque la longitud verificada es de 7k tokens; contextos mayores exigen reducir `--moe-cache-mib` y, por tanto, VRAM.
- Opciones de despliegue: llama.cpp estandar build `b13688` o posterior, mediante `llama-server` con `--jinja`, `-fa on`, `-ub 2048` y gestion MoE (`-ot`, `--moe-cache-mib`, `--moe-cache-cpu-share`). Se requiere `-lm none` para cargar los pesos en RAM en lugar de mapearlos.
- Latencia y throughput: 10,9-11,6 tok/s con una tarjeta y 26,5 tok/s con dos tarjetas y draft head a 2 tokens; ponderado sobre el run de evaluacion (unos 19.000 tokens): 10,2 tok/s la primera release, 11,6 ajustada en una tarjeta, 12,5 con draft y 30,2 en dos tarjetas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| GLM-5.4 (esta build GGUF) | 743.377.032.194 (754B citado) | 7k medidos en local; maximo no disponible | glm-5.4-license | GGUF IQ2_XS + Q8_0 | 10,9-26,5 tok/s segun configuracion |
| zai-org/GLM-5.4-BF16 (modelo base) | idem | no disponible | glm-5.4-license | safetensors BF16 (1,5 TB) | no disponible en local |
| Modelos MoE comparables de 600-800B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks comunes que permitan una comparacion numerica con alternativas; la unica comparativa real es frente al BF16 original, que no cabe en la maquina de pruebas y por tanto carece de linea base local.

## Limitaciones y advertencias

- Solo texto: la vision del modelo original esta ausente en estos ficheros GGUF.
- Razonamiento obligatorio: la plantilla de chat no tiene interruptor para desactivar el pensamiento; solo se puede modular con `reasoning_effort` (`low`, `high`, `max`).
- Tool calling no probado en esta build; no debe asumirse que funcione en produccion sin validacion previa.
- Longitud de contexto corta medida (7k tokens): la model card advierte de que contextos mayores necesitan mas VRAM, reduciendo `--moe-cache-mib`.
- Calidad frente a precision completa sin medir: el BF16 de 1,5 TB no cabe en la maquina de pruebas, por lo que no hay referencia de hasta donde degrada la cuantizacion de 2,75 bits/peso.
- Idiomas: solo ingles y chino; el castellano no figura entre los idiomas soportados.
- Sesgos y alucinaciones: no hay informacion proporcionada sobre evaluaciones de sesgo o tasas de alucinacion.
- Licencia `glm-5.4-license`: no se detallan restricciones concretas para uso comercial en la informacion disponible; conviene revisar el fichero LICENSE antes de desplegar.
- Requiere hardware muy poco comun (96 GB de VRAM por tarjeta) y alrededor de 203 GiB de RAM libre; el rendimiento en GPU de consumo no se ha medido ni parece viable.
- El autor no garantiza que el patron `-ot` funcione si no incluye `gate`, `up` y `down`; un error de configuracion desactiva la cache MoE.

## Enlaces

- Hugging Face: https://huggingface.co/HumanjavaEnterprises/GLM-5.4-upstream-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Repositorio con recipe, herramientas y datos de evaluacion: https://github.com/HumanjavaEnterprises/glm54-upstream
