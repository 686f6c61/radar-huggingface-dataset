# dinykk/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision de la familia Qwen4, publicado en el Hub bajo el espacio de nombres del usuario dinykk (https://huggingface.co/dinykk/Qwen4-35B-A3B). El repositorio contiene pesos y ficheros de configuracion en formato Hugging Face Transformers, con 56.823.261.843 parametros totales contabilizados en los metadatos del Hub y un tamano de repositorio de 113,7 GB. Su pipeline declarado es image-text-to-text y la licencia es Apache 2.0.

La model card describe el modelo como un LM de 35B de parametros con 3B activos, mas un embedding de n-gramas de 20B y un modulo de prediccion multi-token (MTP) de 2B. Se apoya en una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa MoE de 256 expertos, lo que permite un contexto nativo de 1.048.576 tokens con una huella de cache reducida. El objetivo declarado es la ejecucion de tareas agenticas de largo horizonte, con enfasis en flujos de trabajo profesionales, programacion y entregables visuales.

Es relevante ahora porque la model card situa esta serie como la apertura de la gama Qwen4 (tras Qwen3.8-Flash-Next y Qwen4-Max) y porque el propio autor lo presenta como compatible con motores de servido de produccion como vLLM, SGLang y TokenSpeed. No obstante, el repositorio no presenta descargas ni likes en el momento de la consulta y no incluye datos verificables de benchmarks en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision, n-gram embeddings y modulo MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); segun model card: 35B del LM + 20B de n-gram embedding + 2B de MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors; no se detallan formatos cuantizados publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El bloque de lenguaje tiene 40 capas con un patron de disposicion de 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), dimension oculta de 2048 y vocabulario de 248320 entradas con padding. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128); el presupuesto de atencion dispersa es de 512 bloques o 2048 tokens. La capa MoE dispone de 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512 por experto. Ademas incluye un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un embedding de n-gramas de 10.000.000 de entradas (bigramas y trigramas en la capa 2).

Segun la model card, el entrenamiento cubre pre-entrenamiento y post-entrenamiento, pero no se especifica el numero de tokens, la composicion del corpus ni si se aplico RLHF o DPO. El modulo MTP tiene 1 capa entrenada con multiples pasos y fue actualizado el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin cambiar los pesos del modelo principal. La innovacion tecnica principal es la combinacion de atencion lineal con atencion dispersa de presupuesto fijo, que reduce el coste de la cache KV en secuencias muy largas, junto con el embedding de n-gramas como forma de mejorar la calidad sin coste adicional de computo o memoria.

## Capacidades

- Generacion de texto y razonamiento en multiples pasos, con niveles de esfuerzo de razonamiento mas concisos y mejor diferenciados segun la model card.
- Entrada de imagen y texto (pipeline image-text-to-text), con evaluacion declarada en la tarea ChartoGraphy configurando min_pixels a 4096x32x32.
- Programacion y desarrollo de software, incluido codigo para deliverables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: la model card cita los benchmarks Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1 y Work360.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas corto por ronda en todos los niveles de esfuerzo.
- Ventana de contexto de 1.048.576 tokens para tareas que requieren mantener estado durante largas sesiones.
- Decodificacion acelerada mediante modulo MTP, con actualizacion dedicada a la velocidad de generacion.
- Compatibilidad declarada con Hugging Face Transformers, vLLM, SGLang y TokenSpeed; etiqueta endpoints_compatible en el Hub.
- Soporte de tool calling / function calling: no se detalla de forma especifica en la model card, aunque la orientacion agentica y la mencion a herramientas oficiales en la API gestionada lo sugieren.

## Casos de uso

- Asistentes de trabajo de largo horizonte: tareas que requieren mantener contexto entre muchas interacciones, como la redaccion y revision de documentos extensos o el seguimiento de proyectos, aprovechando la ventana nativa de 1.048.576 tokens y el menor numero de rondas de interaccion.
- Automatizacion de flujos industriales y profesionales: la model card define Work360 como benchmark interno de flujos industriales, por lo que el modelo es adecuado para agentes que encadenan pasos sobre herramientas internas en entornos con procesos repetitivos.
- Desarrollo frontend asistido: generacion y modificacion de codigo de interfaz, con soporte de imagenes para interpretar capturas o maquetas y producir componentes coherentes con ellas.
- Cadena de herramientas documentales: procesado de documentos con graficos o tablas, dado el pipeline image-text-to-text y la evaluacion especifica en ChartoGraphy con una configuracion de min_pixels concreta.
- Agentes de terminal y automatizacion de sistemas: el modelo se evalua en Terminal Bench 4.1 y AutomationBench-AA, lo que lo hace candidato para agentes que ejecutan ordenes y automatizan tareas sobre entornos de consola.
- Despliegue autoalojado con alta concurrencia: con 3B parametros activos y motores como vLLM o SGLang, permite servir la variante en infraestructura propia con un coste por token reducido frente a modelos densos de tamano equivalente.
- Analisis de repositorios y bases de codigo grandes: la ventana de contexto permite cargar arboles de codigo extensos y razonar sobre ellos sin troceado agresivo, reduciendo la perdida de dependencias entre ficheros.
- Diseno y prototipado 3D o de videojuegos: la model card cita explicitamente este ambito como objetivo de mejora en la generacion de codigo para entregables creativos.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero no publica la tabla en texto, por lo que no hay cifras verificables disponibles en la informacion proporcionada. Se citan como fuentes de parte de las puntuaciones Artificial Analysis (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA) y el leaderboard de Mercor para APEX-Agents v1.1, ademas del benchmark interno Work360 y ChartoGraphy.

No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Qwen4-35B-A3B | Referencia |
|---|---|---|
| Terminal Bench 4.1 | no disponible en texto | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible en texto | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible en texto | Artificial Analysis |
| AutomationBench-AA | no disponible en texto | Artificial Analysis |
| APEX-Agents v1.1 | no disponible en texto | Leaderboard de Mercor |
| Work360 | no disponible en texto | Benchmark interno del autor |
| ChartoGraphy | no disponible en texto | Evaluado con min_pixels 4096x32x32 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras del autor. Como referencia por tamano, 56,8B de parametros totales en bf16 requieren del orden de 113 GB de pesos (coincide con el tamano de repo de 113,7 GB); en el repositorio no se publican variantes cuantizadas.
- Al ser un MoE con 3B parametros activos, el coste de computo por token es bajo, pero la memoria debe alojar todos los expertos, por lo que el cuello de botella es la capacidad de VRAM, no la velocidad.
- GPU recomendadas: no disponible en la documentacion. Por el tamano de pesos, el despliegue en precision completa exige nodos multi-GPU de clase H100, H200 o superiores; el modelo no cabe en una GPU de consumo en bf16.
- Cuantizacion: sin formatos publicados por el autor; cualquier despliegue en GPU de consumo requeriria cuantizar a 8 bits o menos, cosa no documentada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. Tambien hay una API gestionada en Qwen Cloud con el nombre de modelo qwen4-35b-a3b.
- Latencia y throughput: no se publican cifras; la model card solo indica que la eficiencia y el rendimiento varian de forma significativa segun el framework y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks comparativos utilizables, por lo que la comparativa se limita a datos estructurales y de licencia disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM / 3B activos (56,8B totales con n-gram embedding y MTP) | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | mencionado en la model card |
| Qwen4-Max | no disponible | no disponible | no disponible | blog citado en la model card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

El profilo diferencial frente a la serie descrita en la propia model card es la apertura de pesos con licencia permisiva de una arquitectura con atencion lineal mas dispersa y ventana de un millon de tokens, frente a los modelos citados de la familia (Qwen3.8-Flash-Next y Qwen4-Max), de los que no se ofrecen parametros ni contexto en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. El repositorio no indica idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- Riesgo de alucinacion: no cuantificado; la ventana de un millon de tokens puede aumentar la probabilidad de recuperar informacion incorrecta en contextos muy extensos, aunque no existen mediciones publicadas.
- Idiomas: campo de idiomas vacio en el Hub; no hay garantia documentada de cobertura en castellano.
- Contexto y memoria: aunque la ventana es de 1.048.576 tokens, la memoria necesaria para el contexto completo y para los 256 expertos no se detalla; el autor no publica estimaciones de VRAM ni de throughput.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el repositorio esta alojado en el espacio de un usuario (dinykk) y no consta verificacion de que corresponda a un artefacto oficial de la organizacion Qwen.
- Repositorio sin uso registrado: 0 descargas y 0 likes en el momento de la consulta; es un artefacto recien creado (27 de diciembre de 2026) sin validacion de la comunidad.
- Compatibilidad de frameworks: la model card exige versiones recientes de los motores de servido; versiones antiguas podrian dar resultados incorrectos o no cargar el modelo.
- La actualizacion del modulo MTP del 7 de diciembre de 2026 modifica la velocidad de generacion; conviene fijar la revision del repositorio en entornos de produccion para evitar cambios de comportamiento.
- Los resultados de benchmark solo se presentan en una imagen alojada fuera del repositorio y parcialmente citados de terceros (Artificial Analysis, Mercor); conviene verificarlos en la fuente original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dinykk/Qwen4-35B-A3B
- Servicio gestionado Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud (portal): https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Imagen de resultados de benchmark: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (URL truncada en la informacion disponible)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- vLLM: no disponible en la informacion proporcionada
- TokenSpeed: no disponible en la informacion proporcionada
