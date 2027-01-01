# chanind-goodfire/bsf-gemma-3-4b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-4b-pt` es una colección de block-sparse featurizers (BSF), una variante de autoencoder disperso (SAE) con activaciones por bloques, entrenados sobre el residual stream del modelo `google/gemma-3-4b-pt`. Lo publica el usuario `chanind-goodfire` y se distribuye a través de la librería `saelens` (SAELens 6.61.0 o superior), lo que permite cargar directamente cualquiera de los featurizers con `SAE.from_pretrained`.

El problema que resuelve es el de interpretabilidad mecanística: los BSFs descomponen las activaciones internas de Gemma 3 4B en latentes interpretables, pero a diferencia de un SAE estándar, agrupan los latentes en bloques de 4, 8 o 12 neuronas que se activan conjuntamente. Esto reduce el número de decisiones de activación (L0 medido en bloques, no en latentes sueltos) y mejora la reconstrucción para un mismo presupuesto de dispersión.

La colección cubre tres capas del transformer (2, 8 y 16), con 16.384, 32.768 o 65.536 bloques y configuraciones de L0 de 8, 16, 32 o 96 bloques. El repositorio ocupa 355,8 GB al alojar todas las variantes, y el checkpoint más ligero ronda los 65.536 latentes. Su relevancia ahora es práctica: es una de las primeras colecciones públicas de BSFs de gran escala para un modelo abierto de 4B, pensada para investigación en interpretabilidad más que para inferencia generativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activación JumpReLU sobre el residual stream de `google/gemma-3-4b-pt` |
| Parámetros totales | No disponible (depende de la variante; entre 65.536 y 393.216 latentes por checkpoint) |
| Parámetros activos | No disponible (modelo denso, no MoE; la dispersión se mide en bloques activos L0) |
| Longitud de contexto | No disponible (el BSF es un módulo de interpretabilidad, no un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | No disponible explícitamente; se carga con `saelens` (`SAE.from_pretrained`) |

## Arquitectura y entrenamiento

Cada checkpoint es un block-sparse featurizer con activaciones JumpReLU entrenado sobre la salida post-residual de una capa concreta de Gemma 3 4B (`blocks.2.hook_resid_post`, `blocks.8.hook_resid_post` y `blocks.16.hook_resid_post`). El featurizer proyecta la activación del residual stream a un espacio de latentes organizado en bloques de 4, 8 o 12 unidades; la dispersión se controla a nivel de bloque, de modo que un L0 de 8 significa 8 bloques activos (32, 64 o 96 latentes según el tamaño de bloque). La colección barre tres tamaños de diccionario (16.384, 32.768 y 65.536 bloques) y varios valores de L0 (8, 16, 32 y 96 según la variante).

La model card reporta métricas de reconstrucción por variante: FVU (fracción de varianza no explicada) y dCE en nats. Los mejores valores aparecen en capas intermedias con diccionarios grandes: por ejemplo, `layer_2/blocks_32k_size_12/l0_32` alcanza FVU 0,011 y dCE 0,008, mientras que en la capa 16 los mejores rondan FVU 0,032-0,041 y dCE 0,063-0,095. También se publican recuentos de latentes muertos e inertes por checkpoint (por ejemplo, 3 muertos y 19 inertes en `layer_2/blocks_16k_size_8/l0_16`, frente a 213 muertos y 287 inertes en `layer_2/blocks_65k_size_4/l0_96`). No se detalla en la información disponible el corpus de entrenamiento, el número de tokens vistos ni si se usó algún tipo de ajuste posterior.

## Capacidades

- Descomposición interpretable de activaciones del residual stream de Gemma 3 4B en latentes agrupados por bloques.
- Control explícito de la dispersión a nivel de bloque (L0 de 8, 16, 32 o 96 bloques según la variante).
- Cobertura de tres capas (2, 8 y 16) para estudiar cómo cambia la representación a lo largo de la red.
- Tres tamaños de diccionario (16k, 32k y 65k bloques) para ajustar el compromiso entre granularidad y coste de reconstrucción.
- Métricas de calidad publicadas por variante (FVU, dCE, latentes muertos e inertes) para seleccionar el checkpoint adecuado.
- Integración directa con `saelens` mediante `SAE.from_pretrained`.
- No es un modelo generativo: no produce texto ni realiza tool calling, razonamiento o tareas de agente.

## Casos de uso

- Análisis de características en la capa 2: usar `layer_2/blocks_16k_size_8/l0_16` (FVU 0,022) para inspeccionar qué features tempranas activa Gemma 3 4B ante prompts concretos y correlacionarlas con tokens de entrada.
- Detección de features en capas intermedias: emplear `layer_8/blocks_16k_size_4/l0_32` (dCE 0,068) para estudiar representaciones semánticas de nivel medio con un presupuesto de 32 bloques activos.
- Auditoría de sesgos: activar el BSF sobre un corpus etiquetado y medir qué latentes se disparan de forma diferencial entre grupos demográficos, como paso previo a un análisis más fino.
- Interpretabilidad de circuitos: combinar BSFs de las capas 2, 8 y 16 para seguir la evolución de una misma feature a lo largo de la red y detectar dónde se forma una decisión concreta.
- Investigación de mecanismos de copia y memorización: analizar en la capa 16 (`blocks_16k_size_12/l0_8`, sin latentes muertos ni inertes) qué latentes se activan cuando el modelo reproduce secuencias vistas en entrenamiento.
- Selección de checkpoint para estudios de escalado: comparar FVU y dCE entre 16k, 32k y 65k bloques para justificar el tamaño de diccionario en un experimento de interpretabilidad reproducible.
- Debugging de activaciones anómalas: usar el BSF para identificar qué bloques responden a entradas adversariales o a prompts fuera de distribución, como herramienta de diagnóstico interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de reconstrucción y salud de latentes por variante, resumidas a continuación para las configuraciones destacadas.

| Variante | Capa | Bloques | Tamaño de bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,046 | 0,045 | 7 | 30 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,91 | 382,9 | 0,011 | 0,008 | 25 | 44 |
| `layer_8/blocks_16k_size_8/l0_16` | 8 | 16.384 | 8 | 131.072 | 15,96 | 127,7 | 0,038 | 0,077 | 7 | 16 |
| `layer_8/blocks_32k_size_12/l0_32` | 8 | 32.768 | 12 | 393.216 | 31,95 | 383,4 | 0,024 | 0,029 | 29 | 58 |
| `layer_16/blocks_16k_size_8/l0_16` | 16 | 16.384 | 8 | 131.072 | 16,00 | 128,0 | 0,053 | 0,168 | 4 | 10 |
| `layer_16/blocks_16k_size_12/l0_8` | 16 | 16.384 | 12 | 196.608 | 8,00 | 96,0 | 0,068 | 0,269 | 0 | 0 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud, cada checkpoint contiene entre 65.536 y 393.216 latentes sobre un residual stream de Gemma 3 4B; el repositorio completo ocupa 355,8 GB.
- GPU recomendadas: no disponible. Para cargar varias variantes a la vez conviene una GPU con al menos 24-48 GB de VRAM; las variantes de 65k bloques y 393k latentes son las más exigentes.
- Cabida en GPU de consumo: presumiblemente sí para las variantes más pequeñas (16k bloques / 4 latentes por bloque), pero no hay datos publicados de huella de memoria ni de cuantización.
- Opciones de despliegue: carga mediante `saelens` 6.61.0 o superior; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables con los que contrastar parámetros, contexto, rendimiento o licencia. Como referencia de la categoría, el modelo base sobre el que se entrenan los BSFs es `google/gemma-3-4b-pt`, pero no se publican aquí sus especificaciones ni métricas comparativas con otros SAEs.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-turno. Utilizarlo como sustituto de Gemma 3 4B sería un error.
- Los featurizers solo son válidos para las capas y el checkpoint concreto de Gemma 3 4B sobre el que se entrenaron; no son transferibles a otras capas ni a otros modelos.
- Los valores de FVU y dCE empeoran claramente al aumentar la profundidad de la capa (capa 2 mejor que capa 8 mejor que capa 16), por lo que la interpretabilidad es más fiable en capas tempranas.
- Algunas variantes presentan un número elevado de latentes muertos e inertes (por ejemplo, 213 muertos y 287 inertes en `layer_2/blocks_65k_size_4/l0_96`, y 1.584 inertes en `layer_8/blocks_65k_size_4/l0_8`), lo que limita el número de features realmente útiles.
- La licencia no está declarada en la información disponible, por lo que no puede asumirse uso comercial sin verificar el repositorio y la licencia de Gemma 3.
- El tamaño del repositorio (355,8 GB) obliga a descargar selectivamente la variante deseada; descargar todo el repo no es viable en la mayoría de entornos.
- No se documentan sesgos del featurizer ni evaluación de robustez frente a entradas fuera de distribución; las conclusiones extraídas de sus features requieren validación adicional.
- No se especifica el corpus de entrenamiento ni el número de tokens utilizados, lo que dificulta reproducir o auditar el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-4b-pt
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Librería de carga: `saelens` (se requiere la versión 6.61.0 o superior)
