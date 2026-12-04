# Charle1-2/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado en Hugging Face bajo el identificador Charle1-2/Qwen4-35B-A3B. Segun su model card, se presenta como parte de la serie abierta Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un diseno hibrido con capas Mixture of Experts, lo que reduce el coste computacional y el footprint de cache en secuencias largas.

El modelo declara 35.000 millones de parametros con 3.000 millones activos, a los que se anaden 20.000 millones de parametros de embedding n-gram y 2.000 millones de MTP (multi-token prediction). El recuento real de pesos en safetensors es de 56.823.261.843 parametros, coherente con la suma de las tres componentes. Su ventana de contexto nativa es de 1.048.576 tokens, orientada a cargas de trabajo agenticas de largo horizonte y a tareas de productividad profesional.

La relevancia del modelo radica en su diseno para eficiencia en inferencia: la combinacion de atencion lineal y dispersa, los embeddings n-gram y el MTP buscan reducir el coste por tarea y el numero de turnos de interaccion. El pipeline declarado es image-text-to-text, lo que implica un codificador visual integrado. La licencia es Apache 2.0 y los pesos estan en formato safetensors para transformers, con compatibilidad declarada con vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador visual y MTP |
| Parametros totales | 35B (LM) + 20B (embedding n-gram) + 2B (MTP); 56.823.261.843 en safetensors |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con codificador visual. El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), es decir, 40 capas en total con un patron 3:1 entre atencion lineal y atencion dispersa. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE tiene 256 expertos con 8 enrutados mas 1 compartido activados, y dimension intermedia de experto 512. La dimension oculta es 2048, el embedding de tokens es 248320 (con padding) y el embedding n-gram es de 10.000.000 de bigramas/trigramas en la capa 2. Incluye gated residual con 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos. El modelo se entreno en dos fases, preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron RLHF o DPO.

Las innovaciones tecnicas destacadas por el autor son la ventana de contexto nativa de un millon de tokens con menor footprint de cache, los embeddings n-gram que mejoran la calidad sin coste adicional de computo o memoria, y el MTP para decodificacion especulativa. La model card tambien menciona mejoras en eficiencia de tokens, con menos rondas de interaccion y razonamiento mas conciso en todos los niveles de esfuerzo.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador visual integrado.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas multi-paso para tareas de productividad sostenidas en el tiempo.
- Soporte declarado de tool calling y function calling a traves de la API oficial de Qwen Cloud, con herramientas integradas.
- Decodificacion especulativa mediante la capa MTP.
- Niveles de esfuerzo de razonamiento diferenciados (thinking mode), con etiquetas think.
- Capacidades multilingues: no disponible el detalle de idiomas.

## Casos de uso

- Asistencia agentica de largo horizonte: el modelo puede mantener tareas de multiples pasos durante sesiones extensas gracias a su contexto nativo de 1.048.576 tokens, adecuado para flujos de trabajo profesionales que requieren memoria de estado prolongada.
- Desarrollo frontend y creativo: con soporte de codigo y vision, puede generar y revisar interfaces a partir de capturas o especificaciones visuales, integrándose en pipelines de desarrollo con herramientas.
- Analisis de documentos extensos: informes, expedientes o bases de codigo de cientos de miles de tokens caben en una sola ventana, lo que evita estrategias de troceado y perdida de contexto.
- Automatizacion de flujos con tool calling: la compatibilidad con vLLM, SGLang y TokenSpeed permite desplegarlo como backend de agentes que invocan APIs y herramientas externas en produccion.
- Modelado 3D y desarrollo de videojuegos: la model card cita mejoras en codigo para entregables visuales y creativos con software profesional, lo que lo hace util en pipelines de assets y scripting.
- Despliegue self-hosted eficiente: con 3B parametros activos y arquitectura de atencion hibrida, es candidato para inferencia local o en infraestructura propia con coste controlado, especialmente en escenarios de secuencias largas.
- Evaluacion de imagenes y texto combinados: al ser image-text-to-text, sirve para tareas de descripcion, extraccion de informacion y control de calidad visual en lotes.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) con referencias a Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no proporciona los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parametros en safetensors ocupan unos 113,7 GB en precision de 16 bits; en cuantizaciones de 8 y 4 bits el peso se reduciria aproximadamente a la mitad y a un cuarto, respectivamente, aunque no se confirman formatos de cuantizacion soportados.
- GPU recomendadas: no disponible. Para servir los pesos completos en 16 bits se necesitarian aceleradores con al menos 120-140 GB de memoria agregada, lo que apunta a H100/H200 o A100 de 80 GB en configuraciones multi-GPU; no hay datos oficiales.
- Cabe en GPU de consumo: no disponible. Con 3B parametros activos el coste por token es bajo, pero el peso total dificulta el despliegue en una sola GPU de consumo sin cuantizacion agresiva.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed, segun la model card, con cookbooks y recipes enlazados. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card afirma mejoras de eficiencia en secuencias largas y menor footprint de cache, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Pesos en HF, API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Blog oficial y API |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de gran escala, es esperable en tareas factuales sin verificacion.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se detalla el rendimiento mas alla de esa ventana ni la lista de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la API Qwen Cloud si se usa el servicio gestionado.
- Caveat de procedencia: el repositorio pertenece al usuario Charle1-2, no a una organizacion oficial de Qwen, y registra 0 descargas y 0 likes en el momento de la consulta; la model card reproduce el texto de la serie Qwen4, por lo que la autoria y la integridad de los pesos deberian verificarse antes de usarlos en produccion.
- Compatibilidad: la model card advierte que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes de SGLang, vLLM y TokenSpeed.
- Despliegue: el tamano del repositorio (113,7 GB) y la ausencia de datos oficiales de cuantizacion complican la planificacion de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Charle1-2/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Recipe vLLM Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
