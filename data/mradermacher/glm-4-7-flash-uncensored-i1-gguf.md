# mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-i1-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo hletrd/GLM-4.7-Flash-Uncensored, elaborada por mradermacher con cuantizacion basada en matriz de importancia (imatrix). El modelo subyacente es una variante "abliterated" y sin censura de la familia GLM-4.7-Flash, de arquitectura MoE (expertos mezclados) segun las etiquetas del repositorio, con 31.221.488.576 parametros registrados en los metadatos del Hub.

La relevancia practica de este repositorio es que ofrece el modelo en un rango muy amplio de cuantizaciones GGUF, desde IQ1_S (7,7 GB) hasta Q6_K (26,1 GB), lo que permite ejecutarlo en GPUs de consumo con llama.cpp u Ollama, o en despliegues mas grandes con vLLM. El repositorio completo ocupa 346,2 GB y fue creado el 26 de diciembre de 2026, con licencia MIT y etiquetado para un solo idioma (ingles).

La model card del cuantizador no documenta datos de entrenamiento, contexto, benchmarks ni detalles de arquitectura mas alla de las etiquetas. Todo dato no presente en la informacion disponible se indica como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta glm4-moe); detalles internos no disponibles |
| Parametros totales | 31.221.488.576 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_M, IQ3_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_0, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; archivo imatrix adicional |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo principal); modelo base en formato transformers |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion del modelo base hletrd/GLM-4.7-Flash-Uncensored, que a su vez es una variante abliterated (modificacion de pesos para eliminar la direccion de rechazo) del modelo GLM-4.7-Flash de la familia GLM-4. Las etiquetas indican arquitectura de mezcla de expertos (glm4-moe) y un total de 31.221.488.576 parametros, pero no se especifican dimensiones de capas, numero de expertos, parametros activos por token ni tipo de atencion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el procedimiento de abliteration aplicado por hletrd. La cuantizacion i1 de mradermacher utiliza archivos imatrix para ponderar la importancia de los tensores durante la cuantizacion, lo que habitualmente mejora la calidad respecto a cuantizaciones estaticas del mismo tamano; la model card incluye ademas enlaces a comparativas de perplejidad entre tipos de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles (etiquetas conversational y en).
- Compatible con endpoints y con despliegue mediante vLLM segun las etiquetas del repositorio.
- Eliminacion parcial de filtros de rechazo (abliterated/uncensored), lo que reduce las negativas a peticiones que el modelo original rechazaria.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes en la informacion disponible.
- No se documenta ninguna capacidad multilingue fuera del ingles.

## Casos de uso

- Investigacion de seguridad y alineacion: evaluar el efecto de la abliteration sobre la tasa de rechazos y sobre la calidad general, comparando respuestas con el modelo GLM-4.7-Flash original en un mismo conjunto de prompts.
- Despliegue local en GPU de consumo: usar la cuantizacion Q4_K_M (19,6 GB) con llama.cpp u Ollama en tarjetas con 24 GB de VRAM para ejecutar un MoE de 31.221 millones de parametros a velocidades usables.
- Experimentacion con cuantizaciones extremas: las variantes IQ1_S a IQ2_M (7,7 a 11,4 GB) permiten probar el modelo en equipos con 8-12 GB de VRAM, midiendo la perdida de calidad con la tabla de perplejidad referenciada.
- Generacion de texto creativo sin filtros: el modelo esta orientado a casos donde se necesita escribir ficcion o contenido que otros modelos rechazan, con la advertencia de revisar el uso conforme a la licencia MIT y a la legislacion aplicable.
- Creacion de cuantizaciones propias: el archivo imatrix incluido (0,2 GB) permite generar cuantizaciones GGUF a medida con llama.cpp para un hardware concreto.
- Servicio de inferencia con vLLM: las etiquetas indican compatibilidad con vLLM y endpoints, por lo que puede desplegarse como servidor HTTP en una GPU de centro de datos (A100/H100) usando los pesos del modelo base en transformers o los GGUF en el servidor adecuado.
- Banco de pruebas de pipelines de herramientas GGUF: usar el modelo para validar flujos de carga de GGUF multi-parte o de integracion con clientes compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas la cache KV y el overhead. Rangos por cuantizacion: 8-12 GB (IQ1_S a IQ2_M), 12-18 GB (Q2_K a IQ4_XS), 18-21 GB (Q4_K_S, Q4_0, Q4_K_M, Q4_1), 22-27 GB (Q5_K_S a Q6_K). La VRAM final depende de la longitud de contexto, que no esta documentada.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para el modelo sin cuantizar o cuantizaciones Q6_K con contexto amplio; RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para Q3_K_M o IQ3_S; GPUs de 8-12 GB para las cuantizaciones IQ1-IQ2.
- Cabe en GPU de consumo: si, desde IQ1_S (7,7 GB) en tarjetas de 8 GB hasta Q6_K (26,1 GB) en tarjetas de 32 GB; las cuantizaciones Q4_K_M y Q5_K_M encajan en 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM aparece en las etiquetas; el modelo base en transformers puede servirse con TGI o vLLM. Los archivos GGUF de gran tamano pueden estar partidos en varias partes y requieren concatenacion previa segun las instrucciones de TheBloke enlazadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-i1-GGUF (este) | 31,2 mM | no disponible | GGUF i1 | MIT | Cuantizaciones con imatrix de 7,7 a 26,1 GB |
| hletrd/GLM-4.7-Flash-Uncensored | no disponible | no disponible | transformers | no disponible | Modelo base sin cuantizar del que deriva este repo |
| mradermacher/GLM-4.7-Flash-Uncensored-GGUF | no disponible | no disponible | GGUF estatico | no disponible | Cuantizaciones estaticas del mismo modelo base |
| GLM-4.7-Flash original | no disponible | no disponible | no disponible | no disponible | Modelo sin abliteration; no hay datos comparativos en la informacion disponible |

No estan disponibles datos de rendimiento ni de contexto de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: reduce los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino o inapropiado y traslada la responsabilidad del filtrado al operador.
- Solo ingles documentado; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no evaluado; no hay benchmarks que respalden su fiabilidad en tareas factuales o de codigo.
- La cuantizacion degrada la calidad, especialmente por debajo de Q3; la propia model card desaconseja Q2_K_S ("very low quality") y califica IQ1 como "for the desperate".
- No se documenta la longitud de contexto, lo que impide dimensionar la cache KV y planificar despliegues con contexto largo.
- Licencia MIT: permite uso comercial, pero el modelo base no documenta su licencia ni el procedimiento de abliteration, por lo que conviene verificar obligaciones adicionales del modelo original.
- El repositorio ocupa 346,2 GB; hay que seleccionar la cuantizacion concreta en lugar de descargar todo.
- No hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-GGUF
- Pagina de vista general del autor: https://hf.tst.eu/model#GLM-4.7-Flash-Uncensored-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
