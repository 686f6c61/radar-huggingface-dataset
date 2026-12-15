# calebt9990/sentinel-curator-34m-a19m-c1

## Resumen

Sentinel-Curator-34M-A19M-C1 es un clasificador de calidad de datos de preentrenamiento desarrollado por el usuario calebt9990. Se trata de un modelo de arquitectura MoE con transformer en bucle (looped transformer) de 34,56 millones de parametros totales y 19,35 millones activos, afinado a partir del modelo base `calebt9990/sentinel-looped-moe-34m-a19m-c1`. Su funcion es puntuar documentos de texto en una escala de 0 a 10 a lo largo de cinco ejes canonicos (profundidad de razonamiento, importancia del conocimiento, transferencia procedimental, densidad de senal y utilidad IQ global) en una sola pasada hacia delante.

El modelo es relevante porque ofrece una alternativa de alto rendimiento a clasificadores densos como FineWeb-Edu 109M o ModernBERT-base para el filtrado de corpus de preentrenamiento. Segun los datos del autor, alcanza hasta 3,54 veces mas velocidad que FineWeb-Edu 109M en una A100 con `torch.compile`, emitiendo cinco puntuaciones por pasada frente a una sola, con un AUROC de 0,9840 en la tarea High-IQ. Su ventana de inspeccion se limita a los primeros 3.200 caracteres (768 tokens).

La licencia es Apache-2.0 y el modelo esta orientado exclusivamente a ingles. El repositorio ocupa 0,1 GB y esta publicado en formato safetensors con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE (sentinel-looped-moe) |
| Parametros totales | 34.556.133 |
| Parametros activos | 19,35 M (6,47 M no-embed activos) |
| Longitud de contexto | 768 tokens (3.200 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer en bucle con mezcla de expertos (looped transformer MoE), una variante que reutiliza bloques de atencion en multiples iteraciones y activa solo una fraccion de los parametros por token. El modelo parte de `calebt9990/sentinel-looped-moe-34m-a19m-c1` y se afina como cabecera de clasificacion multi-eje para curation de datos. Los detalles completos del preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El autor publica un estudio controlado de seleccion de datos (M1 Pretraining Screen) con 10 ejecuciones de un modelo denso de 91,3 M de parametros entrenado con 2.000 millones de tokens sobre FineWeb-10BT, comparando distintas estrategias de filtrado. Los resultados muestran que no hay separacion agregada entre filtros web a esa escala, pero si una especializacion replicada en codigo tecnico para el eje `knowledge_importance` (mejora de -0,0336 BPB en Pile-Code, con una tasa de victoria del 86,3 % y p = 2,0e-41). El 81,4 % de la ganancia se concentra en tokens de codigo, sintaxis e indentacion.

## Capacidades

- Puntuacion multi-eje de documentos en una sola pasada: emite cinco puntuaciones (0-10) por documento (`reasoning_depth`, `knowledge_importance`, `procedural_transfer`, `signal_density`, `overall_iq_utility`).
- Clasificacion de calidad de datos de preentrenamiento a alto rendimiento (hasta 7.182 documentos/s en A100 con `torch.compile`).
- Deteccion de especializacion en codigo tecnico mediante el eje `knowledge_importance`.
- Procesamiento por lotes con `max_length=512` y `batch_size=256` en los benchmarks publicados.
- Soporte de compilacion con `torch.compile(dynamic=True)` para acelerar la inferencia.
- Capacidad de integracion en pipelines de filtrado de corpus (CLI y cascada disponibles en el repositorio GitHub del autor).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un modelo exclusivamente discriminativo.

## Casos de uso

- Filtrado de corpus web a gran escala: el modelo puntua cada documento en cinco ejes en una sola pasada, lo que permite seleccionar el top-k de calidad de datasets como FineWeb-10BT a velocidades de miles de documentos por segundo en GPU de datacenter.
- Seleccion de datos para preentrenamiento de modelos de codigo: el eje `knowledge_importance` muestra una especializacion replicada en codigo tecnico (-0,0336 BPB en Pile-Code), por lo que es adecuado para priorizar documentos con sintaxis e indentacion de codigo.
- Cascada de curation en dos etapas: el modelo actua como filtro de primera etapa de alto rendimiento y se combina con el socio de alta precision `sentinel-curator-222m-a70m-c1` para refinar los documentos seleccionados.
- Investigacion sobre seleccion de datos: los scores publicados sobre FineWeb-10BT (14,87 M de documentos) permiten reproducir experimentos de seleccion y comparar estrategias de filtrado sin reentrenar el clasificador.
- Clasificacion de calidad en entornos con GPU de consumo: cabe en una RTX 3060 12 GB con 2.459 MiB de VRAM pico y procesa 760 documentos/s, lo que lo hace viable para proyectos de investigacion con hardware limitado.
- Construccion de datasets etiquetados: las puntuaciones por eje pueden usarse como etiquetas debiles para entrenar clasificadores mas ligeros o para analizar la distribucion de calidad de un corpus existente.
- Analisis de densidad de senal y utilidad IQ en colecciones de documentos: permite priorizar documentos con mayor densidad informativa para tareas posteriores de ajuste fino.

## Benchmarks y rendimiento

Rendimiento de inferencia comparado con FineWeb-Edu 109M (4.096 documentos de FineWeb-10BT Shard-0, `max_length=512`, `bs=256`):

| GPU | Modo y precision | Sentinel-34M (5 ejes) | FineWeb-Edu 109M (1 eje) | Aceleracion docs/s | Aceleracion ejes/s | VRAM pico |
|---|---|---:|---:|---:|---:|---:|
| RTX 3060 12GB | eager bf16 | 760,4 docs/s | 372,6 docs/s | 2,04x | 10,2x | 2.459 vs 3.553 MiB |
| V100-SXM2-16GB | eager fp16 | 1.601,3 docs/s | 740,5 docs/s | 2,16x | 10,8x | 2.212 vs 3.553 MiB |
| A100-SXM4-40GB | eager bf16 | 2.808,1 docs/s | 1.862,7 docs/s | 1,51x | 7,5x | 2.458 vs 3.552 MiB |
| A100-SXM4-40GB | torch.compile bf16 | 7.182,5 docs/s | 2.028,0 docs/s | 3,54x | 17,7x | 1.181 vs 2.033 MiB |

Estudio M1 de seleccion de datos (modelo denso de 91,3 M, 2.000 M de tokens, 10 ejecuciones):

| Brazo | Seed | Holdout BPB | Clean8 Pile BPB | Pile-Code BPB | Pile-Wiki BPB | Deriv5 BPB | Margin6 | avg_core8 | LAMBADA | BoolQ Pred-Yes% |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| random | 42 | 1,09093 | 1,52791 | 1,6529 | 1,2050 | 1,7635 | +0,02323 | 40,22 % | 29,36 % | 53,2 % |
| dclm | 42 | 1,10443 | 1,48258 | 1,5826 | 1,2058 | 1,6595 | +0,02607 | 40,81 % | 30,80 % | 93,1 % |
| fineweb_edu | 42 | 1,11352 | 1,48183 | 1,5820 | 1,1852 | 1,6501 | +0,02606 | 41,11 % | 29,09 % | 33,6 % |
| fineweb_edu | 137 | 1,11258 | 1,49287 | 1,5940 | 1,2022 | 1,6475 | +0,02796 | 41,31 % | 29,42 % | 94,6 % |
| sentinel_overall | 42 | 1,10944 | 1,47734 | 1,5842 | 1,1859 | 1,6700 | +0,02520 | 41,09 % | 29,59 % | 89,2 % |
| sentinel_reasoning | 42 | 1,10901 | 1,47283 | 1,5688 | 1,2080 | 1,6455 | +0,02695 | 41,27 % | 30,39 % | 89,6 % |
| sentinel_reasoning | 137 | 1,10809 | 1,48977 | 1,5846 | 1,2123 | 1,6617 | +0,02508 | 40,26 % | 29,69 % | 84,4 % |
| sentinel_knowledge | 42 | 1,11199 | 1,46235 | 1,5468 | 1,1924 | 1,6304 | +0,02400 | 40,42 % | 27,11 % | 87,5 % |
| sentinel_knowledge | 137 | 1,11158 | 1,48254 | 1,5619 | 1,2049 | 1,6603 | +0,02335 | 40,74 % | 27,98 % | 81,9 % |
| sentinel_kr_composite | 42 | 1,11009 | 1,47077 | 1,5527 | 1,1994 | 1,6416 | +0,02469 | 41,11 % | 29,17 % | 87,6 % |

Veredicto del autor: no hay separacion agregada entre filtros web a escala 91M/2B (todos los brazos filtrados se situan en 40,3-41,3 % de `avg_core8` con una desviacion estandar de seed de ~0,6 pp), pero `sentinel_knowledge` supera a `fineweb_edu` en -0,0336 BPB en `pile_code` con una tasa de victoria del 86,3 % (t = -16,30, p = 2,0e-41). El autor tambien reporta un AUROC de 0,9840 en High-IQ y una aceleracion de 4,53x frente a ModernBERT-base con K=1.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.459 MiB pico en RTX 3060 12 GB (bf16 eager), 2.212 MiB en V100 (fp16 eager), 1.181 MiB en A100 con `torch.compile`.
- GPU recomendadas: A100-SXM4-40GB (mejor rendimiento, 7.182 docs/s con `torch.compile`), V100-SXM2-16GB (1.601 docs/s), RTX 3060 12GB (760 docs/s).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB y superiores; el consumo de VRAM es inferior a 2,5 GB.
- Opciones de despliegue: inferencia con PyTorch (eager o `torch.compile(dynamic=True)`), CLI y cascada en el repositorio GitHub del autor. No se dispone de informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 760 docs/s en RTX 3060, 1.601 docs/s en V100, 2.808 docs/s en A100 eager y 7.182 docs/s en A100 con `torch.compile`.

## Comparativa con modelos similares

| Modelo | Parametros | Ejes por pasada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentinel-Curator-34M-A19M-C1 | 34,56 M totales / 19,35 M activos | 5 | 768 tokens | 2,04x-3,54x docs/s vs FineWeb-Edu; 10,2x-17,7x ejes/s | Apache-2.0 | Hugging Face |
| FineWeb-Edu 109M | 109,48 M densos | 1 | no disponible | Referencia base | no disponible | Hugging Face |
| ModernBERT-base | no disponible | no disponible | no disponible | Sentinel 4,53x mas rapido con K=1 | no disponible | Hugging Face |
| Sentinel-Curator-222M-A70M-C1 | 222 M / 70 M activos | no disponible | no disponible | Socio de etapa 2 de alta precision | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inspecciona los primeros 3.200 caracteres (768 tokens) de cada documento; el contenido posterior no se evalua.
- No filtra toxicidad, datos personales (PII) ni errores factuales.
- Entrenado exclusivamente en ingles; no hay soporte multilingue.
- En el estudio M1 no se observa separacion agregada entre filtros web a escala 91M/2B; las mejoras dependen del eje y del tipo de contenido.
- El eje `sentinel_knowledge` queda por debajo de `fineweb_edu` en `Margin6`, `avg_core8` y `LAMBADA` en ambas semillas.
- Requiere `custom_code` para cargar el modelo; no es un transformer estandar.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda leer la seccion de uso previsto y limitaciones de la model card.
- No se dispone de informacion sobre sesgos conocidos ni sobre tasas de alucinacion (el modelo no genera texto).
- El modelo tiene 65 descargas y 0 likes en Hugging Face; no hay validacion externa independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/calebt9990/sentinel-curator-34m-a19m-c1
- Modelo base: https://huggingface.co/calebt9990/sentinel-looped-moe-34m-a19m-c1
- Socio de etapa 2: https://huggingface.co/calebt9990/sentinel-curator-222m-a70m-c1
- Dataset de scores FineWeb-10BT: https://huggingface.co/datasets/calebt9990/sentinel-fineweb10bt-scores
- Repositorio GitHub (CLI y cascada): https://github.com/calebtt/sentinel-looped-moe
