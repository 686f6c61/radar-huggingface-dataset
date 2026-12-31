# chanind-goodfire/bsf-olmo-3-1025-7b

## Resumen

`chanind-goodfire/bsf-olmo-3-1025-7b` no es un modelo de lenguaje generativo, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre la corriente residual del modelo base `allenai/Olmo-3-1025-7B`. Se trata de herramientas de interpretabilidad mecanicista diseñadas para descomponer las activaciones internas de un transformer de 7.000 millones de parámetros en caracteristicas dispersas y agrupadas en bloques, siguiendo la estela de los sparse autoencoders (SAE) pero con una restriccion de dispersidad por bloques de neuronas latentes en lugar de por latentes individuales.

El repositorio lo publica el usuario `chanind-goodfire` bajo la libreria `saelens` (SAELens 6.61.0 o superior) y contiene decenas de variantes entrenadas en tres capas distintas del modelo base (capas 2, 8 y 16), con configuraciones que abarcan desde 16.384 hasta 65.536 bloques, tamanos de bloque de 4, 8 y 12 latentes y niveles de activacion dispersa (L0) de 8, 16, 32 y 96 bloques. El conjunto permite a investigadores en interpretabilidad analizar circuitos, caracteristicas y representaciones internas del modelo Olmo de AI2 sin entrenar sus propios featurizers.

Su relevancia actual radica en que los BSF se presentan como una alternativa mas interpretable y computacionalmente compacta a los SAE clasicos: al agrupar latentes en bloques, las caracteristicas activadas tienden a corresponderse con unidades semanticas mas limpias y con menos interferencia entre neuronas. El repositorio, de 468,2 GB, es un artefacto de investigacion, no un modelo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) sobre corriente residual de `allenai/Olmo-3-1025-7B` |
| Parametros totales | No disponible (el repositorio pesa 468,2 GB; los parametros del featurizer dependen de la variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (hereda los del modelo base Olmo-3-1025-7B) |
| Licencia | No disponible |
| Formato de pesos | Compatible con `saelens` 6.61.0+ (formato nativo de SAELens); no se indica si son safetensors |
| Capas soportadas | 2, 8 y 16 (`blocks.2.hook_resid_post`, `blocks.8.hook_resid_post`, `blocks.16.hook_resid_post`) |
| Bloques por variante | 16.384, 32.768 y 65.536 |
| Tamano de bloque | 4, 8 y 12 latentes |
| Latentes totales por variante | Entre 65.536 y 393.216 segun configuracion |
| Niveles L0 disponibles | 8, 16, 32 y 96 bloques activos (segun variante) |
| Libreria | `saelens` (SAELens 6.61.0 o superior) |

## Arquitectura y entrenamiento

Los BSF son featurizers dispersos que proyectan las activaciones de una capa concreta del transformer (en este caso, la salida post-residual de los bloques 2, 8 y 16 de `allenai/Olmo-3-1025-7B`) hacia un espacio latente de dimension mucho mayor, imponiendo una restriccion de dispersidad estructurada por bloques: en lugar de activar neuronas latentes sueltas, se activan bloques contiguos de 4, 8 o 12 latentes. El objetivo es obtener representaciones mas interpretables que los SAE tradicionales, en los que las caracteristicas activadas con frecuencia se mezclan o comparten direcciones.

La model card proporciona una tabla detallada con metricas de calidad de reconstruccion para cada variante: FVU (fraccion de varianza no explicada), dCE (variacion en la perdida de entropia cruzada, en nats) y numero de latentes muertos ("dead") e inertes ("inert"). Los datos muestran un patron claro: a mayor numero de bloques y mayor tamano de bloque, mejor reconstruccion (FVU mas bajo), pero tambien mas latentes muertos e inertes. En la capa 2, por ejemplo, la variante `blocks_16k_size_4/l0_8` presenta un FVU de 0,202 y un dCE de 0,048 nats con 7 latentes muertos y 55 inertes, mientras que `blocks_32k_size_12/l0_32` alcanza un FVU de 0,077 y un dCE de 0,006 nats, con 66 muertos y 105 inertes. La capa 2 ofrece la mejor reconstruccion de las tres, seguida de la 8 y con la 16 en ultimo lugar.

No se detalla en la informacion disponible el dataset de entrenamiento, el numero de tokens procesados ni si se emplearon tecnicas como JumpReLU (la model card menciona "JumpReLU block-sparse featurizers", lo que sugiere el uso de esa funcion de activacion). Tampoco se especifican hiperparametros de entrenamiento, regimen de aprendizaje ni procedimiento de seleccion de caracteristicas.

## Capacidades

- Extraccion de caracteristicas interpretables de las activaciones internas del modelo Olmo-3-1025-7B en capas 2, 8 y 16.
- Analisis de la corriente residual (`hook_resid_post`) con featurizers entrenados en tres configuraciones de granularidad (tamanos de bloque 4, 8 y 12).
- Control de la dispersidad via L0 fijado por variante (8, 16, 32 o 96 bloques activos), lo que permite elegir el equilibrio entre reconstruccion y legibilidad.
- Carga directa mediante la API de SAELens: `SAE.from_pretrained("chanind-goodfire/bsf-olmo-3-1025-7b", "layer_2/blocks_16k_size_4/l0_8")`.
- Soporte para analisis de latentes muertos e inertes (la model card reporta el recuento por variante, lo que facilita filtrar caracteristicas no informativas).
- No es un modelo generativo: no ofrece generacion de texto, tool calling, agentes, vision ni capacidades multilingues propias. Hereda el comportamiento del modelo base solo en tanto que se usa para analizar sus activaciones.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: usar los BSF de la capa 2 o 8 para identificar caracteristicas concretas del modelo Olmo-3-1025-7B y analizar como se combinan para formar representaciones en tareas downstream.
- Analisis de circuitos: seleccionar variantes con FVU bajo (p. ej. `layer_2/blocks_32k_size_12/l0_32`, FVU 0,077) para estudiar cadenas de activacion entre capas y reconstruir el flujo de informacion del transformer.
- Audicion de sesgos: localizar bloques latentes asociados a terminos o conceptos sensibles en las capas 2, 8 y 16 y cuantificar su contribucion a las salidas del modelo base.
- Deteccion de latentes muertos e inertes: usar los recuentos reportados (por ejemplo, 66 muertos y 105 inertes en `layer_2/blocks_32k_size_12/l0_32`) para evaluar la salud del featurizer y depurar variantes antes de entrenar otras nuevas.
- Comparacion metodologica SAE vs BSF: entrenar o cargar un SAE clasico sobre el mismo modelo y capas y contrastar metricas FVU, dCE y numero de latentes muertos con las de los BSF disponibles.
- Educacion y formacion en interpretabilidad: usar las variantes mas pequenas (`layer_2/blocks_16k_size_4/l0_8`, 65.536 latentes, 8 bloques activos) como ejemplo didactico para ensenar a extraer y visualizar caracteristicas en un transformer real.
- Evaluacion de robustez: analizar si los bloques activos cambian entre dominios de texto (codigo, prosa, matematicas) para estudiar la generalizacion de las caracteristicas aprendidas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de rendimiento en tareas downstream (MMLU, HumanEval, GSM8K, etc.), porque no se trata de un modelo generativo. Los unicos datos publicados son metricas de calidad del propio featurizer: FVU, dCE, latentes muertos e inertes por variante. A continuacion se muestran las variantes de las tres capas con mejor y peor reconstruccion para ilustrar el rango.

| Variante | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 8,01 | 0,202 | 0,048 | 7 | 55 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,94 | 0,077 | 0,006 | 66 | 105 |
| `layer_8/blocks_16k_size_4/l0_8` | 8 | 16.384 | 4 | 65.536 | 7,99 | 0,368 | 0,112 | 22 | 74 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | 32.768 | 12 | 393.216 | 31,99 | 0,191 | 0,017 | 29 | 110 |
| `layer_16/blocks_16k_size_4/l0_8` | 16 | 16.384 | 4 | 65.536 | 7,99 | 0,373 | 0,246 | 7 | 17 |
| `layer_16/blocks_32k_size_8/l0_8` | 16 | 32.768 | 8 | 262.144 | 8,00 | 0,309 | 0,154 | 26 | 147 |

Las variantes de la capa 16 con bloques de 12 y L0 32 no aparecen completas en el extracto de la model card (la tabla se corta). En general, la capa 2 reconstruye mejor que la 8, y esta mejor que la 16, lo cual es coherente con la mayor simplicidad de las representaciones tempranas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio completo pesa 468,2 GB, lo que sugiere cientos de miles de parametros latentes repartidos entre muchas variantes; como orientacion cuantitativa, un featurizer con 393.216 latentes y un diccionario de 7.000 millones de dimensiones residuales puede requerir decenas de GB en precision completa. No hay datos publicados de memoria por variante.
- GPU recomendadas: no disponible. Por el tamano de las capas y latentes, se espera que las variantes mas grandes (32k/65k bloques) requieran GPUs con 40-80 GB (A100, H100) para cargar el featurizer completo; las variantes de 16k bloques podrian caber en GPUs de 24 GB (RTX 4090, A10G).
- Cabe en GPU de consumo: muy probablemente las variantes pequenas de la capa 2 (`layer_2/blocks_16k_size_4/l0_8`, 65.536 latentes) puedan cargarse en RTX 3090/4090 con cuantizacion o en precision reducida, pero no se proporcionan datos oficiales.
- Opciones de despliegue: la unica via documentada es `saelens` (SAELens 6.61.0+) mediante `SAE.from_pretrained`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / featurizer | Base | Capas | Latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-olmo-3-1025-7b` | `allenai/Olmo-3-1025-7B` | 2, 8, 16 | 65.536 a 393.216 (segun variante) | No disponible | Hugging Face vía SAELens 6.61.0+ |
| SAE clasico sobre Olmo-3 (si existiera) | Olmo-3 | No disponible | No disponible | No disponible | No disponible |
| SAE de Gemma-2 / Llama-3 (ejemplos de la literatura SAELens) | Distintos | Distintas | Distintos | Distintas | Disponibles publicamente via SAELens |
| BSF de otros autores sobre Olmo | Olmo | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros featurizers comparables directamente sobre Olmo-3-1025-7B. Las alternativas mas cercanas serian los SAE publicados para otros modelos (Gemma-2, Llama-3) que sirven como referencia metodologica pero no son intercambiables porque dependen de las activaciones del modelo base.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, razonar, ejecutar tool calling ni tareas de agentes. Solo sirve para analizar las activaciones de Olmo-3-1025-7B.
- Depende de la version exacta del modelo base: si `allenai/Olmo-3-1025-7B` cambia de checkpoint o de tokenizer, las metricas FVU y dCE pueden degradarse.
- Numero notable de latentes muertos e inertes en varias variantes (por ejemplo, 180 muertos y 269 inertes en `layer_2/blocks_65k_size_4/l0_32`), lo que reduce la cobertura efectiva del espacio de caracteristicas.
- La capa 16 presenta metricas de reconstruccion notablemente peores (FVU 0,373 y dCE 0,246 en `layer_16/blocks_16k_size_4/l0_8`) que las capas 2 y 8, por lo que su uso en analisis de circuitos avanzados debe hacerse con cautela.
- Licencia no disponible: impide confirmar si se permite uso comercial o redistribucion; conviene contactar con el autor antes de integrarlo en productos.
- La model card se corta a partir de `layer_16/blocks_32k_size_12/l0_8` (bloques 32.768), por lo que faltan metricas de varias variantes de las capas 8 y 16 y del tramo de 65k bloques en la mayoria de capas.
- Requiere SAELens 6.61.0 o superior; versiones anteriores pueden no cargar el formato de pesos.
- Tamano del repositorio (468,2 GB) muy elevado: descargar todas las variantes es costoso en almacenamiento y ancho de banda.
- Riesgo de interpretacion erronea: la identificacion de caracteristicas a partir de BSF requiere validacion manual; los bloques activos correlacionan con direcciones del espacio residual pero no garantizan una explicacion causal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-3-1025-7b
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B (referenciado en la model card, no incluido en la informacion proporcionada)
- Libreria SAELens: https://github.com/decoderesearch/SAELens (referenciada por la libreria `saelens`; no aparece URL explicita en la informacion disponible)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados al repositorio.
