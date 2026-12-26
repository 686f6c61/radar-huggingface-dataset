# chanind-goodfire/bsf-gemma-3-4b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-4b-pt` no es un modelo generativo, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre el residual stream de `google/gemma-3-4b-pt`. Los BSFs son una variante de autoencoder disperso (SAE) en la que las características se agrupan en bloques de activación conjunta, lo que permite extraer representaciones interpretables del modelo base con una estructura más cercana a conceptos que a neuronas aisladas. El repositorio lo publica el usuario `chanind-goodfire` y se distribuye con la librería `saelens`.

El paquete incluye 36 variantes organizadas por capa del transformer (2, 8, 16 y 25), número de bloques (16k, 32k y 65k), tamaño de bloque (4, 8 y 12) y nivel de dispersión (L0 de 8 o 32 bloques activos). Cada variante se ancla a un hook point concreto (`blocks.N.hook_resid_post`) y va acompañada de métricas de reconstrucción (FVU, dCE en nats) y de salud del diccionario (latentes muertos e inertes).

Su relevancia es práctica para investigación en interpretabilidad: permite analizar las activaciones internas de Gemma 3 4B con diccionarios de hasta 393.216 latentes, comparar granularidades de bloque y medir el coste de reconstrucción por capa. El repo ocupa 268,5 GB, lo que refleja el conjunto completo de variantes y no un único artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activación JumpReLU sobre el residual stream de `google/gemma-3-4b-pt` |
| Parametros totales | No disponible (depende de la variante; el diccionario varía entre 65.536 y 393.216 latentes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con SAELens (no se detalla el formato exacto en la model card) |

Variantes disponibles (selección representativa del total de 36):

| Carpeta | Capa | Hook point | Bloques | Tamano bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | `blocks.2.hook_resid_post` | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,046 | 0,045 | 7 | 30 |
| `layer_2/blocks_32k_size_8/l0_32` | 2 | `blocks.2.hook_resid_post` | 32.768 | 8 | 262.144 | 31,95 | 255,6 | 0,014 | 0,011 | 21 | 49 |
| `layer_2/blocks_65k_size_4/l0_32` | 2 | `blocks.2.hook_resid_post` | 65.536 | 4 | 262.144 | 32,03 | 128,1 | 0,017 | 0,012 | 92 | 173 |
| `layer_8/blocks_16k_size_8/l0_32` | 8 | `blocks.8.hook_resid_post` | 16.384 | 8 | 131.072 | 32,02 | 256,2 | 0,027 | 0,045 | 14 | 28 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | `blocks.8.hook_resid_post` | 32.768 | 12 | 393.216 | 31,95 | 383,4 | 0,024 | 0,029 | 29 | 58 |
| `layer_16/blocks_16k_size_4/l0_32` | 16 | `blocks.16.hook_resid_post` | 16.384 | 4 | 65.536 | 31,94 | 127,8 | 0,049 | 0,141 | 6 | 12 |
| `layer_16/blocks_32k_size_12/l0_32` | 16 | `blocks.16.hook_resid_post` | 32.768 | 12 | 393.216 | 31,95 | 383,4 | 0,036 | 0,072 | 5.196 | 6.857 |
| `layer_25/blocks_16k_size_4/l0_32` | 25 | `blocks.25.hook_resid_post` | 16.384 | 4 | 65.536 | 31,85 | 127,4 | 0,102 | 0,141 | 13 | 21 |

## Arquitectura y entrenamiento

Cada artefacto es un block-sparse featurizer con activación JumpReLU entrenado sobre la salida del residual stream del bloque indicado (`blocks.N.hook_resid_post`) de `google/gemma-3-4b-pt`. A diferencia de un SAE clásico, que activa características individuales de forma independiente, el BSF organiza los latentes en bloques de tamaño fijo (4, 8 o 12) y aplica la dispersión a nivel de bloque: el parámetro L0 controla cuántos bloques se activan por token (8 o 32), lo que se traduce en un L0 efectivo de latentes entre 32 y 384.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de refinamiento posteriores. Sí publica, para cada variante, métricas de calidad: FVU (fracción de varianza no explicada), dCE en nats (cambio en la pérdida de cross-entropy al sustituir activaciones por la reconstrucción) y recuentos de latentes muertos e inertes. Los BSFs de capa 2 presentan el mejor ajuste (FVU de 0,011 en `blocks_32k_size_12/l0_32`), mientras que en capas profundas como la 16 el número de latentes muertos e inertes crece de forma notable en configuraciones grandes (5.196 y 6.857 en `layer_16/blocks_32k_size_12/l0_32`).

## Capacidades

- Extracción de características interpretables del residual stream de Gemma 3 4B en las capas 2, 8, 16 y 25.
- Diccionarios de 65.536 a 393.216 latentes según bloques y tamaño de bloque.
- Control explícito de la dispersión mediante bloques activos (L0 de 8 o 32) y tamaño de bloque (4, 8 o 12).
- Activación JumpReLU con umbral aprendido por latente.
- Métricas por variante: FVU, dCE, latentes muertos e inertes, para comparar trade-offs de reconstrucción y granularidad.
- Integración con `saelens` mediante `SAE.from_pretrained("chanind-goodfire/bsf-gemma-3-4b-pt", "<carpeta>")`.
- No es un modelo de generación de texto ni soporta tool calling, agentes o capacidades multilingües propias; su función es el análisis de activaciones.

## Casos de uso

- Análisis de conceptos por capa: cargar variantes de distintas capas (`layer_2`, `layer_8`, `layer_16`, `layer_25`) del mismo modelo y comparar qué características aparecen en cada profundidad, usando el FVU y el dCE como criterio de fidelidad de la reconstrucción.
- Auditoría de representaciones en investigación de seguridad: inspeccionar los latentes activos ante prompts concretos para detectar direcciones asociadas a temas sensibles antes de desplegar Gemma 3 4B en producción.
- Comparación de granularidades de diccionario: entrenar o evaluar una tarea de clasificación de características con `blocks_16k_size_4` frente a `blocks_32k_size_12` y medir el impacto del tamaño de bloque en la interpretabilidad y en el coste computacional.
- Interpretación de circuitos: usar las variantes con L0 bajo (8 bloques) para obtener descripciones más compactas por token y localizar subredes responsables de comportamientos específicos.
- Detección de latentes problemáticos: aprovechar los recuentos de latentes muertos e inertes publicados para descartar variantes con diccionarios degradados (por ejemplo, `layer_16/blocks_32k_size_12/l0_32` con más de 5.000 latentes muertos) antes de invertir tiempo de análisis.
- Evaluación de fidelidad de SAEs: usar dCE en nats como métrica objetiva para comparar BSFs con SAEs clásicos sobre el mismo modelo base y decidir qué arquitectura de diccionario usar en un pipeline de interpretabilidad.
- Reproducción de experimentos de interpretabilidad: cargar exactamente la variante citada en un paper o notebook (`layer_2/blocks_16k_size_4/l0_8`) para replicar resultados sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de reconstrucción y salud del diccionario (FVU, dCE, latentes muertos e inertes) para cada variante, resumidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio completo ocupa 268,5 GB, pero cada variante individual es mucho menor; el tamaño exacto por variante no se detalla.
- GPU recomendadas: no disponible. Al tratarse de diccionarios de hasta 393.216 latentes, se recomienda al menos una GPU con memoria suficiente para cargar el diccionario seleccionado y ejecutar el modelo base Gemma 3 4B en paralelo para extraer activaciones.
- Cabe en GPU de consumo: no disponible; depende de la variante elegida y de si se ejecuta junto al modelo base.
- Opciones de despliegue: carga mediante la librería `saelens`, con soporte de block-sparse featurizer disponible en el pull request https://github.com/decoderesearch/SAELens/pull/844 hasta que se publique la versión estable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Latentes | Dispersión | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `chanind-goodfire/bsf-gemma-3-4b-pt` | Block-sparse featurizer (BSF) | google/gemma-3-4b-pt | 65.536 a 393.216 | L0 de 8 o 32 bloques (32 a 384 latentes) | No disponible | Hugging Face, requiere SAELens con soporte BSF |
| SAEs clásicos sobre Gemma 3 4B | Sparse autoencoder | google/gemma-3-4b-pt | No disponible | No disponible | No disponible | No disponible |
| BSFs sobre otros modelos | Block-sparse featurizer | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no especifica licencia; no se puede asumir uso comercial sin consultar al autor o a la licencia del modelo base Gemma 3 4B.
- No se documentan idiomas soportados ni el dataset de entrenamiento de los BSFs, por lo que su comportamiento en dominios alejados del corpus de entrenamiento es incierto.
- Requiere una versión de SAELens con soporte de block-sparse featurizer, actualmente en un pull request no fusionado (https://github.com/decoderesearch/SAELens/pull/844); la API puede cambiar.
- Varias variantes presentan un número elevado de latentes muertos e inertes (por ejemplo, 5.196 y 6.857 en `layer_16/blocks_32k_size_12/l0_32`, y 6.586 y 10.670 en `layer_16/blocks_32k_size_12/l0_8`), lo que reduce la cobertura efectiva del diccionario.
- El FVU y el dCE empeoran en capas profundas (capa 16 y 25), de modo que las características extraídas en esas capas tienen menor fidelidad de reconstrucción.
- El repositorio completo ocupa 268,5 GB; descargar todas las variantes puede ser inviable en entornos con cuota de disco o ancho de banda limitados.
- Los BSFs no sustituyen al modelo base en tareas de generación: no producen texto ni responden a prompts, solo analizan activaciones.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-4b-pt
- Pull request de SOPORTE BSF en SAELens: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Repositorio SAELens: https://github.com/decoderesearch/SAELens
