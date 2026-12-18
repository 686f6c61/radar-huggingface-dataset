# Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF

## Resumen

Mistral-5-Nano-95B-A7B-Preview-GGUF es una conversion a formato GGUF del checkpoint Mistral-5-Nano-95B-A7B-Preview, un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI y distribuido en el Hub bajo el identificador mistralai/NemoChonk-Nano-95B-A7B-Preview. La conversion la firma el usuario Hob-forge y mantiene intactos los pesos empaquetados de los expertos en formato MXFP4, con matrices compartidas en Q8_0 y parametros de normalizacion y SSM en F32, sin recuantizacion con imatrix ni recetas mixtas.

El modelo cuenta con 95.192.439.439 parametros totales y, segun la model card, 6.7B parametros activos por token, lo que lo situa en la categoria de MoE de gran escala con activacion dispersa. Su interes practico radica en que permite ejecutar un modelo de casi 95B parametros en hardware de consumo o en configuraciones hibridas GPU+CPU gracias al offload de expertos MoE a CPU y a la cuantizacion MXFP4. La conversacion GGUF ocupa 53,4 GB repartida en dos ficheros (32 GiB y 18 GiB).

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del repositorio de conversion; no se dispone de documentacion tecnica adicional del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts); la model card menciona parametros SSM, por lo que se infiere una arquitectura hibrida con componentes de espacio de estados, aunque el detalle no esta disponible |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6.7B (segun la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card indica que la atencion dispersa de contexto largo no esta habilitada en el PR de llama.cpp y recomienda usar `-c 2048` explicitamente |
| Tipos de cuantizacion | MXFP4 para los expertos enrutados, Q8_0 para matrices compartidas, F32 para normas y parametros SSM |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (licencia "other" en el Hub) |
| Formato de pesos | GGUF (dos shards: 32 GiB y 18 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 95,2B parametros totales y 6,7B activos. La model card de la conversion menciona explicitamente parametros SSM (state space model) almacenados en F32, lo que apunta a una arquitectura hibrida que combina capas de atencion con capas de espacio de estados, aunque no se detalla la proporcion ni el diseno exacto. Los expertos enrutados se almacenan en formato MXFP4 empaquetado, un formato de punto flotante de 4 bits con exponente compartido que Mistral emplea en sus checkpoints open weight recientes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal mas alla de la mencion a la atencion dispersa de contexto largo, que segun la model card no esta habilitada en la implementacion actual de llama.cpp (PR #35028). El modelo base fue convertido con `convert_hf_to_gguf.py` en modo `--mistral-format --outtype q8_0` y dividido en dos ficheros de hasta 35G.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento explicito mediante etiquetas think (la model card muestra un ejemplo de razonamiento limpio con 62 tokens en una prueba aritmetica).
- Resolucion de problemas aritmeticos secuenciales y explicaciones tecnicas coherentes, segun las pruebas de humo documentadas por el autor de la conversion.
- Generacion de codigo ejecutable: la model card reporta que una funcion Python `is_balanced` paso todas las aserciones unitarias ocultas.
- Capacidad de seguir cadenas de operaciones multi-paso sin bucles de repeticion, segun las verificaciones 3/3 del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente evidenciado por el modo think y las pruebas de razonamiento secuencial, pero sin documentacion especifica de agentes.
- Capacidades multilingues: no disponibles.
- Vision, audio y otras modalidades: no disponibles; la model card indica explicitamente que la vision, MTP y la atencion dispersa de contexto largo no estan habilitadas en el PR actual de llama.cpp.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).

## Casos de uso

- Razonamiento aritmetico y matematico de varios pasos en local: el modelo ha demostrado resolver cadenas de operaciones secuenciales con razonamiento limpio, por lo que es adecuado para asistentes de calculo simbolico o verificacion de expresiones en entornos sin conexion.
- Generacion de codigo en pipelines de desarrollo: la prueba de humo con `is_balanced` sugiere capacidad para producir funciones Python correctas; puede integrarse en flujos de autocompletado o generacion de tests con llama.cpp como backend.
- Explicaciones tecnicas y documentacion: el modelo genera explicaciones coherentes de estructuras de datos (arboles binarios de busqueda en la prueba documentada), util para asistentes de documentacion tecnica.
- Despliegue en hardware de consumo con offload hibrido: gracias a los 6,7B parametros activos y al offload de expertos MoE a CPU (`--cpu-moe`), puede ejecutarse en estaciones con GPU de gama alta y RAM suficiente, sin necesidad de un cluster.
- Prototipado de asistentes conversacionales: el tag `conversational` y el soporte de plantilla Jinja (`--jinja`) permiten montar un servidor de chat local con `llama-server` para pruebas de concepto.
- Evaluacion de modelos MoE de gran escala en investigacion: la conversion preserva los pesos MXFP4 originales sin recuantizacion, lo que la hace util para reproducir el comportamiento del checkpoint oficial en entornos llama.cpp.
- Experimentacion con arquitecturas hibridas SSM+atencion: al mantener los parametros SSM en F32, sirve como base para estudiar el comportamiento de este tipo de arquitecturas en inferencia cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta tres pruebas de humo cualitativas (aritmetica secuencial, explicacion tecnica de un BST y generacion de codigo Python) sin metricas comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 53,4 GB en dos ficheros (32 GiB + 18 GiB). Con offload completo de expertos a CPU (`--cpu-moe`), la VRAM necesaria se reduce a las matrices compartidas y capas no-MoE, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, configuraciones con 24 GB o mas de VRAM (RTX 4090, A6000, A100, H100) son las candidatas razonables, pero no hay datos confirmados.
- Cabe en consumer GPU: si, con offload hibrido GPU+CPU de los expertos MoE; el ejemplo de la model card usa `-ngl 99 --cpu-moe -c 2048 -t 8 -fa on`.
- Opciones de despliegue: llama.cpp (rama `xsn/nemochonk`, PR #35028, commit `c6a808e`, o posterior merge en mainline) mediante `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Requisito critico: es necesario un build de llama.cpp que incluya el PR #35028 o su merge posterior; versiones anteriores no cargaran el modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica referencia directa es el checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, del que esta conversion es una version cuantizada a GGUF (95,2B parametros totales, 6,7B activos, licencia Mistral 5 Ecosystem Open Weight License). No se pueden establecer comparaciones cuantitativas con alternativas como otros MoE de Mistral o de terceros sin inventar datos.

## Limitaciones y advertencias

- La implementacion actual de llama.cpp (PR #35028) es solo texto: vision, MTP y atencion dispersa de contexto largo no estan habilitadas. Hay que pasar `-c 2048` explicitamente hasta que llegue el soporte upstream de contexto largo.
- El contexto efectivo esta limitado a 2048 tokens en la configuracion recomendada, lo que restringe tareas que requieran ventanas largas.
- Requiere un build especifico de llama.cpp (rama `xsn/nemochonk` o mainline con el PR #35028 mergeado); no funciona con versiones estandar.
- La licencia Mistral 5 Ecosystem Open Weight License es una licencia "other" con terminos propios; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion documentados; al ser un modelo de 95B con 6,7B activos, el riesgo de alucinacion en dominios especializados no puede descartarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la verificacion se limita a tres pruebas de humo del autor de la conversion; no hay validacion independiente.
- La cuantizacion MXFP4 de los expertos puede degradar la precision respecto al checkpoint original en tareas sensibles, aunque la model card afirma preservar los pesos originales sin recuantizacion.
- No se dispone de informacion sobre el pipeline, los idiomas ni el rendimiento en benchmarks estandar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Hob-forge/Mistral-5-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE.md dentro del repositorio GGUF
