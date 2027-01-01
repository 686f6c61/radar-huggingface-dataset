# mulbio/shared-latent-v1

## Resumen

`mulbio/shared-latent-v1` es un checkpoint preentrenado del modelo `SharedLatentSpace`, desarrollado por el proyecto de codigo abierto `mulbio`. Se trata de un world model multimodal biomedico que proyecta imagenes medicas 2D y 3D, secuenciacion genomica completa, registros de historia clinica electronica (EHR) longitudinales y notas clinicas sobre una variedad de paciente compartida y de tiempo continuo.

El checkpoint corresponde a la etapa 2 (`latent_space`) del pipeline de `mulbio` y es un componente de extraccion de caracteristicas que alinea representaciones entre modalidades mediante un puente de pares entre modalidades. Con 37.891 parametros y 25 tensores en float32, el modelo es extremadamente pequeno: actua como capa de fusion y proyeccion a un espacio latente comun de dimension 64 para cada modalidad (EHR, genomica, imagen y espacio compartido).

Su relevancia actual radica en que propone una arquitectura de tipo JEPA (Joint Embedding Predictive Architecture) aplicada a datos biomedicos heterogeneos, con distribucion en safetensors sin pickle, y con una declaracion explicita de gobernanza de datos: el repositorio contiene unicamente pesos y metadatos de configuracion, sin datos de participantes. Esta pensado exclusivamente para investigacion y benchmarking metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `SharedLatentSpace` (familia JEPA, proyeccion a espacio latente compartido) |
| Parametros totales | 37.891 (25 tensores, float32) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` y `stage2_fusion_adapters.safetensors`) |

Dimensiones internas declaradas en la model card: `ehr_dim` = 64, `genomic_dim` = 64, `imaging_dim` = 64 y `shared_dim` = 64.

## Arquitectura y entrenamiento

El modelo implementa la arquitectura `SharedLatentSpace` dentro de `mulbio` (version `0.1.8`, commit `55028ae`), un framework de world model biomedico multimodal. El checkpoint pertenece a la etapa 2 del pipeline (`latent_space`), que trabaja sobre representaciones ya codificadas de cada modalidad y las proyecta a un espacio latente compartido de 64 dimensiones. La model card lo etiqueta como JEPA y lo orienta a `feature-extraction`.

Junto con los pesos del modelo, el repositorio incluye `stage2_fusion_adapters.safetensors`, que contiene los pesos del bloque `ModalityFusionBlock` de etapa 2 y adaptadores residuales por modalidad, serializados sin pickle. El entrenamiento se realizo con cohortes de alineamiento cross-modal mediante un puente de pares entre modalidades. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas y proyeccion a un espacio latente compartido para imagenes medicas 2D y 3D, genomica completa, EHR longitudinal estructurado y notas clinicas.
- Alineamiento cross-modal: mapeo de distintas modalidades sobre una variedad de paciente comun de tiempo continuo.
- Fusion de modalidades mediante `ModalityFusionBlock` y adaptadores residuales por modalidad.
- Generacion de texto, razonamiento, codigo o matematicas: no disponible; el pipeline declarado es `feature-extraction`, no generacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: alineamiento de espacio latente comun entre modalidades biomedicas heterogeneas.

## Casos de uso

- Benchmarking metodologico de representaciones biomedicas: usar el checkpoint como linea base para comparar estrategias de fusion cross-modal sobre imagenes, genomica y EHR proyectadas a un espacio comun de 64 dimensiones.
- Investigacion en world models biomedicos: integrar el checkpoint en experimentos de modelado predictivo de trayectorias de paciente sobre una variedad latente de tiempo continuo.
- Desarrollo de pipelines de feature extraction multimodales: emplear `stage2_fusion_adapters.safetensors` para obtener embeddings alineados de modalidades distintas en un unico vector de 64 dimensiones.
- Prototipado de sistemas de recuperacion cross-modal: usar las proyecciones al espacio compartido para buscar pacientes o registros similares entre modalidades.
- Validacion reproducible de investigacion: al distribuirse en safetensors sin pickle y con configuracion saneada, es adecuado para replicar experimentos en entornos de investigacion con requisitos estrictos de serializacion segura.
- Educacion y formacion en IA biomedica: servir de ejemplo compacto y auditable de una arquitectura JEPA con fusion de modalidades, con solo 25 tensores y 37.891 parametros.
- Integracion en estudios de alineamiento de datos clinicos heterogeneos: usar los adaptadores residuales por modalidad para experimentar con combinaciones de EHR, genomica e imagen sin tocar los codificadores base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 37.891 parametros en float32 el peso total de los tensores es del orden de decenas de kilobytes, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible. Por el tamano declarado y la carga en `device="cpu"` que muestra la model card, la inferencia en CPU es viable.
- Cabe en GPU consumer: no disponible de forma verificada; el ejemplo de uso de la model card emplea CPU.
- Opciones de despliegue: carga mediante `mulbio.hub.load_pretrained` (libreria `mulbio`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulbio/shared-latent-v1` | 37.891 (25 tensores) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face + GitHub (`mulbio`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion y benchmarking metodologico; no esta aprobado para diagnostico clinico.
- El recuento de parametros (37.891, 25 tensores) no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de el.
- El repositorio declara un tamano de 0.0 GB, coherente con un checkpoint minusculo, pero no se documenta su comportamiento efectivo.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad de las representaciones ni de la alineacion cross-modal.
- Idiomas soportados no disponibles; el modelo es de extraccion de caracteristicas, no de generacion de texto.
- Capacidades de tool calling, agentes y razonamiento multi-paso no disponibles.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada; al operar sobre representaciones biomedicas, cualquier uso en produccion clinica requeriria validacion externa.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero la restriccion de uso clinico es una advertencia del autor, no una clausula de licencia.
- Modelo creado el 2027-01-01 con 0 descargas y 0 likes en el momento de la consulta.
- Depende de la libreria `mulbio` (version `0.1.8`, commit `55028ae`) para su carga.

## Enlaces

- Hugging Face: https://huggingface.co/mulbio/shared-latent-v1
- Repositorio GitHub de `mulbio`: https://github.com/mleming/mulbio
