# mradermacher/Hodologic-Qwen3.5-9B-heretic-GGUF

## Resumen

Hodologic-Qwen3.5-9B-heretic-GGUF es la version cuantizada a formato GGUF del modelo vmombo/Hodologic-Qwen3.5-9B-heretic, un modelo de lenguaje de aproximadamente 8.950 millones de parametros derivado de la familia Qwen3.5. La cuantizacion ha sido realizada por mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos abiertos para su uso con llama.cpp y ecosistemas compatibles.

El modelo destaca por ser una variante "abliterated" y "decensored", es decir, con los mecanismos de rechazo del modelo original reducidos o eliminados, lo que permite generar contenido que el modelo base rechazaria. Adicionalmente, el repositorio incluye ficheros mmproj (tanto en f16 como en Q8_0), lo que indica capacidad multimodal de vision.

Es relevante para desarrolladores e investigadores que necesitan ejecutar localmente un modelo de ~9B con capacidades conversacionales y multimodales en hardware de consumo, sin restricciones de filtrado, y con una licencia permisiva (Apache 2.0). Los idiomas declarados en la model card son frances e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5); no se detallan mas especificaciones en la informacion disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (mas mmproj Q8_0 y f16 para multimodalidad) |
| Idiomas soportados | frances (fr) e ingles (en), segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye ficheros mmproj para vision) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de que deriva de la familia Qwen3.5 y se presenta como transformer conversacional. El modelo base (vmombo/Hodologic-Qwen3.5-9B-heretic) ha sido modificado mediante tecnicas de tipo "abliteration" o "decensored" que reducen los mecanismos de rechazo del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo procesos de RLHF o DPO.

La cuantizacion realizada por mradermacher es de tipo "static" y con "output_tensor_quantised: 1", segun los comentarios de la model card. No hay cuantizaciones ponderadas ni imatrix disponibles por el momento segun el propio autor. El repositorio incluye ficheros mmproj (multi-modal supplement) en f16 (1,0 GB) y Q8_0 (0,7 GB), lo que confirma que el modelo base soporta entrada multimodal de imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Capacidad multimodal de vision (a traves de los ficheros mmproj incluidos).
- Generacion de contenido sin filtros de rechazo (variante abliterated/decensored).
- Soporte multilingue limitado a frances e ingles segun la model card.
- Ejecucion local via llama.cpp y derivados (Ollama, lmstudio, etc.) al estar en formato GGUF.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- No se especifica en la informacion disponible soporte explicito de tool calling, function calling ni modo de razonamiento.

## Casos de uso

- Generacion de texto creativo sin restricciones: el modelo esta disenado para no rechazar solicitudes, lo que lo hace adecuado para escritura de ficcion con contenido adulto o controversial, siempre que sea legal en el contexto de uso.
- Investigacion sobre seguridad y alineamiento: investigadores pueden estudiar el comportamiento de modelos abliterated frente a los originales para analizar como afectan las tecnicas de decensoring a la utilidad y a la seguridad.
- Ejecucion local en hardware de consumo: al estar cuantizado en GGUF (desde Q2_K de 4 GB hasta f16 de 18 GB), puede ejecutarse en portatiles con GPU de 8-16 GB VRAM mediante llama.cpp o Ollama.
- Analisis multimodal de imagenes en local: los ficheros mmproj permiten procesar imagenes junto con texto, util para tareas de descripcion o extraccion de informacion visual sin enviar datos a servicios en la nube.
- Desarrollo de asistentes conversacionales en frances e ingles: al soportar ambos idiomas de forma nativa, sirve como base para prototipos de chatbots en estos idiomas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion distintos, lo que permite analizar el trade-off entre calidad y tamano en un modelo de ~9B.
- Experimentos de generacion aumentada por recuperacion (RAG): como modelo conversacional de 9B, puede integrarse en pipelines RAG siempre que el contexto sea suficiente, aunque la longitud de contexto no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~4 GB, Q4_K_M ~5,8 GB, Q8_0 ~9,6 GB, f16 ~18 GB (tamanos de fichero del repositorio, a los que hay que anadir overhead de contexto KV-cache).
- Con mmproj (0,7-1,0 GB adicional) si se usa la capacidad multimodal.
- Cabe en GPU de consumo: si en RTX 3060/4060 de 12 GB o superiores con Q4_K_M o Q5_K_M; en RTX 4090/3090 con Q8_0 o f16; modelos de 8 GB VRAM pueden albergar Q3_K_M o Q4_K_S con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, y cualquier runtime compatible con GGUF; tambien Transformers si se usa la version original del modelo base.
- La model card no indica latencia ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hodologic-Qwen3.5-9B-heretic-GGUF | ~8,95B | no disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj) |
| Qwen3.5-9B (base, no abliterated) | ~9B | no disponible | Apache 2.0 (tipico de Qwen) | safetensors | Modelo original con filtros de seguridad; no confirmado en la informacion disponible |
| Modelos 8-9B abliterated genericos (p. ej. Llama-3-8B-abliterated) | ~8B | 8K-128K segun variante | variable | GGUF, safetensors | No confirmado en la informacion proporcionada |

No se dispone de datos de benchmarks para realizar una comparativa de rendimiento cuantitativa con estos modelos.

## Limitaciones y advertencias

- Variante "abliterated" / "decensored": la eliminacion de filtros de seguridad implica que el modelo puede generar contenido danino, ilegal o inapropiado; no es recomendable para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de ~9B, especialmente con cuantizaciones muy agresivas como Q2_K o Q3_K_S.
- Idiomas soportados limitados a frances e ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se puede asumir un contexto largo para tareas RAG o conversaciones extensas.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; el autor recomienda Q4_K_S, Q4_K_M y Q8_0.
- El repositorio ocupa 83,5 GB por albergar todas las cuantizaciones; hay que descargar solo el fichero necesario.
- Aunque la licencia es Apache 2.0, el uso de una variante abliterated puede conllevar implicaciones legales o de responsabilidad en funcion de la jurisdiccion y del contenido generado.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento, por lo que no se debe asumir en produccion sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Hodologic-Qwen3.5-9B-heretic-GGUF
- Modelo base: https://huggingface.co/vmombo/Hodologic-Qwen3.5-9B-heretic
- Listado de cuants y descarga: https://hf.tst.eu/model#Hodologic-Qwen3.5-9B-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
