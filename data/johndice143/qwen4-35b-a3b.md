# Johndice143/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts desarrollado dentro de la familia Qwen4. Combina 35.000 millones de parametros totales con solo 3.000 millones activados por token, a los que se suman 20.000 millones de parametros de embeddings n-gram y 2.000 millones adicionales para un modulo de prediccion multi-token (MTP). El modelo resuelve el cuello de botella de coste en inferencia de contexto largo mediante una arquitectura hibrida de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con una ventana nativa de 1.048.576 tokens.

Es relevante porque traslada a la serie abierta las tecnicas del modelo insignia Qwen4-Max, orientado a tareas agenticas de largo horizonte. El modelo esta publicado por el usuario Johndice143 en Hugging Face con licencia Apache 2.0 y pesos en formato safetensors, compatible con Transformers, vLLM, SGLang y TokenSpeed. El repositorio ocupa 113,7 GB y el recuento de pesos completos reportado por el Hub es de 56.823.261.843 parametros, coherente con los 35B del LM mas los 20B de n-gram y los 2B de MTP.

La publicacion es muy reciente (30 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, por lo que se trata de un artefacto sin validacion comunitaria todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram; incluye codificador de vision |
| Parametros totales | 35B en el LM + 20B de embedding n-gram + 2B de MTP (56.823.261.843 pesos totales segun el Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo tiene 40 capas organizadas en un patron de 10 bloques, cada uno con 3 sub-bloques de (Gated DeltaNet seguido de MoE) y 1 sub-bloque de (Qwen Sparse Attention seguido de MoE). La dimension oculta es 2048 y el vocabulario (embeddings de tokens y salida del LM) es de 248.320 entradas con padding. La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension de cabeza 128. La atencion dispersa emplea 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de dimension 64, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida con dimension 128, y un presupuesto de 512 bloques o 2048 tokens.

El MoE consta de 256 expertos de dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Los embeddings n-gram son 10 millones de bigramas y trigramas aplicados en la capa 2. El bloque de residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El modulo MTP es de una capa y se entreno con multiples pasos; segun la model card, su actualizacion del 7 de diciembre de 2026 mejoro la velocidad de generacion sin cambiar los pesos del modelo principal.

El entrenamiento comprendio pre-entrenamiento y post-entrenamiento, e integro trabajo sobre flujos de conocimiento profesional para reforzar la capacidad agentica de largo horizonte. Tambien se declara una mejora de eficiencia de tokens: menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contexto largo de hasta 1.048.576 tokens.
- Comprension de imagenes: el pipeline declarado es image-text-to-text y el modelo incluye codificador de vision.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas multi-paso, comparando con benchmarks como Terminal Bench 4.1 y APEX-Agents v1.1.
- Programacion orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens con niveles de esfuerzo de razonamiento diferenciados; la model card menciona parametros de razonamiento, pero no se describen como etiquetas think literales en los metadatos.
- Decodificacion acelerada mediante el modulo MTP de 1 capa.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling: la model card menciona herramientas integradas en el servicio Qwen Cloud, pero no explicita el soporte de function calling dentro del modelo abierto.

## Casos de uso

- Asistentes agenticos de larga duracion: con 1.048.576 tokens de contexto nativo y un coste de cache muy reducido por la atencion lineal, el modelo puede mantener estado de tareas prolongadas sin reenviar el historial completo.
- Automatizacion de terminal y entornos de desarrollo: el rendimiento reportado en Terminal Bench 4.1 y FrontierCode-AA 2.0 apunta a agentes que ejecutan comandos y corrigen errores en bucles largos.
- Desarrollo frontend y prototipado visual: la combinacion de vision y generacion de codigo permite iterar sobre capturas de interfaz para producir componentes funcionales.
- Flujos industriales y de conocimiento profesional: el benchmark interno Work360 evalua tareas profesionales; el modelo es adecuado para procesos documentales con entrada de imagenes y texto.
- Analisis de documentos extensos en contexto propio: 1M de tokens permite procesar libros tecnicos, expedientes o bases de codigo completas sin fragmentacion.
- Servicio de inferencia de alta concurrencia: al activar solo 3B parametros por token, el modelo se sirve con vLLM, SGLang o TokenSpeed en nodos multi-GPU, con menor coste por peticion que un modelo denso de 35B.
- Analisis multimodal de graficos y diagramas: el benchmark ChartoGraphy se evaluo con min_pixels fijado a 4096x32x32, lo que indica soporte para interpretacion de graficos complejos.
- Autoalojamiento local en entornos con presupuesto de memoria: el bajo numero de parametros activos reduce la demanda de ancho de banda de memoria frente a alternativas densas.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no tabula cifras en el texto proporcionado. Los benchmarks citados en las notas al pie son: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy (con min_pixels = 4096x32x32). Los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 113,7 GB en safetensors, lo que sugiere pesos en 16 bits; las cuantizaciones no estan publicadas en el repo.
- GPU recomendadas: no indicadas por el autor. El despliegue en inferencia de gran escala se asocia en la model card a motores como SGLang, vLLM y TokenSpeed.
- Encaje en GPU de consumo: no se especifica. Los 35B totales implican que la carga completa de pesos supera ampliamente la VRAM de tarjetas de consumo actuales; no hay datos verificados de cuantizacion para afirmar lo contrario.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed. Tambien existe el servicio gestionado Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput: la model card afirma mejoras de velocidad con la actualizacion del modulo MTP y una cache de atencion mucho menor, pero no publica cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos tabulados de los modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram, +2B MTP) | 1.048.576 tokens | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes y se creo el 30 de diciembre de 2026: no existe validacion comunitaria de la integridad de los pesos ni confirmacion de que el checkpoint corresponda al oficial.
- La model card no documenta sesgos, datos de entrenamiento ni composicion del corpus, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinacion no cuantificado: no hay resultados publicados de benchmarks de fidelidad o factualidad en la informacion disponible.
- Ambito de idiomas no declarado en los metadatos; no se garantiza un rendimiento equilibrado fuera de los idiomas de entrenamiento no especificados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni soporte del autor del repositorio.
- El contexto de 1.048.576 tokens es nativo segun la model card, pero no hay mediciones verificadas de degradacion de calidad a longitudes extremas.
- Los resultados de benchmarks solo aparecen como imagen; no se han podido extraer cifras verificables.
- El modelo se ofrece mediante un usuario particular y no como repositorio oficial de la organizacion Qwen, por lo que se recomienda contrastar los hashes de los archivos antes de desplegarlo en produccion.
- La cuantizacion no esta disponible oficialmente, lo que dificulta el despliegue en memoria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Johndice143/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
