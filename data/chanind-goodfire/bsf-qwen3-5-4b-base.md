# chanind-goodfire/bsf-qwen3.5-4b-base

## Resumen

`chanind-goodfire/bsf-qwen3.5-4b-base` es un conjunto de block-sparse featurizers (BSF) entrenados sobre el residual stream del modelo `Qwen/Qwen3.5-4B-Base`. No es un modelo generativo en si mismo, sino una herramienta de interpretabilidad mecanicista: descompone las activaciones internas del modelo base en caracteristicas dispersas y bloques estructurados, lo que permite analizar que representaciones internas se activan ante cada entrada.

El autor, `chanind-goodfire`, publica dos variantes con distinto nivel de dispersión (L0 de 8 y 32 bloques activos) en la capa 2 del transformer, con 16.384 bloques de tamano 4 y 65.536 latentes totales. La libreria de carga es `saelens`, y requiere una version con soporte para block-sparse featurizers que en el momento de la publicacion estaba pendiente de merge en un pull request del repositorio oficial de SAELens.

Su relevancia radica en que los BSFs ofrecen una alternativa estructurada a los sparse autoencoders clasicos para interpretabilidad, con metricas publicadas de reconstruccion (FVU) y de impacto en la distribucion de salida (dCE) que permiten comparar calidad de forma objetiva. El repo ocupa 2,7 GB y no incluye informacion sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (JumpReLU) sobre residual stream de Qwen/Qwen3.5-4B-Base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.5-4B-Base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos cargables via `sae_lens` (SAE.from_pretrained); formato de fichero no especificado |

Variantes publicadas:

| Folder | Capa | Hook point | Bloques | Tamano de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,163 | 0,033 | 52 | 116 |
| `layer_2/blocks_16k_size_4/l0_32` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 31,93 | 127,7 | 0,130 | 0,016 | 36 | 54 |

## Arquitectura y entrenamiento

Cada featurizer es un block-sparse featurizer con activacion JumpReLU entrenado sobre el residual stream (`blocks.2.hook_resid_post`) del modelo base Qwen/Qwen3.5-4B-Base en su capa 2. La representacion se organiza en 16.384 bloques de 4 dimensiones cada uno, lo que da un total de 65.536 latentes. La esparsidad se controla mediante el numero objetivo de bloques activos por token (L0 de 8 o 32 bloques, equivalentes a 32 y 127,7 latentes activos respectivamente).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de regularizacion adicionales mas alla del objetivo de esparsidad. Las metricas publicadas evaluan la calidad de la reconstruccion sobre tokens no-BOS de un conjunto held-out: FVU (varianza residual sobre varianza total) y dCE (incremento de cross-entropy del siguiente token en nats/token al empalmar la reconstruccion). La variante L0_32 obtiene mejor FVU (0,130 frente a 0,163) y mejor dCE (0,016 frente a 0,033), a costa de mayor densidad de activacion. El recuento de bloques muertos (nunca activados) e inertes (activados en menos de 1e-5 de tokens) es bajo en ambas variantes, lo que indica una utilizacion razonablemente completa del diccionario.

## Capacidades

- Extraccion de caracteristicas dispersas del residual stream de Qwen/Qwen3.5-4B-Base en la capa 2.
- Analisis de activaciones por bloque y por latente individual, con soporte para inspeccionar que bloques se activan ante cada token.
- Dos niveles de esparsidad configurables (L0 de 8 y L0 de 32 bloques) para equilibrar fidelidad de reconstruccion y legibilidad de las caracteristicas.
- Evaluacion cuantitativa de la calidad de reconstruccion mediante FVU y dCE.
- No es un modelo generativo: no produce texto, codigo ni razonamiento por si mismo.
- No soporta tool calling, agentes ni capacidades multilingues propias.
- Requiere la libreria `sae_lens` con soporte de block-sparse featurizers (pull request #844 de decoderesearch/SAELens).

## Casos de uso

- Analisis de mecanismos internos de Qwen3.5-4B-Base: cargar el featurizer en la capa 2 y proyectar las activaciones de un prompt para identificar que bloques se activan en cada token, lo que permite estudiar representaciones concretas (sintaxis, entidades, temas) sin necesidad de entrenar un SAE desde cero.
- Deteccion de caracteristicas anomalas o sesgos: inspeccionar los bloques con mayor activacion ante entradas sensibles y comparar su comportamiento entre prompts para localizar representaciones asociadas a sesgos o comportamientos indeseados.
- Investigacion de interpretabilidad comparativa: usar las dos variantes (L0_8 y L0_32) para estudiar el compromiso entre esparsidad y fidelidad de reconstruccion en la misma capa y modelo base, con metricas FVU y dCE ya publicadas.
- Monitorizacion de activaciones en pipelines de evaluacion: integrar el featurizer en un script que procese lotes de texto y registre la frecuencia de activacion de bloques para detectar cambios de distribucion entre dominios.
- Estudio de la evolucion de representaciones por capa: aunque solo se publica la capa 2, el mismo flujo de carga (`SAE.from_pretrained`) permite sustituir el folder por otros featurizers del mismo autor o de la comunidad para comparar capas.
- Docencia y formacion en interpretabilidad mecanicista: usar un modelo base de 4B parametros con featurizers ya entrenados y metricas publicadas como ejemplo practico de analisis de residual stream con SAELens.
- Base para entrenar featurizers derivados: reutilizar la configuracion (16.384 bloques de tamano 4, hook `blocks.2.hook_resid_post`) como punto de partida para experimentos con otros objetivos de L0 o distintas capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas proporcionadas son las de reconstruccion del featurizer (FVU y dCE) recogidas en la tabla de especificaciones tecnicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 2,7 GB, lo que da una cota inferior del espacio en disco necesario para los pesos; la VRAM dependera del modelo base Qwen3.5-4B-Base sobre el que se aplica el featurizer.
- GPU recomendadas: no disponible. Al tratarse de un featurizer sobre un modelo de 4B parametros, la inferencia requiere cargar el modelo base, por lo que se necesitan GPUs con capacidad suficiente para un modelo de ese tamano (no se especifica cuales).
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga mediante `sae_lens` con `SAE.from_pretrained("chanind-goodfire/bsf-qwen3.5-4b-base", "layer_2/blocks_16k_size_4/l0_8")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables (otros block-sparse featurizers o SAEs sobre Qwen3.5-4B-Base) con datos que permitan una comparativa cuantitativa. La unica comparacion interna posible es entre las dos variantes publicadas por el propio autor:

| Variante | L0 bloques | L0 latentes | FVU | dCE (nats) | Dead | Inert |
|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 7,99 | 32,0 | 0,163 | 0,033 | 52 | 116 |
| `layer_2/blocks_16k_size_4/l0_32` | 31,93 | 127,7 | 0,130 | 0,016 | 36 | 54 |

## Limitaciones y advertencias

- Solo se publica un featurizer para la capa 2 (`blocks.2.hook_resid_post`); no hay cobertura de otras capas ni del modelo completo.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido.
- No se especifican los idiomas soportados; las capacidades linguisticas dependen exclusivamente del modelo base Qwen3.5-4B-Base.
- La carga requiere una version de `sae_lens` con soporte de block-sparse featurizers que, segun la model card, estaba pendiente de merge en el pull request #844 de decoderesearch/SAELens; sin esa version la carga puede fallar.
- El modelo no es generativo: no debe usarse como sustituto de un LLM para tareas de texto, codigo o razonamiento.
- Las metricas FVU y dCE se han medido sobre tokens no-BOS de un conjunto held-out no especificado; su generalizacion a otros dominios o idiomas no esta documentada.
- Existen bloques muertos (52 en L0_8, 36 en L0_32) e inertes (116 y 54 respectivamente), lo que implica que una fraccion del diccionario no aporta informacion util en la evaluacion.
- Riesgo de alucinacion: no aplica al featurizer en si, pero cualquier interpretacion de las caracteristicas extraidas debe validarse empiricamente, ya que los bloques no tienen etiquetas semanticas publicadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-qwen3.5-4b-base
- Pull request de SAELens con soporte de block-sparse featurizers: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-4B-Base
