# mradermacher/Flint-v1.1-abliterated-GGUF

## Resumen

Flint-v1.1-abliterated-GGUF es la distribucion en formato GGUF del modelo Flint-v1.1-abliterated, una variante "abliterated" (sin censura) del modelo Flint v1.1 desarrollado por orcarouter. La version GGUF la publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face que produce versiones optimizadas de modelos para su uso en hardware de consumo. El modelo base es un transformer de tipo mezcla de expertos (MoE) con aproximadamente 39.785 millones de parametros totales, orientado a razonamiento, generacion de codigo, uso agentico y conversacion.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales en un mismo paquete: arquitectura MoE, licencia Apache 2.0 (permisiva para uso comercial) y una modificacion "abliterated" que elimina los mecanismos de rechazo del modelo original. Esta ultima caracteristica lo hace especialmente interesante para investigacion de seguridad (red teaming) y para aplicaciones que requieren respuestas sin filtros editoriales, pero tambien conlleva riesgos importantes que se detallan en la seccion de limitaciones.

El modelo declara soporte para ingles y chino, y se distribuye en once cuantizaciones GGUF que van desde Q2_K (14,8 GB) hasta Q8_0 (42,5 GB), lo que permite desplegarlo en un rango amplio de hardware, desde GPUs de consumo con 16-24 GB de VRAM hasta estaciones de trabajo con multiples aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 39.785.287.456 (~39,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones con imatrix en repo i1-GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en safetensors) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con mezcla de expertos (MoE), segun los tags declarados en la model card. Los parametros totales ascienden a 39.785.287.456, aunque no se especifica cuantos estan activos por token ni el numero de expertos ni la estrategia de enrutamiento. Tampoco se detalla la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

La informacion disponible no incluye datos sobre el numero de tokens de entrenamiento, la mezcla de datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La variante "abliterated" implica que se ha aplicado una tecnica de ablacion de direcciones de activacion para eliminar el comportamiento de rechazo, un procedimiento habitual en la comunidad de modelos sin censura que modifica los pesos para suprimir la direccion latente asociada a las negativas del modelo. No se documenta el metodo exacto ni el grado de ablacion aplicado. El autor original del modelo base es orcarouter, y mradermacher se limita a producir las cuantizaciones estaticas y ponderadas (imatrix).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte declarado para dialogos.
- Razonamiento (tag "reasoning"), presumiblemente con cadenas de pensamiento o modo de razonamiento extendido, aunque no se detalla el mecanismo.
- Generacion de codigo (tag "coding"), orientada a tareas de programacion y posiblemente completado y explicacion de codigo.
- Capacidades agenticas (tag "agentic"), lo que sugiere soporte para planificacion multi-paso y uso de herramientas, aunque no se confirma tool calling explicito.
- Multilingue limitado a ingles y chino.
- Modo sin censura (abliterated/uncensored): el modelo no aplica los rechazos tipicos de los modelos alineados, lo que lo hace adecuado para red teaming y generacion de contenido sin filtros.
- No se declaran capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion de seguridad y red teaming: el caracter abliterated permite probar la robustez de sistemas de moderacion y estudiar como responde un modelo sin alineacion ante prompts adversarios, lo que resulta util para disenar defensas y filtros en produccion.
- Generacion de codigo en pipelines internos: con cuantizaciones Q4_K_M (24,3 GB) o Q5_K_M (28,4 GB) puede desplegarse en estaciones de trabajo con una sola GPU de 24-32 GB para autocompletado, generacion de tests y refactorizacion, gracias a su orientacion explicita a coding.
- Asistentes conversacionales sin filtros editoriales: para aplicaciones de escritura creativa, guiones o narrativa que requieren respuestas sin las restricciones tipicas de los modelos alineados, el modo abliterated evita rechazos innecesarios.
- Agentes autonomos de investigacion: el tag agentic sugiere capacidad para descomponer tareas y ejecutar pasos multiples; puede integrarse en flujos de recopilacion y sintesis de informacion, aunque requiere validacion externa por el riesgo de alucinacion.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K (14,8 GB) y Q3_K_M (19,2 GB) caben en GPUs de 16-24 GB, lo que permite ejecutar un MoE de ~40B en equipos domesticos con llama.cpp u Ollama para experimentacion y prototipado.
- Analisis de documentos en ingles y chino: con contexto suficiente (no documentado) podria emplearse para resumen y extraccion de informacion en entornos bilingues, aunque la falta de datos sobre la ventana de contexto obliga a validar este uso empiricamente.
- Generacion de datos sinteticos para entrenamiento: la ausencia de rechazos facilita la produccion de datasets diversos, incluyendo escenarios que los modelos alineados declinarian generar, siempre con supervision humana y filtros posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~14,8 GB; Q3_K_M ~19,2 GB; Q4_K_M ~24,3 GB; Q5_K_M ~28,4 GB; Q6_K ~32,8 GB; Q8_0 ~42,5 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que no se puede calcular sin conocer la longitud de contexto y la configuracion de atencion.
- GPU recomendadas: para Q8_0 o Q6_K, una A100 80 GB o H100; para Q5_K_M/Q6_K, una RTX 4090 (24 GB) no basta sola, se requiere A6000 (48 GB) o dos GPUs de 24 GB; para Q4_K_M y Q4_K_S, una RTX 4090 o RTX 3090 de 24 GB es suficiente; para Q3_K_M y Q2_K, una RTX 4080/4070 Ti Super de 16 GB puede ser suficiente.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas (Q2_K, Q3_K_S, Q3_K_M) con GPUs de 16-24 GB, y en Q4_K_S/Q4_K_M con 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; tambien puede usarse vLLM si se convierte o se emplea el modelo base en safetensors, aunque el formato nativo de este repo es GGUF.
- Latencia y throughput estimados: no disponible. Al ser un MoE, el throughput depende del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-GGUF | ~39,8B (MoE) | no disponible | Apache 2.0 | GGUF | Version sin censura, cuantizada por mradermacher |
| Modelo base orcarouter/Flint-v1.1-abliterated | ~39,8B (MoE) | no disponible | Apache 2.0 | safetensors | Pesos completos sin cuantizar |
| Flint v1.1 (original, no abliterated) | no disponible | no disponible | no disponible | no disponible | Version alineada del mismo modelo; no se dispone de ficha en la informacion proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de la misma categoria en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El caracter abliterated elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es apto para aplicaciones de cara al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, especialmente en un modelo sin alineacion y sin datos publicados de evaluacion; cualquier uso en produccion requiere verificacion factual.
- No se documenta la longitud de contexto, lo que impide garantizar el rendimiento en tareas de contexto largo; hay que validarlo empiricamente.
- Soporte multilingue limitado a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo base ni sobre el cumplimiento normativo en jurisdicciones con restricciones sobre contenido generado.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos especificos, pero al ser un modelo abliterated es probable que los sesgos presentes en los datos de entrenamiento se manifiesten sin la atenuacion que aporta la alineacion.
- La fecha de creacion del repositorio (2026-12-04) y la ausencia de likes y de documentacion detallada sugieren un modelo reciente y poco validado por la comunidad; conviene tratarlo con cautela.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-GGUF
- Modelo base: https://huggingface.co/orcarouter/Flint-v1.1-abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Flint-v1.1-abliterated-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Flint-v1.1-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
