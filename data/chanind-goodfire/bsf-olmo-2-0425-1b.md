# chanind-goodfire/bsf-olmo-2-0425-1b

## Resumen

Block-sparse featurizers (BSF) es un conjunto de extractores de caracteristicas dispersas por bloques entrenados sobre el flujo residual (residual stream) del modelo de lenguaje allenai/OLMo-2-0425-1B, un modelo abierto de 1.000 millones de parametros de Allen Institute for AI. El repositorio lo publica chanind-goodfire y esta disenado para interpretabilidad mecanistica: busca descomponer las activaciones internas del LLM en unidades (latentes) agrupadas en bloques, siguiendo la linea de los sparse autoencoders (SAE) pero con una estructura de dispersion por bloques en lugar de latente a latente.

El artefacto no es un modelo generativo independiente, sino un conjunto de adaptadores/pesos de featurizacion cargables con la libreria SAELens (version 6.61.0 o superior). Incluye decenas de configuraciones que varian por capa (layers 1, 4 y 8), numero de bloques (16.384, 32.768 y 65.536), tamano de bloque (4, 8 y 12) y nivel de actividad dispersa (L0 de bloques 8, 16, 32 y 96).

Su relevancia actual radica en que la comunidad de interpretabilidad esta migrando de SAE clasicos a featurizers estructurados por bloques para controlar mejor la asignacion de conceptos y reducir artefactos de entrenamiento; este repo ofrece una matriz sistematica de configuraciones comparable en un modelo base pequeno (1B) y completamente abierto, lo que facilita experimentos reproducibles sin grandes requisitos de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizers con activacion JumpReLU sobre el residual stream de allenai/OLMo-2-0425-1B (hook points `blocks.1.hook_resid_post`, `blocks.4.hook_resid_post`, `blocks.8.hook_resid_post`) |
| Parametros totales | No disponible (depende de laconfiguracion; los latentes van de 65.536 a 393.216 por featurizer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos para SAELens (cargables con `SAE.from_pretrained`); tamano de repo 255,6 GB |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Libreria | saelens >= 6.61.0 |
| Capas cubiertas | 1, 4 y 8 |
| Numero de bloques | 16.384 / 32.768 / 65.536 |
| Tamano de bloque | 4 / 8 / 12 |
| Latentes por configuracion | 65.536 / 131.072 / 196.608 / 262.144 / 393.216 |
| L0 (bloques activos) | 8 / 16 / 32 / 96 |
| Modelo base | allenai/OLMo-2-0425-1B |

## Arquitectura y entrenamiento

Cada featurizer es un modulo de extraccion de caracteristicas entrenado para reconstruir las activaciones del residual stream del modelo OLMo-2-0425-1B en un hook point concreto (`blocks.N.hook_resid_post`). A diferencia de un SAE clasico, la dispersion se impone a nivel de bloque: los latentes se organizan en bloques contiguos y solo se permite activar un numero pequeno de bloques por token (L0 de bloques). La funcion de activacion es JumpReLU, un mecanismo que aplica un umbral aprendido con una estimacion directa del gradiente para controlar el error de reconstruccion frente a la dispersion.

Los datos de entrenamiento no vienen detallados en la informacion disponible: el repositorio no especifica numero de tokens, composicion del dataset ni si se aplico RLHF o DPO (el artefacto no es un LLM generativo, sino un featurizer de interpretabilidad). Lo que si se publica son las metricas de calidad de reconstruccion por configuracion: FVU (Fraction of Variance Unexplained), dCE (cambio en cross-entropy en nats), numero de latentes muertos (dead) e inertes (inert). Por ejemplo, `layer_1/blocks_32k_size_12/l0_32` alcanza FVU de 0,047 y dCE de 0,012 nats con 38 latentes muertos y 95 inertes sobre 393.216 latentes, mientras que `layer_1/blocks_16k_size_4/l0_8` obtiene FVU de 0,157 y dCE de 0,086 nats.

## Capacidades

- Extraccion de caracteristicas interpretables: descompone las activaciones del residual stream de OLMo-2-0425-1B en un numero controlado de bloques activos por token, lo que facilita analisis de atribucion y descubrimiento de conceptos.
- Reconstruccion fiel de activaciones: las metricas FVU y dCE publicadas permiten comparar rapidamente la fidelidad de cada configuracion frente a sus variantes.
- Cobertura de varias capas: featurizers entrenados en capas 1, 4 y 8, lo que permite estudiar como evolucionan las representaciones a lo largo del modelo.
- Barrido de granularidad: desde bloques de tamano 4 (latentes muy especificos) hasta tamano 12, y desde 16.384 hasta 65.536 bloques, con latentes de 65.536 a 393.216.
- Control de dispersion: niveles L0 de 8, 16, 32 y 96 bloques por token, permitiendo elegir entre interpretabilidad extrema y mejor reconstruccion.
- Integracion con SAELens: carga directa mediante `SAE.from_pretrained` y uso con pipelines de interpretabilidad de la libreria.
- Modo de evaluacion: los campos dead e inert permiten filtrar latentes inutiles antes de analisis posteriores.
- No dispone de capacidades generativas, de vision, audio ni de tool calling, al no ser un modelo de lenguaje autoregresivo.

## Casos de uso

- Descubrimiento de conceptos en OLMo-2-0425-1B: cargar un featurizer y analizar que bloques se activan ante conjuntos de textos etiquetados, para identificar representaciones de temas o entidades en la capa 8.
- Analisis de circuitos y mecanismo: usar los featurizers de multiples capas (1, 4 y 8) para rastrear como se transforman las representaciones entre capas y construir hipotesis de circuitos.
- Comparativa de metodos de interpretabilidad: confrontar el BSF con SAE densos o JumpReLU clasicos en el mismo modelo base usando FVU y dCE como criterios objetivos.
- Seleccionado de hyperparametros: el barrido sistematico de bloques, tamano de bloque y L0 sirve como guia empirica para elegir configuraciones en modelos mayores.
- Deteccion de sesgos y contenido toxico: inspeccionar que bloques se activan ante prompts sensibles para auditar representaciones internas del modelo base.
- Investigacion academica reproducible: como OLMo-2 es un modelo abierto con datos de entrenamiento tambien abiertos, permite estudios reproducibles sobre la evolucion de caracteristicas dispersas.
- Monitorizacion de activaciones en produccion: en pipelines de auditoria de un OLMo-2 desplegado, los BSFs pueden registrar que bloques se activan ante cada prompt y detectar anomalias.
- Ensenanza de interpretabilidad mecanistica: disponible como ejemplo practico de entrenamiento de featurizers con SAELens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval ni GSM8K para este artefacto). Las metricas internas de calidad del featurizer si estan disponibles y se resumen a continuacion para una seleccion de configuraciones.

| Configuracion | FVU | dCE (nats) | Dead | Inert | Latentes |
|---|---|---|---|---|---|
| layer_1/blocks_16k_size_4/l0_8 | 0,157 | 0,086 | 7 | 39 | 65.536 |
| layer_1/blocks_32k_size_12/l0_32 | 0,047 | 0,012 | 38 | 95 | 393.216 |
| layer_4/blocks_16k_size_4/l0_8 | 0,259 | 0,136 | 8 | 23 | 65.536 |
| layer_4/blocks_32k_size_12/l0_32 | 0,122 | 0,029 | 147 | 205 | 393.216 |
| layer_8/blocks_16k_size_4/l0_8 | 0,298 | 0,280 | 1 | 5 | 65.536 |

Observacion: el FVU empeora con la profundidad de la capa en configuraciones equivalentes (capa 8 peor que capa 1), y mejora con mayor numero de bloques y mayores L0.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la configuracion. Con 65.536 latentes (layer_1/blocks_16k_size_4) los pesos ocupan del orden de baja decena de GB en precision completa; con 393.216 latentes (layer_1/blocks_32k_size_12) el peso del modulo crece proporcionalmente. El repo completo ocupa 255,6 GB, por lo que no se recomienda descargarlo entero.
- GPU recomendadas: para configuraciones pequenas (65.536 latentes) cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB valdria para algunas configuraciones con cuantizacion o carga por partes); configuraciones de 262.144 o 393.216 latentes requieren A100 40/80 GB, H100 o cargas particionadas.
- Cabe en consumer GPU: parcialmente, solo las configuraciones de menor numero de latentes y siempre que se cargue una unica variante; no el repositorio completo.
- Opciones de despliegue: SAELens >= 6.61.0 (carga directa con `SAE.from_pretrained`), que internamente puede usar PyTorch; tambien es posible cargar pesos al estilo transformers/pytorch con Hugging Face Hub. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponible en el repositorio; dependera de la GPU, la configuracion de latentes y la longitud del texto evaluado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chanind-goodfire/bsf-olmo-2-0425-1b | Block-sparse featurizer (JumpReLU) sobre OLMo-2-0425-1B | No disponible (latentes de 65k a 393k) | No disponible | No disponible | Hugging Face, libreria saelens |
| Gemma Scope / SAEs sobre Gemma 2 | Sparse autoencoders densos | No disponible | No disponible | No disponible | Hugging Face |
| SAE clasicos sobre OLMo-2 (SAELens) | Sparse autoencoders | No disponible | No disponible | No disponible | Hugging Face |

Comparativa cualitativa: frente a los SAE densos, la propuesta de BSF agrupa latentes en bloques y controla la actividad a nivel de bloque, lo que facilita interpretar activaciones conjuntas; SAELens provee utilidades para entrenar y evaluar ambos. Las comparativas cuantitativas sobre el mismo OLMo-2-0425-1B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso debe ser como componente de analisis de activaciones.
- Licencia no disponible: no se puede asumir uso comercial libre; el modelo base OLMo-2 si tiene licencia Apache-2.0, pero los términos del featurizer no aparecen.
- Sesgos: los featurizers heredan las representaciones y sesgos del modelo OLMo-2-0425-1B sobre el que se entrenaron.
- Alucinacion no aplica en el sentido generativo, pero la interpretacion de los bloques puede ser erronea y requiere validacion manual.
- Cobertura limitada: solo se ofrecen las capas 1, 4 y 8; no hay featurizers para el resto de capas del OLMo-2.
- Repositorio muy grande (255,6 GB): conviene descargar solo una configuracion concreta, no el conjunto completo.
- Requiere SAELens >= 6.61.0; versiones anteriores no podran cargar estos pesos.
- Los latentes muertos e inertes varian por configuracion (por ejemplo, 147 muertos y 205 inertes en layer_4/blocks_32k_size_12/l0_32) y deben filtrarse antes de analisis.
- La calidad de reconstruccion empeora en capas profundas en configuraciones comparables, algo a tener en cuenta al elegir capa.
- No se especifican datos de entrenamiento ni si se aplicaron tecnicas de regularizacion adicionales, lo que dificulta reproducir exactamente el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-0425-1b
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Libreria SAELens: https://github.com/safety-research/SAELens
- Papers, blogs o repos adicionales: no disponibles en la informacion proporcionada.
