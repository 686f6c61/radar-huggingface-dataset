# chanind-goodfire/bsf-gemma-3-1b-pt

## Resumen

`chanind-goodfire/bsf-gemma-3-1b-pt` no es un modelo de lenguaje generativo, sino un conjunto de block-sparse featurizers (BSF) entrenados sobre la corriente residual de `google/gemma-3-1b-pt`. Los BSF son una variante de autoencoder disperso (SAE) en la que las características se agrupan en bloques de 4 u 8 latentes que se activan conjuntamente, lo que impone una estructura de dispersión por bloques en lugar de dispersión a nivel de latente individual.

El repositorio contiene 20 configuraciones distintas que cubren cinco capas del modelo base (1, 6, 12, 19 y 24), dos tamaños de bloque (4 y 8) y dos niveles de dispersión (L0 de 8 o 32 bloques activos). Cada configuración se identifica mediante una ruta como `layer_1/blocks_16k_size_4/l0_8`, que se carga con la librería SAELens.

Su relevancia es exclusivamente de interpretabilidad: permite diseccionar las representaciones internas de Gemma 3 1B en características interpretables y medir su fidelidad mediante métricas como FVU (fracción de varianza no explicada) y dCE (incremento de entropía cruzada al reconstruir la activación). El repo ocupa 18,1 GB y no incluye pesos del modelo base, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Block-sparse featurizer (BSF) con activación JumpReLU sobre la corriente residual de Gemma 3 1B |
| Parametros totales | No disponible (depende de la configuración: 16.384 bloques x tamaño de bloque) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (es un SAE, no un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Pesos compatibles con SAELens (formato exacto no especificado en la model card) |
| Modelo base | google/gemma-3-1b-pt |
| Capas cubiertas | 1, 6, 12, 19, 24 (hook `blocks.N.hook_resid_post`) |
| Bloques por configuración | 16.384 |
| Tamaño de bloque | 4 u 8 latentes |
| Latentes totales | 65.536 (bloque 4) o 131.072 (bloque 8) |
| Dispersión (L0 bloques) | 8 o 32 bloques activos |
| Latentes activos (L0 latentes) | 32, 64, 128 o 256 según configuración |
| Librería | saelens (requiere soporte de BSF, PR #844) |

## Arquitectura y entrenamiento

Los BSF son autoencoders dispersos con activación JumpReLU en los que la unidad de dispersión es un bloque de latentes contiguos, no un latente aislado. En este repositorio cada configuración tiene 16.384 bloques; con tamaño de bloque 4 se obtienen 65.536 latentes y con tamaño de bloque 8 se obtienen 131.072 latentes. El hook de extracción es `blocks.N.hook_resid_post` en las capas 1, 6, 12, 19 y 24 de `google/gemma-3-1b-pt`.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales. Sí publica métricas de fidelidad sobre tokens no-BOS de held-out: FVU (varianza residual sobre varianza total) y dCE (aumento de entropía cruzada en nats por token al empalmar la reconstrucción), además del número de bloques muertos (nunca activados) e inertes (activados en menos de 1e-5 de los tokens, incluyendo los muertos).

## Capacidades

- Extracción de características interpretables de las activaciones residuales de Gemma 3 1B en cinco capas.
- Reconstrucción de activaciones con dispersión controlada por bloques (L0 de 8 o 32 bloques).
- Evaluación cuantitativa de fidelidad mediante FVU y dCE.
- Análisis de bloques muertos e inertes para diagnosticar colapso de características.
- Integración con SAELens para carga directa mediante `SAE.from_pretrained`.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni capacidades multilingües.

## Casos de uso

- Interpretabilidad mecanística de Gemma 3 1B: cargar una configuración concreta (por ejemplo `layer_12/blocks_16k_size_8/l0_32`, con FVU de 0,152 y dCE de 0,072) para estudiar qué características se activan en la capa 12 durante la inferencia.
- Análisis de circuitos: comparar activaciones de bloques entre capas 1, 6, 12, 19 y 24 para rastrear cómo se transforma una representación a lo largo de la red.
- Detección de características muertas: usar las configuraciones con menor número de bloques muertos (por ejemplo `layer_12/blocks_16k_size_4/l0_8`, con 0 muertos y 0 inertes) para estudios que requieran cobertura completa del diccionario.
- Auditoría de sesgos y comportamientos: identificar bloques que se activan ante tokens sensibles y analizar su efecto en la salida del modelo base.
- Investigación de métodos de dispersión: comparar el compromiso entre tamaño de bloque (4 frente a 8) y dispersión (L0 8 frente a 32) usando las métricas FVU y dCE publicadas.
- Desarrollo de herramientas de SAELens: validar la implementación de BSF del PR #844 de SAELens frente a las métricas de referencia del repositorio.
- Interpretabilidad comparativa: usar los BSF como línea base para comparar con SAE clásicos entrenados sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible. La model card sí publica métricas de fidelidad del propio featurizer:

| Configuración | Capa | Bloques | Tamaño bloque | Latentes | L0 bloques | L0 latentes | FVU | dCE (nats) | Muertos | Inertes |
|---|---|---|---|---|---|---|---|---|---|---|
| `layer_1/blocks_16k_size_4/l0_8` | 1 | 16.384 | 4 | 65.536 | 8,00 | 32,0 | 0,114 | 0,054 | 3 | 5 |
| `layer_1/blocks_16k_size_4/l0_32` | 1 | 16.384 | 4 | 65.536 | 31,99 | 128,0 | 0,082 | 0,025 | 18 | 20 |
| `layer_1/blocks_16k_size_8/l0_8` | 1 | 16.384 | 8 | 131.072 | 8,00 | 64,0 | 0,082 | 0,032 | 3 | 3 |
| `layer_1/blocks_16k_size_8/l0_32` | 1 | 16.384 | 8 | 131.072 | 32,01 | 256,1 | 0,051 | 0,012 | 9 | 10 |
| `layer_6/blocks_16k_size_4/l0_8` | 6 | 16.384 | 4 | 65.536 | 7,99 | 32,0 | 0,210 | 0,146 | 1 | 4 |
| `layer_6/blocks_16k_size_4/l0_32` | 6 | 16.384 | 4 | 65.536 | 31,98 | 127,9 | 0,144 | 0,055 | 1 | 5 |
| `layer_6/blocks_16k_size_8/l0_8` | 6 | 16.384 | 8 | 131.072 | 7,98 | 63,9 | 0,171 | 0,090 | 1 | 8 |
| `layer_6/blocks_16k_size_8/l0_32` | 6 | 16.384 | 8 | 131.072 | 31,98 | 255,9 | 0,110 | 0,034 | 1 | 5 |
| `layer_12/blocks_16k_size_4/l0_8` | 12 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,290 | 0,302 | 0 | 0 |
| `layer_12/blocks_16k_size_4/l0_32` | 12 | 16.384 | 4 | 65.536 | 31,94 | 127,8 | 0,197 | 0,110 | 0 | 0 |
| `layer_12/blocks_16k_size_8/l0_8` | 12 | 16.384 | 8 | 131.072 | 7,98 | 63,8 | 0,244 | 0,207 | 0 | 2 |
| `layer_12/blocks_16k_size_8/l0_32` | 12 | 16.384 | 8 | 131.072 | 31,92 | 255,4 | 0,152 | 0,072 | 1 | 1 |
| `layer_19/blocks_16k_size_4/l0_8` | 19 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,233 | 0,385 | 0 | 1 |
| `layer_19/blocks_16k_size_4/l0_32` | 19 | 16.384 | 4 | 65.536 | 31,98 | 127,9 | 0,158 | 0,157 | 2 | 3 |
| `layer_19/blocks_16k_size_8/l0_8` | 19 | 16.384 | 8 | 131.072 | 7,97 | 63,8 | 0,193 | 0,282 | 3 | 7 |
| `layer_19/blocks_16k_size_8/l0_32` | 19 | 16.384 | 8 | 131.072 | 31,97 | 255,8 | 0,124 | 0,102 | 1 | 1 |
| `layer_24/blocks_16k_size_4/l0_8` | 24 | 16.384 | 4 | 65.536 | 7,98 | 31,9 | 0,307 | 0,592 | 0 | 2 |
| `layer_24/blocks_16k_size_4/l0_32` | 24 | 16.384 | 4 | 65.536 | 31,88 | 127,5 | 0,223 | 0,291 | 1 | 2 |
| `layer_24/blocks_16k_size_8/l0_8` | 24 | 16.384 | 8 | 131.072 | 7,98 | 63,8 | 0,261 | 0,459 | 1 | 2 |
| `layer_24/blocks_16k_size_8/l0_32` | 24 | 16.384 | 8 | 131.072 | 31,90 | 255,2 | 0,177 | 0,199 | 4 | 5 |

Las métricas se calculan sobre tokens no-BOS de held-out. En general, FVU y dCE empeoran al avanzar hacia capas más profundas (mejor fidelidad en la capa 1, peor en la capa 24) y mejoran al aumentar el tamaño de bloque y la dispersión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repo completo ocupa 18,1 GB en disco, pero cada configuración individual es mucho menor.
- GPU recomendadas: no disponible. Para usar los BSF es necesario ejecutar el modelo base `google/gemma-3-1b-pt` y cargar el featurizer en la capa correspondiente.
- Cabe en GPU consumer: previsiblemente sí, dado que Gemma 3 1B es un modelo pequeño, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: SAELens (requiere la versión con soporte de BSF del PR #844). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, este repositorio es un BSF sobre Gemma 3 1B; sería comparable con SAE clásicos (no block-sparse) entrenados sobre el mismo modelo base, pero no se dispone de sus métricas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni puede usarse para tareas de inferencia generativa.
- Requiere la versión de SAELens con soporte de BSF (PR #844); sin ese soporte la carga falla.
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial.
- El modelo base `google/gemma-3-1b-pt` debe obtenerse por separado y está sujeto a su propia licencia.
- Las métricas FVU y dCE empeoran notablemente en capas profundas (capa 24: FVU hasta 0,307 y dCE hasta 0,592 en `l0_8`), lo que indica reconstrucciones menos fieles.
- Existen bloques muertos e inertes en varias configuraciones (hasta 20 inertes en `layer_1/blocks_16k_size_4/l0_32`), lo que reduce la cobertura efectiva del diccionario.
- No hay información sobre sesgos del featurizer ni sobre el dataset de entrenamiento utilizado.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es un artefacto de investigación sin validación comunitaria amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanind-goodfire/bsf-gemma-3-1b-pt
- Pull request de SAELens con soporte de BSF: https://github.com/decoderesearch/SAELens/pull/844
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
