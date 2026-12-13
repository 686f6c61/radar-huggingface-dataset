# Madnoa/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por Madnoa en Hugging Face bajo licencia Apache 2.0, que implementa la arquitectura Qwen4 de la familia Qwen. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en el modulo de prediccion multi-token (MTP), resultando en 56.823.261.843 parametros totales segun los pesos en safetensors.

El modelo resuelve el problema de la inferencia eficiente en contextos extremadamente largos y en tareas agenticas de horizonte prolongado. Su arquitectura hibrida combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens. Incorpora ademas un codificador de vision, lo que lo habilita para tareas de imagen-a-texto.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4 a la comunidad tras el lanzamiento de Qwen4-Max, con mejoras en eficiencia de tokens, capacidades agenticas de largo horizonte y generacion de codigo para entregables visuales y creativos. El repositorio ocupa 113,7 GB e incluye pesos compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y codificador de vision |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno causal con codificador de vision y una disposicion de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La dimension oculta es de 2048. La atencion lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension de cabeza 256, embedding posicional rotatorio de dimension 64, una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, y un presupuesto de 512 bloques o 2048 tokens.

La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. Incorpora ademas un residual con compuerta de 4 ramas y rango de cuello de botella 256. El vocabulario de salida y de embedding de tokens es de 248.320 (con padding), y existe un embedding n-gram de 10.000.000 de bigramas y trigramas en la capa 2. El modulo MTP consta de 1 capa entrenada con multiples pasos. El modelo fue sometido a preentrenamiento y postentrenamiento; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

La innovacion principal es la combinacion de atencion lineal y dispersa, que reduce la huella de cache y acelera la inferencia en secuencias largas, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de computo o memoria. El modulo MTP se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Generacion de codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte para tareas de conocimiento y productividad sostenida.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en el servicio oficial Qwen Cloud).
- Razonamiento multi-paso con niveles de esfuerzo de pensamiento claramente diferenciados y thinking mas conciso.
- Eficiencia de tokens mejorada: menos rondas de interaccion por tarea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy extenso gracias a su ventana de 1.048.576 tokens, manteniendo coherencia en sesiones largas sin truncar contexto.
- Generacion de codigo en produccion: su soporte de tool calling y su capacidad para frontend y desarrollo de videojuegos lo hacen adecuado para pipelines de CI/CD y asistentes de codigo integrados en IDE.
- Agentes autonomos de largo horizonte: tareas de productividad que requieren decenas de pasos de razonamiento y uso de herramientas, como automatizacion de flujos de trabajo de conocimiento.
- Analisis de documentos extensos con imagenes: al combinar vision y contexto de un millon de tokens, puede procesar informes, graficos y tablas en un unico pase.
- Despliegue autoalojado eficiente: con solo 3B de parametros activos y atencion lineal, es viable en infraestructura local con menor coste de cache KV que un modelo denso equivalente.
- Asistencia creativa visual: generacion de codigo para entregables de diseno, modelado 3D y prototipado de interfaces con herramientas profesionales.
- Procesamiento de bases de codigo completas: la ventana nativa permite analizar repositorios enteros para tareas de refactorizacion o revision.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que referencia Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no proporciona los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.823.261.843 parametros totales y pesos en safetensors (113,7 GB de repositorio), la inferencia en precision completa requiere varios aceleradores. Al activar solo 3B por token, el coste computacional por paso es bajo, pero la memoria para pesos sigue siendo elevada.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, se orientaria a A100/H100 multi-GPU para precision completa.
- Cabe en GPU de consumo: no disponible; probablemente no en precision completa por el tamano del repositorio, y sin datos de cuantizacion no puede confirmarse.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para produccion y alto throughput). Tambien disponible via API oficial en Qwen Cloud con el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponibles; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado en la model card; como modelo generativo, persiste el riesgo habitual en tareas de conocimiento.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni su calidad relativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del servicio oficial Qwen Cloud si se usa la API.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 13 de diciembre de 2026, por lo que su adopcion y validacion por la comunidad son practicamente nulas en el momento de la consulta.
- El autor del repositorio es Madnoa, no el equipo oficial de Qwen; la model card reproduce material de la familia Qwen4, por lo que debe confirmarse la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el rendimiento real medido de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Madnoa/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Artificial Analysis: https://artificialanalysis.ai/
