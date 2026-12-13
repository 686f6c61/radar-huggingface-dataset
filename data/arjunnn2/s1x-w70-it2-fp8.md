# Arjunnn2/s1x-w70-it2-fp8

## Resumen

s1x-w70-it2-fp8 es un ajuste fino del modelo Qwen3.5-9B de Alibaba, publicado por el usuario Arjunnn2 en Hugging Face. Está especializado en extracción de JSON guiada por esquema (schema-guided JSON extraction), una tarea típica de pipelines de datos estructurados en los que se necesita convertir texto libre en objetos JSON que cumplan un esquema predefinido. El modelo se distribuye en formato FP8 con cuantización por bloques de 128x128, lo que reduce el peso del repositorio a 12,2 GB frente a los aproximadamente 19 GB que ocuparía en bf16.

El ajuste se realizó mediante LoRA (r=64) con SFT sobre un conjunto de práctica con aumentación de esquemas y unos 3.000 documentos sintéticos ficticios de estilo "toy". Posteriormente, los pesos se fusionaron y se interpolaron con el modelo base en una proporción 0,7 / 0,3 (ajustado / base), una técnica habitual para preservar capacidades generales mientras se refuerza la tarea objetivo. El contexto declarado es de 32K tokens.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de especialización de un modelo pequeño (9,65B parámetros) para una tarea de producción muy acotada; por otro, sirve de ejemplo de empaquetado en FP8 compatible con vLLM de forma nativa. El modelo no tiene descargas ni likes en el momento de redactar esta ficha, por lo que debe considerarse un artefacto experimental de un autor individual, no un modelo validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (incluye atención lineal y tower de visión según la model card) |
| Parametros totales | 9.653.104.368 (9,65B) |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | FP8 block-wise 128x128 (float8_e4m3fn, activaciones dinámicas); componentes clave en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 con `quantization_config.quant_method = fp8`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, que según la model card incluye atención lineal (con capas conv1d e in_proj_a/in_proj_b), un tower de visión y un módulo MTP (multi-token prediction). El ajuste fino se aplicó con LoRA de rango 64 mediante SFT supervisado sobre el conjunto de práctica de la System One Extraction Challenge, con aumentación basada únicamente en esquemas, más aproximadamente 3.000 documentos sintéticos ficticios de estilo toy. Tras fusionar el adaptador, los pesos se interpolaron con el modelo base (0,7 del ajustado y 0,3 del base) para mitigar el olvido catastrófico.

La cuantización a FP8 es block-wise de 128x128 con formato float8_e4m3fn y activaciones dinámicas, siguiendo el formato oficial de FP8 de Qwen. Se mantienen en bf16 el lm_head, los embeddings, el tower de visión, las capas conv1d e in_proj_a/in_proj_b de la atención lineal y el módulo MTP fc. El modelo se carga directamente en vLLM sin conversión adicional. La plantilla de chat tiene el modo de razonamiento desactivado por defecto (etiquetas think desactivadas) y la configuración de generación es greedy, con salida esperada de un único objeto JSON.

## Capacidades

- Extracción de JSON guiada por esquema: la tarea principal para la que fue ajustado, con salida de un único objeto JSON.
- Generación de texto conversacional: heredada del modelo base Qwen3.5-9B.
- Capacidades de visión: el tower de visión se conserva en bf16, por lo que el modelo mantiene el soporte multimodal del base (no validado en la información disponible).
- Razonamiento en modo thinking: disponible en el modelo base, pero desactivado por defecto en esta variante.
- Soporte multilingüe: heredado del base, aunque no se especifican idiomas en la información disponible.
- Tool calling y function calling: no confirmado en la información proporcionada; probablemente heredado del base, pero sin verificación.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante especializada.

## Casos de uso

- Extracción de datos estructurados en pipelines ETL: el modelo convierte documentos de texto libre en objetos JSON que cumplen un esquema predefinido, integrándose en procesos de ingesta de datos con validación posterior contra el esquema.
- Procesamiento de formularios y documentos administrativos: con 32K tokens de contexto puede ingerir documentos completos y devolver los campos relevantes en JSON, lo que reduce la necesidad de reglas heurísticas frágiles.
- Enriquecimiento de bases de datos y catálogos: extracción de atributos de descripciones de producto, fichas técnicas o reseñas para poblar tablas relacionales de forma automatizada.
- Preprocesamiento para sistemas RAG: normalización de metadatos y extracción de entidades estructuradas antes de indexar documentos en un almacén vectorial.
- Automatización de back-office: conversión de correos y tickets de soporte en JSON con campos como categoría, prioridad y datos del cliente, para su enrutamiento automático.
- Despliegue en infraestructura con vLLM: al cargarse directamente en vLLM con FP8, encaja en servicios de inferencia de baja latencia con GPUs que soporten FP8 nativo, sin pasos de conversión adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 10-12 GB solo para pesos, más overhead de KV cache; con contexto de 32K la caché puede añadir varios GB según el lote.
- GPU recomendadas: H100, H200, L40S o A100 (las A100 no tienen FP8 nativo, por lo que vLLM aplicaría emulación o dequantización, con menor rendimiento); GPUs Ada Lovelace como RTX 4090 o L4 soportan FP8.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen para contexto moderado; en GPUs de 16 GB probablemente requiera reducir el contexto o el lote.
- Opciones de despliegue: vLLM es la vía documentada por el autor; llama.cpp y Ollama no están confirmados para este formato FP8 con atención lineal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| s1x-w70-it2-fp8 | 9,65B | 32K | Apache 2.0 | safetensors FP8 | Especializado en extracción JSON; autor individual, sin validación comunitaria |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache 2.0 | safetensors bf16 | Modelo generalista del que deriva; sin especialización en JSON |
| Alternativas de extracción JSON de 7-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Modelo experimental de un autor individual, con cero descargas y cero likes en el momento de la ficha: no hay evidencia de validación independiente.
- El ajuste se realizó sobre documentos sintéticos "toy", lo que puede limitar la generalización a documentos reales con ruido, formatos heterogéneos o esquemas complejos.
- La interpolación con el modelo base (0,3) puede diluir la adherencia estricta al esquema; conviene validar la salida contra el esquema en producción.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar campos o valores si el esquema no está bien especificado en el prompt.
- Idiomas soportados no declarados: el rendimiento fuera del inglés (o del idioma de entrenamiento) no está verificado.
- El modo thinking está desactivado por defecto y la generación es greedy: no se aprovecha el razonamiento del base salvo que se modifique la configuración.
- Aunque la licencia es Apache 2.0, el uso comercial debería ir acompañado de una evaluación propia de calidad y sesgos, dado que no hay benchmarks publicados.
- El soporte de tool calling y de agentes no está confirmado para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arjunnn2/s1x-w70-it2-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del ajuste previo (referenciado en la model card): https://huggingface.co/Arjunnn2/s1x-w70-it2
- Documentación de vLLM: https://docs.vllm.ai
- System One Extraction Challenge: no disponible
