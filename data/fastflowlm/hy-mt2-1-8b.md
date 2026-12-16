# FastFlowLM/Hy-MT2-1.8B

## Resumen

FastFlowLM/Hy-MT2-1.8B es la conversión de los pesos del modelo de traducción tencent/Hy-MT2-1.8B (revisión `2518b5470cae9c6752518a7b2d2cdbebcde2e622`) al formato `.q4nx` propietario de FastFlowLM, pensado para ejecutar inferencia sobre NPU de AMD (aie_next). No es un modelo nuevo: es un artefacto de despliegue derivado del checkpoint BF16 original, con cuantización Q4_K en proyecciones y `lm_head` (redondeo calibrado con matriz de importancia, layout de llama.cpp) y embedding y normalizaciones en BF16.

El modelo subyacente pertenece a la familia Hy-MT2 de Tencent Hunyuan, modelos de traducción multilingüe con modo de razonamiento rápido que cubren 33 idiomas y siguen instrucciones de traducción en varios idiomas. La variante de 1.8B está orientada a despliegue en dispositivo; el autor original publica además cuantizaciones extremas de 1.25 bits (440 MB) y 2 bits en GGUF.

La relevancia de esta ficha es acotada: el repositorio solo contiene pesos para FastFlowLM, no cargables con `transformers`, por lo que cualquier uso fuera de esa herramienta requiere acudir al modelo base. La precisión declarada frente al BF16 es de 94,5 % de acuerdo top-1 y divergencia KL media de 0,055 sobre 7336 posiciones de salida en 283 prompts de cinco conjuntos de traducción (incluidos prompts de 1k-4k tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Hy-MT2 de Tencent Hunyuan; detalles finos no disponibles en la informacion proporcionada) |
| Parametros totales | 1,8 mil millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE; la variante MoE de la familia es Hy-MT2-30B-A3B) |
| Longitud de contexto | no disponible (se han evaluado prompts de hasta 1k-4k tokens) |
| Tipos de cuantizacion | Q4_K en proyecciones y lm_head, BF16 en embedding y normas (formato `.q4nx`); el modelo base ofrece FP8, GGUF, 2 bits y 1,25 bits |
| Idiomas soportados | 33 idiomas segun la model card del modelo base; lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (layout propietario de FastFlowLM, no cargable por transformers); el modelo base en safetensors y GGUF |

## Arquitectura y entrenamiento

El artefacto es una conversión del checkpoint BF16 de tencent/Hy-MT2-1.8B a la precisión Q4_K de FastFlowLM. Las matrices de proyección y la cabeza de lenguaje (`lm_head`) se cuantizan a Q4_K con layout de llama.cpp y redondeo calibrado mediante matriz de importancia; el embedding y las normalizaciones se mantienen en BF16. El resultado se empaqueta en carpetas por precisión (aquí `q4_k/`), que FastFlowLM descarga mediante `flm pull hy-mt2-flash:1.8b`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card del original describe la familia Hy-MT2 como modelos de traducción con "pensamiento rápido" (fast-thinking) y menciona AngelSlim 1.25 como técnica de cuantización extrema para despliegue en dispositivo (440 MB y 1,5x de velocidad en el 1.8B). El informe técnico está en arXiv:2605.22064.

## Capacidades

- Traducción automática multilingüe entre 33 idiomas, según la model card del modelo base.
- Seguimiento de instrucciones de traducción en varios idiomas (no solo traducción literal).
- Modo de razonamiento rápido ("fast-thinking"), orientado a baja latencia.
- Evaluación específica de instrucciones de traducción mediante el benchmark abierto IFMTBench, publicado junto a la familia.
- Integración con la skill Hy-MT2-Translator (ClawHub y SkillHub) para tareas de traducción.
- No hay evidencia en la información proporcionada de soporte de tool calling, agentes, visión, audio ni otras capacidades fuera de la traducción.

## Casos de uso

- Traducción de documentos largos: el modelo se ha evaluado con prompts de 1k-4k tokens, por lo que es adecuado para traducir secciones de documentación técnica o artículos manteniendo coherencia terminológica dentro de la ventana.
- Localización de interfaces y contenido de producto: al soportar 33 idiomas y seguir instrucciones de traducción, permite aplicar guías de estilo (tono, tratamiento formal, glosarios) en el prompt.
- Subtitulado y traducción de vídeo: la familia Hy-MT patrocina la tarea de traducción de subtítulos de vídeo de WMT26, lo que indica idoneidad para segmentos cortos con restricciones de longitud.
- Traducción en dispositivo (edge): el artefacto está pensado para NPU de AMD vía FastFlowLM, y el modelo base admite cuantizaciones de 1,25 bits (440 MB), útil en equipos sin GPU dedicada.
- Atención al cliente multilingüe: como componente de traducción en un pipeline que traduzca entradas y salidas de un asistente, con latencia baja gracias al modo fast-thinking.
- Procesamiento por lotes de contenido multilingüe: traducción masiva de reseñas, tickets o catálogos en 33 idiomas con un modelo de 1,8B parámetros, económicamente viable en CPU/NPU.
- Traducción con control de instrucciones: uso de IFMTBench como referencia para validar que el modelo respeta restricciones (por ejemplo, no traducir nombres propios o mantener formato).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este artefacto concreto. La model card del modelo base indica que el 1.8B "supera en conjunto a APIs comerciales de Microsoft y Doubao" y que los modelos 7B y 30B-A3B superan a DeepSeek-V4-Pro y Kimi K2.6 en modo fast-thinking, pero no se incluyen cifras numéricas en la información proporcionada.

La única métrica concreta disponible es la fidelidad de la cuantización Q4_K frente al BF16 del modelo base:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 | 94,5 % |
| Divergencia KL media | 0,055 |
| Conjunto de evaluacion | 283 prompts en 5 conjuntos de traduccion, 7336 posiciones de salida (incluye prompts de 1k-4k tokens) |

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,5 GB; el checkpoint BF16 de 1,8B parámetros ronda los 3,6 GB. La cuantización Q4_K reduce el peso a aproximadamente 1 GB, más overhead de contexto.
- GPU/NPU recomendadas: NPU de AMD (aie_next) mediante FastFlowLM, que es el destino declarado de estos pesos. No se especifican modelos concretos de NPU.
- Compatibilidad con GPU de consumo: los pesos `.q4nx` no son cargables por transformers ni por llama.cpp; para RTX 4090 u otras GPU de consumo debe usarse el modelo base en GGUF (por ejemplo, Hy-MT2-1.8B-GGUF o las variantes de 2 bits y 1,25 bits).
- Opciones de despliegue: FastFlowLM (`flm pull hy-mt2-flash:1.8b`) para NPU AMD; llama.cpp con los GGUF del modelo base; transformers con el checkpoint original (no con este repositorio).
- Latencia y throughput: no disponibles. La model card del modelo base menciona una mejora de 1,5x en velocidad con la cuantización de 1,25 bits, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| FastFlowLM/Hy-MT2-1.8B (este) | 1,8B | no disponible | 33 (segun base) | Apache-2.0 | `.q4nx`, solo FastFlowLM |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | 33 | Apache-2.0 | safetensors, transformers |
| tencent/Hy-MT2-1.8B-GGUF | 1,8B | no disponible | 33 | Apache-2.0 | GGUF, llama.cpp |
| tencent/Hy-MT2-7B | 7B | no disponible | 33 | Apache-2.0 | safetensors y GGUF |
| tencent/Hy-MT2-30B-A3B | 30B totales, 3B activos (MoE) | no disponible | 33 | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento numéricos para comparar en la información proporcionada.

## Limitaciones y advertencias

- Los pesos están en formato `.q4nx` de FastFlowLM y no son cargables con `transformers`; fuera de esa herramienta el repositorio es inutilizable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción ni mantenimiento verificable.
- La cuantización Q4_K introduce una pérdida medible: 94,5 % de acuerdo top-1 y KL media de 0,055 frente al BF16, lo que puede afectar a traducciones sensibles a matices.
- No se detalla la lista de 33 idiomas ni el contexto máximo en la información proporcionada; conviene verificar ambos en la model card del modelo base antes de producción.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; al ser un modelo de traducción, los riesgos típicos son omisiones, adiciones y deriva terminológica en textos largos.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el `LICENSE.txt` del modelo original.
- La model card del modelo base recomienda migrar a Hy-MT3 (102 idiomas), lo que sugiere que Hy-MT2 es una generación anterior.
- El modelo base está orientado a traducción; no debe asumirse capacidad de razonamiento general, código o tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FastFlowLM/Hy-MT2-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Colección Hy-MT2: https://huggingface.co/collections/tencent/hy-mt2
- Colección Hy-MT3: https://huggingface.co/collections/tencent/hy-mt3
- ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT2
- Informe tecnico (arXiv): https://arxiv.org/pdf/2605.22064
- GitHub Hy-MT2: https://github.com/Tencent-Hunyuan/Hy-MT2
- AngelSlim (cuantizacion): https://github.com/Tencent/AngelSlim/tree/main
- FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Web oficial: https://aistudio.tencent.com/llm/en?tabIndex=0
- Skill Hy-MT2-Translator (ClawHub): https://clawhub.ai/tencent-adm/hy-mt2-translator-skill
- Skill Hy-MT2-Translator (SkillHub): https://skillhub.cn/skills/hy-mt2-translator
- WMT26 tarea de traduccion de subtitulos de video: https://www2.statmt.org/wmt26/video-subtitle-translation.html
- WMT26 tarea general de traduccion automatica: https://www2.statmt.org/wmt26/translation-task.html
