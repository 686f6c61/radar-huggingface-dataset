# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-peft

## Resumen

Este modelo es un adaptador LoRA sobre el modelo base Thinking Machines Inkling 2 Mini, publicado por cometadata. Su funcion es extraer metadatos estructurados de financiacion a partir de declaraciones de financiacion y fragmentos de texto academico: identifica financiadores, identificadores de subvencion, esquemas de financiacion y titulos de las ayudas, y devuelve una matriz JSON que agrupa las ayudas por financiador. Resuelve un problema concreto de ingenieria de datos cientificos: la normalizacion y extraccion automatica de agradecimientos de financiacion, que en la literatura aparece en formatos muy dispares y multilingues.

El adaptador se entreno sobre Inkling 2 Mini mediante ajuste supervisado seguido de GRPO (optimizacion de politica con recompensa relativa de grupo) sobre una mezcla multilingue de ejemplos limpios, degradados, contextuales y sinteticos. Cubre 18 idiomas y esta pensado para un caso de uso estrecho y bien definido, no como modelo generico. Es relevante ahora porque demuestra el uso de RL con recompensa mixta para tareas de extraccion estructurada en produccion, con evaluacion publicada por split y por campo.

El adaptador pesa 6.55 GB en FP32, usa rango 64 y alpha 32, y requiere cargar el modelo base en BF16 (unos 53 GB) para fusionarlo en memoria. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer del modelo base Inkling 2 Mini |
| Parametros totales | no disponible (depende del modelo base; el adaptador pesa 6.55 GB en FP32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa un limite de salida de 12.288 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP32; el base se carga en BF16) |
| Idiomas soportados | cs, de, en, es, fr, hu, id, it, ja, ko, nl, pl, pt, ru, sk, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling 2 Mini, un modelo de la familia Inkling de Thinking Machines. Segun los metadatos del adaptador, la base emplea proyecciones de atencion y expertos enrutados (routed experts), lo que indica una arquitectura de mezcla de expertos (MoE). El adaptador LoRA de rango 64 y alpha 32, con dropout cero, cubre las proyecciones de atencion, los expertos enrutados y la cabeza de salida del modelo de lenguaje. El export PEFT preserva los 434 tensores entrenados de origen bit a bit, combinando factores compartidos y expandiendo la dimension de expertos al formato que espera PEFT.

El entrenamiento consistio en ajuste supervisado seguido de GRPO con recompensa mixta sobre un conjunto multilingue que mezcla ejemplos limpios, degradados, contextuales y sinteticos. El adaptador continua el trabajo de un extractor anterior de financiacion del mismo autor. La evaluacion se realizo cargando el adaptador sobre el base original con PEFT 0.22.0, fusionandolo en memoria en BF16 y generando de forma greedy con la plantilla de chat del tokenizador base, esfuerzo de razonamiento cero y un limite de salida de 12.288 tokens.

## Capacidades

- Extraccion estructurada de financiadores, identificadores de subvencion, esquemas de financiacion y titulos de ayudas a partir de declaraciones de financiacion.
- Salida en JSON agrupada por financiador, con identificadores como cadenas que preservan ceros a la izquierda.
- Procesamiento multilingue en 18 idiomas (checo, aleman, ingles, espanol, frances, hungaro, indonesio, italiano, japones, coreano, neerlandes, polaco, portugues, ruso, eslovaco, turco, ucraniano, vietnamita y chino).
- Manejo de texto degradado y de fragmentos con contexto circundante, segun los splits de evaluacion publicados.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` de la plantilla de chat (la evaluacion usa "none").
- Generacion determinista en modo greedy, adecuada para extraccion reproducible.
- No se documentan capacidades de tool calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Normalizacion de agradecimientos en repositorios cientificos: procesar declaraciones de financiacion de articulos para poblar bases de datos de subvenciones, aprovechando la salida JSON agrupada por financiador.
- Enriquecimiento de metadatos en gestores de referencias bibliograficas: extraer identificadores de subvencion y esquemas a partir del texto de los articulos para vincular publicaciones con proyectos financiados.
- Analisis de carteras de financiacion institucional: agregar financiadores y ayudas declaradas en corpus multilingues para informes de dependencia de financiacion.
- Auditoria de cumplimiento de agradecimientos: verificar que las declaraciones de financiacion incluyen los identificadores exigidos por agencias, con salida estructurada verificable.
- Extraccion sobre texto OCR o degradado: el split degraded/test (2.050 filas) demuestra robustez ante ruido, util para documentos escaneados o maquetaciones complejas.
- Procesamiento de pasajes con contexto: el split with_context/test (1.084 filas) cubre casos en los que la declaracion aparece rodeada de texto, habitual en secciones de agradecimientos completas.
- Pipelines de mineria de literatura cientifica: integrar el adaptador como paso de extraccion en flujos ETL que convierten texto libre en registros estructurados de financiacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, como micro-F1 por campo en porcentaje. Las puntuaciones de los campos de ayuda se calculan dentro del financiador correspondiente. Los splits contienen 4.543 filas puntuadas y 3.060 entradas distintas.

Emparejamiento equilibrado (balanced matching):

| Split | Filas | Financiador | ID de ayuda | Esquema | Titulo |
| --- | ---: | ---: | ---: | ---: | ---: |
| degraded/test | 2.050 | 91,96 | 87,74 | 71,48 | 60,43 |
| with_context/test | 1.084 | 91,35 | 89,16 | 76,98 | 68,20 |
| bare/test | 1.109 | 90,97 | 87,15 | 68,38 | 47,90 |
| bare/arxiv_test | 300 | 93,17 | 93,51 | 72,37 | 70,21 |
| Todas las filas | 4.543 | 91,64 | 88,15 | 72,13 | 59,18 |

Emparejamiento permisivo (permissive matching):

| Split | Filas | Financiador | ID de ayuda | Esquema | Titulo |
| --- | ---: | ---: | ---: | ---: | ---: |
| degraded/test | 2.050 | 92,77 | 87,47 | 75,32 | 63,51 |
| with_context/test | 1.084 | 92,08 | 88,91 | 80,45 | 69,35 |
| bare/test | 1.109 | 92,17 | 87,50 | 71,50 | 50,81 |
| bare/arxiv_test | 300 | 94,10 | 91,74 | 73,93 | 72,34 |
| Todas las filas | 4.543 | 92,53 | 87,97 | 75,64 | 61,71 |

Emparejamiento estricto (strict matching): la model card incluye la tabla, pero los datos disponibles se interrumpen tras el split with_context/test, por lo que no se reproducen aqui de forma completa.

## Requisitos de hardware

- El adaptador pesa 6,55 GB en FP32; el modelo base en BF16 requiere aproximadamente 53 GB, mas memoria adicional para el adaptador, la fusion y la generacion.
- El ejemplo de la model card usa `device_map={"": "cuda"}` con una sola GPU y `attn_implementation="eager"` y `experts_implementation="eager"`.
- GPU recomendadas: por el tamano del base en BF16, se necesitan aceleradores de clase profesional (A100 80 GB, H100 80 GB) o configuraciones multi-GPU. No se documenta el uso en GPU de consumo.
- No cabe en GPU de consumo con el base en BF16; no se proporcionan datos de cuantizacion del base para reducir el requisito.
- Opciones de despliegue: Transformers 5.24.1 con PEFT 0.22.0, cargando el base y fusionando el adaptador en memoria. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Notas |
| --- | --- | --- | --- | --- | --- |
| Este adaptador (cometadata sobre Inkling 2 Mini) | Adaptador de 6,55 GB FP32 sobre base | no disponible | Extraccion de financiacion multilingue con GRPO | Apache 2.0 | Evaluacion publicada por split y campo |
| Extractor anterior de cometadata (artifact-data-mix-grpo-mixed-reward) | Adaptador sobre el mismo base | no disponible | Extraccion de financiacion | Apache 2.0 | Predecesor del que aqui se describe |
| Checkpoint fusionado multilingue de cometadata | Modelo fusionado | no disponible | Extraccion de financiacion multilingue | Apache 2.0 | Version fusionada del adaptador |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de proposito especifico: no es un modelo generico y su uso fuera de la extraccion de metadatos de financiacion no esta validado.
- Riesgo de alucinacion en campos estructurados: los identificadores de ayuda y los nombres de financiador pueden generarse de forma incorrecta; conviene validar contra fuentes oficiales.
- El rendimiento en el campo "titulo de la ayuda" es el mas bajo de la evaluacion (59,18 de micro-F1 equilibrado en el conjunto completo), por lo que ese campo requiere revision.
- Dependencia estricta de versiones: Transformers 5.24.1 y PEFT 0.22.0, con comprobacion estricta de pesos del adaptador.
- Requisito de memoria elevado: el base en BF16 ocupa unos 53 GB, lo que limita el despliegue a hardware profesional.
- Cobertura linguistica limitada a los 18 idiomas listados; no se documenta comportamiento en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben verificarse por separado.
- No se documentan sesgos especificos ni resultados de robustez fuera de los splits publicados.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-peft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del base usada: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Dataset de entrenamiento: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual/tree/801a3651ff01129f98bde857129795ec263cde9f
- Extractor anterior: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward
- Checkpoint fusionado multilingue: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual
- Adaptador original de Tinker: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual/tree/bdb3754b3b34457f0e345768091effa9f4ce3d32
