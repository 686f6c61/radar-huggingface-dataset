# joaoalvarenga/Muse-Glimmer-1.5-30B-6bit-mlx

## Resumen

Muse-Glimmer-1.5-30B-6bit-mlx es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B, publicada por el usuario joaoalvarenga. El modelo original lo desarrolla Meta Superintelligence Lab y es un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción dedicado (ViT-G/14 de unos 1,8B) que acepta entradas intercaladas de texto e imagen y produce texto. Está diseñado para tareas agénticas autónomas en hardware de consumo, con soporte de razonamiento multi-paso, uso de herramientas y recuperación ante fallos.

La conversión usa cuantización afín con tamaño de grupo 64, generada con mlx-vlm, y ocupa 26,5 GB en el repositorio. La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con visión en equipos Apple Silicon mediante MLX, sin infraestructura en la nube. La ventana de contexto supera los 131.072 tokens y el modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | 6-bit MLX con cuantización afín y tamaño de grupo 64 |
| Idiomas soportados | Más de 100 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso con 52 capas, dimensión oculta de 6656, 32 cabezas de atención de consulta y 2 de clave/valor (GQA con ratio 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia de 19.968 y patrón de atención repetido [Local, Local, Local, Global] con ventana deslizante de 2048. Usa RoPE con theta 500.000 solo en las capas locales y atención con compuerta. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con parches de 14 píxeles, con hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 entradas (200.000 BPE más 2.048 especiales).

El entrenamiento se realizó sobre contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, con fecha de corte de conocimiento el 4 de enero de 2026. El modelo fue destilado de Muse Spark. La model card menciona decodificación especulativa mediante un modelo "drafter" basado en DFlash, una red de difusión por bloques que propone bloques de 16 tokens en un pase y que el modelo principal verifica en paralelo. También se ofrecen variantes cuantizadas con degradación declarada (0,2% para K-Quant-Dynamic en 32 GB de VRAM y 1,0% para K-Quant-17GB en 24 GB). No se detalla en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos.
- Comprensión multimodal de entradas intercaladas de texto e imagen (capturas de pantalla, gráficos, documentos).
- Uso de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Ejecución de tareas agénticas de extremo a extremo, incluyendo depuración de código y resolución de peticiones multi-turno.
- Recuperación ante fallos: diagnostica errores de herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds de orquestación como OpenClaw y Hermes Agent.
- Esfuerzo de razonamiento controlable para equilibrar calidad y velocidad.
- Multilingüe, con datos de más de 100 idiomas.
- Modo de conversación y etiquetas think para razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de más de 131.000 tokens, lo que permite mantener el historial completo de un cliente y adjuntar capturas o documentos sin truncar.
- Agentes de búsqueda y recuperación: su rendimiento declarado en DeepSearch QA y MCP-Atlas lo hace adecuado para orquestar búsquedas multi-paso con llamadas a herramientas y verificación de resultados.
- Automatización de tareas de desarrollo: con soporte de tool calling y evaluación en SWE-Bench, puede integrarse en pipelines para escribir, depurar y corregir código dentro de un scaffold agéntico.
- Análisis de documentos e imágenes en local: el codificador ViT-G/14 permite interpretar gráficos, tablas y capturas sin enviar datos a la nube, relevante para entornos con requisitos de privacidad.
- Asistentes de escritorio en Apple Silicon: al estar en formato MLX 6-bit, se ejecuta con mlx-vlm en equipos con memoria unificada, habilitando agentes locales sin conexión.
- Evaluación de flujos agénticos en investigación: su compatibilidad con varios scaffolds y el esfuerzo de razonamiento configurable permiten comparar estrategias de planificación y recuperación de fallos.
- Procesamiento multilingüe: con más de 100 idiomas en entrenamiento, sirve para clasificación, resumen y extracción de información en corpus multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta conversión. La model card indica explícitamente que los benchmarks del modelo original no miden esta conversión cuantizada. El modelo base declara evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,5 GB en 6 bits; se necesita memoria adicional para la caché KV, el codificador de visión y el drafter de decodificación especulativa.
- Hardware objetivo de la conversión: Apple Silicon con memoria unificada suficiente para cargar 26,5 GB más overhead (equipos de 32 GB o más).
- El modelo original documenta despliegue en 64 GB de VRAM (precisión completa), 32 GB (K-Quant-Dynamic) y 24 GB (K-Quant-17GB); esta conversión de 6 bits es más pesada que las variantes de 4 bits del original.
- No cabe en GPU de consumo con 24 GB en esta cuantización de 6 bits; las variantes 4-bit del modelo base sí están orientadas a 24 GB.
- Opciones de despliegue: mlx-vlm (librería nativa de esta conversión); para el modelo base, los formatos cuantizados K-Quant.
- Latencia y throughput: no disponibles. La model card menciona aceleración mediante decodificación especulativa con DFlash, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-6bit-mlx | ~29,6B | 131.072+ | Texto + imagen | Apache 2.0 | MLX 6-bit |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 131.072+ | Texto + imagen | Apache 2.0 | Pesos originales y cuantizaciones K-Quant |
| Muse-Glimmer-30B (versión anterior) | ~29,6B | No disponible | Texto + imagen | Apache 2.0 | Modelo previo citado en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La conversión cuantizada a 6 bits no ha sido evaluada con los benchmarks del modelo original; el impacto de la cuantización en tareas agénticas no está medido para esta versión.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en menos de un minuto; no hay evidencia de validación comunitaria.
- El tamaño de 26,5 GB limita su ejecución a equipos con memoria unificada amplia; no es apto para GPU de consumo de 24 GB en esta cuantización.
- Riesgo de alucinación inherente a modelos de lenguaje; la model card no documenta tasas específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La fecha de corte de conocimiento es el 4 de enero de 2026; información posterior no está cubierta.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base incluye datos de productos y servicios de Meta cuyas condiciones de uso no se detallan.
- El modelo acepta solo texto e imagen como entrada y produce texto; no hay soporte de audio ni de salida multimodal.
- La model card del modelo base describe la versión 30B anterior y remite a la tarjeta de la versión 1.5 para evaluaciones y uso, que no está incluida en la información disponible.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/joaoalvarenga/Muse-Glimmer-1.5-30B-6bit-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base anterior citado: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Librería mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Paper adicional referenciado (arxiv:2610.24628): https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
