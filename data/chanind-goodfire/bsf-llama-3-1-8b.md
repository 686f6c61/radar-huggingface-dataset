# chanind-goodfire/bsf-llama-3.1-8b

## Resumen

`chanind-goodfire/bsf-llama-3.1-8b` es un conjunto de block-sparse featurizers (BSF) entrenados por el usuario chanind-goodfire sobre el residual stream de `meta-llama/Llama-3.1-8B`. No es un modelo generativo: se trata de un mecanismo de interpretabilidad que descompone las activaciones internas del modelo base en bloques dispersos de caracteristicas, siguiendo la linea de investigacion de los sparse autoencoders (SAE) aplicados a modelos de lenguaje.

El repositorio contiene dos variantes de featurizer para la capa 2 del modelo (hook `blocks.2.hook_resid_post`), diferenciadas por su nivel de dispersión (L0): una con L0 de 8 bloques y otra con L0 de 32 bloques. Cada variante opera sobre 16.384 bloques de tamano 4, lo que produce 65.536 latentes en total. La libreria de carga es `saelens`, con soporte de block-sparse featurizers pendiente de fusionar en la rama principal en el momento de publicar la model card.

Su relevancia es acotada pero especifica: permite a investigadores en interpretabilidad mecanica analizar las representaciones del residual stream de Llama 3.1 8B con una estructura de dispersión por bloques, lo que facilita el analisis de caracteristicas agrupadas y la atribucion de comportamiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (JumpReLU) sobre residual stream de Llama-3.1-8B |
| Parametros totales | no disponible (el repo ocupa 4,3 GB; no se indica el numero de parametros del featurizer) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Llama-3.1-8B, 128k tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga via `sae_lens.SAE.from_pretrained`) |

## Arquitectura y entrenamiento

Los featurizers son del tipo JumpReLU con estructura block-sparse, entrenados sobre el residual stream de `meta-llama/Llama-3.1-8B` en la capa 2, en el hook point `blocks.2.hook_resid_post`. Cada featurizer agrupa las activaciones en 16.384 bloques de tamano 4, generando 65.536 latentes. La model card reporta dos configuraciones: `layer_2/blocks_16k_size_4/l0_8` (L0 de 7,98 bloques, 31,9 latentes activos de media) y `layer_2/blocks_16k_size_4/l0_32` (L0 de 32,04 bloques, 128,1 latentes activos de media).

Las metricas de calidad reportadas sobre tokens no-BOS de validacion son: para la variante L0=8, FVU de 0,212 y dCE de 0,089 nats/token; para L0=32, FVU de 0,174 y dCE de 0,048 nats/token. Se reportan tambien 13 bloques muertos y 28 inertes en L0=8, y 32 muertos y 41 inertes en L0=32. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (no aplica a un featurizer).

## Capacidades

- Descomposicion de activaciones del residual stream de Llama-3.1-8B en caracteristicas dispersas agrupadas en bloques.
- Analisis de interpretabilidad mecanica sobre la capa 2 del modelo base.
- Extraccion de latentes activos por token (media de 31,9 o 128,1 latentes segun variante).
- Soporte de carga mediante `sae_lens.SAE.from_pretrained` con la API de SAELens.
- No es un modelo generativo: no produce texto, codigo ni realiza tool calling.
- No dispone de modo thinking, vision, audio ni capacidades de agente.

## Casos de uso

- Analisis de interpretabilidad en investigacion: cargar el featurizer con SAELens y estudiar que caracteristicas del residual stream de la capa 2 se activan ante prompts concretos, comparando las variantes L0=8 y L0=32.
- Deteccion de caracteristicas anomolas o sesgadas: inspeccionar los bloques activos en respuestas problematicas del modelo base para identificar direcciones asociadas a sesgos o toxicidad.
- Monitorizacion de activaciones en produccion: usar el featurizer como sonda ligera sobre el residual stream de Llama-3.1-8B para detectar patrones internos (por ejemplo, activacion de bloques asociados a jailbreaks) sin necesidad de un clasificador externo.
- Estudio de la dinamica de activacion por capa: comparar los latentes activos en la capa 2 frente a otras capas con featurizers equivalentes para trazar la evolucion de representaciones.
- Validacion metodologica de block-sparse featurizers: emplear las metricas FVU y dCE reportadas para comparar la calidad de reconstruccion frente a SAE clasicos (top-k, JumpReLU sin agrupacion).
- Investigacion academica reproducible: el repo incluye configuraciones exactas (L0, tamano de bloque, capa, hook point) que permiten reproducir experimentos de interpretabilidad sobre Llama-3.1-8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del featurizer:

| Variante | Layer | Hook point | Blocks | Block size | Latents | L0 blocks | L0 latents | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,212 | 0,089 | 13 | 28 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 32,04 | 128,1 | 0,174 | 0,048 | 32 | 41 |

FVU = varianza residual / varianza total; dCE = incremento de cross-entropy de siguiente token (nats/token) al empalmar la reconstruccion; ambos sobre tokens no-BOS de validacion. Dead = bloques que nunca se activan; inert = bloques que se activan en menos de 1e-5 de los tokens (incluye los muertos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 4,3 GB en disco, lo que da una cota inferior aproximada del espacio necesario en memoria para cargar los pesos del featurizer.
- GPU recomendadas: no disponible. Al tratarse de un featurizer sobre Llama-3.1-8B, la inferencia requiere cargar el modelo base (8B parametros, ~16 GB en fp16) ademas del featurizer.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el modelo base Llama-3.1-8B en fp16 no cabe en GPUs de 16 GB, aunque en cuantizacion 4-bit podria caber en RTX 3090/4090 (no verificado en la ficha).
- Opciones de despliegue: `sae_lens` (requiere el PR https://github.com/decoderesearch/SAELens/pull/844 con soporte de block-sparse featurizers hasta su fusion). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (otros featurizers o SAE sobre Llama-3.1-8B de otros autores).

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generacion de texto, codigo, razonamiento ni tareas de NLP en sentido amplio.
- Solo cubre la capa 2 del residual stream de Llama-3.1-8B; no hay featurizers para otras capas en este repo.
- Requiere una version de SAELens con soporte de block-sparse featurizers (PR 844 no fusionado en el momento de publicar la model card), lo que puede romper la carga en versiones estables.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor ni al modelo base (Llama 3.1 tiene su propia licencia comunitaria).
- Idiomas soportados no disponibles; el comportamiento del featurizer depende del modelo base y de los datos de entrenamiento del featurizer, no detallados.
- Riesgo de interpretacion erronea: los bloques muertos (13 en L0=8, 32 en L0=32) e inertes (28 y 41 respectivamente) indican que parte de la capacidad del featurizer no se utiliza en los datos de validacion.
- Las metricas FVU y dCE son internas del featurizer y no equivalen a rendimiento en tareas downstream.
- No se han publicado datos sobre sesgos, alucinaciones ni comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-llama-3.1-8b
- Pull request de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
