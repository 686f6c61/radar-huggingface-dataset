# intellics/kabuken-v4-ja-fin

## Resumen

kabuken-v4-ja-fin es un modelo de extraccion de caracteristicas (feature-extraction) especializado en texto financiero japones, desarrollado por intellics. Su proposito es generar representaciones vectoriales de documentos financieros japoneses, con enfasis en ficheros EDINET y datos XBRL, para su uso en sistemas de recuperacion (retrieval) y busqueda semantica sobre informacion corporativa regulada. El modelo soporta japones e ingles y se distribuye en formato ONNX, con un tamano de repositorio de aproximadamente 0,3 GB.

La relevancia del modelo reside en su nicho: el tratamiento de informes financieros japoneses publicados a traves de EDINET, un dominio con vocabulario tecnico, estructura XBRL y terminologia contable especifica que los modelos de embeddings generalistas suelen representar de forma suboptima. Al estar orientado a retrieval, encaja en pipelines de busqueda documental, RAG sobre informes anuales y sistemas de analisis financiero automatizado.

El acceso al modelo esta restringido (gated): es necesario aceptar las condiciones de la licencia kabuken-model-license-v1 en Hugging Face antes de poder descargar los pesos. La informacion publica disponible no detalla la arquitectura interna, el numero de parametros ni los datos de entrenamiento, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | kabuken-model-license-v1 (acceso restringido, gated) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. El pipeline declarado es feature-extraction y el formato de pesos es ONNX, lo que indica que el modelo esta preparado para inferencia mediante runtime ONNX (por ejemplo, ONNX Runtime) en lugar de frameworks de pesos nativos como safetensors o GGUF. El tamano del repositorio (0,3 GB) sugiere un modelo de escala moderada, pero no permite inferir el numero de parametros ni la arquitectura con rigor.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. Los tags del repositorio (edinet, xbrl, finance, retrieval) indican que el entrenamiento o el ajuste se ha orientado a documentos financieros japoneses y a tareas de recuperacion de informacion, pero no se especifican detalles metodologicos.

## Capacidades

- Generacion de embeddings para extraccion de caracteristicas sobre texto financiero en japones e ingles.
- Representacion de documentos financieros japoneses, con soporte declarado para contenido EDINET y XBRL.
- Recuperacion de informacion (retrieval) y busqueda semantica sobre corpus financieros.
- Integracion en pipelines de RAG (generacion aumentada por recuperacion) como componente de indexacion y recuperacion.
- Ejecucion mediante ONNX, compatible con entornos de inferencia ligeros y despliegue en servidor o edge.
- Capacidad multilingue limitada a japones e ingles.
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica sobre informes EDINET: indexar los embeddings de miles de documentos regulatorios japoneses y recuperar los fragmentos relevantes ante consultas en japones, aprovechando el ajuste del modelo al vocabulario contable y a la estructura XBRL.
- RAG para analisis financiero: usar el modelo como retriever en un pipeline que alimente a un LLM generativo con pasajes de informes anuales, facilitando respuestas fundamentadas en datos publicados.
- Deteccion de duplicados y similitud documental: comparar embeddings de presentaciones y estados financieros para identificar documentos equivalentes o variaciones entre ejercicios.
- Clasificacion y agrupacion de documentos: aplicar clustering sobre los vectores generados para agrupar informes por sector, tipo de emisor o tematica sin necesidad de etiquetas previas.
- Monitorizacion regulatoria: construir alertas que recuperen automaticamente comunicaciones EDINET potencialmente relevantes para una cartera o un sector, filtrando por similitud semantica.
- Extraccion de pasajes para auditoria: localizar en informes extensos las secciones que mencionan partidas concretas (por ejemplo, riesgos o operaciones vinculadas) para revision humana posterior.
- Sistemas de recomendacion de documentacion: sugerir informes relacionados a un analista a partir de la similitud entre embeddings de consultas y documentos indexados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (0,3 GB) sugiere que la inferencia en ONNX puede ejecutarse en CPU con requisitos de memoria moderados, pero no se especifica el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato ONNX permite ejecucion en CPU y en GPU segun el runtime elegido.
- Opciones de despliegue: ONNX Runtime; no consta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo es de extraccion de caracteristicas y no de generacion de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Los modelos generalistas de embeddings multilingues podrian cubrir parcialmente la tarea, pero no se han facilitado datos de rendimiento ni especificaciones que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kabuken-v4-ja-fin | no disponible | no disponible | no disponible | kabuken-model-license-v1 (gated) | Hugging Face, acceso restringido |
| Alternativas generalistas de embeddings | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al estar especializado en documentos financieros japoneses, es previsible un sesgo hacia el dominio contable y regulatorio, aunque no se documenta.
- Riesgo de alucinacion: no aplica directamente a un modelo de extraccion de caracteristicas, pero los vectores generados pueden producir recuperaciones imprecisas si el documento de consulta se aleja del dominio financiero.
- Limitaciones de contexto o idioma: solo se declaran japones e ingles; no consta soporte para otros idiomas. La longitud de contexto no esta documentada, lo que dificulta planificar la fragmentacion de documentos largos.
- Restricciones de licencia: la licencia kabuken-model-license-v1 y el acceso gated implican condiciones adicionales que deben revisarse antes de cualquier uso comercial o redistribucion.
- Caveat para produccion: al no publicarse arquitectura, parametros ni benchmarks, no es posible validar el rendimiento frente a alternativas sin una evaluacion propia sobre el corpus objetivo.
- El formato ONNX obliga a disponer de un runtime compatible y a convertir o adaptar los pipelines de indexacion que esperen safetensors o GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/intellics/kabuken-v4-ja-fin
