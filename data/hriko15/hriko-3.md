# hriko15/hriko.3

## Resumen

hriko15/hriko.3 es un repositorio de pesos alojado en Hugging Face que, segun su model card, corresponde a Qwen4-35B-A3B, un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). El modelo emplea la arquitectura Qwen4, que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) en un esquema hibrido, e incorpora un Mixture of Experts de 256 expertos con 8 activados mas uno compartido. El resultado es un modelo con 35.000 millones de parametros totales y solo 3.000 millones activos por token, pensado para inferencia eficiente en despliegues autoalojados.

El modelo esta disenado para tareas de largo horizonte con agentes, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales, con una ventana de contexto nativa de 1.048.576 tokens. Incorpora ademas 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP), lo que eleva el total real de pesos a unos 56.800 millones segun los safetensors del repositorio.

Es relevante ahora porque representa la apertura de la serie Qwen4 tras el lanzamiento de Qwen4-Max, ofreciendo capacidades de agente y contexto ultralargo con una licencia Apache 2.0 permisiva y compatibilidad con los principales motores de inferencia (Transformers, vLLM, SGLang, TokenSpeed). El repositorio, sin embargo, tiene cero descargas y cero likes en el momento de la consulta, y su nombre de autoria (hriko15) no coincide con una organizacion oficial, lo que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention); MoE con 256 expertos |
| Parametros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 segun safetensors) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 se organiza en 40 capas con una distribucion de 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension de cabeza 128; la atencion dispersa Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, embedding posicional rotatorio de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es 248.320 (con padding) y el embedding n-gram alcanza 10.000.000 de bigramas y trigramas en la capa 2. El MoE tiene 256 expertos con dimension intermedia de 512, y el residual con compuerta usa 4 ramas con rango de cuello de botella 256. El modulo MTP consta de una capa entrenada con multiples pasos.

El modelo ha pasado por preentrenamiento y postentrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO. La innovacion tecnica principal es la combinacion de atencion lineal y dispersa, que reduce drasticamente la huella de cache y acelera la inferencia en secuencias largas, junto con los embeddings n-gram, que mejoran la calidad sin coste adicional de computo o memoria. El modulo MTP se actualizo el 2026/12/07 para mejorar la velocidad de generacion sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte, con thinking mas conciso y niveles de esfuerzo mejor separados.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Comprension de imagenes mediante codificador de vision (pipeline image-text-to-text).
- Soporte de tool calling y function calling, con herramientas oficiales integradas en la API de Qwen Cloud.
- Capacidades de agente multi-paso y ejecucion sostenida de tareas de productividad.
- Ventana de contexto ultralarga de 1.048.576 tokens para documentos y conversaciones extensas.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar, revisar y corregir codigo, apoyandose en tool calling y en la ventana de contexto de 1M tokens para analizar repositorios completos.
- Desarrollo frontend asistido: genera componentes y maquetacion a partir de descripciones o capturas, gracias a su codificador de vision y a su especializacion en entregables visuales.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo, manteniendo el hilo de casos complejos sin perder informacion previa.
- Analisis de documentos extensos: procesa contratos, informes o bases de conocimiento de cientos de miles de tokens en una sola pasada, con atencion dispersa que reduce el coste de cache.
- Asistentes de productividad profesional: automatiza flujos de trabajo de conocimiento sostenidos en el tiempo, como investigacion, redaccion y sintesis de informes.
- Modelado 3D y desarrollo de juegos: asiste en la generacion de scripts y herramientas de software profesional, aprovechando su entrenamiento en escenarios creativos.
- Despliegue autoalojado en local: con solo 3B parametros activos, puede servirse en infraestructura propia mediante vLLM, SGLang o TokenSpeed para cargas de alta concurrencia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) citados de Artificial Analysis, el leaderboard de Mercor y benchmarks internos, pero no se proporcionan los valores numericos en texto. No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 56.800 millones de parametros totales en safetensors, los pesos en precision completa superan los 100 GB, por lo que la cuantizacion es practicamente obligatoria para GPUs de consumo.
- El repositorio ocupa 113,7 GB, lo que da una idea del espacio en disco necesario para los pesos sin cuantizar.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se requeririan aceleradores de clase A100/H100 para precision completa, y GPUs de consumo solo con cuantizacion agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card.
- Latencia y throughput estimados: no disponible; la model card indica que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (hriko15/hriko.3) | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen Cloud / blog |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene cero descargas y cero likes, y el autor (hriko15) no aparece como organizacion oficial de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- La model card no especifica idiomas soportados, lo que impide garantizar un rendimiento multilingue adecuado.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de sesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificarse contra los terminos reales del repositorio y de los pesos originales de Qwen.
- El tamano de 113,7 GB y los 56.800 millones de parametros totales hacen inviable el despliegue en GPUs de consumo sin cuantizacion.
- La model card advierte que la eficiencia de inferencia varia mucho entre frameworks, por lo que el rendimiento en produccion depende de la version y el motor elegidos.
- Los benchmarks se presentan solo como imagen sin valores numericos en texto, lo que dificulta su verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/hriko15/hriko.3
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
