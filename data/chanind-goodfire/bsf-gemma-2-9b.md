# chanind-goodfire/bsf-gemma-2-9b

## Resumen

`bsf-gemma-2-9b` es un repositorio de block-sparse featurizers (BSF) entrenados sobre el residual stream de `google/gemma-2-9b`. A diferencia de los sparse autoencoders clasicos, estos featurizers activan bloques contiguos de neuronas latentes con una funcion JumpReLU, lo que reduce la interferencia entre caracteristicas y facilita el analisis de representaciones internas del modelo. El autor es `chanind-goodfire` y la libreria de carga es SAELens.

El repositorio contiene 36 variantes entrenadas en cuatro puntos de enganche del modelo Gemma 2 9B (capas 2, 10, 20 y 31), con configuraciones de 16.384, 32.768 y 65.536 bloques y tamanos de bloque de 4, 8 y 12. Cada variante se define por su nivel de sparseidad L0 (8 o 32 bloques activos) y se evalua mediante FVU y dCE. El modelo base, Gemma 2 9B, es un transformer de 9.000 millones de parametros con ventana de contexto de 8.192 tokens.

Su relevancia radica en que los BSF ofrecen una alternativa estructurada a los SAE tradicionales para interpretabilidad mecaniscista: al agrupar caracteristicas en bloques, se obtienen metricas de reconstruccion mas limpias (FVU tan bajo como 0,043 en la capa 2) y tasas de activaciones muertas reducidas en configuraciones bien elegidas. El repositorio ocupa 375,9 GB y tiene 7.789 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (JumpReLU) sobre residual stream de Gemma 2 9B |
| Parametros totales | no disponible (depende de la variante; hasta 393.216 latentes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo base Gemma 2 9B: 8.192 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (carga via SAELens) |

## Arquitectura y entrenamiento

Los block-sparse featurizers son una variante de sparse autoencoder que agrupa los latentes en bloques contiguos y aplica una activacion JumpReLU a nivel de bloque. El entrenamiento se realiza sobre el residual stream post-bloque (`hook_resid_post`) de las capas 2, 10, 20 y 31 de `google/gemma-2-9b`. El repositorio agrupa 36 configuraciones: tres tamanos de diccionario (16k, 32k y 65k bloques), tres tamanos de bloque (4, 8 y 12) y dos niveles de sparseidad L0 (8 y 32 bloques activos).

El autor reporta metricas de reconstruccion FVU (0,043–0,331) y dCE (0,004–0,414 nats) para cada variante, junto a conteos de bloques muertos e inertes. La mejor reconstruccion se obtiene en la capa 2 con 32k bloques, tamano 12 y L0 32 (FVU 0,043, dCE 0,004). La carga requiere SAELens con soporte de block-sparse featurizers, disponible en el PR abierto `decoderesearch/SAELens#844`.

## Capacidades

- Extraccion de caracteristicas interpretables del residual stream de Gemma 2 9B en cuatro capas (2, 10, 20, 31).
- Mapeo de activaciones dispersas en bloques contiguos de latentes para analisis mecanisticista.
- Evaluacion cuantitativa de reconstruccion via FVU y dCE por variante.
- Compatibilidad con el ecosistema SAELens para intervenciones y visualizacion de caracteristicas.
- Seleccion configurable entre 36 variantes segun trade-off entre resolución (numero de bloques/latentes) y sparseidad (L0).
- No es un modelo generativo: no produce texto, codigo ni respuestas.

## Casos de uso

- Analisis de interpretabilidad mecaniscista: usar la variante `layer_10/blocks_32k_size_8/l0_32` (FVU 0,122, dCE 0,014) para descomponer representaciones en caracteristicas interpretables con un numero moderado de bloques activos.
- Deteccion de caracteristicas en capas tempranas: la configuracion `layer_2/blocks_32k_size_12/l0_32` con FVU 0,043 permite estudiar representaciones de bajo nivel con la mejor reconstruccion del repositorio.
- Auditoria de activaciones inactivas: los conteos de bloques muertos (0–261) e inertes (1–5.317) permiten seleccionar configuraciones sanas y evitar diccionarios con latentes no utilizados.
- Investigacion de circuitos: al engancharse en `hook_resid_post` de capas concretas, los BSF sirven para correlacionar caracteristicas con comportamientos observados del modelo base.
- Comparativa de arquitecturas de diccionario: usar las 36 variantes para estudiar el efecto del tamano de bloque y del L0 en la calidad de la descomposicion.
- Reproduccion de experimentos de interpretabilidad: la carga via `SAE.from_pretrained` con identificadores de variante facilita replicar analisis en SAELens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las metricas reportadas son de reconstruccion del featurizer, no de tareas downstream:

| Variante | Capa | Bloques | Tam. bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_2/blocks_16k_size_4/l0_8` | 2 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,116 | 0,025 | 1 | 15 |
| `layer_2/blocks_32k_size_12/l0_32` | 2 | 32.768 | 12 | 393.216 | 31,90 | 382,8 | 0,043 | 0,004 | 7 | 16 |
| `layer_10/blocks_32k_size_8/l0_32` | 10 | 32.768 | 8 | 262.144 | 31,90 | 255,2 | 0,122 | 0,014 | 31 | 88 |
| `layer_20/blocks_32k_size_12/l0_32` | 20 | 32.768 | 12 | 393.216 | 31,94 | 383,3 | 0,158 | 0,040 | 380 | 498 |
| `layer_31/blocks_16k_size_4/l0_8` | 31 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,269 | 0,414 | 10 | 24 |

## Requisitos de hardware

- El repositorio completo ocupa 375,9 GB, por lo que la mayoria de flujos de trabajo cargan una unica variante.
- Una variante de 393.216 latentes con tamano de bloque 12 supone del orden de cientos de millones de parametros del featurizer; no se proporcionan cifras de VRAM exactas ("no disponible").
- El featurizer debe ejecutarse junto al modelo base `google/gemma-2-9b`, que requiere GPU con memoria suficiente para 9B parametros (A100 40/80 GB, H100, o consumer con cuantizacion).
- Carga mediante SAELens con soporte de block-sparse featurizers (PR `decoderesearch/SAELens#844`); no se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

No se han identificado alternativas comparables concretas en la informacion proporcionada. Los block-sparse featurizers son una linea especifica de interpretabilidad; no hay datos en el material disponible sobre otros BSF publicados para Gemma 2 9B ni sobre SAE clasicos equivalentes con los que comparar cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; es un artefacto de interpretabilidad para el residual stream de Gemma 2 9B.
- Requiere SLENs con soporte BSF mediante PR abierto (`decoderesearch/SAELens#844`); hasta su integracion estable, la API puede cambiar.
- La licencia no aparece en la informacion proporcionada, por lo que el uso comercial queda sin confirmar.
- Los datos de idiomas y cuantizacion no estan disponibles.
- Las metricas por variante muestran variabilidad importante en bloques muertos e inertes (hasta 5.317 en `layer_20/blocks_65k_size_4/l0_8`); no todas las configuraciones son igual de utiles.
- El tamano total del repositorio (375,9 GB) puede ser un cuello de botella de almacenamiento y descarga si se desean multiples variantes.
- No se ha documentado el dataset de entrenamiento ni la composicion de los activaciones extraidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-2-9b
- Pull request SAELens con soporte BSF: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/google/gemma-2-9b
