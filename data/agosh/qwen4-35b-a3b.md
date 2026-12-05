# agosh/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario agosh en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de la variante abierta de la serie Qwen4, construida sobre la misma arquitectura y tecnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo combina un transformer con mezcla de expertos (MoE) muy dispersa, atencion lineal hibrida y un codificador de vision, disenado para cargas de trabajo agenticas de largo horizonte y despliegue local autoalojado.

La arquitectura declara 35.000 millones de parametros con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embeddings n-gram y 2.000 millones adicionales de prediccion multi-token (MTP). El repositorio real de safetensors contiene 56.823.261.843 parametros, coherente con la suma de todos los componentes. La ventana de contexto nativa es de 1.048.576 tokens, apoyada en un diseno hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) que reduce drasticamente la huella de cache KV.

El modelo resulta relevante porque promete eficiencia de inferencia propia de un modelo de 3.000 millones de parametros activos con calidad de un modelo denso mucho mayor, y porque integra vision, tool calling y razonamiento multi-paso en un unico artefacto compatible con Transformers, vLLM, SGLang y TokenSpeed. No obstante, la informacion publicada es escasa en cuanto a datos de entrenamiento, idiomas y resultados numericos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de vision; hibrido de Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP, segun model card) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | no disponible (la model card no detalla variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA de 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048, el embedding de tokens es de 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. Incorpora ademas un residual con compuertas de 4 ramas y rango de cuello de botella 256, y una capa MTP entrenada con multiples pasos.

Segun la model card, el entrenamiento incluye fases de preentrenamiento y postentrenamiento, y el modelo se ha orientado explicitamente a flujos de trabajo de conocimiento profesional y a tareas de codigo visual y creativo (desarrollo frontend, modelado 3D, desarrollo de videojuegos). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron RLHF o DPO. Las innovaciones destacadas son la ventana nativa de un millon de tokens con cache KV reducida, los embeddings n-gram que mejoran la calidad sin coste adicional de computo o memoria, y una mayor eficiencia de tokens (menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo).

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento diferenciados.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples pasos e interacciones.
- Tool calling y function calling, con herramientas integradas en la oferta oficial de Qwen Cloud.
- Contexto ultralargo de hasta 1.048.576 tokens para documentos y sesiones prolongadas.
- Decodificacion especulativa mediante la capa MTP.
- Capacidades multilingues: no disponibles en detalle (la model card no enumera idiomas).

## Casos de uso

- Atencion al cliente automatizada: la ventana de un millon de tokens permite mantener historiales completos de conversaciones multi-turno y documentacion de producto en contexto sin truncar, con coste de cache reducido gracias a la atencion lineal.
- Generacion de codigo en produccion: el soporte de tool calling y su integracion en vLLM y SGLang permiten insertarlo en pipelines de CI/CD para revision de parches, generacion de tests y refactorizacion asistida.
- Agentes de automatizacion de conocimiento: tareas de largo horizonte como investigacion documental, sintesis de informes o gestion de flujos administrativos, donde el modelo mantiene el estado a lo largo de muchas rondas con menos interacciones.
- Analisis de documentos extensos con imagenes: gracias al codificador de vision y al contexto de un millon de tokens, puede procesar informes escaneados, graficos y tablas junto al texto asociado en una sola pasada.
- Desarrollo frontend y creativo: generacion de interfaces, prototipos y assets para videojuegos o modelado 3D, ambito que la model card destaca como reforzado.
- Despliegue local autoalojado: con solo 3.000 millones de parametros activos, es adecuado para servir en infraestructura propia con SGLang, vLLM o TokenSpeed y para entornos con requisitos de soberania de datos.
- Procesamiento por lotes de corpus masivos: la eficiencia de cache y la decodificacion MTP reducen el coste por token en tareas de clasificacion, extraccion y resumen a gran escala.

## Benchmarks y rendimiento

La model card referencia una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no incluye los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB, por lo que se requiere al menos un nodo con 2 x H100 80 GB o 4 x A100 80 GB para cargar los pesos completos.
- Con cuantizacion a 8 bits, la huella de pesos se reduciria aproximadamente a la mitad (en torno a 57 GB), y a 4 bits a unos 28-30 GB, aunque no se han publicado variantes GGUF oficiales en la informacion disponible.
- GPU recomendadas: H100 80 GB, A100 80 GB y H200 para servicio de produccion; RTX 4090 (24 GB) no permite cargar los pesos completos ni siquiera en 4 bits con margen para cache KV, salvo cuantizaciones agresivas no documentadas.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card; llama.cpp y Ollama no se mencionan.
- Latencia y throughput: no disponibles. La arquitectura declara ventajas de eficiencia en secuencias largas por la atencion lineal y la capa MTP, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B / 3B | 1.048.576 | Apache 2.0 | Hugging Face (repo agosh), API Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial Qwen; API |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Idiomas soportados no documentados: no hay garantia de calidad fuera de los idiomas principales, presumiblemente chino e ingles.
- El repositorio pertenece al usuario agosh y no a la organizacion oficial Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- El nombre declara 35B, pero el repo contiene 56,8B parametros reales por los embeddings n-gram y la capa MTP; el dimensionamiento de hardware debe basarse en el total.
- Ausencia de variantes cuantizadas oficiales publicadas, lo que limita el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero las herramientas integradas de Qwen Cloud y posibles dependencias externas pueden tener condiciones propias.
- No se documentan datos de entrenamiento, por lo que no es posible evaluar contaminacion de benchmarks ni composicion del corpus.

## Enlaces

- [Hugging Face: agosh/Qwen4-35B-A3B](https://huggingface.co/agosh/Qwen4-35B-A3B)
- [Blog Qwen4-Max](https://qwen.ai/blog?id=qwen4-max)
- [Qwen Cloud: Qwen4-35B-A3B](https://www.qwencloud.com/models/qwen4-35b-a3b)
- [Qwen Cloud](https://www.qwencloud.com)
- [SGLang](https://www.sglang.io/)
- [Cookbook SGLang para Qwen4-35B-A3B](https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B)
- [vLLM](https://vllm.ai/)
- [Artificial Analysis](https://artificialanalysis.ai/)
- [Leaderboard APEX-Agents de Mercor](https://www.mercor.com/apex/apex-agents-leaderboard/)
