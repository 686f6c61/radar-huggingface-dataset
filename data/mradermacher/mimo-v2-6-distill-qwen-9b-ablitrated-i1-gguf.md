# mradermacher/MiMo-V2.6-Distill-Qwen-9B-Ablitrated-i1-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-Ablitrated-i1-GGUF es la cuantizacion en formato GGUF, generada con imatrix, del modelo Hikari07jp/MiMo-V2.6-Distill-Qwen-9B-Ablitrated. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos abiertos. El modelo subyacente es un destilado de la familia MiMo V2.6 sobre una base Qwen de 9B parametros, al que se le ha aplicado una ablacion de rechazos (abliteration) mediante steering de activaciones con pesos "horneados" y sin hooks en tiempo de ejecucion.

El interes practico de esta publicacion es doble. Por un lado, ofrece un modelo de ~9B en decenas de variantes de cuantizacion (desde IQ1_S de 2,8 GB hasta Q6_K), lo que permite desplegarlo en hardware de consumo. Por otro, la ablacion de rechazos elimina el sesgo de negativa del modelo original, algo relevante para investigadores que estudian alineamiento, robustez y comportamiento de modelos abiertos, y para desarrolladores que necesitan un modelo local con menos friccion en tareas de agente.

La model card es escasa: no documenta longitud de contexto, composicion del dataset de entrenamiento ni resultados de benchmarks. Los datos tecnicos disponibles provienen de los metadatos del repositorio y de la lista de cuantizaciones publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, segun el nombre del modelo); detalles no disponibles |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (tambien hay cuantizaciones estaticas en repo separado) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer derivado de Qwen con 8.953.803.264 parametros. El nombre indica que es un modelo destilado (Distill) de MiMo V2.6 sobre una base Qwen de 9B, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada es la ablacion de rechazos: el modelo base Hikari07jp/MiMo-V2.6-Distill-Qwen-9B-Ablitrated incorpora "baked weights" y steering de activaciones sin hooks (no-hook), es decir, la modificacion del comportamiento de rechazo esta integrada en los pesos en lugar de aplicarse mediante intervenciones en tiempo de inferencia. Las etiquetas del repositorio indican tambien orientacion agentica (agentic), destilacion y uso de herramientas (tool-use). Esta version concreta anade cuantizacion con imatrix (i1), que calibra los tensores con un dataset de calibracion para mejorar la calidad respecto a cuantizaciones estaticas del mismo tamano.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational).
- Uso de herramientas y function calling (etiquetas tool-use y agentic).
- Razonamiento multi-paso orientado a agentes, segun las etiquetas del repositorio.
- Capacidades de vision: la model card del cuantizador indica que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico; no se detalla el soporte multimodal mas alla de esa mencion.
- Comportamiento con rechazos ablacionados: menor tendencia a negarse a responder, por diseno del modelo base.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento al eliminar la ablacion de rechazos, comparando respuestas con el modelo base sin ablacionar en el mismo hardware.
- Agentes locales con tool calling: al estar disponible en GGUF y con etiqueta agentic, puede ejecutarse con llama.cpp u Ollama en una estacion de trabajo y conectarse a herramientas locales (shell, APIs internas) sin depender de la nube.
- Prototipado de asistentes conversacionales en ingles: las variantes Q4_K_M (5,7 GB) o Q5_K_M permiten iterar rapidamente en una GPU de consumo con latencia baja.
- Evaluacion de cuantizaciones: el repositorio ofrece mas de veinte variantes i1, lo que facilita medir la degradacion de calidad entre IQ2 y Q6_K en tareas concretas antes de fijar una version para produccion.
- Despliegue en entornos con recursos limitados: la variante IQ1_S (2,8 GB) o IQ2_M (3,7 GB) permite ejecutar el modelo en equipos con poca VRAM o incluso en CPU, a costa de calidad.
- Pipelines de generacion de codigo y texto en local: con licencia MIT y pesos GGUF, puede integrarse en flujos internos donde no se permite enviar datos a servicios externos.
- Docencia y experimentacion: servir el modelo con llama.cpp en un portatil con GPU discreta para demostrar tecnicas de cuantizacion y ablacion en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar KV cache): IQ1_S ~2,8 GB; IQ2_M ~3,7 GB; IQ3_M ~4,5 GB; IQ4_XS ~5,3 GB; Q4_K_M ~5,7 GB; Q5_K_M y Q6_K por encima de 6 GB (el tamano exacto de Q6_K no figura en la lista proporcionada).
- GPU de consumo: las variantes hasta Q4_K_M caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070); Q5_K_M y Q6_K requieren 8-12 GB (RTX 4070, RTX 3080) dejando margen para el contexto.
- GPU profesionales: A100, H100 o L40S permiten servir el modelo en BF16/FP16 con throughput alto y contexto largo, aunque el contexto maximo no esta documentado.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; tambien es posible usar llama-cpp-python. vLLM y TGI no consumen GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Vision: si se usa la capacidad multimodal, hay que descargar los ficheros mmproj del repositorio estatico de mradermacher.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-Ablitrated-i1-GGUF (este) | ~8,95B | no disponible | MIT | GGUF (i1) | Ablacion de rechazos, orientado a agentes |
| Hikari07jp/MiMo-V2.6-Distill-Qwen-9B-Ablitrated | ~8,95B | no disponible | MIT | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/MiMo-V2.6-Distill-Qwen-9B-Ablitrated-GGUF | ~8,95B | no disponible | MIT | GGUF (estatico) | Misma base, cuantizaciones estaticas en lugar de imatrix |

No se dispone de datos de rendimiento para comparar con alternativas de otros autores; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Solo ingles: el campo language declara exclusivamente en, por lo que el rendimiento en castellano no esta garantizado.
- Ablacion de rechazos: el modelo ha sido modificado para reducir negativas; puede generar contenido que el modelo original rechazaria. No es adecuado para aplicaciones donde se requiera un filtrado de seguridad estricto sin capas adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; como todo modelo de ~9B, la tasa de alucinacion puede ser significativa en dominios especializados.
- Sesgos: no documentados; al derivar de Qwen y de un proceso de destilacion, hereda los sesgos de sus datos de origen, que no se detallan.
- Contexto desconocido: no se especifica la ventana de contexto, lo que impide planificar tareas de documento largo con garantias.
- Cuantizaciones muy agresivas: las variantes IQ1 e IQ2 degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas en esta ficha; conviene revisar el repositorio original.
- Model card incompleta: no hay informacion sobre dataset, proceso de destilacion ni evaluaciones, lo que limita la confianza para produccion.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/MiMo-V2.6-Distill-Qwen-9B-Ablitrated-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/MiMo-V2.6-Distill-Qwen-9B-Ablitrated-GGUF
- Modelo base: https://huggingface.co/Hikari07jp/MiMo-V2.6-Distill-Qwen-9B-Ablitrated
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MiMo-V2.6-Distill-Qwen-9B-Ablitrated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
