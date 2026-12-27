# mradermacher/sabi-noema-1.5-Heretic-GGUF

## Resumen

`sabi-noema-1.5-Heretic-GGUF` es la distribucion en formato GGUF de `cleyesode/sabi-noema-1.5-Heretic`, una variante "abliterated" (sin rechazos de seguridad) de un modelo conversacional de aproximadamente 26.900 millones de parametros. El trabajo de cuantizacion lo realiza `mradermacher`, un conocido publicador de cuantizaciones GGUF en el ecosistema de Llama.cpp.

El modelo esta orientado a tareas agenticas, programacion y uso de herramientas (tool-use), con una arquitectura que incluye atencion hibrida y "loopres" segun las etiquetas del repositorio. Se distribuye bajo licencia Apache 2.0 y esta etiquetado unicamente para ingles.

Su relevancia inmediata radica en la disponibilidad de cuantizaciones estaticas que van desde 11,2 GB (Q2_K) hasta 28,7 GB (Q8_0), lo que permite ejecutar un modelo de ~27B en hardware de consumo con 16-24 GB de VRAM, e incluso en configuraciones con memoria unificada. Las 2634 descargas registradas en apenas un dia desde su publicacion indican interes activo en la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (etiqueta `hybrid-attention`); detalles exactos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers) |

## Arquitectura y entrenamiento

La model card distribuida por mradermacher no documenta la arquitectura del modelo base mas alla de las etiquetas del repositorio: `hybrid-attention`, `loopres`, `agentic`, `coding`, `tool-use`, `conversational`, `heretic`, `uncensored`, `decensored` y `abliterated`. Estas etiquetas sugieren un transformer con mecanismos de atencion hibrida (combinando atencion completa y alguna forma de atencion lineal o de ventana) y posiblemente una variante de "residual por bucle" (`loopres`), pero no se dispone de detalles tecnicos concretos en la informacion proporcionada.

Tampoco se documentan datos de entrenamiento: no se conoce el numero de tokens entrenados, la composicion del dataset, si hubo fases de RLHF/DPO ni el proceso de "abliteration" aplicado (que implica la eliminacion alineada de direcciones de rechazo en los pesos). El prefijo "Heretic" y las etiquetas `uncensored`/`decensored` indican que esta variante ha sido modificada para eliminar o reducir drasticamente los mecanismos de rechazo de seguridad del modelo original. No se proporciona ninguna innovacion tecnica adicional documentada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Programacion y generacion de codigo (etiqueta `coding`).
- Uso de herramientas y function calling (etiqueta `tool-use`).
- Comportamiento agentico y razonamiento multi-paso (etiqueta `agentic`).
- Soporte multimodal: el repositorio incluye ficheros `mmproj` (proyecciones multimodales), lo que indica capacidad para procesar imagenes junto con texto.
- Capacidad de razonamiento de bucle/residual prolongado segun la etiqueta `loopres`.
- Comportamiento sin rechazos de seguridad (abliterated/uncensored), por diseno de la variante.
- Idiomas: exclusivamente ingles segun los metadatos.

## Casos de uso

- Asistencia a la programacion en local: un modelo de ~27B cuantizado a Q4_K_M (~16,9 GB) cabe en una RTX 4090 o en Mac con 24 GB de memoria unificada y puede servir como copiloto de codigo offline para desarrolladores que no quieren enviar codigo a servicios en la nube.
- Pipelines CI/CD con generacion de codigo y uso de herramientas: gracias a la etiqueta `tool-use`, el modelo puede integrarse en flujos automatizados de revision, generacion de tests o ejecucion de herramientas mediante function calling en local.
- Agentes autonomos multi-paso: la combinacion de `agentic` y `loopres` permite orquestar tareas de varios pasos que requieren encadenar acciones y observaciones sin depender de una API externa.
- Atencion al cliente automatizada en ingles: la naturaleza conversacional y el contexto multi-turno permiten desplegar un asistente en entornos controlados; no obstante, el comportamiento sin rechazos (abliterated) requiere filtros adicionales si se expone a usuarios finales.
- Procesamiento multimodal en local: los ficheros `mmproj-Q8_0` y `mmproj-f16` permiten asociar imagenes a peticiones de texto, util en tareas de descripcion o extraccion de informacion de capturas.
- Prototipado de investigacion sobre modelos sin alineacion: investigadores que estudian comportamientos sin rechazos de seguridad o que necesitan generar contenido no filtrado en entornos controlados pueden usar las distintas cuantizaciones para comparar variantes (Q2_K hasta Q8_0).
- Despliegue en estaciones de trabajo con cuantizaciones mixtas: la disponibilidad de 11 cuantizaciones (desde 11,2 GB hasta 28,7 GB) permite ajustar el modelo al presupuesto de VRAM disponible sin cambiar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin KV cache): Q2_K ~11,2 GB; Q3_K_M ~13,6 GB; Q4_K_S ~15,7 GB; Q4_K_M ~16,9 GB; Q6_K ~22,2 GB; Q8_0 ~28,7 GB; ademas, los `mmproj` anaden 0,7-1,0 GB si se usa el modo multimodal.
- GPU recomendadas: cuantizaciones Q4_K_M/Q5_K_M aptas para una RTX 4090 (24 GB) o una A100/H100 si se busca mayor contexto mediante KV cache. Para Q8_0 con contexto amplio se recomienda A40, A100 o H100 de 40-80 GB.
- Cabe en GPU de consumo: si, las cuantizaciones Q2_K hasta Q4_K_M caben en tarjetas consumer como RTX 4090 (24 GB) o incluso RTX 3090; Q3_K_S o Q2_K pueden caber en tarjetas de 12 GB solo si el contexto se mantiene corto y el KV cache se gestiona con cuidado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp y otras herramientas basadas en GGUF; vLLM y TGI no estan recomendadas para GGUF sin conversion previa a otro formato. El fichero `mmproj` es compatible con llava.cpp/llama.cpp multimodal.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas para este modelo en la informacion proporcionada. A modo de contexto estructural dentro de la familia GGUF de ~27B con etiquetas agenticas, se puede mencionar la existencia de modelos abliterated del mismo rango de tamano (por ejemplo variantes de Gemma, Mistral o Qwen en ~24-27B), pero no se dispone de datos verificables para construir una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|
| sabi-noema-1.5-Heretic-GGUF | ~26,9B | No disponible | Apache 2.0 | Si (este repo) |
| Alternativas abliterated de ~27B | No disponible | No disponible | Variable | Si, pero sin datos comparables en esta busqueda |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al ser una variante "abliterated" y entrenada predominantemente en ingles, es probable que los sesgos linguisticos y culturales del modelo original se mantengan o amplifiquen.
- Riesgo de alucinacion: no documentado, pero es una limitacion intrinseca de los modelos de ~27B entrenados sin datos de evaluacion publicados. No se dispone de cifras de comportamiento en contextos largos.
- Limitaciones de contexto e idioma: solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar tareas de ventana larga con garantias.
- Restriccion critica de seguridad: al ser un modelo abliterated/uncensored, se han eliminado los mecanismos de rechazo. Usarlo en produccion expuesta a usuarios finales requiere capas adicionales de filtrado y moderacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se explicita en la ficha si el modelo base tenia condiciones adicionales; conviene verificar `cleyesode/sabi-noema-1.5-Heretic` antes de produccion.
- Caveat de cuantizacion: las cuantizaciones Q2_K y Q3_K_S/K_M tienen perdida de calidad notable; el autor marca explicitamente Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M.
- Software de inferencia: al ser GGUF, no es compatible directamente con vLLM o TGI en su configuracion estandar; requiere llama.cpp o conversion de formato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-GGUF
- Modelo base: https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-i1-GGUF
- Pagina de listado de cuantizaciones: https://hf.tst.eu/model#sabi-noema-1.5-Heretic-GGUF
- Guia de uso de GGUF (ejemplo de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
