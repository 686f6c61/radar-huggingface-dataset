# Modjj/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el usuario Modjj en Hugging Face, construido sobre la arquitectura Qwen4 de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros en el modelo de lenguaje, de los cuales solo 3.000 millones se activan por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones de un módulo MTP (multi-token prediction). El repositorio reporta 56.823 millones de parámetros totales en safetensors, coherente con esa suma.

La propuesta central del modelo es la eficiencia en secuencias largas: combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código, desarrollo de frontend, modelado 3D y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Es relevante ahora porque representa la apertura de la generación Qwen4 al ecosistema autoalojado, con licencia Apache 2.0 y compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed. No obstante, la ficha se basa únicamente en la model card y los metadatos del repositorio: no hay resultados de benchmarks verificables en formato numérico ni información sobre composición del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de visión |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantización | no disponible (solo se indica formato safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas organizadas en un patrón repetido 10 veces: tres bloques de Gated DeltaNet seguidos de un bloque de Qwen Sparse Attention, cada uno acompañado de una capa MoE. La dimensión oculta es 2048, con 248.320 tokens de vocabulario (con padding). Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2.048 tokens.

La capa MoE contiene 256 expertos de dimensión intermedia 512, activando 8 enrutados más 1 compartido por token. Incorpora además un mecanismo de residual con compuerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de 10 millones de entradas (bigramas y trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, habilita decodificación especulativa.

El modelo pasa por preentrenamiento y postentrenamiento, pero la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineación. Tampoco se especifican los datos de entrenamiento del codificador de visión.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento y niveles de esfuerzo configurables.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas con múltiples rondas de interacción.
- Soporte declarado de tool calling y function calling a través de la API oficial de Qwen Cloud, con herramientas integradas.
- Contexto extremadamente largo (1M tokens) para documentos, repositorios y sesiones agénticas prolongadas.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso por nivel de esfuerzo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes autónomos de larga duración: el contexto nativo de 1M tokens permite mantener el estado de una tarea compleja (exploración de repositorios, edición iterativa, verificación) sin truncar el historial, y el bajo número de parámetros activos reduce el coste por paso.
- Desarrollo de frontend asistido: el modelo puede generar y refactorizar componentes visuales a partir de capturas o maquetas gracias al codificador de visión, integrándose en flujos de trabajo con herramientas de diseño.
- Análisis de repositorios completos: con 1M tokens de contexto puede ingerir un proyecto mediano y responder preguntas de arquitectura, dependencias o deuda técnica sin trocear el código.
- Automatización de flujos de trabajo profesionales: la model card cita un benchmark interno (Work360) orientado a tareas industriales y profesionales, lo que sugiere uso en asistentes de productividad con tool calling.
- Atención al cliente multi-turno: la ventana larga y el modo de razonamiento permiten gestionar conversaciones extensas con historial completo y llamadas a APIs internas.
- Generación de código en producción: compatible con vLLM, SGLang y TokenSpeed, puede desplegarse como servicio de completado o de agente en pipelines de CI/CD con decodificación especulativa vía MTP.
- Procesamiento de documentos extensos con imagen: informes, planos o capturas combinados con texto en un mismo contexto, útil en sectores como ingeniería o legal.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (`score.png`) y menciona benchmarks como Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero no proporciona los valores numéricos en texto. No se han publicado resultados de benchmarks en formato verificable en la información disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | no disponible (solo imagen) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible (solo imagen) | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible (solo imagen) | Artificial Analysis |
| AutomationBench-AA | no disponible (solo imagen) | Artificial Analysis |
| APEX-Agents v1.1 | no disponible (solo imagen) | Mercor |
| Work360 | no disponible (solo imagen) | Benchmark interno |
| ChartoGraphy | no disponible (solo imagen) | Benchmark propio |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 113 GB solo para pesos, más caché KV y activaciones; requiere múltiples GPU.
- Cuantización: no se documentan versiones GGUF ni AWQ/GPTQ oficiales; sería necesario generarlas a partir de los safetensors.
- GPU recomendadas: para BF16, 8×H100 80 GB o 4×H200; para despliegues con cuantización de 4 bits (no oficial), podría caber en 2×A100 80 GB o en una RTX 4090 de 24 GB solo con cuantización agresiva y contexto reducido, algo no verificado.
- No cabe en GPU de consumo en precisión completa; el tamaño del repo (113,7 GB) lo descarta para una sola RTX 4090 o similar.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp y Ollama no están confirmados.
- Latencia y throughput: no disponibles. La arquitectura híbrida y el MTP están diseñados para reducir la huella de caché y acelerar la decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales (35B LM) | 3B | 1.048.576 | Apache 2.0 | Hugging Face (repo de terceros) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card como insignia |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (por ejemplo, otros MoE de ~35B con contexto largo) porque la model card no aporta cifras numéricas de benchmarks.

## Limitaciones y advertencias

- El repositorio pertenece al usuario Modjj y no a un canal oficial de Alibaba; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La model card no especifica idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano.
- No se documenta la composición del dataset ni las técnicas de alineación, por lo que no es posible evaluar sesgos conocidos ni el riesgo de alucinación más allá de lo habitual en modelos de este tipo.
- El contexto de 1M tokens no implica que el modelo atienda igual de bien en todo el rango; no hay datos de rendimiento por posición.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse contra los términos del modelo base Qwen4 y de los componentes de visión.
- El tamaño del repo (113,7 GB) y la ausencia de cuantizaciones oficiales complican el despliegue en infraestructura modesta.
- Las referencias a Qwen Cloud y a la API oficial pueden implicar dependencia de servicios externos si se opta por esa vía.
- No hay garantías de soporte ni mantenimiento del repositorio por parte del autor original del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Modjj/Qwen4-35B-A3B
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
