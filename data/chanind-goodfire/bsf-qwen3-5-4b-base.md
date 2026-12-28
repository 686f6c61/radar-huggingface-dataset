# chanind-goodfire/bsf-qwen3.5-4b-base

## Resumen

`chanind-goodfire/bsf-qwen3.5-4b-base` no es un modelo de lenguaje generativo, sino una coleccion de block-sparse featurizers (BSF) entrenados sobre la corriente residual de `Qwen/Qwen3.5-4B-Base`. Un BSF es una variante de autoencoder disperso (SAE) en la que las unidades no se activan de forma individual sino por bloques contiguos de latentes, lo que impone estructura en las representaciones aprendidas y facilita su interpretacion. El autor es `chanind-goodfire` y el repositorio se publica bajo la libreria `saelens`, con 7.790 descargas y 268,5 GB de peso total.

El repositorio agrupa decenas de variantes organizadas por capa de extraccion (capas 2, 8, 16 y 23), numero de bloques (16k, 32k y 65k), tamano de bloque (4, 8 y 12 latentes) y nivel de dispersión objetivo (L0 de 8 o 32 bloques). Cada variante se expone como un subdirectorio independiente que se carga con `SAE.from_pretrained` indicando la ruta, por ejemplo `layer_2/blocks_16k_size_4/l0_8`. La relevancia actual reside en que permite estudiar el modelo base Qwen3.5-4B con granularidad de 32 a 384,7 latentes activos por token, con metricas de reconstruccion (FVU y dCE) publicadas para cada configuracion.

Al tratarse de un artefacto de interpretabilidad, sus especificaciones se miden en bloques, latentes y dispersión, no en parametros de un transformer. La model card no documenta licencia, idiomas ni pipeline, por lo que estos campos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (SAE con activacion por bloques) sobre la corriente residual de Qwen/Qwen3.5-4B-Base |
| Parametros totales | No disponible (depende de la configuracion; el repo completo ocupa 268,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con SAELens 6.61.0 o superior (formato de fichero no especificado) |

Configuraciones disponibles por capa, con metricas publicadas en la model card:

| Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 16.384 | 4 | 65.536 | 7,99 / 31,93 | 32,0 / 127,7 | 0,163 / 0,130 | 0,033 / 0,016 | 50 / 36 | 116 / 54 |
| 2 | 16.384 | 8 | 131.072 | 7,99 / 32,00 | 63,9 / 256,0 | 0,131 / 0,106 | 0,022 / 0,012 | 19 / 11 | 65 / 23 |
| 2 | 16.384 | 12 | 196.608 | 7,99 / 32,06 | 95,9 / 384,7 | 0,114 / 0,079 | 0,017 / 0,006 | 15 / 18 | 50 / 44 |
| 2 | 32.768 | 8 | 262.144 | 7,99 / 31,81 | 63,9 / 254,5 | 0,111 / 0,089 | 0,016 / 0,008 | 74 / 32 | 276 / 107 |
| 2 | 32.768 | 12 | 393.216 | 7,96 / 31,76 | 95,6 / 381,1 | 0,097 / 0,067 | 0,012 / 0,004 | 74 / 60 | 254 / 229 |
| 2 | 65.536 | 4 | 262.144 | 7,98 / 31,93 | 31,9 / 127,7 | 0,121 / 0,095 | 0,019 / 0,010 | 292 / 198 | 745 / 393 |
| 8 | 16.384 | 4 | 65.536 | 7,99 / 31,94 | 32,0 / 127,7 | 0,279 / 0,199 | 0,114 / 0,035 | 3 / 14 | 17 / 22 |
| 8 | 16.384 | 8 | 131.072 | 7,99 / 31,93 | 63,9 / 255,5 | 0,235 / 0,162 | 0,073 / 0,022 | 4 / 6 | 10 / 9 |
| 8 | 16.384 | 12 | 196.608 | 7,98 / 31,96 | 95,8 / 383,5 | 0,212 / 0,138 | 0,054 / 0,013 | 15 / 10 | 25 / 23 |
| 8 | 32.768 | 8 | 262.144 | 7,99 / 31,94 | 63,9 / 255,5 | 0,218 / 0,150 | 0,060 / 0,019 | 17 / 12 | 46 / 21 |
| 8 | 32.768 | 12 | 393.216 | 7,99 / 31,94 | 95,9 / 383,3 | 0,198 / 0,128 | 0,045 / 0,011 | 213 / 128 | 980 / 191 |
| 8 | 65.536 | 4 | 262.144 | 7,98 / 31,96 | 31,9 / 127,9 | 0,238 / 0,170 | 0,076 / 0,026 | 35 / 19 | 1.505 / 49 |
| 16 | 16.384 | 4 | 65.536 | 8,00 / 31,93 | 32,0 / 127,7 | 0,347 / 0,245 | 0,281 / 0,078 | 3 / 3 | 5 / 6 |
| 16 | 16.384 | 8 | 131.072 | 8,00 / 31,98 | 64,0 / 255,9 | 0,301 / 0,201 | 0,183 / 0,047 | 7 / 1 | 10 / 4 |
| 16 | 16.384 | 12 | 196.608 | 8,00 / 32,04 | 95,9 / 384,5 | 0,276 / 0,175 | 0,145 / 0,032 | 561 / 326 | 584 / 336 |
| 16 | 32.768 | 8 | 262.144 | 7,99 / 31,92 | 64,0 / 255,3 | 0,287 / 0,192 | 0,156 / 0,043 | 535 / 161 | 667 / 182 |
| 16 | 32.768 | 12 | 393.216 | 7,97 / 32,06 | 95,7 / 384,7 | 0,265 / 0,167 | 0,130 / 0,029 | 3.231 / 2.207 | 4.062 / 2.315 |
| 16 | 65.536 | 4 | 262.144 | 8,00 / 31,98 | 32,0 / 127,9 | 0,315 / 0,221 | 0,200 / 0,060 | 4.357 / 243 | 6.609 / 355 |
| 23 | 16.384 | 4 | 65.536 | 8,00 / 31,95 | 32,0 / 127,8 | 0,272 / 0,175 | 0,376 / 0,110 | 9 / 18 | 14 / 23 |
| 23 | 16.384 | 8 | 131.072 | 7,99 / no disp. | 63,9 / no disp. | 0,228 / no disp. | 0,258 / no disp. | 7 / no disp. | 21 / no disp. |

En cada celda con dos valores, el primero corresponde a la variante `l0_8` y el segundo a `l0_32`.

## Arquitectura y entrenamiento

Cada featurizer es un SAE de tipo JumpReLU con activacion estructurada por bloques: en lugar de seleccionar latentes individuales, se activan bloques contiguos de tamano 4, 8 o 12, de modo que una activacion dispersa de nivel L0 se mide en bloques (7,99-32,06 en todos los casos registrados) y se traduce en 31,9-384,7 latentes activos por token. El hook punto de extraccion es `blocks.N.hook_resid_post`, es decir, la salida de la corriente residual del bloque N del modelo Qwen/Qwen3.5-4B-Base en las capas 2, 8, 16 y 23.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de ajuste tipo RLHF o DPO (no aplica a un SAE). Si documenta las metricas de calidad por configuracion: FVU (fraccion de varianza no explicada) y dCE en nats, ademas del numero de latentes muertos (`dead`) e inertes (`inert`). Las cifras muestran una degradacion clara con la profundidad: en la capa 2 se alcanza un FVU minimo de 0,067 (32k bloques, tamano 12, L0 32), mientras que en la capa 16 las mismas configuraciones pasan a FVU de 0,167-0,347 y las variantes densas acumulan miles de latentes muertos (hasta 4.357 en `layer_16/blocks_65k_size_4/l0_8`). Requiere SAELens 6.61.0 o superior.

## Capacidades

- Descomposicion dispersa de activaciones del modelo base Qwen/Qwen3.5-4B-Base en la corriente residual de las capas 2, 8, 16 y 23.
- Extraccion de caracteristicas interpretables con granularidad configurable: de 65.536 a 393.216 latentess totales y de 32,0 a 384,7 latentes activos por token.
- Analisis comparativo de compromiso entre reconstruccion y dispersión (51 configuraciones con FVU y dCE documentados).
- Deteccion de latentes no utilizados o inertes durante el entrenamiento, reportada por variante.
- Integracion programatica via `SAE.from_pretrained` de la libreria SAELens.
- No realiza generacion de texto, codigo, matematicas ni vision por si mismo; requiere el modelo base Qwen3.5-4B-Base para producir activaciones.
- Soporte de tool calling, agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica (no disponible).

## Casos de uso

- Auditoria de representaciones internas: cargar la variante de capa 2 con `layer_2/blocks_16k_size_4/l0_8` (FVU 0,163, 32 latentes activos) y buscar latentes asociados a conceptos concretos para auditar sesgos o memorizacion del modelo base.
- Analisis de circuitos en capas intermedias: usar `layer_8/blocks_16k_size_8/l0_32` (FVU 0,162, 255,5 latentes activos) para estudiar como se transforma la representacion entre las capas 2 y 16 con una dispersion manejable.
- Investigacion de mecanismos de razonamiento en capas profundas: emplear `layer_23/blocks_16k_size_4/l0_32` (dCE 0,110) para localizar direcciones asociadas a decisiones de salida antes del unembedding.
- Comparativa metodologica de SAE frente a BSF: entrenar o evaluar un SAE clasico sobre el mismo hook punto y comparar FVU y dCE con las variantes publicadas, midiendo si la estructura por bloques reduce latentes muertos (por ejemplo, 36 muertos en `layer_2/blocks_16k_size_4/l0_32`).
- Deteccion de caracteristicas raras y polisemanticas: las configuraciones con tamano de bloque 12 y 196.608-393.216 latentes ofrecen 384,7 latentes activos por token, utiles para separar conceptos poco frecuentes en analisis de corpus.
- Monitorizacion de seguridad en produccion: aplicar el featurizer sobre activaciones de Qwen3.5-4B-Base en inferencia real para disparar alertas cuando se activan bloques concretos, a costa de una pasada extra del SAE por token.
- Estudio de degradacion por profundidad: las metricas publicadas permiten cuantificar la caida de calidad (FVU de 0,067 en capa 2 frente a 0,175-0,347 en capa 16) y elegir la capa de compromiso para un presupuesto de memoria dado.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K u otros), pero si metricas de reconstruccion y dispersion por configuracion. La tabla siguiente resume las configuraciones destacadas:

| Ruta | Capa | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) |
|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,76 | 381,1 | 0,067 | 0,004 |
| `layer_2/blocks_32k_size_12/l0_8` | 2 | 32.768 | 12 | 393.216 | 7,96 | 95,6 | 0,097 | 0,012 |
| `layer_2/blocks_65k_size_4/l0_32` | 2 | 65.536 | 4 | 262.144 | 31,93 | 127,7 | 0,095 | 0,010 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | 32.768 | 12 | 393.216 | 31,94 | 383,3 | 0,128 | 0,011 |
| `layer_16/blocks_32k_size_12/l0_32` | 16 | 32.768 | 12 | 393.216 | 32,06 | 384,7 | 0,167 | 0,029 |
| `layer_23/blocks_16k_size_4/l0_32` | 23 | 16.384 | 4 | 65.536 | 31,95 | 127,8 | 0,175 | 0,110 |

No se han publicado resultados de benchmarks de tareas generativas en la informacion disponible para este repositorio ni la model card incluye comparaciones con otros featurizers.

## Requisitos de hardware

- Tamanio total del repositorio: 268,5 GB; conviene descargar solo el subdirectorio de la variante deseada, no el snapshot completo.
- Las variantes con 65.536 latentes (tamano de bloque 4) y las de 393.216 latentes son las mas ligeras y las mas pesadas respectivamente; la model card no detalla el peso por fichero.
- Para variantes de 65.536 latentes cabe esperar requisitos de memoria del orden de decenas de GB en precision completa; no disponible la cifra exacta publicada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen del repo (268,5 GB) la mayoria de configuraciones no encajan en GPU de consumo.
- Cabe en GPU de consumo: no disponible; hay que verificar con el tamano del subdirectorio elegido.
- Opciones de despliegue: carga mediante SAELens 6.61.0 o superior (`SAE.from_pretrained`), ejecutandose sobre activaciones producidas por Qwen/Qwen3.5-4B-Base en PyTorch; soporte de vLLM, llama.cpp, Ollama o TGI no disponible (no aplica a un featurizer).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Latentes | L0 latentes | FVU (capa 2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-qwen3.5-4b-base` | Block-sparse featurizer (JumpReLU, activacion por bloques) | 65.536 - 393.216 | 31,9 - 384,7 | 0,067 - 0,163 | No disponible | Hugging Face, via SAELens |
| `layer_2/blocks_16k_size_4/l0_8` del mismo repo | BSF, configuracion concreta | 65.536 | 32,0 | 0,163 | No disponible | Hugging Face, via SAELens |
| `layer_2/blocks_32k_size_12/l0_32` del mismo repo | BSF, configuracion mas densa | 393.216 | 381,1 | 0,067 | No disponible | Hugging Face, via SAELens |

No se proporcionan en la informacion disponible otros modelos comparables (SAE de Qwen u otros featurizers de tamano similar), por lo que la comparativa externa figura como no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para tareas de texto, codigo o razonamiento sin el modelo base Qwen/Qwen3.5-4B-Base, del que hereda cualquier sesgo o capacidad de alucinacion.
- Licencia no disponible: no debe asumirse uso comercial permitido; la model card tampoco incluye terminos de uso.
- Idiomas soportados no disponibles; el comportamiento del featurizer depende de la distribucion de Qwen3.5-4B-Base en cada idioma.
- Los modelos de interpretabilidad no son fiables al 100 %: las latentes pueden ser polisemanticas y las conclusiones sobre circuitos requieren validacion con intervenciones controladas.
- Riesgo de conclusiones espurias si se interpreta un unico featurizer como definitivo; conviene contrastar entre capas y tamanos de bloque.
- Miles de latentes muertos o inertes en varias configuraciones (por ejemplo, 4.357 muertos y 6.609 inertes en `layer_16/blocks_65k_size_4/l0_8`), lo que reduce la cobertura efectiva.
- Repositorio de 268,5 GB: el coste de almacenamiento y descarga es elevado si se clona completo.
- Requiere SAELens 6.61.0 o superior; versiones anteriores no cargaran los subdirectorios correctamente.
- La informacion de la capa 23 en la model card esta truncada a partir de `layer_23/blocks_16k_size_8/l0_32`, por lo que no se pueden enumerar todas sus configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-qwen3.5-4b-base
- Repositorio del modelo base (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Libreria de carga: https://github.com/sae-lens/sae-lens
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
