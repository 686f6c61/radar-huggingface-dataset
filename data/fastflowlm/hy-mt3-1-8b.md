# FastFlowLM/Hy-MT3-1.8B

## Resumen

FastFlowLM/Hy-MT3-1.8B es la conversión a formato NPU (AMD, aie_next) del modelo de traducción automática tencent/Hy-MT3-1.8B, tercera generación de la familia Hy-MT de Tencent. El repositorio no contiene los pesos originales en BF16, sino una carpeta `q4_k/` con pesos cuantizados en el formato propietario `.q4nx` de FastFlowLM, pensados para ejecutarse en NPUs AMD mediante el runtime FastFlowLM (`flm pull hy-mt3-flash:1.8b`). Los ficheros no son cargables con `transformers`.

El modelo subyacente es un traductor multilingüe de 1,8B de parámetros que cubre 102 idiomas (frente a 38 de Hy-MT2) y está optimizado para traducción general, localización de videojuegos y traducción de imágenes en cascada OCR. Según la model card original, Hy-MT3-1.8B supera a APIs comerciales de traducción como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.

Su relevancia radica en que permite desplegar un traductor de calidad industrial en hardware de consumo con NPU AMD, sin GPU dedicada, manteniendo una fidelidad del 93,4 % en top-1 y una divergencia KL media de 0,051 respecto al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de la familia Hy-MT3; transformer de traducción, detalles no especificados) |
| Parametros totales | 1,8B |
| Parametros activos | No aplica (no es MoE; la variante MoE es Hy-MT3-30B-A3B) |
| Longitud de contexto | No disponible (la evaluación incluye prompts de 1k-4k tokens) |
| Tipos de cuantizacion | Q4_K (proyecciones y lm_head, layout llama.cpp con redondeo calibrado por matriz de importancia); embedding y norms en BF16 |
| Idiomas soportados | 102 idiomas (según la model card del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4nx` (formato propietario de FastFlowLM, no cargable con transformers) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, dimensiones). Se sabe que pertenece a la tercera generación de la familia Hy-MT de Tencent, que incluye variantes de 1,8B, 7B y 30B-A3B (MoE). El modelo está especializado en traducción y se distribuye con `pipeline_tag: translation`.

El proceso de conversión de este repositorio parte del checkpoint BF16 original (revisión `3e6f986e50bc409f31168973183bf653b236174d`) y aplica cuantización Q4_K con redondeo calibrado mediante matriz de importancia en proyecciones y `lm_head`, manteniendo embeddings y capas de normalización en BF16. La evaluación de fidelidad se realizó con teacher forcing sobre 283 prompts de 5 conjuntos de traducción (incluyendo prompts de 1k-4k tokens) y 7430 posiciones de salida, obteniendo un 93,4 % de acuerdo top-1 y una KL media de 0,051 frente al modelo BF16.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Traducción automática multilingüe entre 102 idiomas.
- Traducción general con mayor precisión, completitud y fidelidad a restricciones del usuario que Hy-MT2 (reducción del 43 % de mistranslaciones, 74 % de omisiones/añadidos y 40 % de errores de seguimiento de instrucciones en datos de escenarios reales).
- Localización de videojuegos: optimizado con datos de dominio y sistema de evaluación del equipo de Honor of Kings (tasa de fuera de objetivo, errores de placeholders, rich-text y terminología).
- Traducción de imágenes en cascada OCR: tolerancia a errores de OCR y corrección de contexto (mejor resultado en VISTA-Bench entre modelos de tamaño comparable).
- Seguimiento de restricciones del usuario en la traducción (instrucciones específicas de estilo o terminología).
- No se documentan capacidades de tool calling, agentes, visión nativa ni modo de razonamiento en la información disponible.

## Casos de uso

- Localización de videojuegos en pipelines de desarrollo: el modelo puede integrarse en la cadena de herramientas TiMiHOKGameTranslator para traducir diálogos, textos de interfaz y rich-text manteniendo placeholders y terminología, gracias a su entrenamiento específico con datos del dominio.
- Traducción de documentación técnica multilingüe: con soporte para 102 idiomas y prompts de hasta 4k tokens, es adecuado para traducir manuales y documentación por bloques en entornos sin GPU dedicada.
- Traducción de imágenes en aplicaciones móviles o de escritorio: su tolerancia a errores de OCR permite usarlo como etapa de traducción tras un OCR en cascada, con buen rendimiento en VISTA-Bench.
- Atención al cliente multilingüe: puede traducir conversaciones entre agentes y clientes en 102 idiomas, ejecutándose en NPU AMD de bajo consumo para despliegues en el borde.
- Traducción de contenido web y extensiones de navegador: el modelo base alimenta la extensión Tencent Hy Translate (traducción de selección, página completa y panel lateral), por lo que es viable integrarlo en herramientas similares.
- Procesamiento por lotes en servidores con NPU AMD: mediante FastFlowLM (`flm pull hy-mt3-flash:1.8b`) se puede desplegar en infraestructura con NPUs AMD sin GPUs NVIDIA, reduciendo costes de traducción a escala.
- Evaluación automática de traducciones: combinado con TransRubric (suite de evaluación por rúbricas open source de Tencent), puede formar parte de pipelines de control de calidad de traducciones.

## Benchmarks y rendimiento

La model card original menciona que Hy-MT3-1.8B supera a iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, y que Hy-MT3-30B-A3B obtiene el mejor rendimiento global en modo no-thinking frente a Qwen3.8-Max, Kimi-K3.1-Pro y DeepSeek-V4.1-Flash. Sin embargo, no se incluyen tablas numéricas de benchmarks en la información proporcionada.

| Metrica | Valor |
|---|---|
| Acuerdo top-1 vs BF16 (Q4_K) | 93,4 % |
| Divergencia KL media vs BF16 | 0,051 |
| Prompts de evaluacion | 283 (5 conjuntos de traduccion, 1k-4k tokens) |
| Posiciones de salida evaluadas | 7430 |

No se han publicado resultados numéricos de benchmarks (MMLU, BLEU, COMET, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/VRAM equivalente: el repo ocupa 1,5 GB en disco con cuantización Q4_K; la inferencia requiere aproximadamente 1,5-2 GB de memoria en la NPU.
- Hardware objetivo: NPUs AMD (arquitectura aie_next) mediante el runtime FastFlowLM; no está pensado para GPUs NVIDIA ni para ejecución con transformers.
- GPU de consumo: no aplica directamente; el modelo está empaquetado para NPU AMD, no para CUDA. Para GPUs consumer habría que usar el modelo base tencent/Hy-MT3-1.8B en BF16 o convertirlo a GGUF.
- Opciones de despliegue: FastFlowLM (`flm pull hy-mt3-flash:1.8b`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en este formato `.q4nx`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| FastFlowLM/Hy-MT3-1.8B | 1,8B | No disponible | 102 | Apache-2.0 | `.q4nx` (NPU AMD, FastFlowLM) |
| tencent/Hy-MT3-1.8B | 1,8B | No disponible | 102 | Apache-2.0 | BF16 (transformers) |
| tencent/Hy-MT3-7B | 7B | No disponible | 102 | Apache-2.0 | BF16 (transformers) |
| tencent/Hy-MT3-30B-A3B | 30B totales / 3B activos (MoE) | No disponible | 102 | Apache-2.0 | BF16 (transformers) |
| Qwen-MT-Flash | No disponible | No disponible | No disponible | No disponible | API comercial |

La ventaja diferencial de esta variante es la ejecución en NPU AMD con cuantización Q4_K calibrada; el resto de alternativas de la familia requieren GPU o CPU con transformers.

## Limitaciones y advertencias

- Los pesos están en formato `.q4nx` propietario de FastFlowLM y no son cargables con `transformers`; solo funcionan con el runtime FastFlowLM en NPUs AMD.
- La cuantización Q4_K introduce una pérdida de fidelidad medible: 93,4 % de acuerdo top-1 y KL media de 0,051 frente al BF16, lo que puede degradar traducciones en casos límite.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente (diciembre de 2026) sin validación comunitaria extensa.
- No se dispone de información sobre sesgos lingüísticos, tasas de alucinación ni comportamiento en idiomas de bajos recursos dentro de los 102 soportados.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar `LICENSE.txt` y atribuir al modelo original de Tencent.
- No se documentan restricciones de contexto máximas; la evaluación con prompts de 1k-4k tokens sugiere que funciona en ese rango, pero no se garantiza más allá.
- Al ser un modelo especializado en traducción, no debe esperarse buen rendimiento en tareas generales de razonamiento, código o generación creativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FastFlowLM/Hy-MT3-1.8B
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- GitHub de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- GitHub de Hy-MT3: https://github.com/Tencent-Hunyuan/Hy-MT3
- Informe técnico Hy-MT3 (arXiv): https://arxiv.org/pdf/2611.27673
- Herramienta de traducción de videojuegos TiMiHOKGameTranslator: https://github.com/Tencent/TiMiHOKGameTranslator
- Suite de evaluación TransRubric: https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/TransRubric/README.md
- Sitio oficial de Tencent AI Studio: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
