# blearyhope/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) publicado por el usuario blearyhope en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un modelo post-entrenado de la familia Qwen4 que combina un transformer con mezcla de expertos (MoE) y un codificador de vision, disenado para inferencia eficiente en entornos autoalojados. El nombre comercial sugiere 35B de parametros totales con 3B activos, aunque el recuento real de pesos en safetensors asciende a 56.823.261.843 parametros, incluyendo los embeddings n-gram y el modulo MTP.

La arquitectura destaca por un diseno hibrido de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention), con una ventana de contexto nativa de 1.048.576 tokens. Incorpora 256 expertos con 8 enrutados mas 1 compartido, embeddings de bigramas y trigramas de 10 millones de entradas, y una capa MTP entrenada con multiples pasos. El modelo esta pensado para tareas agenticas de largo horizonte, generacion de codigo y flujos de trabajo profesionales, y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

La relevancia actual radica en su propuesta de eficiencia: atencion lineal mas dispersa reduce la huella de cache KV, y la eficiencia de tokens busca abaratar el coste por tarea completada. No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y la model card no incluye datos de benchmarks en formato tabular (solo una imagen externa), por lo que la evaluacion cuantitativa queda pendiente de verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE, atencion hibrida (Gated DeltaNet + Qwen Sparse Attention) y codificador de vision |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); la model card indica 35B + 20B n-gram embedding + 2B MTP |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento
El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64 y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048, el embedding de tokens es de 248.320 entradas (con padding) y el modulo MoE tiene 256 expertos con dimension intermedia 512. Se anade un residual con compuerta de 4 ramas y rango de cuello de botella 256.

El entrenamiento consta de fases de pre-entrenamiento y post-entrenamiento, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion principal es la combinacion de atencion lineal y dispersa para reducir la cache KV en secuencias largas, junto con embeddings n-gram (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo o memoria. La capa MTP (1 capa, entrenada con multiples pasos) habilita decodificacion especulativa. La model card menciona niveles de esfuerzo de razonamiento mas concisos y mejor separados, pero no especifica la metodologia de alineacion.

## Capacidades
- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de vision.
- Generacion de codigo, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales, segun la model card.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas y entrega de resultados a lo largo de multiples pasos.
- Soporte de tool calling y function calling (la model card menciona herramientas integradas en el servicio Qwen Cloud).
- Razonamiento multi-paso con niveles de esfuerzo de pensamiento configurables (etiquetas think).
- Capacidades multilingues: no se especifican idiomas concretos en la informacion disponible.
- Eficiencia de tokens mejorada: menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo.

## Casos de uso
- Desarrollo de software asistido: el modelo puede generar y revisar codigo en pipelines de CI/CD, apoyandose en su contexto de 1M tokens para analizar repositorios completos y en tool calling para invocar linters o ejecutar tests.
- Agentes autonomos de largo horizonte: tareas que requieren decenas de pasos, como investigacion documental o gestion de incidencias, se benefician de la ventana nativa de 1M tokens y de la reduccion de cache KV para mantener el estado entre pasos.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y adjuntos de imagen, gracias al codificador de vision y al contexto largo.
- Analisis de documentos extensos con imagenes: extraccion de informacion de informes, contratos o manuales tecnicos que combinan texto e ilustraciones en un unico contexto.
- Generacion de interfaces y prototipos: creacion de codigo frontend y assets visuales a partir de bocetos o capturas, usando la entrada image-text-to-text.
- Automatizacion de flujos de trabajo profesionales: la model card cita benchmarks como Work360 y AutomationBench-AA orientados a tareas industriales y de conocimiento, lo que sugiere uso en asistentes de productividad empresarial.
- Despliegue autoalojado con vLLM o SGLang: equipos que necesitan control de datos y latencia pueden servir el modelo en infraestructura propia con los motores recomendados.

## Benchmarks y rendimiento
La model card incluye una imagen externa con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy) y cita fuentes como Artificial Analysis y el leaderboard de Mercor, pero no presenta los valores numericos en formato tabular. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible en formato verificable.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 113,7 GB en safetensors, lo que en precision completa (BF16) requiere aproximadamente 114 GB de VRAM solo para pesos; con cuantizacion a 8 bits se reduciria a unos 57 GB y a 4 bits a unos 29 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: para BF16 se necesitan multiples aceleradores, como 2 × H100 80 GB o 4 × A100 80 GB; para cuantizacion de 4 bits podria caber en una unica GPU de 48 GB (A6000, L40S) o en configuraciones multi-GPU consumer.
- GPU consumer: con cuantizacion agresiva (4 bits) podria ejecutarse en RTX 4090 (24 GB) solo si se aplica offloading parcial o se reduce el contexto; en BF16 no cabe en ninguna GPU consumer.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card; no se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card afirma mejoras de eficiencia en secuencias largas gracias a la atencion lineal y dispersa, pero sin cifras.

## Comparativa con modelos similares
No se dispone de datos verificables de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. La model card menciona Qwen4-Max como modelo insignia de la misma familia y Qwen3.8-Flash-Next como predecesor arquitectonico, pero no ofrece tablas comparativas con parametros, contexto o rendimiento. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio registra cero descargas y cero likes, y fue creado y actualizado el mismo dia (2026-12-04), lo que impide validar su calidad o reproducibilidad de forma independiente.
- La model card no detalla la composicion del dataset de entrenamiento ni el proceso de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la ausencia de benchmarks numericos verificables impide cuantificarlo.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte ni documentacion adicional.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperacion exacta si no se gestiona adecuadamente; no hay datos publicados sobre su rendimiento en long-context.
- El peso del repositorio (113,7 GB) y el recuento real de parametros (56,8B) difieren de la denominacion comercial "35B", lo que puede confundir en la planificacion de infraestructura.
- La model card promociona el servicio Qwen Cloud y enlaces externos; conviene verificar la procedencia oficial de los pesos antes de usarlos en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/blearyhope/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio del modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
