# mradermacher/Ling-3.2-air-Uncensored-i1-GGUF

## Resumen

Ling-3.2-air-Uncensored-i1-GGUF es la version cuantizada en formato GGUF del modelo Ling-3.2-air-Uncensored, publicada por el usuario mradermacher. Se trata de una variante "abliterated" y "uncensored" del modelo base Ling-3.2-air, orientada a eliminar las capas de rechazo y las restricciones de contenido del modelo original. El repositorio incluye unicamente cuantizaciones de tipo imatrix (i1-Q2_K y el fichero imatrix), no la coleccion completa de cuantizaciones estaticas, que el autor distribuye en un repositorio separado.

El modelo cuenta con 127.486.405.600 parametros segun los metadatos del Hub y una arquitectura de mezcla de expertos (MoE), segun las etiquetas del repositorio. El tamano del repositorio es de 47,5 GB. La model card indica que se trata de un modelo con capacidad de vision (se mencionan ficheros mmproj en el repositorio estatico) y que esta pensado para su uso con transformers, vLLM y SGLang. La licencia declarada es MIT y el unico idioma soportado segun los metadatos es el ingles.

La relevancia de esta ficha radica en que documenta una cuantizacion de baja precision de un modelo MoE de gran tamano con capacidad multimodal, un caso poco frecuente en el ecosistema GGUF, donde la mayoria de cuantizaciones de modelos de mas de 100.000 millones de parametros se limitan a formatos de 4 bits o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del repositorio; detalles de la arquitectura no disponibles |
| Parametros totales | 127.486.405.600 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (imatrix); cuantizaciones estaticas adicionales en repositorio separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura de mezcla de expertos (MoE), con 127.486.405.600 parametros totales. No se dispone de datos sobre el numero de parametros activos por token, el numero de expertos, la dimension de las capas ni la longitud de contexto nativa. El modelo deriva de hletrd/Ling-3.2-air-Uncensored, que a su vez es una variante "abliterated" (sin capas de rechazo) del modelo Ling-3.2-air.

No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La etiqueta "abliterated" sugiere que se aplico una tecnica de edicion de pesos para suprimir la direccion de rechazo en el espacio de activaciones, pero no se detalla el procedimiento concreto. La model card menciona que el modelo tiene capacidad de vision, lo que implica que el modelo base incorpora un codificador visual, aunque no se especifican sus caracteristicas.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational".
- Capacidad de vision: la model card indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico.
- Modo "uncensored" / "abliterated": el modelo ha sido modificado para reducir los rechazos de contenido.
- Compatibilidad con vLLM y SGLang, segun las etiquetas del repositorio.
- Soporte de cuantizacion imatrix para reducir la perdida de calidad en precisiones bajas.
- No se dispone de informacion sobre soporte de tool calling, function calling, razonamiento multi-paso, agentes o modo de pensamiento.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la tecnica de abliteration comparando sus respuestas con las del modelo original, util para analizar como se distribuyen las direcciones de rechazo en un MoE de gran tamano.
- Generacion creativa sin filtros: para proyectos de escritura donde se requiere un modelo que no aplique rechazos automaticos, siempre que el usuario asuma la responsabilidad del contenido generado.
- Evaluacion de cuantizaciones de baja precision en MoE: el fichero i1-Q2_K permite medir la degradacion de calidad de un MoE de 127.000 millones de parametros a ~2 bits, un caso de estudio util para investigar tecnicas de cuantizacion.
- Despliegue en entornos con VRAM limitada: al ocupar 46,6 GB, la cuantizacion i1-Q2_K permite ejecutar un modelo de este tamano en una unica GPU de 48 GB (A6000, L40S) o en dos GPUs de 24 GB, algo inviable con los pesos completos.
- Procesamiento multimodal en ingles: si se dispone de los ficheros mmproj del repositorio estatico, el modelo puede emplearse para tareas de descripcion de imagenes o respuesta a preguntas visuales en ingles.
- Base para experimentos de ajuste fino: al estar bajo licencia MIT, el modelo puede utilizarse como punto de partida para investigacion academica o proyectos comerciales que necesiten un MoE grande sin restricciones de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la cuantizacion i1-Q2_K: aproximadamente 47 GB para los pesos, mas overhead de contexto y de cache KV; se recomienda al menos 48-56 GB de VRAM total.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 (80 GB), H100 (80 GB). En configuracion multi-GPU, dos RTX 4090 (24 GB cada una) pueden alojar los pesos, aunque la latencia dependera del soporte de tensor parallelism.
- No cabe en una unica GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM y SGLang para el modelo base en formato transformers/fp8.
- Latencia y throughput: no disponibles. La cuantizacion a ~2 bits reduce el ancho de banda de memoria necesario, pero la arquitectura MoE puede incrementar la latencia por la gestion de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-Uncensored-i1-GGUF | 127,5 B (MoE) | no disponible | MIT | GGUF (i1-Q2_K) | Variante abliterated, vision, solo ingles |
| Ling-3.2-air-Uncensored (base) | 127,5 B (MoE) | no disponible | MIT | transformers | Pesos completos, sin cuantizar |
| Ling-3.2-air (original) | no disponible | no disponible | no disponible | no disponible | Modelo no abliterated, con filtros de rechazo |

No se dispone de informacion suficiente para comparar con alternativas de otros autores de la misma categoria.

## Limitaciones y advertencias

- La tecnica de abliteration puede degradar capacidades generales del modelo, como el razonamiento o la coherencia, al eliminar direcciones de activacion que tambien participan en otras tareas.
- El modelo puede generar contenido danino, ilegal o eticamente cuestionable al haber sido modificado para reducir los rechazos; el usuario es responsable de su uso.
- La cuantizacion i1-Q2_K es de muy baja precision (~2 bits), lo que introduce una perdida de calidad significativa frente a los pesos completos; el propio autor sugiere que IQ3_XXS puede ser preferible.
- El modelo solo soporta ingles segun los metadatos; no se garantiza un rendimiento adecuado en castellano.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con conversaciones largas.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- Aunque la licencia es MIT, el uso comercial de un modelo abliterated puede tener implicaciones legales y reputacionales que conviene evaluar.
- El repositorio solo incluye la cuantizacion i1-Q2_K y el fichero imatrix; las cuantizaciones de mayor calidad estan en un repositorio separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Ling-3.2-air-Uncensored
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Ling-3.2-air-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Ling-3.2-air-Uncensored-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
