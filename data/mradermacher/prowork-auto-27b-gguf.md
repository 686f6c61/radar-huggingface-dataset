# mradermacher/ProWork-Auto-27B-GGUF

## Resumen

ProWork-Auto-27B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo ProWork-Auto-27B, desarrollado por aibuildai-inc y cuantizado por mradermacher. Se trata de un modelo de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) orientado a tareas de agente, trabajo de conocimiento (knowledge work), uso de herramientas (tool use) y automatizacion de flujos de trabajo, segun las etiquetas declaradas en el repositorio.

El modelo base esta publicado bajo licencia Apache 2.0 y esta etiquetado como conversacional y compatible con endpoints. La model card del repositorio GGUF no incluye informacion sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que esos apartados se documentan como no disponibles.

La relevancia de esta publicacion radica en que ofrece 13 variantes de cuantizacion estatica (desde Q2_K de 11,4 GB hasta Q8_0 de 29,2 GB) mas dos ficheros mmproj para suplemento multimodal, lo que permite desplegar un modelo de 27B en hardware de consumo y en entornos de servidor con llama.cpp u otros runtimes compatibles con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, detalles no publicados) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

No se dispone de informacion publicada en el repositorio sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones de embedding o si emplea mezcla de expertos). Los metadatos del Hub indican que el modelo base es aibuildai-inc/ProWork-Auto-27B, con 27.320.697.856 parametros totales, y que el pipeline es conversacional.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica adicional del repositorio es que las cuantizaciones son estaticas (convert_type: hf, quantize_version: 2, output_tensor_quantised: 1) y que no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. Se incluyen ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere soporte de entrada multimodal en el modelo base, aunque no se detalla el tipo de modalidad.

## Capacidades

- Generacion de texto conversacional en ingles.
- Orientado a tareas de agente (tag `agent`).
- Uso de herramientas y function calling (tag `tool-use`).
- Automatizacion de flujos de trabajo (tag `workflow-automation`).
- Tareas de trabajo de conocimiento (tag `knowledge-work`).
- Soporte multimodal mediante los ficheros mmproj incluidos (tipo de modalidad no especificado).
- Compatible con endpoints (tag `endpoints_compatible`).
- Razonamiento multi-paso y agentes: implicito por las etiquetas, sin detalles tecnicos publicados.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Automatizacion de flujos de trabajo empresariales: el modelo esta etiquetado especificamente para workflow-automation, por lo que puede orquestar secuencias de acciones encadenadas con llamadas a herramientas en pipelines internos.
- Agentes de uso de herramientas (tool use): integrable como cerebro de un agente que invoca APIs, consulta bases de datos o ejecuta funciones externas mediante function calling.
- Asistentes de trabajo de conocimiento: redaccion, resumen y analisis de documentos en ingles dentro de flujos de productividad (correo, informes, actas).
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB) permiten ejecutar el modelo en GPUs de 24 GB (RTX 4090) o en configuraciones con RAM del sistema mediante llama.cpp.
- Servidores de inferencia ligeros: las variantes Q5_K_M (19,8 GB) y Q6_K (22,6 GB) ofrecen mayor calidad para entornos con GPUs de 24-32 GB; Q8_0 (29,2 GB) para GPUs de 40 GB o superiores.
- Procesamiento multimodal: los ficheros mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permiten incorporar entrada multimodal en runtimes compatibles con llama.cpp.
- Evaluacion y prototipado rapido: la variante Q2_K (11,4 GB) permite probar el modelo en GPUs de 12-16 GB antes de escalar a cuantizaciones de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~11,4 GB
  - Q3_K_S: ~12,4 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~15,1 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_S: ~16,0 GB (recomendado por el autor: rapido)
  - Q4_K_M: ~17,1 GB (recomendado por el autor: rapido)
  - Q5_K_S: ~19,1 GB
  - Q5_K_M: ~19,8 GB
  - Q6_K: ~22,6 GB (muy buena calidad)
  - Q8_0: ~29,2 GB (mejor calidad)
  - mmproj-Q8_0: ~0,7 GB adicional; mmproj-f16: ~1,0 GB adicional
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; A100 40 GB o H100 para Q8_0; GPUs de 12-16 GB para Q2_K y Q3_K_S.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con Q4_K_M/Q5_K_M/Q6_K y en GPUs de 16 GB con Q3_K_L o IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion suficiente para compararlo con alternativas concretas de la misma categoria (modelos de ~27B orientados a agentes y tool use). Los datos objetivos disponibles se limitan a parametros y cuantizaciones.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ProWork-Auto-27B-GGUF | 27,3B | no disponible | apache-2.0 | GGUF | 13 cuantizaciones, etiquetado agent/tool-use |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no se identifican modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks publicados no se puede estimar su fiabilidad en tareas factuales.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con ventanas largas.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q6_K/Q8_0 para maxima calidad.
- No habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion; el autor indica que podrian no aparecer.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base aibuildai-inc/ProWork-Auto-27B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El tamano total del repositorio (192,6 GB) incluye todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProWork-Auto-27B-GGUF
- Modelo base: https://huggingface.co/aibuildai-inc/ProWork-Auto-27B
- Vista general y lista de descargas: https://hf.tst.eu/model#ProWork-Auto-27B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
