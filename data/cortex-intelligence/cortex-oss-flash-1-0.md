# Cortex-Intelligence/Cortex-OSS-Flash-1.0

## Resumen

Cortex-OSS-Flash-1.0 es un checkpoint de preentrenamiento en fase 1 (Stage 1) publicado por Cortex-Intelligence. No se trata de un modelo listo para inferencia conversacional, sino de un estado intermedio de entrenamiento reanudable, guardado integramente en formato `.safetensors` y JSON, sin ficheros pickle `.pt`. El checkpoint corresponde al paso 30.000 de un plan de preentrenamiento de 110.000 millones de tokens, del cual se han consumido 7,86 mil millones (7,14 % del total de la fase 1).

El modelo emplea una arquitectura poco convencional que combina profundidad recurrente (recurrent-depth) con capas de memoria dispersa denominadas Engram y UltraMemV2, junto con un optimizador NorMuon y un esquema de mezcla de expertos enrutado. Los pesos densos suman 113.432.407 parametros, mientras que el repositorio ocupa 178,7 GB debido a los estados de optimizador, las tablas dispersas y los cursores de dataset por fuente.

Su relevancia es fundamentalmente de investigacion: documenta de forma reproducible un pipeline de preentrenamiento con profundidad recurrente, FIM (fill-in-the-middle) ponderado por dominio y gestion exacta de cursores de streaming de datos. No es un modelo para produccion ni para uso general, ya que no se ha completado el entrenamiento ni se ha publicado informacion sobre licencia, idiomas o pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (recurrent-depth), memoria dispersa Engram + UltraMemV2, enrutado tipo MoE, optimizador NorMuon/AdamW |
| Parametros totales | 113.432.407 (pesos densos, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors + JSON (sin ficheros `.pt`) |

## Arquitectura y entrenamiento

La arquitectura combina un tronco transformer con profundidad recurrente: el checkpoint declara un bucle de profundidad medio exacto de `10.00L` con `TBPTT = 2` (truncated backpropagation through time), es decir, el modelo reutiliza el mismo bloque de parametros varias veces en lugar de apilar capas independientes. Incorpora dos mecanismos de memoria dispersa: Engram, con una convolucion causal `DepthwiseConv1d(k=4)+SiLU`, y UltraMemV2, con tablas dispersas fragmentadas en 4 shards. El enrutado se regula mediante sesgo y EMA, con entropia de router de 0,995 y un `max_load_ratio` de 6,62, lo que sugiere un desequilibrio de carga notable entre expertos. Tambien se aplica un clamp FiLM con funcion `2π + 0.25*tanh`.

El entrenamiento usa un schedule de learning rate WSD con 2.000 pasos de warmup lineal y LR pico constante (`lr_scale = 1.0`, sin activar la fase de decaimiento). Se ha entrenado con FIM ponderado por dominio al 50/50 PSM/SPM, con un 50 % de codigo y un 10 % de otros dominios. Los datos consumidos hasta el paso 30.000 se reparten entre `fineweb_edu` (3,43 B tokens), `ultradata_stack_v3_l2` (1,71 B), `nemotron_cc_math_4plus` (1,07 B), `scibase_filtered` (0,72 B), `sangraha_ver_rom` (0,50 B) y `wikipedia_en` (0,43 B). El throughput registrado es de 347.480,6 tokens/s sobre 4× A100-80GB, con un tiempo de pared de 442,38 minutos.

## Capacidades

- Generacion de texto autoregresiva en fase de preentrenamiento (no ajustada por instrucciones).
- Razonamiento y modelado de lenguaje medido por `lm_loss` de 2,3432 y perplejidad de 10,415 en el checkpoint.
- Capacidad de infilling de codigo gracias al entrenamiento FIM ponderado (50 % codigo, esquema PSM/SPM al 50/50).
- Memoria de largo alcance mediante Engram y UltraMemV2 (tablas dispersas de recuperacion).
- Profundidad adaptativa mediante bucle recurrente (media de 10 iteraciones por paso).
- Soporte multilingue limitado a lo presente en el corpus (predominantemente ingles; `sangraha_ver_rom` aporta contenido indico-romanizado).
- No se ha publicado soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Investigacion sobre profundidad recurrente: permite estudiar como un mismo bloque reutilizado 10 veces distribuye la computacion y afecta a la perdida, comparando con arquitecturas de capas independientes del mismo presupuesto de parametros.
- Estudio de memorias dispersas tipo Engram/UltraMemV2: util para analizar el impacto de tablas de recuperacion en tareas de recall de contexto largo frente a atencion densa.
- Reproduccion de pipelines de preentrenamiento reanudable: el checkpoint incluye cursores exactos por fuente de datos y estados de optimizador, lo que permite reanudar el entrenamiento bit a bit en 4× A100-80GB.
- Analisis de balanceo de expertos: el `max_load_ratio` de 6,62 y la entropia de router de 0,995 sirven como caso de estudio para diagnosticar colapso o desequilibrio de enrutado.
- Evaluacion de infilling de codigo en fase temprana: el FIM al 50 % de codigo permite medir la curva de aprendizaje de tareas de autocompletado antes de que el modelo este alineado.
- Base para fine-tuning posterior: una vez completada la fase 1, el checkpoint podria servir como inicializacion para ajuste supervisado, aunque hoy no es apto para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son las del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Paso | 30.000 |
| Tokens vistos | 7.864.320.000 (7,86 B de 110 B) |
| `tot_loss` | 3,33456 |
| `lm_loss` | 2,3432 |
| Perplejidad | 10,415 |
| `echo_loss` | 2,49762 |
| `aux_loss` | 0,00129 |
| `gnorm_core` | 0,1161 |
| `gnorm_router` | 0,2128 |
| Entropia de router | 0,99496 |
| `max_load_ratio` | 6,621 |
| `eng_gate` | 0,3574 |
| `mem_gate` | 0,2533 |
| `bridge_rms` | 0,575 |
| Throughput | 347.480,6 tokens/s (4× A100-80GB) |
| Tiempo de pared | 442,38 min |

## Requisitos de hardware

- El checkpoint fue entrenado en 4× A100-80GB y esta disenado para reanudarse en esa misma configuracion.
- VRAM para inferencia: no disponible (el checkpoint incluye estados de optimizador y tablas dispersas, no solo pesos densos; los 113 M de parametros densos en fp16 ocuparian unos 0,23 GB, pero el repo completo es de 178,7 GB).
- GPU recomendadas: A100-80GB para reanudar entrenamiento; para inferencia del tronco denso bastaria una GPU consumer, pero las tablas Engram/UltraMemV2 fragmentadas condicionan el despliegue.
- Cabe en GPU consumer solo si se aislan los pesos densos; el checkpoint completo no.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El formato safetensors + JSON es compatible con carga directa, pero no hay guia de inferencia publicada.
- Latencia y throughput de inferencia: no disponibles. Solo se conoce el throughput de entrenamiento (347 K tokens/s).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (checkpoint de preentrenamiento con profundidad recurrente y memorias dispersas). La busqueda web devuelve resultados no relacionados (Wikipedia sobre el cortex cerebral, Razer Cortex, Cortex SA), sin alternativas tecnicas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Cortex-OSS-Flash-1.0 | 113,4 M densos | no disponible | no disponible | Checkpoint fase 1 (paso 30.000) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (7,86 B de 110 B tokens), no un modelo alineado ni listo para produccion.
- No se ha publicado licencia, por lo que el uso comercial no esta autorizado de forma explicita.
- No hay informacion sobre idiomas soportados ni evaluacion multilingue.
- El desequilibrio de enrutado (`max_load_ratio` de 6,62) indica posible infrautilizacion de expertos y riesgo de inestabilidad en el entrenamiento.
- Riesgo elevado de alucinacion y de salidas incoherentes por la fase temprana del entrenamiento.
- Longitud de contexto no documentada; no se puede asumir una ventana concreta.
- El repositorio de 178,7 GB incluye estados de optimizador y tablas dispersas; no es un artefacto ligero de despliegue.
- No hay guia de inferencia, tokenizer documentado ni pipeline declarado en Hugging Face.
- Las etiquetas think no aparecen en la model card; no se documenta modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/Cortex-Intelligence/Cortex-OSS-Flash-1.0
- Referencia interna citada en la model card: `AGENTS.md` (dentro del repositorio, no se proporciona URL directa)
- No se han encontrado en la busqueda web papers, blogs, repos ni demos relacionados con este modelo.
