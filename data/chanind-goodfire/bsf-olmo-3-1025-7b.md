# chanind-goodfire/bsf-olmo-3-1025-7b

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre la corriente residual de `allenai/Olmo-3-1025-7B`, un transformer de 7.000 millones de parámetros de la familia OLMo. Los BSFs son una variante de los sparse autoencoders (SAE) orientada a interpretabilidad mecanística: descomponen las activaciones internas del modelo en un conjunto disperso de características interpretables.

El autor, `chanind-goodfire`, publica dos configuraciones de featurizer (L0 de 8 y de 32 bloques activos) sobre la capa 2 del modelo base, con 16.384 bloques de tamaño 4 y 65.536 latentes en total. El paquete se distribuye con la librería `saelens` y requiere una versión con soporte de block-sparse featurizers (actualmente en un pull request abierto de SAELens).

Su relevancia es práctica para investigadores de interpretabilidad que quieran analizar representaciones de OLMo-3 sin entrenar sus propios SAE: el repositorio incluye métricas de reconstrucción (FVU, delta de cross-entropy) y de salud de las características (bloques muertos e inertes) que permiten evaluar la calidad del featurizer antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (JumpReLU) sobre la corriente residual de `allenai/Olmo-3-1025-7B` |
| Parametros totales | No disponible (el repositorio ocupa 4,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base OLMo-3-1025-7B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos de SAELens (cargables con `SAE.from_pretrained`), formato exacto no disponible |
| Libreria | `saelens` (requiere soporte de block-sparse featurizer, PR 844) |
| Capa / hook point | Capa 2, `blocks.2.hook_resid_post` |
| Bloques / tamano de bloque / latentes | 16.384 bloques, tamano 4, 65.536 latentes |
| Configuraciones | `layer_2/blocks_16k_size_4/l0_8` y `layer_2/blocks_16k_size_4/l0_32` |

## Arquitectura y entrenamiento

Los block-sparse featurizers son una evolución de los SAE clásicos: en lugar de activar latentes individuales de forma dispersa, agrupan los latentes en bloques y aplican una no linealidad JumpReLU a nivel de bloque. Cada bloque activado libera sus 4 latentes simultáneamente, lo que impone una estructura de dispersión por bloques que facilita la interpretación de las características y reduce el número de combinaciones posibles.

Se entrenaron dos variantes sobre la salida residual post-capa 2 (`blocks.2.hook_resid_post`) de OLMo-3-1025-7B, con objetivos de dispersión distintos: L0 de 8 bloques (32 latentes activos de media) y L0 de 32 bloques (127,8 latentes activos de media). La tokenización no añade token de inicio: el config de SAELens fija `prepend_bos: false`, y la posición 0 se incluyó tanto en entrenamiento como en evaluación. El número de tokens de entrenamiento, la composición del dataset y si hubo ajuste fino adicional no están disponibles en la información proporcionada.

## Capacidades

- Descomposición de activaciones internas de OLMo-3-1025-7B en características interpretables mediante bloques dispersos.
- Reconstrucción de la corriente residual con métricas cuantificadas: FVU de 0,202 (L0=8) y 0,170 (L0=32); incremento de cross-entropy de 0,048 y 0,024 nats/token respectivamente al empalmar la reconstrucción.
- Análisis de salud de las características: 7 bloques muertos y 55 inertes en la variante L0=8; 11 muertos y 55 inertes en la L0=32.
- Integración con SAELens mediante `SAE.from_pretrained`, con dos configuraciones seleccionables por nombre de carpeta.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, no tiene capacidades multilingües propias ni modos de razonamiento.

## Casos de uso

- Análisis de características en la capa 2 de OLMo-3: cargar el featurizer con SAELens y proyectar activaciones de un corpus para identificar qué direcciones del espacio residual se activan ante patrones sintácticos o léxicos concretos, aprovechando que la capa 2 captura representaciones tempranas de bajo nivel.
- Detección de rasgos asociados a tokens específicos: usar los 65.536 latentes para localizar bloques que respondan de forma selectiva a entidades, idiomas o formatos, comparando las variantes L0=8 (más dispersa) y L0=32 (más expresiva).
- Auditoría de representaciones antes de entrenar un clasificador: el featurizer permite inspeccionar qué información está disponible en la capa 2 y decidir si merece la pena extraer características de capas más profundas.
- Estudio de la salud del diccionario: los recuentos de bloques muertos (7 y 11) e inertes (55) sirven para evaluar si el diccionario está infrautilizado y ajustar el objetivo de dispersión en entrenamientos futuros.
- Comparación de métodos de interpretabilidad: el BSF puede contrastarse con SAE estándar sobre el mismo modelo y capa, midiendo FVU y delta de cross-entropy como criterios objetivos.
- Reproducción de experimentos de interpretabilidad en OLMo-3: al publicarse las métricas de evaluación sobre tokens no-BOS retenidos, otros grupos pueden verificar los resultados con la misma configuración (`prepend_bos: false`).

## Benchmarks y rendimiento

| Configuracion | Capa | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats/token) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 8,01 | 32,0 | 0,202 | 0,048 | 7 | 55 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | 16.384 | 4 | 65.536 | 31,96 | 127,8 | 0,170 | 0,024 | 11 | 55 |

FVU = varianza residual / varianza total; dCE = incremento de cross-entropy del siguiente token en nats/token al empalmar la reconstrucción. Ambas métricas se calcularon sobre tokens no-BOS retenidos. Muertos = bloques que nunca se activan; inertes = bloques que se activan en menos de 1e-5 de esos tokens (incluye los muertos).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,3 GB, por lo que cargar ambos featurizers en memoria requiere del orden de esa cifra más el modelo base OLMo-3-1025-7B (7.000 millones de parámetros) si se van a proyectar activaciones reales.
- GPU recomendadas: no especificadas en la información proporcionada. Para ejecutar el modelo base junto con el featurizer se necesita una GPU con VRAM suficiente para 7B parámetros (por ejemplo, A100 40 GB, H100 80 GB o RTX 4090 24 GB en cuantización reducida).
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantización elegida, no del featurizer.
- Opciones de despliegue: carga vía `saelens` con `SAE.from_pretrained`; requiere la versión con soporte de block-sparse featurizer (PR 844 de SAELens). No se documentan opciones de vLLM, llama.cpp, Ollama o TGI porque no aplican a un featurizer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Capa / hook | Latentes | L0 | FVU | dCE (nats) | Licencia |
|---|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-olmo-3-1025-7b` (L0=8) | BSF (JumpReLU) | 2 / `blocks.2.hook_resid_post` | 65.536 | 8,01 bloques | 0,202 | 0,048 | No disponible |
| `chanind-goodfire/bsf-olmo-3-1025-7b` (L0=32) | BSF (JumpReLU) | 2 / `blocks.2.hook_resid_post` | 65.536 | 31,96 bloques | 0,170 | 0,024 | No disponible |
| SAE estándar sobre OLMo-3 | SAE | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros featurizers o SAE comparables sobre OLMo-3 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts; cualquier uso como modelo conversacional es incorrecto.
- Solo cubre la capa 2 (`blocks.2.hook_resid_post`); no hay featurizers para capas más profundas en este repositorio.
- Requiere una versión de SAELens con soporte de block-sparse featurizer (PR 844 abierto); con la versión estable actual la carga puede fallar.
- La tokenización asume `prepend_bos: false`. Si la herramienta añade un token de inicio por defecto (TransformerLens lo hace para OLMo-2), hay que pasar `prepend_bos=False` o las métricas y activaciones no serán comparables.
- Presencia de bloques muertos (7 y 11) e inertes (55) en ambas configuraciones: parte del diccionario no aporta señal útil.
- La licencia no está indicada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados; dependen del modelo base OLMo-3-1025-7B.
- El delta de cross-entropy no es nulo (0,048 y 0,024 nats/token), lo que indica que la reconstrucción introduce una pérdida medible de información respecto a las activaciones originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-3-1025-7b
- Pull request de SAELens con soporte de block-sparse featurizer: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: `allenai/Olmo-3-1025-7B` (referenciado en la model card; enlace directo no proporcionado)
