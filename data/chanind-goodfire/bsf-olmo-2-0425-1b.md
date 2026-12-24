# chanind-goodfire/bsf-olmo-2-0425-1b

## Resumen

Los block-sparse featurizers (BSF) de `chanind-goodfire/bsf-olmo-2-0425-1b` son artefactos de interpretabilidad entrenados sobre el modelo base `allenai/OLMo-2-0425-1B`. No se trata de un modelo de lenguaje generativo, sino de un diccionario de caracteristicas dispersas por bloques (block-sparse) que descompone el flujo residual del modelo en representaciones interpretables. El autor es `chanind-goodfire` y se publican bajo la libreria `saelens` en Hugging Face.

La relevancia radica en que los BSFs constituyen una alternativa estructural a los sparse autoencoders (SAE) clasicos: agrupan las caracteristicas en bloques de tamano fijo (4 neuronas) y aplican una funcion JumpReLU, lo que permite medir directamente el coste computacional y estructural de una representacion, algo especialmente util para analizar modelos pequenos y abiertos como OLMo-2.

El repositorio ocupa 2,1 GB e incluye dos configuraciones entrenadas sobre la capa 1 del transformer, con 16.384 bloques de tamano 4 (65.536 latentes) y distintos niveles de dispersión L0: 8 y 32 bloques activos de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activacion JumpReLU, entrenado sobre el flujo residual de un transformer |
| Parametros totales | no disponible (el repositorio ocupa 2,1 GB en disco) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto cargable con `sae_lens.SAE.from_pretrained`) |

Configuraciones incluidas:

| Carpeta | Capa | Punto de hook | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | dead | inert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | `blocks.1.hook_resid_post` | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,157 | 0,086 | 7 | 39 |
| `layer_1/blocks_16k_size_4/l0_32` | 1 | `blocks.1.hook_resid_post` | 16.384 | 4 | 65.536 | 31,83 | 127,3 | 0,122 | 0,050 | 13 | 42 |

## Arquitectura y entrenamiento

Cada BSF descompone la activacion del flujo residual en `blocks.1.hook_resid_post` de `allenai/OLMo-2-0425-1B` (capa 1) mediante 16.384 bloques de tamano 4, lo que arroja 65.536 latentes en total. La activacion es JumpReLU a nivel de bloque, de modo que la dispersion se mide en bloques activos (L0 bloques) y la representacion resultante es un diccionario de caracteristicas agrupadas, no un conjunto de neuronas independientes.

En la configuracion `l0_8` la media es de 7,99 bloques activos (32,0 latentes), con un FVU de 0,157 y un incremento de cross-entropy (dCE) de 0,086 nats por token al sustituir la reconstruccion. En la configuracion `l0_32` la media es de 31,83 bloques (127,3 latentes), con FVU de 0,122 y dCE de 0,050 nats. Ambas metricas se calculan sobre tokens no-BOS de validacion; "dead" contabiliza bloques que nunca se activan y "inert" los que se activan en menos del 1e-5 de los tokens (dead incluidos).

El entrenamiento se realizo sin token de inicio: los documentos se tokenizaron tal como lo hace por defecto el tokenizer de Hugging Face para estos modelos base, y la posicion 0 se incluyo tanto en entrenamiento como en evaluacion. La configuracion de SAELens fija `prepend_bos: false`; si las herramientas del usuario anaden un BOS por defecto (como hace TransformerLens con OLMo-2), hay que pasar `prepend_bos=False`.

## Capacidades

- Extraccion de caracteristicas interpretables del flujo residual de OLMo-2-0425-1B en la capa 1.
- Reconstruccion dispersa por bloques de 4 neuronas con activaciones JumpReLU.
- Dos niveles de dispersion configurables (L0 de bloques 8 y 32) para ajustar el compromiso entre fidelidad (FVU, dCE) y esparsidad.
- Analisis de activaciones que nunca disparan (dead) o lo hacen de forma marginal (inert).
- Integracion con la libreria SAELens mediante `SAE.from_pretrained`.
- No es un modelo generativo: no genera texto, codigo ni vision, y no soporta tool calling ni agentes.
- Idiomas soportados: no disponibles.

## Casos de uso

- Analisis de mecanismos internos de OLMo-2-1B: sustituir la activacion original por la reconstruccion de un BSF y medir el dCE para localizar subespacios del flujo residual que contribuyen a la prediccion.
- Deteccion de caracteristicas en la capa 1: usar los latentes como representacion interpretable de entradas concretas y estudiar que bloques se activan ante distintos tipos de tokens.
- Interpretabilidad comparada entre SAEs y BSFs: el repositorio permite comparar FVU y dCE de los BSFs frente a sparse autoencoders equivalentes sobre el mismo modelo y capa.
- Experimentos de supervivencia de codigo: la metrica de bloques dead/inert sirve para diagnosticar colapso de caracteristicas durante el entrenamiento y ajustar hiperparametros.
- Tutorizacion y formacion: usar la reconstruccion controlada (L0 bloques 8 o 32) para ilustrar como se descompone una representacion en componentes dispersas.
- Pipeline de investigacion en Python con SAELens: cargar los BSFs mediante `SAE.from_pretrained` y ejecutarlos sobre activaciones capturadas con hooks de TransformerLens o la herramienta de extraccion del usuario, cuidando de pasar `prepend_bos=False`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos estandar (MMLU, HumanEval, GSM8K) porque el artefacto no es un modelo generativo. Las metricas disponibles son las propias de reconstruccion de los BSFs:

| Configuracion | L0 bloques | L0 latentes | FVU | dCE (nats/token) | dead | inert |
|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 7,99 | 32,0 | 0,157 | 0,086 | 7 | 39 |
| `layer_1/blocks_16k_size_4/l0_32` | 31,83 | 127,3 | 0,122 | 0,050 | 13 | 42 |

No se dispone de comparativas con otros BSFs o SAEs en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el repositorio ocupa 2,1 GB en disco y las activaciones residen sobre el modelo OLMo-2-0425-1B de 1B de parametros (aprox. 2-3 GB en fp16, 4-8 GB en cuantizacion segun precision).
- GPU recomendadas: no disponibles; el modelo base OLMo-2-0425-1B cabe en GPUs consumer modernas, y las BSFs anaden una carga moderada al ser tensores de 65.536 latentes por bloque agrupado.
- Opciones de despliegue: carga mediante `sae_lens.SAE.from_pretrained`; requiere SAELens con soporte de block-sparse featurizer (actualmente el PR https://github.com/decoderesearch/SAELens/pull/844, hasta que se publique una release).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chanind-goodfire/bsf-olmo-2-0425-1b` | Block-sparse featurizer sobre OLMo-2-1B | no disponible | no disponible | no disponible | Hugging Face, 2,1 GB |
| SAE equivalente sobre OLMo-2-1B | Sparse autoencoder | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otros BSF de chanind-goodfire | Block-sparse featurizer | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, vision ni agentes.
- Requiere una version de SAELens con soporte de block-sparse featurizer (PR 844); sin ella, `from_pretrained` no funciona.
- El tokenizador debe llamarse con `prepend_bos=False` si la herramienta anade BOS por defecto; de lo contrario, la reconstruccion se degrada.
- Los BSFs se han entrenado solo en la capa 1 y en el punto de hook `blocks.1.hook_resid_post`; no representan el comportamiento de capas superiores.
- Metricas condicionadas a tokens no-BOS de validacion; los valores de FVU y dCE no son transferibles directamente a otros conjuntos.
- La licencia no esta indicada en la informacion proporcionada, por lo que no puede asumirse uso comercial libre.
- El autor registra 7-13 bloques dead y 39-42 inert, lo que advierte de la existencia de caracteristicas no utilizadas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-olmo-2-0425-1b
- PR de SAELens con soporte para block-sparse featurizer: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Libreria SAELens: https://github.com/decoderesearch/SAELens
