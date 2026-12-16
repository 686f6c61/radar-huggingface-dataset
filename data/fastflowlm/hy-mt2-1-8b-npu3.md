# FastFlowLM/Hy-MT2-1.8B-NPU3

## Resumen

Hy-MT2-1.8B-NPU3 es una conversión a formato propietario `.q4nx` del modelo de traducción tencent/Hy-MT2-1.8B, publicada por FastFlowLM para su ejecución en aceleradores AMD NPU3 (arquitectura aie_next). El modelo original pertenece a la familia Hy-MT2 de Tencent Hunyuan, orientada a traducción multilingüe "fast-thinking" entre 33 idiomas con seguimiento de instrucciones de traducción.

La conversión parte del checkpoint BF16 original (revisión `2518b5470cae9c6752518a7b2d2cdbebcde2e622`) y aplica cuantización Q4_K en las proyecciones y en `lm_head` con redondeo calibrado mediante matriz de importancia (layout de llama.cpp), manteniendo embeddings y capas de normalización en BF16. Según el autor de la conversión, la fidelidad frente al modelo BF16 medida en 283 prompts (5 conjuntos de traducción, prompts de 1k a 4k tokens, 7336 posiciones de salida) es de un 94,5 % de acuerdo top-1 y una divergencia KL media de 0,055.

Es relevante porque demuestra el despliegue de un modelo de traducción de 1.8B parámetros en hardware NPU de bajo consumo, un escenario en el que las alternativas suelen requerir GPU. La contrapartida es que los pesos no son cargables por `transformers`: solo funcionan con el runtime de FastFlowLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso, según tag `hunyuan_v1_dense`) |
| Parametros totales | 1.8B (según denominación del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K en proyecciones y lm_head (layout llama.cpp, redondeo calibrado por matriz de importancia); embeddings y norms en BF16; formato `.q4nx` de FastFlowLM |
| Idiomas soportados | 33 idiomas según la model card del modelo base (no detallados en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (FastFlowLM), no cargable por `transformers` |
| Tamano del repo | 1,5 GB |
| Modelo base | tencent/Hy-MT2-1.8B |
| Pipeline | translation |
| Libreria declarada | transformers (aunque los pesos no son cargables por transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent. El modelo original es un modelo de traducción "fast-thinking" de la familia Hy-MT2, que incluye tres tamaños (1.8B, 7B y 30B-A3B MoE) y soporta traducción entre 33 idiomas con seguimiento de instrucciones de traducción en varios idiomas. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable de esta publicación concreta es el proceso de cuantización: Q4_K con redondeo calibrado por matriz de importancia en proyecciones y cabeza de salida, preservando embeddings y normalizaciones en BF16. El autor reporta una fidelidad del 94,5 % de acuerdo top-1 y KL media de 0,055 frente al BF16 en 283 prompts de traducción. Además, la familia Hy-MT2 incluye una cuantización extrema de 1,25 bits desarrollada con AngelSlim que reduce el almacenamiento del modelo de 1.8B a 440 MB y acelera la inferencia 1,5x, aunque esa variante se distribuye como GGUF aparte y no es la publicada en este repositorio.

## Capacidades

- Traducción automática multilingüe entre 33 idiomas (según la model card del modelo base).
- Seguimiento de instrucciones de traducción en varios idiomas (tareas de instruction-following translation).
- Modo "fast-thinking": la familia está diseñada para respuestas de traducción rápidas y directas.
- Traducción de entradas largas: la evaluación de fidelidad de esta conversión incluye prompts de 1k a 4k tokens.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Traducción de documentación técnica en local: el modelo puede traducir manuales y referencias de API entre los 33 idiomas soportados ejecutándose íntegramente en una NPU AMD, sin depender de APIs en la nube, lo que encaja con el tamaño reducido del checkpoint cuantizado.
- Subtitulado y localización de vídeo: la capacidad de procesar prompts de hasta 4k tokens permite traducir bloques completos de subtítulos manteniendo coherencia de contexto dentro de cada bloque.
- Traducción de correo y atención al cliente multilingüe: el seguimiento de instrucciones de traducción permite fijar tono, registro o terminología por prompt, útil en respuestas automatizadas con instrucciones específicas.
- Integración en pipelines de CI/CD de localización: al ser un modelo de 1.8B con licencia Apache-2.0, puede desplegarse en servidores de build para traducir ficheros de recursos (`.po`, `.json`, `.xliff`) de forma reproducible y sin coste por token.
- Traducción en dispositivos de borde: el formato `.q4nx` está pensado para NPU3 de AMD, lo que habilita traducción en equipos con acelerador NPU y consumo reducido, por ejemplo portátiles o mini-PC.
- Evaluación comparativa de traducción: al publicarse junto a IFMTBench, el modelo sirve como línea base ligera para medir capacidades de seguimiento de instrucciones de traducción frente a modelos mayores de la misma familia.

## Benchmarks y rendimiento

La información disponible no incluye resultados numéricos de benchmarks (MMLU, BLEU, COMET, etc.) para este checkpoint. El único dato de rendimiento publicado es la fidelidad de la cuantización frente al modelo BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 vs BF16 | 94,5 % |
| Divergencia KL media vs BF16 | 0,055 |
| Prompts de evaluacion | 283 (5 conjuntos de traduccion, prompts de 1k-4k tokens) |
| Posiciones de salida evaluadas | 7336 |

La model card del modelo base menciona que el 1.8B supera en conjunto a APIs comerciales de Microsoft y Doubao, y que los modelos 7B y 30B-A3B superan a DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 1,5 GB en disco; la inferencia requiere cargar los pesos `.q4nx` en el runtime de FastFlowLM sobre NPU3.
- Hardware objetivo: aceleradores AMD NPU3 (arquitectura aie_next). No está pensado para GPU convencional.
- GPU consumer: no aplica; los pesos no son cargables por `transformers` ni por llama.cpp estándar, por lo que no se pueden ejecutar en RTX 4090 u otras GPU sin reconversión.
- Opciones de despliegue: exclusivamente el runtime FastFlowLM (repositorio github.com/FastFlowLM/FastFlowLM). Para otros entornos existen variantes oficiales del modelo base: GGUF (llama.cpp), FP8, 2-bit GGUF y 1,25-bit GGUF.
- Latencia y throughput: no disponibles para este checkpoint. La model card del modelo base menciona una mejora de velocidad de 1,5x con la cuantización de 1,25 bits de AngelSlim, pero no se aplica a esta conversión Q4_K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-NPU3 (este) | 1.8B | no disponible | `.q4nx` (FastFlowLM) | Apache-2.0 | Solo NPU3 AMD; fidelidad 94,5 % top-1 vs BF16 |
| tencent/Hy-MT2-1.8B | 1.8B | no disponible | BF16 (transformers) | Apache-2.0 | Modelo base original; requiere GPU o CPU |
| tencent/Hy-MT2-1.8B-GGUF | 1.8B | no disponible | GGUF (llama.cpp) | Apache-2.0 | Ejecutable en CPU y GPU consumer |
| tencent/Hy-MT2-1.8B-1.25bit-GGUF | 1.8B | no disponible | GGUF 1,25 bits | Apache-2.0 | 440 MB de almacenamiento, 1,5x más rápido |
| tencent/Hy-MT2-7B | 7B | no disponible | BF16 | Apache-2.0 | Mayor precisión, más recursos |

Frente a las variantes GGUF del mismo modelo base, este checkpoint sacrifica portabilidad (solo funciona en FastFlowLM sobre NPU3) a cambio de ejecución nativa en NPU. Frente al modelo base BF16, reduce el tamaño en disco a 1,5 GB con una pérdida medida de fidelidad del 5,5 % en acuerdo top-1.

## Limitaciones y advertencias

- Los pesos están en formato `.q4nx` y no son cargables por `transformers`, pese a que la librería declarada en el repositorio sea `transformers`; solo funcionan con FastFlowLM.
- La cuantización Q4_K introduce una pérdida medible de fidelidad: 94,5 % de acuerdo top-1 y KL media de 0,055 frente al BF16. En traducción de precisión (terminología jurídica, médica o literaria) conviene validar la salida frente al modelo original.
- El modelo está especializado en traducción; no se documentan capacidades generales de razonamiento, código o matemáticas.
- No se detalla la lista de los 33 idiomas soportados ni el comportamiento en idiomas fuera de esa lista.
- Riesgo de alucinación en traducción de contenido ambiguo o muy técnico: no se han publicado métricas de fidelidad semántica (COMET, BLEU) en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue está restringido al runtime FastFlowLM sobre NPU3; para otros entornos debe usarse el modelo base o sus variantes GGUF.
- La model card del modelo base recomienda migrar a Hy-MT3 (102 idiomas) por ser más preciso y robusto; Hy-MT2 es, por tanto, una generación anterior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que permita validar su estabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Hy-MT2-1.8B-NPU3
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Runtime FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Colección Hy-MT2 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt2
- Colección Hy-MT2 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Colección Hy-MT3: https://huggingface.co/collections/tencent/hy-mt3
- Informe técnico Hy-MT2 (arXiv): https://arxiv.org/pdf/2605.22064
- Repositorio GitHub Hy-MT2: https://github.com/Tencent-Hunyuan/Hy-MT2
- AngelSlim (cuantización): https://github.com/Tencent/AngelSlim/tree/main
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
- Hy-MT2-Translator Skill (ClawHub): https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Hy-MT2-Translator Skill (SkillHub): https://skillhub.cn/skills/hy-mt2-translator
- Tarea WMT26 de traducción general: https://www2.statmt.org/wmt26/translation-task.html
- Tarea WMT26 de subtitulado de vídeo: https://www2.statmt.org/wmt26/video-subtitle-translation.html
