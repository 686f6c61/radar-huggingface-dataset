# Gradestar11765/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) desarrollado dentro de la familia Qwen4. Combina 35.000 millones de parametros en el modelo de lenguaje con 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de n-gram embeddings y 2.000 millones correspondientes al modulo de Multi-Token Prediction (MTP). El repositorio de Hugging Face, publicado por el usuario Gradestar11765 bajo licencia Apache 2.0, ocupa 113,7 GB y declara 56.823.261.843 parametros totales en los metadatos del Hub.

El modelo resuelve el problema de la inferencia eficiente en secuencias muy largas y en flujos de trabajo agenticos de largo horizonte. Su arquitectura hibrida alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention), lo que reduce el tamano de la cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Ademas incorpora n-gram embeddings en la capa 2 para mejorar la calidad sin incrementar el coste computacional.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, orientado a aplicaciones agenticas de largo horizonte, y porque su diseno esta pensado para despliegue local y autoalojado con motores como vLLM, SGLang o TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y n-gram embeddings |
| Parametros totales | 35B en el LM + 20B de n-gram embedding + 2B de MTP (56.823.261.843 en metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de vision, entrenado en dos fases: preentrenamiento y postentrenamiento. El layout de capas es 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)), con 40 capas en total y dimension oculta de 2048. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, dimension de RoPE de 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimension 128), con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. Incorpora un Gated Residual de 4 ramas con rango de cuello de botella 256. El vocabulario de tokens es de 248.320 (con padding), y los n-gram embeddings son 10 millones de bigramas y trigramas insertados en la capa 2. El modulo MTP consta de 1 capa entrenada con multiples pasos y se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin modificar los pesos principales. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Capacidades agenticas de largo horizonte, con enfasis declarado en tareas sostenidas y entregables de trabajo profesional.
- Generacion de codigo, con rendimiento destacado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo, con niveles de esfuerzo mejor diferenciados.
- Niveles de esfuerzo de razonamiento (la model card menciona "effort levels", sin detallar su implementacion).
- Compatibilidad con motores de inferencia de produccion: Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de herramientas integradas en la API oficial de Qwen Cloud (no se detalla el soporte de tool calling en los pesos abiertos).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana nativa de 1.048.576 tokens, sin necesidad de truncar o resumir el contexto.
- Analisis de documentos largos y repositorios de codigo: la combinacion de atencion lineal y dispersa reduce el coste de cache, lo que permite procesar contratos, informes o bases de codigo completas en una sola pasada.
- Desarrollo frontend y generacion de codigo en produccion: la model card destaca mejoras en entregables visuales y creativos, por lo que resulta adecuado para generar componentes de interfaz y prototipos web.
- Agentes autonomos de largo horizonte: su entrenamiento orientado a flujos de trabajo profesionales y la eficiencia de tokens lo hacen apto para tareas que requieren multiples pasos e interacciones sostenidas.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo declara capacidad en el uso de software profesional y herramientas para entregables creativos.
- Analisis de imagenes con contexto textual extenso: al combinar codificador de vision con un contexto de un millon de tokens, puede responder preguntas sobre imagenes apoyandose en documentacion adjunta.
- Despliegue local y autoalojado: con solo 3B parametros activos, es viable en infraestructura propia usando vLLM o SGLang, segun indica la model card.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks, pero los valores numericos no estan disponibles en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (fuente: Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de Qwen) y ChartoGraphy (evaluado con min_pixels de 4096x32x32).

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el repositorio de pesos completos ocupa 113,7 GB en safetensors, por lo que la inferencia en precision completa requiere varios aceleradores; con cuantizacion a 8 o 4 bits el requisito se reduce sustancialmente, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas.
- Encaje en GPU de consumo: no disponible. Con 3B parametros activos el modelo es candidato a despliegue en GPU de consumo con cuantizacion, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed; la model card recomienda SGLang, vLLM y TokenSpeed para cargas de produccion o alto throughput.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia y el throughput varian significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia, descrito como un modelo ultra-disperso orientado a aplicaciones agenticas de largo horizonte, y Qwen3.8-Flash-Next como referente previo de la arquitectura Qwen4, pero no se ofrecen parametros, contexto ni resultados comparativos de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales, 3B activos (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Pesos abiertos en Hugging Face y API en Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta en la model card; como todo LM generativo, existe riesgo en tareas factuales.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no esta disponible, por lo que no se puede confirmar el alcance multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- El repositorio pertenece al usuario Gradestar11765 y no a la organizacion oficial de Qwen; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion de la comunidad.
- La model card no detalla datos de entrenamiento, cuantizaciones soportadas ni requisitos de hardware, lo que dificulta planificar el despliegue.
- La actualizacion del modulo MTP del 7 de diciembre de 2026 modifica la velocidad de generacion; la model card afirma que los pesos principales no cambian y que la calidad de salida no se ve afectada.
- Para cargas de produccion, la model card recomienda motores de servicio dedicados (SGLang, vLLM, TokenSpeed) en lugar de Transformers por defecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gradestar11765/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
