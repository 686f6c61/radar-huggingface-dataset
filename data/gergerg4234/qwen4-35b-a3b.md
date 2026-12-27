# gergerg4234/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE), publicado en el Hub por el usuario gergerg4234 bajo licencia Apache 2.0. Segun los metadatos del Hub, el checkpoint totaliza 56.823.261.843 parametros de pesos, con un tamaño de repositorio de 113,7 GB y formato safetensors para la libreria transformers. La model card lo presenta como parte de la serie abierta Qwen4, con 35B de parametros en el modelo de lenguaje y 3B activados por token, mas 20B de embeddings n-gram y 2B correspondientes al modulo MTP.

La propuesta tecnica se apoya en una arquitectura hibrida que alterna Gated DeltaNet (atencion lineal) con Qwen Sparse Attention, lo que reduce el coste de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. El checkpoint incluye codificador de vision y esta orientado a tareas de tipo image-text-to-text, con enfasis declarado en flujos agente de larga duracion, generacion de codigo y productividad profesional.

Su relevancia actual radica en la combinacion de esparsidad alta (256 expertos, 8 enrutados mas 1 compartido), atencion lineal y contexto de un millon de tokens en un modelo abierto: un perfil pensado para despliegue local o autoalojado con requisitos de memoria y latencia inferiores a los de un transformer denso equivalente. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye datos verificables de entrenamiento ni resultados numericos de benchmarks en el texto proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con embeddings n-gram y modulo MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); model card: 35B en el LM + 20B n-gram + 2B MTP |
| Parametros activos | 3B aproximados en el LM (model card: "35B with 3B activated") |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos de arquitectura recogidos en la model card: dimension oculta 2048, 40 capas, layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), vocabulario padded de 248320, Gated Residual con 4 ramas y rank de cuello de botella 256, y 10.000.000 de embeddings n-gram (bigramas/trigramas) en la capa 2. El modulo MTP consta de 1 capa entrenada en multi-step.

## Arquitectura y entrenamiento

El modelo es un lenguaje causal con codificador de vision, entrenado en dos fases: pre-entrenamiento y post-entrenamiento. En el bloque de atencion combina dos mecanismos: por un lado, Gated DeltaNet con atencion lineal, 32 cabezas para V y 16 para QK, dimension de cabeza 128; por otro, Qwen Sparse Attention con 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE 64, indexador MQA con 4 cabezas de consulta y 1 de clave compartida, dimension de cabeza 128 y un presupuesto de atencion dispersa de 512 bloques o 2048 tokens. El router MoE selecciona 8 expertos enrutados mas 1 compartido de un total de 256, con dimension intermedia de experto 512. Ademas de los parametros del LM, incorpora una tabla de embeddings n-gram (10 millones de entradas) que mejora calidad sin coste adicional de computo ni memoria, y un modulo de Multi-Token Prediction de una capa para acelerar la decodificacion.

No se han publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas concretas de alineamiento como RLHF o DPO. La model card indica que los pesos principales no cambiaron en la actualizacion del 7 de diciembre de 2026, en la que solo se actualizo el modulo MTP para mejorar la velocidad de generacion.

## Capacidades

- Generacion de texto y razonamiento, con niveles de esfuerzo de pensamiento diferenciados segun la model card.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas de software profesionales.
- Flujos agente de larga duracion y tareas multi-paso, con ventana nativa de 1.048.576 tokens.
- Eficiencia de tokens declarada: menos rondas de interaccion y razonamiento mas conciso en cada una.
- Compatibilidad con ecosistemas de despliegue y servicio (transformers, vLLM, SGLang, TokenSpeed).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte explicito de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion agente en repositorios extensos: los 1.048.576 tokens de contexto permiten cargar arboles de proyecto completos y mantener el estado entre iteraciones, con el modulo MTP reduciendo el coste de decodificacion.
- Automatizacion de tareas profesionales de larga duracion (flujos de conocimiento y trabajo industrial): la model card orienta el modelo a entregas sostenidas en el tiempo, con benchmarks propios como Work360 y AutomationBench-AA.
- Desarrollo frontend y de videojuegos asistido por herramientas: el modelo recibe capturas o disenios como entrada de imagen y genera codigo e instrucciones para software profesional.
- Analisis de documentos visuales (informes, capturas, diagramas): el pipeline image-text-to-text permite extraer y razonar sobre contenido de imagen junto con texto de referencia.
- Procesamiento de corpus masivos en despliegue autoalojado: la combinacion de atencion lineal y atencion dispersa reduce la huella de cache KV frente a atencion densa, lo que hace viable procesar secuencias de largo alcance en hardware propio.
- Servicio mediante API gestionada cuando no se quiere mantener infraestructura: la model card remite a Qwen Cloud con el nombre de modelo `qwen4-35b-a3b` y herramientas integradas.
- Inferencia en produccion con motores dedicados: se recomiendan SGLang, vLLM y TokenSpeed para escenarios de alto rendimiento, con el cookbook de SGLang como punto de partida.

## Benchmarks y rendimiento

La model card referencia una imagen con resultados de benchmark y cita fuentes externas (Artificial Analysis para Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA; Mercor para APEX-Agents v1.1; benchmark propio Work360; y ChartoGraphy con min_pixels 4096x32x32). Los valores numericos no aparecen en el texto proporcionado.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Benchmark | Fuente citada | Resultado |
|---|---|---|
| Terminal Bench 4.1 | Artificial Analysis | No disponible |
| FrontierCode-AA 2.0 | Artificial Analysis | No disponible |
| AA-Briefcase v1.1 | Artificial Analysis | No disponible |
| AutomationBench-AA | Artificial Analysis | No disponible |
| APEX-Agents v1.1 | Mercor | No disponible |
| Work360 | Benchmark propio | No disponible |
| ChartoGraphy | Benchmark propio | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de calculo, los 35B de parametros del LM mas el codificador de vision en BF16 implican del orden de 70 GB solo en pesos, a los que se suman las tablas de embeddings n-gram y el modulo MTP; el repositorio ocupa 113,7 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada. Los fabricantes y la model card no fijan un minimo de VRAM ni listan GPU concretas.
- Encaje en GPU de consumo: no confirmado. Con cuantizacion agresiva el LM de 35B podria acercarse a configuraciones de consumo alto, pero no hay datos publicados de cuantizacion para este checkpoint.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed segun la model card; tambien se menciona endpoints compatibles en los metadatos del Hub. llama.cpp y Ollama no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles. La model card afirma mejora de velocidad con el MTP actualizado y recomienda usar las versiones mas recientes de los frameworks, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP; 56,8B en el Hub | 1.048.576 tokens | Sin cifras verificables en la informacion disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible | Referenciado en el blog de Qwen |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Mencionado en la model card como version anterior de la arquitectura |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con los modelos de la propia familia citados en la model card (Qwen4-Max y Qwen3.8-Flash-Next); no incluye especificaciones de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo de gran escala, requiere verificacion en tareas facticas.
- Limitaciones de idioma: el listado de idiomas soportados no esta disponible, por lo que no puede confirmarse cobertura multilengue.
- Trazabilidad del repositorio: el checkpoint esta publicado por el usuario gergerg4234, con 0 descargas y 0 likes, creado y actualizado el 27 de diciembre de 2026. La model card replica el texto de la serie Qwen4, pero no hay en la informacion proporcionada verificacion de que se trate de una publicacion oficial del fabricante.
- Licencia: Apache 2.0, que permite uso comercial con las obligaciones de atribucion y aviso correspondientes; revisar el archivo LICENSE del repositorio antes de produccion.
- Especificaciones inconsistentes: los metadatos del Hub indican 56,8B parametros y 113,7 GB de repositorio, mientras que la model card declara 35B + 20B + 2B; conviene validar la configuracion real de `config.json` antes de planificar la infraestructura.
- Cuantizaciones: no se documentan versiones GGUF, AWQ, GPTQ ni similares, lo que dificulta el despliegue en hardware con VRAM limitada.
- Produccion: al ser un lanzamiento reciente sin historial de uso, falta evidencia externa de estabilidad, latencia y calidad en cargas reales.

## Enlaces

- Hugging Face: https://huggingface.co/gergerg4234/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
