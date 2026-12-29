# HJ-AILAB/Muse-Glimmer-1.5-30B-WSP-cal

## Resumen

Muse-Glimmer-1.5-30B-WSP-cal es un checkpoint derivado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por HJ-AILAB bajo licencia Apache 2.0. Se trata de una variante calibrada obtenida mediante tecnicas de edicion de pesos (*weight editing*) y comparacion de diferencias entre modelos (*model diffing*), orientada a investigacion sobre interpretabilidad y modificacion controlada de parametros. El modelo conserva la naturaleza image-text-to-text del checkpoint base y se distribuye en formato safetensors compatible con la libreria transformers.

Con 29.776.626.688 parametros totales y un tamano de repositorio de 65,9 GB, el checkpoint pesa practicamente el doble de lo que corresponderia a pesos en precision bf16/fp16 (unos 59,5 GB), lo que resulta coherente con pesos en fp32 o con artefactos adicionales de calibracion incluidos en el repositorio. El acceso esta restringido (gated) en Hugging Face y exige aceptar las condiciones de uso antes de la descarga.

Su relevancia es acotada pero clara para el nicho de investigacion en edicion de modelos: publica un punto de referencia reproducible que muestra como una calibracion especifica sobre el modelo base modifica el comportamiento sin reentrenar el modelo desde cero, con licencia permisiva Apache 2.0 y trazabilidad explicita del checkpoint del que parte (`meta-models/Muse-Glimmer-1.5-30B`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `muse_glimmer`, multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 (~29,8 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (finetune/derivado) |
| Libreria | transformers |
| Pipeline | text-generation (tags tambien `image-text-to-text`) |
| Acceso | Restringido (gated), requiere aceptacion previa |
| Tamano del repositorio | 65,9 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni la del checkpoint calibrado: no se especifica si se trata de un transformer denso, MoE o un hibrido, ni el mecanismo de atencion o la longitud de contexto. Los metadatos del Hub etiquetan el checkpoint con la arquitectura `muse_glimmer` y con la tarea `image-text-to-text`, lo que indica que el modelo base admite entradas de imagen y texto y produce texto.

La contribucion especifica de HJ-AILAB es el sufijo `WSP-cal`, que corresponde a un proceso de edicion de pesos con calibracion. Segun los tags del repositorio (`weight-editing`, `model-diffing`, `research`), el proceso consistio en comparar los pesos del modelo base `meta-models/Muse-Glimmer-1.5-30B` con una variante modificada para derivar y calibrar una edicion concreta de parametros. No se publican detalles del corpus de calibracion, el numero de tokens empleados, la composicion de los datos, ni si hubo etapas de RLHF, DPO u otra optimizacion adicional. Tampoco se indica si el checkpoint resultante mantiene intacta la torre de vision del modelo base.

## Capacidades

- Generacion de texto conversacional en modo texto a texto (`text-generation`), heredada del checkpoint base.
- Procesamiento multimodal imagen-texto a texto (`image-text-to-text`), segun los tags del Hub.
- Comportamiento de modelo conversacional, segun el tag `conversational`.
- Punto de partida para investigacion en edicion de pesos y analisis de diferencias entre modelos (model diffing).
- Compatible con endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, modo pensamiento, agentes, capacidades de audio ni soporte multilingue especifico.

## Casos de uso

- Investigacion en edicion de pesos: comparar el estado `WSP-cal` con el modelo base `meta-models/Muse-Glimmer-1.5-30B` para aislar el efecto de la calibracion sobre los parametros y sobre el comportamiento en tareas concretas.
- Analisis de model diffing en pipelines de laboratorio: calcular la diferencia elemento a elemento entre weights del base y del checkpoint calibrado para localizar subconjuntos de parametros afectados y estudiar mecanismos internos.
- Estudio de robustez tras edicion: medir desviaciones de rendimiento entre base y calibrado sobre un conjunto de evaluacion fijo, con la ventaja de disponer de ambos checkpoints bajo el mismo linaje declarado.
- Base para experimentos de alineacion o control de comportamiento: usar el checkpoint calibrado como punto inicial de ajuste fino o de tecnicas de edicion posteriores en entornos de investigacion reproducibles.
- Referencia de reproducibilidad: al estar bajo Apache 2.0 y publicarse en el Hub con trazabilidad del modelo base, sirve como snapshot versionado para comparar con futuras iteraciones de calibracion del mismo linaje.
- Despliegue experimental con la libreria transformers: cargar el checkpoint con la clase correspondiente y ejecutar inferencia local sobre entrada texto y, si la torre de vision se conserva, sobre pares imagen-texto, para validar calidad antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~29,8 mil millones de parametros, el checkpoint en bf16/fp16 requiere del orden de 59-60 GB de VRAM solo para pesos; el repositorio ocupa 65,9 GB en disco, lo que sugiere pesos en fp32 o artefactos adicionales de calibracion.
- GPU recomendadas: para bf16 completo se recomendarian GPUs de 80 GB (A100 80GB, H100 80GB) o configuraciones multi-GPU; con 65,9 GB de repo, una unica GPU de 80 GB apenas deja margen para cache KV y activaciones, por lo que en la practica convendria tensor parallel o cuantizacion.
- Consumer GPU: cabe en RTX 4090 (24 GB) y en GPUs de 32-48 GB unicamente con cuantizacion agresiva y, probablemente, con offload a CPU; el propio repositorio no incluye variantes cuantizadas (no hay GGUF ni GPTQ publicados).
- Opciones de despliegue: `transformers` como libreria de referencia (unica documentada en los tags); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura `muse_glimmer`.
- Latencia y throughput: no disponibles; no se ha publicado informacion de rendimiento ni de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| HJ-AILAB/Muse-Glimmer-1.5-30B-WSP-cal | 29,8 mil millones | no disponible | Apache 2.0 | Restringido (gated) | Variante calibrada derivada del base; orientada a investigacion |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva; referencia directa de comparacion |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ningun analisis de sesgos para este checkpoint ni para su modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; el modelo es de 29,8 mil millones de parametros y no se reporta tasa de alucinacion ni evaluacion de factibilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no estan disponibles, por lo que no se puede garantizar el rendimiento en contextos largos ni en castellano.
- Restricciones de licencia: la licencia declarada es Apache 2.0, permisiva para uso comercial, pero el acceso al repositorio es restringido y requiere aceptar condiciones; la advertencia sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuyas condiciones no se detallan, debe verificarse antes de cualquier despliegue comercial.
- Caveat de produccion: es un checkpoint calibrado de investigacion (`research`), sin benchmarks, sin cuantizaciones publicadas y sin informacion sobre latencia; no se recomienda su uso en produccion sin una evaluacion propia y sin validar que la edicion de pesos no ha degradado capacidades del modelo base.
- Trazabilidad: la edicion `WSP-cal` procede de un proceso de edicion de pesos y model diffing cuyos hiperparametros y datos de calibracion no se publican, lo que dificulta auditar exactamente que ha cambiado respecto al modelo base.
- Tamano y consumo: 65,9 GB de repositorio exigen tiempo de descarga y almacenamiento considerables y empujan el checkpoint hacia entornos con GPUs de gran capacidad o con cuantizacion.
- No se indican mecanismos de tool calling ni de agentes; no asumir su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HJ-AILAB/Muse-Glimmer-1.5-30B-WSP-cal
- Modelo base referenciado en los metadatos: `meta-models/Muse-Glimmer-1.5-30B` (no se proporciono URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
