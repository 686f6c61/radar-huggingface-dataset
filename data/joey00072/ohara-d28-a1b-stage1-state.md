# joey00072/ohara-d28-a1b-stage1-state

## Resumen

`joey00072/ohara-d28-a1b-stage1-state` no es un modelo listo para inferencia, sino un conjunto de estados de entrenamiento reanudables (checkpoints completos con pesos, optimizador, RNG y posición del data loader) de una ejecución de preentrenamiento del proyecto ohara. El autor es joey00072 y el repositorio alberga cuatro checkpoints del run `d28-a1b-stage1`, identificado en el nombre como un modelo de aproximadamente 28 mil millones de parámetros totales con 1,1 mil millones activos, lo que sugiere una arquitectura de mezcla de expertos (MoE). El checkpoint final (`step_00042385`) corresponde a 299.996.282.880 tokens procesados, es decir, unos 300 mil millones de tokens de entrenamiento.

El interés de este repositorio es fundamentalmente de investigación y de ingeniería de entrenamiento: permite reanudar exactamente una tirada de preentrenamiento en otro clúster, con verificación de integridad por sha256 y re-sharding automático de DCP al cargar. No incluye los datos de entrenamiento (los shards de tokens no están en el repo), pero sí el manifiesto que describe su composición: una mezcla de dclm, fineweb_edu, arxiv, pes2o, wikipedia, stackexchange, books, stack_edu, code_web, finemath, megamath_web_pro, dolmino y pdfs, entre otros.

La relevancia ahora es que expone públicamente no solo pesos, sino el estado completo de optimizador con momento de Muon, sesgos del router y posición del data loader, algo poco habitual en releases abiertos. El tamaño del repositorio, 865,3 GB, refleja que cada checkpoint ocupa unos 216,3 GB, y la política de retención conserva solo los tres checkpoints completos más recientes más los hitos fijados (pinned).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura del nombre del modelo (d28-a1b); detalles no disponibles |
| Parametros totales | Aproximadamente 28 mil millones (inferido de "d28") |
| Parametros activos | Aproximadamente 1,1 mil millones (inferido de "a1b") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen estados de entrenamiento en precision de entrenamiento, no cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Shards DCP (Distributed Checkpoint) de PyTorch, con estado de modelo y de optimizador; no se ofrecen safetensors ni GGUF en este repositorio |
| Tamano del repositorio | 865,3 GB |
| Checkpoints incluidos | step_00029669 (pinned, pre_decay), step_00038880, step_00041197, step_00042385 (100 %) |
| Tokens del checkpoint final | 299.996.282.880 |
| Optimizador | Muon (se conserva el momento en el estado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la nomenclatura del run y de la mención explícita de Muon como optimizador y de un sesgo de router que forma parte del estado del modelo, lo que confirma una arquitectura de mezcla de expertos con enrutamiento aprendido. El tamaño declarado en el nombre, d28-a1b, apunta a unos 28 mil millones de parámetros totales con 1,1 mil millones activos por token, un régimen de MoE de alta dispersión. No se detallan número de capas, dimensión oculta, número de expertos ni estrategia de atención.

El entrenamiento se organiza en etapas: el checkpoint `step_00029669` está marcado como `pre_decay` y fijado, lo que indica que precede a la fase de decaimiento de la tasa de aprendizaje, y el checkpoint `step_00042385` está marcado como `100pct`, es decir, el final de la etapa 1 con 300 mil millones de tokens vistos. La mezcla de datos cubre web (dclm, fineweb_edu, code_web), científico y académico (arxiv, pes2o, pdfs), matemáticas (finemath, finemath_4plus, megamath_web_pro), código (stack_edu), conocimiento enciclopédico y de comunidad (wiki, stackexchange, books) y datos de instrucción (dolmino). No se mencionan fases de RLHF, DPO ni ajuste instructivo en esta etapa.

La innovación técnica destacable no está en el modelo sino en el formato de publicación: cada carpeta `checkpoints/step_NNNNNNNN/` contiene `state/` (shards DCP de modelo y optimizador, RNG por rango, `trainer.json` con paso, tokens y posición del data loader) y `run/` (configuración del modelo y del entrenamiento, manifiesto de datos, código congelado en `code.tar.gz`, comando de lanzamiento y logs). Un checkpoint solo se considera completo cuando existe `COMPLETE.json`, escrito en último lugar, con tamaños y sha256 de cada fichero.

## Capacidades

- No es un modelo para inferencia directa: el repositorio contiene estados de entrenamiento, no un artefacto listo para generar texto.
- Reanudación exacta de preentrenamiento: el estado incluye pesos, optimizador con momento de Muon, sesgos del router, RNG por rango y posición del data loader.
- Re-sharding en carga: DCP redistribuye los shards, por lo que cualquier tamaño de mundo es válido, manteniendo `batch.batch_tokens` y `batch.seq_len` y ajustando `batch.micro_batch` para conservar el producto rangos × micro_batch.
- Verificación de integridad: el script de descarga comprueba tamaños y sha256 contra `COMPLETE.json`.
- Portabilidad entre clústeres: el manifiesto de datos permite apuntar a una raíz de tokens distinta con `--data-root`.
- Selección de checkpoint por paso: `--step latest`, `--step pre_decay` o `--step N`.
- Capacidades del modelo subyacente (generación, razonamiento, código, matemáticas, multilingüismo, tool calling): no disponibles en la información proporcionada.

## Casos de uso

- Reanudación de preentrenamiento en otro clúster: descargar el checkpoint con `hf_fetch_checkpoint.py`, verificar sha256 y relanzar con `checkpoint.resume=auto`; el estado del optimizador y la posición del loader permiten continuar sin repetir tokens.
- Estudio de la fase de decaimiento: comparar el checkpoint `pre_decay` (209.993.859.072 tokens) con el `100pct` (299.996.282.880 tokens) para analizar el efecto del decaimiento de la tasa de aprendizaje sobre los pesos.
- Investigación sobre optimizadores: al conservarse el momento de Muon, es posible inspeccionar la dinámica del optimizador y reproducir experimentos de ajuste del mismo.
- Análisis de mezcla de datos: el manifiesto permite auditar qué fuentes y en qué proporción alimentaron el run, útil para estudios de ablación de datos.
- Reproducibilidad de código: `code.tar.gz` congela la versión exacta del código de entrenamiento, lo que facilita replicar el pipeline desde el repositorio ohara.
- Extracción de pesos para evaluación: convertir los shards DCP a safetensors y evaluar el modelo base en tareas de validación, aunque este flujo no está documentado en el repositorio.
- Formación de equipos de entrenamiento: servir como ejemplo de estructura de checkpoint resumible con integridad verificable para proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 865,3 GB para el repositorio completo; cada checkpoint ocupa 216,3 GB, por lo que se necesita espacio libre equivalente al número de checkpoints que se descarguen.
- Memoria para carga de estado: al tratarse de un MoE de unos 28 mil millones de parámetros con estado de optimizador, la carga completa en memoria distribuida requiere agregar la memoria de pesos más el momento de Muon; el tamaño exacto no está publicado.
- GPU recomendadas: no disponible; el entrenamiento de un MoE de este tamaño sugiere clústeres multi-GPU, pero la model card no especifica modelos concretos.
- GPU de consumo: no aplicable para el estado completo de entrenamiento; la inferencia del modelo base, si se extrajeran los pesos, dependería de la cuantización, que no está disponible.
- Opciones de despliegue: el flujo documentado es el script `scripts/launch/hf_fetch_checkpoint.py` del repositorio ohara con `uv sync`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ohara-d28-a1b-stage1-state | ~28 B (inferido) | ~1,1 B (inferido) | no disponible | no disponible | Estado de entrenamiento en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa fiable con otros modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo utilizable directamente: contiene estados de entrenamiento, no un artefacto de inferencia con tokenizador, plantilla de chat o pesos en safetensors.
- Los datos de entrenamiento no están incluidos; sin acceso a los shards de tokens en la ruta original o una copia equivalente, la reanudación no es posible.
- La restauración de RNG solo es válida con el mismo tamaño de mundo; en otro tamaño se pierde la reproducibilidad exacta de la aleatoriedad.
- La retención agresiva (solo tres checkpoints completos más los fijados) implica que checkpoints intermedios pueden desaparecer del repositorio.
- La licencia no está declarada, por lo que no puede asumirse uso comercial ni redistribución.
- Los idiomas soportados no están documentados; la mezcla de datos sugiere predominio de inglés y código, pero no se confirma.
- No hay información sobre sesgos, alucinación ni evaluación de seguridad, al tratarse de una etapa de preentrenamiento sin ajuste.
- El tamaño del repositorio y la ausencia de cuantizaciones hacen inviable su uso en hardware de consumo.
- El nombre del run sugiere 28 B totales y 1,1 B activos, pero esta cifra es una inferencia a partir de la nomenclatura y no una especificación confirmada por el autor.

## Enlaces

- Repositorio de estados de entrenamiento: https://huggingface.co/joey00072/ohara-d28-a1b-stage1-state
- Exportación solo de pesos: https://huggingface.co/joey00072/ohara-d28-a1b-stage1
- Repositorio de código ohara: https://github.com/joey00072/ohara
