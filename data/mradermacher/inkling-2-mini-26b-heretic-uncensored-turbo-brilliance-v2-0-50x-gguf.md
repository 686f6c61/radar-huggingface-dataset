# mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X es un modelo de lenguaje de tipo mixture of experts (MoE) con 26.070.385.152 parametros totales, publicado originalmente por DavidAU y cuantizado a GGUF por mradermacher. Se trata de una variante "abliterated" y "uncensored", es decir, con las capas de rechazo alineadas eliminadas o atenuadas, orientada a usos creativos, roleplay y generacion sin filtros. El autor lo etiqueta con un conjunto amplio de "modos" (27 modos de razonamiento, 27 modos instruct, 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs) que en la practica son variantes de prompt predefinidas dentro del modelo.

La relevancia de esta ficha esta en que el repositorio es exclusivamente una coleccion de cuantizaciones estaticas GGUF del modelo base, no un modelo nuevo. mradermacher genera los ficheros con llama.cpp y los publica con una matriz de cuantizaciones que va de Q2_K (11 GB) a Q8_0 (27,9 GB), ademas de dos ficheros mmproj (Q8_0 y f16) que indican soporte multimodal. La licencia declarada es Apache 2.0 y los idiomas soportados segun la model card son ingles y chino.

El modelo esta pensado para despliegue local en llama.cpp, Ollama o interfaces compatibles con GGUF, y su tamano de 26B en MoE lo hace viable en GPUs de consumo con cuantizaciones agresivas. No se han publicado resultados de benchmarks en la informacion disponible, por lo que la evaluacion cualitativa queda en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), segun las etiquetas del repositorio y del modelo base. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la dimension oculta ni la configuracion de atencion. El modelo base es DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X, un fine-tune sobre un modelo previo no identificado en la informacion disponible, con tecnicas de abliteration para eliminar el comportamiento de rechazo.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La model card menciona "NEO Imatrix" como tecnica de cuantizacion, que se refiere al uso de una matriz de importancia para preservar pesos criticos durante la cuantizacion, y "bfloat16" como precision del modelo base. Los "27 reasoning modes" y los "AI Constructs" son variantes de prompt o system prompts embebidos, no modulos arquitectonicos adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito mediante etiquetas think, segun las etiquetas del repositorio.
- Modos de razonamiento "Xhigh" (9 variantes declaradas) para tareas de razonamiento extendido.
- Generacion de codigo, con etiqueta "coder" y un "Coder AI Construct" especifico.
- Escritura creativa en todos los generos: ficcion, narrativa, roleplay y escritura creativa en general.
- Soporte multimodal declarado mediante los ficheros mmproj (Q8_0 y f16), aunque no se detalla que modalidades cubre.
- Modos "Agent AI Construct" y "Brainstorm AI Construct" orientados a flujos de agente y lluvia de ideas.
- Comportamiento sin filtros ("uncensored", "abliterated", "heretic") que reduce los rechazos a peticiones.
- Compatibilidad con endpoints y librerias de inferencia estandar para GGUF (transformers, llama.cpp, Ollama).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado explicitamente para ficcion y roleplay sin restricciones tematicas, con modos de escritura creativa que permiten mantener personajes y tramas a lo largo de conversaciones largas.
- Generacion de ficcion y guiones: los modos de escritura creativa y "all genres" permiten producir relatos, dialogos y estructuras narrativas en ingles y chino, utiles para talleres literarios o prototipado de contenido.
- Asistente de codigo local: la etiqueta "coder" y el "Coder AI Construct" permiten usarlo como asistente de programacion en un entorno aislado, sin enviar codigo a la nube, gracias a su despliegue en GGUF con llama.cpp.
- Lluvia de ideas y brainstorming: el "Brainstorm AI Construct" y el "Brainstorm Business AI Construct" estan pensados para sesiones de ideacion, generacion de variantes y exploracion de escenarios sin las restricciones de un modelo alineado.
- Agentes y automatizacion multi-paso: el "Agent AI Construct" y los modos de razonamiento permiten encadenar pasos en pipelines de agentes locales, con la ventaja de que el modelo corre en hardware propio.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve como caso de estudio para medir como cambia el comportamiento al eliminar las capas de rechazo, comparandolo con el modelo base alineado.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con cuantizaciones de 11 a 28 GB, es adecuado para procesar documentos sensibles sin salida a internet.
- Experimentacion con modos de razonamiento: los 27 modos declarados permiten comparar estilos de respuesta (conciso, extendido, paso a paso) sobre la misma entrada sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11 GB (Q2_K) y 28 GB (Q8_0) solo para los pesos; anadir 1-2 GB para el contexto y overhead de llama.cpp.
- Cuantizaciones recomendadas por el autor: Q4_K_S (16,2 GB) y Q4_K_M (17,6 GB) como "fast, recommended"; Q8_0 (27,9 GB) como "fast, best quality".
- GPU recomendadas: para Q4_K_M cabe en una RTX 4090 (24 GB) o RTX 3090 (24 GB); Q5_K_M (20 GB) y Q6_K (23,6 GB) tambien caben en 24 GB con contexto moderado; Q8_0 requiere A100 40 GB, H100 o dos GPUs de 24 GB.
- GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB, solo hasta Q4_K_S con contexto corto) y GPUs de 16 GB o mas con cuantizaciones Q3 o Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los ficheros mmproj permiten carga multimodal en llama.cpp.
- Latencia y throughput: no disponible; depende del hardware, del numero de parametros activos del MoE y de la cuantizacion.
- Almacenamiento: el repo completo ocupa 190,5 GB, aunque solo es necesario descargar la cuantizacion elegida y, si se usa vision, el mmproj correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B (este) | 26B totales (MoE) | no disponible | Apache 2.0 | GGUF | Uncensored, abliterated, multimodal via mmproj |
| Qwen3-30B-A3B-abliterated | 30B totales (MoE) | no disponible | no disponible | GGUF | Variante abliterated de Qwen3, tambien cuantizada por mradermacher |
| Modelos heretic/uncensored de 20-30B | variable | variable | variable | GGUF | Familia de fine-tunes sin filtros, sin benchmarks publicados |

La comparacion con alternativas cerradas o alineadas no es directa porque este modelo renuncia deliberadamente a la alineacion de seguridad. Frente a Qwen3-30B-A3B-abliterated, el Inkling declara un conjunto mayor de modos y soporte multimodal, pero carece de benchmarks publicados que permitan una comparacion objetiva. No se dispone de datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica filtros de seguridad, por lo que puede generar contenido ofensivo, ilegal o danino; no es apto para produccion orientada al publico general sin una capa de moderacion externa.
- Riesgo elevado de alucinacion: al no haber benchmarks publicados ni evaluaciones independientes, no hay evidencia de su fiabilidad factual.
- Idiomas limitados a ingles y chino segun la model card; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no disponible: no se puede garantizar el manejo de conversaciones o documentos largos.
- Los "27 reasoning modes" y "AI Constructs" son convenciones de prompt, no capacidades verificadas; su comportamiento real depende de la implementacion.
- Licencia Apache 2.0 permite uso comercial, pero el autor original no ofrece garantias ni asume responsabilidad sobre el contenido generado.
- El repositorio es una cuantizacion estatica: la calidad puede degradarse en Q2_K y Q3_K_S; el autor recomienda Q4_K_S o superior.
- El modelo base no esta identificado en la informacion disponible, lo que impide conocer su procedencia, datos de entrenamiento y sesgos subyacentes.
- El repo ocupa 190,5 GB; conviene descargar solo la cuantizacion necesaria para evitar consumo innecesario de almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- GitHub de mradermacher: https://github.com/mradermacher
- Perfil de mradermacher en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
