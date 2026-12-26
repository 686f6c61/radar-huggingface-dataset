# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF es el repositorio de cuantizaciones GGUF estáticas creado por mradermacher a partir del modelo DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x. El modelo original es un ajuste fino ("finetune") de tipo dense con las etiquetas "uncensored" y "abliterated", orientado a generar texto sin las restricciones de rechazo habituales de los modelos alineados, y con un énfasis declarado en escritura creativa, ficción, rol y modos de razonamiento configurables.

Este repositorio concreto no contiene pesos entrenados nuevos: redistribuye el modelo base en 11 formatos de cuantización GGUF (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB) para permitir su ejecución con llama.cpp y compatibles en hardware de consumo. Los metadatos del Hub indican 27.854.794.240 parámetros en los pesos completos, aunque las etiquetas del autor mencionan "Mixture of Experts" y "MOE" sin aclarar parámetros activos.

Su relevancia práctica reside en que un modelo de unos 28.000 millones de parámetros solo puede ejecutarse en GPU de gama alta en bfloat16; las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB) lo hacen viable en tarjetas de 24 GB o en configuraciones con volcado a RAM. El repositorio registra 28.891 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta "dense"); el autor tambien incluye las etiquetas "Mixture of Experts" y "MOE" sin mas detalle |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien existe una variante imatrix i1-GGUF) |
| Idiomas soportados | Ingles (campo language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales del modelo base en formato transformers, no incluidos en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base: no se indican numero de capas, dimension de atencion, atencion lineal o ventana deslizante, ni mecanismo MoE real. Las etiquetas del autor mezclan "dense" con "Mixture of Experts" y "MOE", lo que impide confirmar si existe una estructura de expertos. Tampoco se especifica la longitud de contexto nativa.

En cuanto al entrenamiento, la model card del repositorio de mradermacher no describe el dataset, el numero de tokens, ni si hubo RLHF o DPO. Las unicas senales sobre el proceso son las etiquetas del finetune: "uncensored", "abliterated" (eliminacion de direcciones de rechazo en los pesos), "Turbo-Brilliance V 2.0" y un conjunto declarado de 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, mas "constructs" etiquetados como AI, Super AI, AGI, Brainstorm, Universal Teacher, Agent y Coder. El autor menciona tambien soporte de etiquetas think para modo de razonamiento, y bfloat16 como tipo de datos de referencia. No hay informacion sobre el proceso de cuantizacion mas alla del listado de ficheros y la referencia a cuantizaciones imatrix en un repositorio separado; el repo declara "skip_mmproj: 1", lo que sugiere que no se han generado proyecciones multimodales.

## Capacidades

- Generacion de texto libre y conversacional, con enfasis en escritura creativa, ficcion, generacion de historias y rol.
- Modos de razonamiento e instruct configurables: el autor declara 54 modos instruct, 54 de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, con etiquetas think para el modo de pensamiento.
- Etiquetas de "constructs" predefinidos: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI y Coder AI, ademas de 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs.
- Soporte declarado de tools, agents y harness en las etiquetas del modelo.
- Comportamiento "uncensored" y "abliterated": el modelo esta ajustado para no rechazar peticiones que los modelos alineados rechazarian.
- Capacidades multilingues: solo se declara ingles; no hay soporte documentado de otros idiomas.
- No se documentan capacidades de vision, audio ni multimodalidad; el campo pipeline no esta disponible.

## Casos de uso

- Escritura creativa y generacion de ficcion: el modelo esta entrenado y etiquetado especificamente para narrativa, generacion de historias y ficcion de todos los generos; sus 54 modos instruct permiten alternar estilo y nivel de razonamiento segun la tarea, y las cuantizaciones Q4_K_M (17,0 GB) o Q5_K_M (19,9 GB) conservan calidad suficiente para generar textos largos en local.
- Rol conversacional y juegos de texto: las etiquetas "roleplaying" y "uncensored" indican que el modelo evita rechazos en dialogos de personaje; puede desplegarse con llama.cpp en un equipo con GPU de 24 GB usando Q4_K_S o Q4_K_M.
- Prototipado de agentes con tool calling: el autor declara soporte de tools, agents y harness; el modelo puede integrarse en un bucle de agente que invoque funciones externas, aunque no se documenta el formato exacto de tool calling ni el contexto maximo.
- Generacion de codigo en pipelines de desarrollo: la etiqueta Coder AI Construct sugiere un modo orientado a programacion; puede servir como asistente de codigo en local, sin enviar fragmentos de codigo a servicios externos, usando Q5_K_M o Q6_K para minimizar perdida de calidad.
- Tareas de brainstorming y generacion de ideas de negocio: los modos Brainstorm AI y Brainstorm Business AI del autor estan pensados para sesiones de ideacion; con una ventana de contexto no documentada, la utilidad estara limitada a conversaciones de duracion moderada.
- Docencia y explicaciones tecnicas: el Universal Teacher AI Construct apunta a un uso de tutoria y explicacion de conceptos, con el modo de razonamiento alto o Xhigh activado para problemas que lo requieran.
- Experimentacion de investigacion sobre modelos abliterated: para investigadores que estudian el efecto de la eliminacion de direcciones de rechazo, este repositorio ofrece 11 cuantizaciones del mismo checkpoint, lo que permite comparar comportamiento entre tamanos de cuantizacion con una unica base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos; las unicas referencias de calidad son las etiquetas subjetivas de la tabla de cuantizaciones ("fast, recommended", "lower quality", "very good quality") y el grafico de perplejidad de ikawrakow enlazado por el autor de las cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (solo pesos, sin contar la cache KV ni el contexto): Q2_K 10,8 GB; Q3_K_S 12,6 GB; Q3_K_M 13,8 GB; Q3_K_L 14,8 GB; IQ4_XS 15,4 GB; Q4_K_S 16,2 GB; Q4_K_M 17,0 GB; Q5_K_S 19,4 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB; Q8_0 29,7 GB.
- Con cache KV y overhead de runtime, la VRAM real necesaria es superior: para Q4_K_M cabria esperar del orden de 18-21 GB, lo que entra en GPUs de 24 GB (RTX 3090, RTX 4090, A10G, A5000); para Q8_0 se requiere una GPU profesional de 40-48 GB (A100 40 GB, A6000, L40S) o volcar capas a CPU.
- GPU recomendadas: para Q4_K_S y Q4_K_M, RTX 4090 o RTX 3090 de 24 GB es el minimo comodo; para Q8_0, A100 40/80 GB o H100; para Q2_K y Q3_K, GPUs de 12-16 GB (RTX 4070 Ti Super, RTX 4080) con contexto reducido.
- Cabe en GPU de consumo: si, en configuraciones de 24 GB con cuantizaciones Q4 o inferiores; en tarjetas de 12-16 GB solo con Q2_K o Q3_K y sacrificando calidad y contexto.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp) son el destino natural del formato GGUF; tambien es posible usar servidores compatibles con GGUF como llama-cpp-server o vLLM con backend GGUF, aunque este ultimo no es la ruta recomendada para este tipo de checkpoint. El repositorio i1-GGUF ofrece variantes imatrix para mayor calidad a igual tamano.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la informacion proporcionada. A modo de referencia general, un modelo denso de ~28.000 millones de parametros en Q4_K_M en una RTX 4090 suele situarse en decenas de tokens por segundo, pero no se dispone de datos especificos de este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x (original) | 27.854.794.240 | no disponible | transformers (bfloat16) | Apache 2.0 | Modelo base sin cuantizar; requiere ~56 GB en bfloat16 |
| Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF | 27.854.794.240 | no disponible | GGUF con imatrix | Apache 2.0 | Mismas cuantizaciones con pesos imatrix, mayor calidad a igual tamano |
| mradermacher/*-GGUF (familia generica de cuantizaciones de modelos densos de ~30B) | ~30.000 millones | no disponible | GGUF | depende del modelo | Mismo perfil de VRAM (Q4_K_M ~17 GB); sin datos comparativos de benchmarks |

No se dispone de datos de rendimiento en la informacion proporcionada que permitan comparar este modelo frente a alternativas por calidad (MMLU, HumanEval, etc.); la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre sesgos en la model card; al ser un ajuste fino "uncensored" y "abliterated", es esperable que el modelo produzca contenido que los modelos alineados filtran, incluido contenido sensible o inapropiado, sin garantia de moderacion.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; un modelo abliterated tiende a ser menos fiable en auto-verificacion y rechazo de premisas falsas, por lo que su uso en tareas factuales requiere verificacion externa.
- Limitaciones de contexto e idioma: solo se declara el ingles como idioma soportado; el castellano no esta listado y su rendimiento no esta garantizado. La longitud de contexto no esta documentada, por lo que no debe asumirse una ventana amplia.
- Restricciones de licencia: la licencia Apache 2.0 declarada permite uso comercial y modificacion, pero el repositorio original debe verificarse en la pagina de DavidAU para confirmar si incluye terminos adicionales; la informacion del Hub solo refleja la etiqueta del repositorio de cuantizaciones.
- Incertidumbre sobre la arquitectura: las etiquetas mezclan "dense" con "Mixture of Experts" y "MOE", y no se indica el numero de parametros activos; cualquier estimacion de coste computacional debe tratarse como aproximada.
- Las etiquetas "54 modos", "15 AI Constructs", "21 AGI Constructs", etc., son afirmaciones del autor sin documentacion verificable; deben considerarse caracteristicas descriptivas del prompt system, no medidas de capacidad.
- La ausencia de datos de benchmark y la escasa documentacion del repositorio implican que la calidad real de cada cuantizacion (especialmente Q2_K y Q3_K_M, marcadas como de menor calidad) debe validarse en el caso de uso concreto antes de pasar a produccion.
- No se incluye proyeccion multimodal (skip_mmproj: 1), por lo que el modelo no debe esperarse que procese imagenes o audio a traves de este repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Variante imatrix (i1-GGUF): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Descarga directa Q4_K_M (17,0 GB): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x.Q4_K_M.gguf
- Descarga directa Q8_0 (29,7 GB): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x.Q8_0.gguf
- Guia de uso de ficheros GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Repositorio de peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa de mradermacher (nethype GmbH): https://www.nethype.de/
