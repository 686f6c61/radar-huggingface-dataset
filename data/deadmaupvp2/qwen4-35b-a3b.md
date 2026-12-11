# Deadmaupvp2/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, al que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo de prediccion multi-token (MTP). El repositorio de Hugging Face esta alojado por el usuario Deadmaupvp2, que replica los pesos y la configuracion del modelo en formato Transformers.

La propuesta central del modelo es la eficiencia en secuencias largas: combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de cache muy reducida. Esta orientado a cargas de trabajo agenticas de largo horizonte, generacion de codigo, desarrollo frontend, modelado 3D y flujos de trabajo profesionales que exigen multiples pasos de razonamiento.

Es relevante ahora porque representa la apertura de la arquitectura Qwen4, previamente disponible solo en modelos propietarios como Qwen4-Max, y porque su diseno MoE con solo 3.000 millones de parametros activos permite despliegues self-hosted con requisitos de computo muy contenidos en relacion con su calidad. El modelo acepta entradas de imagen y texto (pipeline image-text-to-text) y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision |
| Parametros totales | 35B en el LM + 20B en embeddings n-gram + 2B en MTP (56.823.261.843 parametros reales en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimension oculta es 2048, con un embedding de tokens de 248.320 entradas (con padding) y un embedding n-gram de 10 millones de bigramas y trigramas inyectado en la capa 2. La Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de query, 1 de key compartida) con presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. Incorpora ademas un residual con compuertas de 4 ramas y rango de cuello de botella 256.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el numero de tokens ni la composicion del dataset, ni confirma el uso de RLHF o DPO. La innovacion mas destacable es la combinacion de atencion lineal y dispersa, que reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, junto con los embeddings n-gram (que mejoran la calidad sin coste adicional de computo ni memoria) y el modulo MTP de una capa entrenado con multiples pasos para decodificacion especulativa. La actualizacion del 7 de diciembre de 2026 mejoro la velocidad de generacion del MTP sin alterar los pesos principales.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento claramente separados y mas concisos.
- Comprension de imagenes y texto combinados (image-text-to-text), con soporte para tareas de graficos y documentos visuales.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples rondas de interaccion y menor coste por tarea.
- Soporte de tool calling y function calling, con herramientas integradas en la API oficial de Qwen Cloud.
- Capacidades multilingues: la model card no especifica la lista de idiomas, por lo que no se puede confirmar el alcance.
- Modo de pensamiento (etiquetas think) con niveles de esfuerzo configurables.
- Decodificacion especulativa mediante el modulo MTP para acelerar la generacion.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historiales extensos y documentacion de producto adjunta sin truncar contexto, y la atencion lineal reduce el coste de cache en sesiones largas.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento en entornos de terminal (Terminal Bench) lo hacen adecuado para integrarse en pipelines de CI/CD y agentes de reparacion de codigo.
- Desarrollo frontend y creativo: la combinacion de vision y generacion de codigo permite transformar maquetas o capturas en componentes de interfaz, y la model card destaca mejoras especificas en entregables visuales.
- Agentes de automatizacion de flujos de trabajo: con contexto de un millon de tokens y capacidad de multiples pasos, puede gestionar tareas de knowledge work que requieren consultar repositorios de documentos extensos.
- Analisis de documentos visuales: al ser image-text-to-text, puede procesar graficos, tablas e infografias (la model card menciona el benchmark ChartoGraphy) para extraer datos estructurados.
- Asistente de investigacion y sintesis: la ventana nativa de un millon de tokens permite resumir y cruzar articulos o informes completos en una sola pasada.
- Despliegue self-hosted en produccion: con solo 3.000 millones de parametros activos, es viable servirlo con vLLM o SGLang en infraestructura moderada manteniendo alta concurrencia.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) pero no proporciona los valores numericos en texto. Los benchmarks mencionados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citados de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado los valores numericos en la informacion disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 113,7 GB en safetensors (pesos en precision original). En cuantizacion de 4 bits, los 35B del LM mas los 20B de embeddings n-gram requeririan aproximadamente 30-35 GB, aunque el dato exacto no esta disponible.
- GPU recomendadas: para precision completa, multiples A100/H100 de 80 GB; para cuantizacion 8 bits, una H100 o A100 de 80 GB; para 4 bits, una RTX 4090 de 24 GB podria ser insuficiente por los embeddings n-gram, por lo que se recomienda 48 GB o mas (A6000, L40S).
- Cabe en GPU consumer: probablemente solo en configuraciones de 4 bits y con GPU de 32-48 GB; no confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varia significativamente entre frameworks y recomienda las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face, API Qwen Cloud |
| Qwen4-Max | no disponible (ultra-sparse) | no disponible | propietaria | API Qwen Cloud |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks numericos ni de especificaciones completas de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La model card no especifica la lista de idiomas soportados, por lo que el rendimiento multilingue no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de error ni mecanismos de mitigacion especificos.
- Sesgos conocidos: no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio es una replica alojada por un tercero (Deadmaupvp2), no el repositorio oficial de Qwen; conviene verificar la integridad de los pesos antes de usarlos en produccion.
- El modelo tiene 0 descargas y 0 likes, y fue creado el 11 de diciembre de 2026, lo que sugiere que es un espejo reciente sin validacion de la comunidad.
- La ventana de contexto de un millon de tokens, aunque nativa, puede degradar la calidad en los extremos; no se documentan pruebas de aguja en pajar.
- El modulo MTP se actualizo el 7 de diciembre de 2026; versiones anteriores de frameworks pueden no soportar la version nueva.
- No se detallan los datos de entrenamiento, lo que limita la evaluacion de sesgos y de contaminacion de benchmarks.

## Enlaces

- Hugging Face: https://huggingface.co/Deadmaupvp2/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
