# ITLL/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y alojado en el Hub por el usuario ITLL. Pertenece a la serie abierta Qwen4, que hereda la arquitectura y las técnicas de entrenamiento del modelo insignia Qwen4-Max. Se trata de un modelo de mezcla de expertos (MoE) disperso: de sus 35.000 millones de parámetros del modelo de lenguaje solo se activan 3.000 millones por token, a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones del módulo de predicción multi-token (MTP).

La innovación principal es la arquitectura híbrida de atención: combina capas de atención lineal (Gated DeltaNet) con capas de atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. Además incorpora embeddings n-gram de bigramas y trigramas en la capa 2 para mejorar la calidad sin coste adicional de cómputo ni memoria.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte: tareas sostenidas en el tiempo, desarrollo de frontend, modelado 3D, desarrollo de videojuegos y flujos de trabajo profesionales con herramientas. Su licencia Apache 2.0 y su compatibilidad con transformers, vLLM, SGLang y TokenSpeed lo hacen relevante para despliegues autoalojados que necesitan contexto muy largo con un coste de inferencia contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE y embeddings n-gram |
| Parametros totales | 35B en el modelo de lenguaje + 20B de embeddings n-gram + 2B de MTP (56.823.261.843 parámetros de pesos completos según metadatos del Hub) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se organiza en 40 capas con dimensión oculta de 2048 y un patrón repetido 10 veces: tres bloques de (Gated DeltaNet → MoE) seguidos de un bloque de (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La MoE cuenta con 256 expertos de dimensión intermedia 512. El residual con compuerta tiene 4 ramas y rango de cuello de botella 256. El embedding de tokens es de 248.320 entradas (con padding) y el de n-gram de 10.000.000 de entradas en la capa 2.

El módulo MTP consta de una capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. El modelo pasó por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. La combinación de atención lineal y dispersa reduce el coste de caché en secuencias largas, y los embeddings n-gram mejoran la calidad sin sobrecoste de cómputo.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento claramente separados y más concisos.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Codificación para entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso para tareas sostenidas en el tiempo (evaluado en Terminal Bench 4.1, APEX-Agents v1.1, AutomationBench-AA y Work360).
- Eficiencia de tokens mejorada: menos rondas de interacción por tarea y pensamiento más breve en cada ronda.
- Compatibilidad con motores de servicio de producción (transformers, vLLM, SGLang, TokenSpeed).
- Disponibilidad de servicio gestionado mediante Qwen Cloud bajo el nombre `qwen4-35b-a3b`, con herramientas oficiales integradas.
- Soporte de tool calling: no confirmado explícitamente en la información disponible, aunque el enfoque agéntico y las herramientas integradas de la API lo sugieren.
- Capacidades multilingües: no disponible.

## Casos de uso

- Desarrollo frontend asistido: el modelo puede generar y refactorizar componentes de interfaz a partir de capturas o especificaciones visuales gracias al codificador de visión y a su contexto de un millón de tokens, que permite mantener todo el repositorio en la ventana.
- Agentes de automatización de flujos de trabajo profesionales: con contexto nativo de 1M tokens y entrenamiento orientado a tareas de largo horizonte, puede sostener sesiones agénticas de varias horas sobre documentación y herramientas corporativas.
- Análisis de documentación extensa con imágenes: informes, planos o manuales técnicos de cientos de páginas pueden procesarse en una sola pasada sin troceado, combinando texto y figuras.
- Modelado 3D y desarrollo de videojuegos: la model card destaca su rendimiento en herramientas profesionales de creación, por lo que encaja en pipelines que generan scripts, assets o lógica de juego.
- Asistente de investigación sobre corpus masivos: la ventana de 1M tokens y la caché KV reducida permiten indexar y consultar colecciones completas de artículos sin recuperación externa.
- Despliegue autoalojado de bajo coste: al activar solo 3B parámetros por token, es adecuado para servir en infraestructura propia con vLLM o SGLang, manteniendo calidad de un modelo de 35B.
- Evaluación comparativa de agentes: puede integrarse en arneses de evaluación como Terminal Bench o AutomationBench para medir capacidades agénticas en entornos controlados.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 113,7 GB en safetensors, lo que condiciona el almacenamiento y la VRAM en precisión completa.
- VRAM estimada para inferencia: no disponible de forma oficial; con 35B parámetros del modelo de lenguaje más 20B de embeddings n-gram, la inferencia en BF16 requeriría del orden de 70 GB solo para pesos del LM, por lo que no cabe en GPU de consumo en precisión completa.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, se orienta a A100/H100 o GPUs de centro de datos con suficiente memoria.
- ¿Cabe en GPU de consumo? No disponible; probablemente no en precisión completa, y no se documentan cuantizaciones.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed (recomendados para producción y alto rendimiento).
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible (ultradisperso) | no disponible | no disponible | Blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- Los idiomas soportados no están especificados, por lo que no puede garantizarse un rendimiento multilingüe homogéneo.
- No se detallan los datos de entrenamiento (número de tokens, composición, alineación con RLHF/DPO), lo que dificulta evaluar riesgos de contaminación o sesgo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y está alojado por un tercero (ITLL); conviene verificar la integridad de los pesos frente a la publicación oficial de Qwen.
- El tamaño de 113,7 GB y la ausencia de cuantizaciones documentadas limitan el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del servicio Qwen Cloud si se opta por la API gestionada.
- El módulo MTP se actualizó tras la publicación inicial; los pipelines deben usar versiones recientes de los frameworks para evitar incompatibilidades.

## Enlaces

- Hugging Face: https://huggingface.co/ITLL/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
