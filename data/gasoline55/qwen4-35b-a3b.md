# gasoline55/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en Hugging Face bajo el identificador `gasoline55/Qwen4-35B-A3B`. Segun la model card, corresponde a la serie abierta Qwen4 y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) de 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido. La model card declara 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones en embeddings de n-gramas y 2.000 millones en un modulo de prediccion multi-token (MTP).

El modelo destaca por una ventana de contexto nativa de 1.048.576 tokens, posible gracias al diseno hibrido de atencion que reduce el espacio de cache. Su pipeline declarado es `image-text-to-text`, por lo que incorpora un codificador de vision ademas del modelo de lenguaje. La model card enfatiza capacidades para tareas agenticas de largo horizonte, generacion de codigo para entregables visuales y creativos, y eficiencia en el coste por tarea gracias a una reduccion del numero de rondas de interaccion y de la verbosidad del razonamiento.

Es relevante porque, con solo 3.000 millones de parametros activos, aspira a ofrecer inferencia economica en despliegues autoalojados con contexto de un millon de tokens, un perfil que lo situa en la categoria de modelos MoE dispersos para agentes y trabajo de conocimiento prolongado. El repositorio ocupa 113,7 GB y los metadatos del Hub reportan 56.823.261.843 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision y modulo MTP |
| Parametros totales | 35B en el modelo de lenguaje (metadatos del Hub: 56.823.261.843 pesos completos), mas 20B en embeddings de n-gramas y 2B en MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

Datos adicionales de la model card: dimension oculta de 2048, vocabulario de 248320 tokens (con padding), 10.000.000 embeddings de n-gramas (bigramas y trigramas en la capa 2), 40 capas con disposicion 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), presupuesto de la atencion dispersa de 512 bloques o 2048 tokens.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion: Gated DeltaNet, una atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128; y Qwen Sparse Attention, con 16 cabezas de Q y 2 de KV, dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128). Las capas MoE emplean 256 expertos con 8 enrutados mas 1 compartido activados y dimension intermedia de 512. Ademas, el modelo incorpora un residuo con puerta (Gated Residual) de 4 ramas y rango de cuello de botella 256, y embeddings de n-gramas que mejoran la calidad sin coste adicional de computo ni de memoria de acelerador, segun la model card.

El modulo MTP consta de 1 capa entrenada con multiples pasos y fue actualizado el 2026/12/07 para mejorar la velocidad de generacion sin cambiar los pesos principales. La model card indica que el modelo paso por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso concreto de RLHF o DPO. Tampoco se especifican los datos de entrenamiento del codificador de vision.

## Capacidades

- Generacion de texto y razonamiento con un modo de pensamiento cuyo esfuerzo puede regularse y que, segun la model card, es mas conciso que en versiones anteriores.
- Procesamiento de imagenes y texto (`image-text-to-text`), con soporte de resolucion configurable (`min_pixels`).
- Generacion de codigo, incluido codigo para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multi-paso y uso de herramientas en flujos de trabajo prolongados.
- Eficiencia de tokens: menos rondas de interaccion y razonamiento mas breve en todos los niveles de esfuerzo.
- Contexto nativo de 1.048.576 tokens para documentos y conversaciones extensos.
- Compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling o function calling: no detallado en la model card, aunque la model card menciona herramientas integradas en el servicio Qwen Cloud.

## Casos de uso

- Analisis de repositorios completos: con un contexto nativo de 1.048.576 tokens, el modelo puede cargar decenas de miles de lineas de codigo y responder preguntas de arquitectura o localizar regresiones sin fragmentar el codigo en trozos.
- Agentes de automatizacion de oficina: la model card orienta el modelo a trabajo de conocimiento de largo horizonte; se usaria para ejecutar flujos multi-paso con herramientas (correo, hojas de calculo, calendarios) en sesiones prolongadas.
- Generacion de interfaces frontend a partir de capturas o disenos: al combinar entrada de imagen y generacion de codigo, permite convertir maquetas en componentes HTML/CSS o React.
- Asistente de documentacion tecnica con imagenes: extraccion de informacion de diagramas, capturas y PDF escaneados junto con texto para generar resumenes o manuales.
- Revision de codigo en pipelines de CI/CD: con 3B de parametros activos y motores como vLLM o SGLang, es viable desplegarlo en infraestructura moderada para revision automatica de pull requests.
- Investigacion sobre documentos extensos: analisis de contratos, normativa o literatura cientifica de cientos de paginas en una sola pasada gracias a la ventana de un millon de tokens.
- Prototipado de videojuegos y escenas 3D: generacion de scripts y codigo de herramientas de modelado, un caso explicitamente mencionado en la model card.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes externas para varias metricas: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (Artificial Analysis), APEX-Agents v1.1 (Mercor), Work360 (benchmark propio) y ChartoGraphy (con `min_pixels` fijado a 4096x32x32). Los valores numericos no estan disponibles en la informacion proporcionada, ya que solo se enlaza la imagen y no se transcriben las cifras.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de calculo, los pesos completos en safetensors ocupan 113,7 GB en el repositorio; en precision de 16 bits los 56.823.261.843 parametros del Hub rondarian 113,6 GB, por lo que la carga completa exige varios aceleradores. Con cuantizacion de 4 bits el peso aproximado bajaria a unos 28-30 GB, y a unos 14-15 GB en 3 bits, aunque la model card no confirma formatos de cuantizacion soportados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por volumen de pesos, el despliegue en precision completa requiere GPU de centro de datos (A100 80 GB, H100 80 GB o superiores) en configuracion multi-GPU. La arquitectura de 3B parametros activos reduce el computo por token, pero no el espacio de pesos.
- Cabe en GPU de consumo: no disponible. Con cuantizacion agresiva podria plantearse en RTX 4090 (24 GB) solo si los pesos se reducen por debajo de ese umbral, algo no confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. La model card recomienda SGLang, vLLM y TokenSpeed para produccion y alto rendimiento. Compatibilidad con llama.cpp u Ollama: no disponible.
- Latencia y throughput estimados: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y que el modulo MTP actualizado mejora la velocidad de generacion, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (este repo) y Qwen Cloud |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Qwen Cloud / blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible |

Los unicos modelos comparables mencionados en la informacion son Qwen4-Max, el modelo insignia de la serie descrito como ultra-disperso para aplicaciones agenticas de largo horizonte, y Qwen3.8-Flash-Next, citado como precedente de la arquitectura Qwen4 en la comunidad. No se proporcionan parametros, contexto ni licencia de ninguno de los dos. No hay datos disponibles para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la model card; como en cualquier modelo generativo, el riesgo persiste, especialmente en tareas agenticas de largo horizonte donde los errores se acumulan entre pasos.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible, por lo que no se garantiza cobertura multilingue. El contexto nativo es de 1.048.576 tokens, pero no se documenta el rendimiento efectivo en ventanas completas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; aun asi, conviene revisar los terminos del servicio Qwen Cloud si se usa la API gestionada, que puede aplicar condiciones distintas.
- La model card declara 35B+20B+2B de parametros, mientras que los metadatos del Hub reportan 56.823.261.843 parametros; conviene verificar antes de dimensionar infraestructura.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la consulta (2027-01-01), por lo que no hay evidencia de validacion por parte de la comunidad ni de terceros.
- La autoria en Hugging Face figura como `gasoline55`, mientras la model card hace referencia a Qwen y a Qwen Cloud; no se puede confirmar si el repositorio es una publicacion oficial.
- El modulo MTP se actualizo el 2026/12/07; la model card afirma que la calidad no se ve afectada, pero no hay verificacion independiente.
- La model card menciona un benchmark propio (Work360) y puntuaciones obtenidas de fuentes externas sin transcripcion de valores; no se pueden auditar los resultados.
- La seccion de quickstart y la guia de SGLang aparecen truncadas en el fragmento disponible, por lo que las instrucciones de despliegue no estan completas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gasoline55/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang (enlace truncado en la informacion): https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard de APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
