# likelytobelaura/osteo-glimmer-lora

## Resumen

`osteo-glimmer-lora` es una colección de adaptadores LoRA de bajo rango (r=32) entrenados sobre el modelo base Muse-Glimmer-30B, un modelo de lenguaje de 30.000 millones de parámetros. Los desarrolla la usuaria `likelytobelaura` y su propósito es muy específico: rellenar valores faltantes (imputación) en un conjunto de datos multi-ómicos de osteosarcoma publicado abiertamente por Sid Sijbrandij. No se trata de un modelo autónomo, sino de deltas de bajo rango que deben cargarse sobre el modelo base mediante la librería PEFT.

El conjunto de datos cubre once modalidades distintas: scRNA-seq, CITE-seq, RNA masivo, TCR, proteómica DIA y Olink, inmunofluorescencia múltiplex, Xenium, WGS somático, metagenómica, citometría de flujo, HLA y fusiones génicas. El modelo aprende a predecir los valores ocultos de cualquiera de estas modalidades a partir del contexto restante, devolviendo un objeto JSON que mapea cada ítem ausente con su valor estimado.

Es relevante porque aplica un LLM de gran escala a un problema de bioinformática clínica con datos reales de un solo paciente, e incluye un conjunto inusualmente completo de experimentos de validación (leave-one-type-out, snapshots cruzados, análisis de interpretabilidad). Los adaptadores son de uso exclusivamente investigador y no están pensados para decisiones clínicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (low-rank adaptation) sobre transformer decoder-only (Muse-Glimmer-30B) |
| Parámetros totales | no disponible (adaptadores de ~840 MB cada uno; el modelo base tiene 30B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 6.144 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (entrenado en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` por carpeta) |

## Arquitectura y entrenamiento

Cada adaptador es un LoRA con r=32, α=64 y dropout 0, aplicado sobre las proyecciones q/k/v/o/gate/up/down del modelo de lenguaje de Muse-Glimmer-30B. No se modifica el modelo base: los adaptadores se cargan con `PeftModel.from_pretrained` pasando la carpeta correspondiente como `subfolder`. Cada carpeta incluye el tokenizador original de Muse-Glimmer-30B sin cambios.

El entrenamiento de las ejecuciones `lomo740_*` usa learning rate 1e-4 con schedule coseno durante 740 pasos, precisión bf16, longitud máxima de 6.144 tokens, pérdida solo sobre la completación (completion-only loss) y semilla 42, distribuido en 8 GPUs H200. El adaptador `sid_full` se planificó como una época completa (1.478 pasos) pero se detuvo al 50 % (paso 739), conservando el estado del optimizador, scheduler y RNG en `checkpoint-739/` para poder reanudarlo. El adaptador `lomo740_all` es la versión completada equivalente y se recomienda como adaptador de propósito general. El conjunto de entrenamiento completo consta de 11.824 filas.

La innovación metodológica principal no está en la arquitectura, sino en el diseño experimental: se entrenan adaptadores leave-one-type-out (excluyendo una modalidad cada vez) para medir la capacidad de generalización entre tipos de datos, y se añaden snapshots cruzados (`xtype/lomo740_all_snap`) que continúan el entrenamiento sobre las 5.904 filas no vistas, reconstruidas como snapshots multi-ensayo de "paciente en el timepoint X". También se incluye un análisis de interpretabilidad sobre una neurona MLP concreta (capa 36, índice 15557) que se activa fuera de la metagenómica.

## Capacidades

- Imputación de valores ausentes en datos multi-ómicos de osteosarcoma: el modelo devuelve un objeto JSON que mapea el número de cada ítem faltante con su valor predicho.
- Cobertura de once modalidades: scRNA-seq, CITE-seq, RNA masivo, TCR, proteómica DIA, Olink, inmunofluorescencia múltiplex, Xenium, WGS somático, metagenómica (MetaPhlAn), citometría de flujo, HLA y fusiones génicas.
- Generalización entre modalidades mediante los adaptadores leave-one-type-out, que permiten estimar el rendimiento cuando falta un tipo de dato completo.
- Razonamiento multi-ensayo a través de los snapshots cruzados, que reformulan los datos como descripciones de paciente en un timepoint concreto.
- Interpretabilidad interna: análisis de activaciones de neuronas MLP específicas para estudiar qué representaciones aprende el modelo.
- No soporta tool calling, function calling, visión ni audio de forma nativa; sus capacidades se limitan a la tarea de imputación descrita.

## Casos de uso

- Imputación de proteómica Olink faltante: cargando el adaptador `lomo740_olink`, el modelo predice valores de Olink a partir del resto de modalidades disponibles del mismo paciente, útil cuando un ensayo no se pudo realizar.
- Reconstrucción de datos de citometría de flujo: el adaptador `lomo740_flow` permite estimar poblaciones celulares cuando la citometría no está disponible, apoyándose en scRNA-seq y CITE-seq como contexto.
- Estimación de expresión de RNA masivo: `lomo740_rna` predice valores de RNA masivo a partir de datos de single-cell y proteómica, útil para armonizar cohortes con protocolos heterogéneos.
- Predicción de repertorio TCR: `lomo740_tcr` infiere métricas del repertorio de receptores de células T cuando no se secuenció, a partir de datos inmunológicos y transcriptómicos.
- Imputación de datos espaciales Xenium: `lomo740_xenium` estima la expresión espacial cuando solo se dispone de datos disociados, permitiendo comparar muestras con distintas tecnologías.
- Perfilado metagenómico: `lomo740_mpa` predice la composición del microbioma (MetaPhlAn) a partir de datos del huésped, útil en estudios donde no se secuenció el metagenoma.
- Investigación en representaciones biológicas: el análisis de la neurona de la capa 36 permite estudiar cómo el modelo codifica conceptos de microbioma y si se transfieren a otras modalidades, como base para trabajos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a ficheros del repositorio de GitHub (`06_heldout_experiments/lomo_scores.json`, `06_heldout_experiments/osteo_results_lomo/offtarget_scores.json` y `14_crosstype_snapshots/`) que contienen las puntuaciones de hold-out y off-target, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los adaptadores pesan ~840 MB cada uno, pero requieren cargar el modelo base Muse-Glimmer-30B en bf16, lo que implica del orden de 60 GB de VRAM solo para los pesos del modelo, más el overhead de activaciones.
- GPU recomendadas: el entrenamiento se realizó en 8×H200. Para inferencia se necesita al menos una GPU con suficiente memoria para el modelo base de 30B en bf16 (A100 80 GB, H100 80 GB o H200).
- GPU de consumo: no cabe en GPUs de consumo habituales (RTX 4090 de 24 GB) sin cuantización del modelo base, que no está documentada en la información disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` (el método documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de imputación multi-ómica basados en LLM con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Entrenado sobre los datos de salud de un único paciente (Sid Sijbrandij), publicados de forma abierta; la generalización a otras cohortes o pacientes no está validada.
- Uso exclusivamente investigador; no debe emplearse para decisiones clínicas.
- El adaptador `sid_full` está incompleto (detenido al 50 %, paso 739 de 1.478); para uso general se recomienda `lomo740_all`.
- Los adaptadores `smoke_sid`, `smoke_resume8` y `smoke_all` son pruebas de pipeline de 8 a 20 pasos y no deben usarse.
- No son modelos autónomos: requieren el modelo base Muse-Glimmer-30B, cuya disponibilidad y licencia (Apache 2.0) condicionan su uso.
- Riesgo de alucinación inherente a los modelos de lenguaje: las imputaciones son predicciones estadísticas, no mediciones reales.
- No se documentan sesgos específicos, limitaciones idiomáticas ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio ocupa 15,2 GB, lo que puede dificultar su descarga y almacenamiento en entornos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/likelytobelaura/osteo-glimmer-lora
- Repositorio GitHub (código, inventario de datos, baselines y puntuaciones): https://github.com/likelytobelaura/biohack
- Conjunto de datos de osteosarcoma de Sid Sijbrandij: `s3://sid-sijbrandij-osteosarc-dataset`
- Ficheros de entrenamiento y prompts: `11_modal_osteo_data/train/sid_full.jsonl` y `11_modal_osteo_data/prompts/baseline.jsonl` (en el repositorio de GitHub)
- Resultados de hold-out: `06_heldout_experiments/lomo_scores.json` y `06_heldout_experiments/osteo_results_lomo/offtarget_scores.json` (en el repositorio de GitHub)
- Resultados de snapshots cruzados: `14_crosstype_snapshots/` (en el repositorio de GitHub)
