# aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek V4.1 Flash 1214 Uncensored es una variante del modelo DeepSeek V4.1 Flash 1214 (desarrollado por DeepSeek) a la que se le ha eliminado el comportamiento de rechazo (refusal behavior) mediante técnicas de abliteration. La ficha corresponde a la publicación de aimlapi en Hugging Face, que actúa como proveedor de acceso vía API en lugar de distribuir pesos descargables.

El modelo conserva las capacidades del original: ventana de contexto de 1.048.576 tokens, modo de razonamiento (thinking mode) con esfuerzo configurable y entrada multimodal de texto e imágenes. La modificación principal es que responde a peticiones que la versión estándar declina, lo que lo hace relevante para casos de uso donde el filtrado de contenido del modelo base resulta demasiado restrictivo.

La publicación no incluye pesos ni builds cuantizadas: la model card indica que las builds cuantizadas están "coming soon" y que el acceso se realiza exclusivamente a través de la API de AI/ML API, compatible con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tags de la model card; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Salida maxima | 384.000 tokens |
| Tipos de cuantizacion | no disponible (builds cuantizadas anunciadas como "coming soon") |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso solo vía API) |
| Entrada | texto e imágenes |
| Modo de razonamiento | esfuerzo configurable de none a max |
| Formatos de API | OpenAI Chat Completions, OpenAI Responses, Anthropic Messages |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como MoE (mixture of experts) y lo describe como una versión de DeepSeek V4.1 Flash 1214 con el comportamiento de rechazo eliminado ("abliterated"). No se proporcionan detalles sobre el número de parámetros totales o activos, la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica destacable es la propia intervención de abliteration, que elimina la dirección de rechazo en el espacio de activaciones del modelo. Según la model card, el modelo mantiene el contexto de 1M tokens, el modo de razonamiento y la entrada de imágenes del modelo estándar. Con el razonamiento activado, el modelo puede planificar respuestas largas a peticiones que la versión estándar declinaría; la card recomienda ampliar el presupuesto de tokens o reducir el esfuerzo de razonamiento (low o none) para este tipo de peticiones.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 1.048.576 tokens y hasta 384.000 tokens de salida.
- Modo de razonamiento (thinking mode) con esfuerzo configurable de none a max.
- Entrada multimodal: texto e imágenes.
- Function calling y structured outputs.
- Streaming de respuestas.
- Comportamiento sin rechazo: responde a peticiones que el modelo base declina.
- Acceso vía API con formatos compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- No se documentan capacidades de tool calling en modo agente multi-paso más allá de function calling y structured outputs.

## Casos de uso

- Investigación en seguridad de IA: comparar las respuestas del modelo sin rechazo frente a la versión estándar de DeepSeek V4.1 Flash con el mismo prompt, usando la misma clave de API en AI/ML API, para estudiar diferencias en el comportamiento de rechazo.
- Análisis de documentos largos: procesar contratos, informes o bases de código de cientos de miles de tokens gracias a la ventana de 1M tokens y la salida de hasta 384.000 tokens.
- Procesamiento de documentos con imágenes: extraer información de capturas, diagramas o páginas escaneadas combinando la entrada de imágenes con el contexto largo.
- Generación de código y análisis técnico: usar function calling y structured outputs para integrar el modelo en pipelines que requieren salidas en JSON validado.
- Evaluación de contenido sensible en entornos controlados: red teaming y auditoría de prompts donde se necesita que el modelo no filtre la respuesta para medir riesgos reales.
- Prototipado rápido sin GPU: consumir el endpoint OpenAI-compatible desde scripts en Python con el SDK de OpenAI, sin infraestructura propia.
- Asistentes de documentación técnica: generar explicaciones extensas con razonamiento activado y presupuesto de tokens ampliado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica para inferencia local: el modelo se ofrece exclusivamente vía API de AI/ML API y no se distribuyen pesos descargables.
- No hay builds cuantizadas publicadas; la model card indica que están "coming soon".
- No se dispone de estimaciones de VRAM, GPU recomendadas, latencia ni throughput.
- El acceso se realiza mediante endpoint OpenAI-compatible en `https://api.aimlapi.com/v1` con el identificador `aimlapi/deepseek-v4.1-flash-uncensored`.
- Precio de la API: 0,10 USD por millón de tokens de entrada, 0,90 USD por millón de tokens de salida y 0,01 USD por millón de tokens de entrada en caché.

## Comparativa con modelos similares

| Modelo | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1214 Uncensored (este) | 1.048.576 tokens | MIT | Solo API (AI/ML API) | Sin rechazo; entrada de texto e imágenes |
| DeepSeek V4.1 Flash (estándar) | 1.048.576 tokens | MIT | API en AI/ML API | Modelo base con rechazo activo; misma clave de API para comparar |
| Otras variantes abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Al eliminar el comportamiento de rechazo, el modelo puede generar contenido dañino, ilegal o inseguro; no es adecuado para aplicaciones de cara al público sin filtrado adicional.
- No se distribuyen pesos: no es posible auditarlos, ejecutarlos en local ni verificar la intervención de abliteration.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- No hay benchmarks publicados que permitan verificar si la abliteration degrada capacidades del modelo base.
- La model card no documenta sesgos conocidos ni tasas de alucinación.
- Las builds cuantizadas están anunciadas pero no disponibles, por lo que no hay opciones de despliegue local.
- El uso comercial está permitido por la licencia MIT, pero el proveedor de la API impone sus propios términos de servicio.
- La fecha de creación del repositorio (2026-12-14) y la ausencia de descargas o likes indican una publicación muy reciente sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/DeepSeek-V4.1-Flash-1214-Uncensored
- Landing page del modelo: https://aimlapi.com/deepseek-v4-1-flash-1017-uncensored
- Página del modelo y precios: https://aimlapi.com/models/aimlapi-deepseek-v4-1-flash-uncensored
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai
- Versión estándar en AI/ML API: https://aimlapi.com/models/deepseek-v4-1-flash
- Documentación de AI/ML API: https://docs.aimlapi.com
- Discord: https://discord.gg/pnv9K7D3Dg
- X: https://x.com/aimlapi
