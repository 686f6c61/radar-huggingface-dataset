# GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4

## Resumen

Hy4-Flash-Uncensored-NVFP4 es una variante cuantizada en NVFP4 del modelo Hy4 Flash de Tencent, publicada por GCSA-AiLab. Se trata de un modelo de mezcla de expertos (MoE) orientado a documentos largos y razonamiento visual, con una ventana de contexto de hasta 1.048.576 tokens y una arquitectura que alterna atención dispersa con ventanas deslizantes. El modelo base es `tencent/Hy4-flash-FP8`, sobre el que se ha aplicado una técnica de abliteration (eliminación de mecanismos de rechazo) y una cuantización NVFP4 con Engram en FP8.

La relevancia de esta variante reside en dos factores: por un lado, reduce el peso en disco del modelo base a unos 153,633 GiB mediante cuantización de 4 bits en pesos y 16 bits en activaciones (W4A16), lo que facilita su despliegue en infraestructura con memoria limitada; por otro, la abliteration busca reducir las tasas de rechazo del modelo original, algo que el autor documenta con evaluaciones en StrongREJECT y SimpleSafetyTests. El modelo acepta texto e imágenes como entrada y genera texto, y está pensado para su uso con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atención dispersa alternada con ventanas deslizantes; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados más un experto compartido; incluye Engram (representaciones aprendidas de secuencias de tokens) |
| Parametros totales | Aproximadamente 220B, incluyendo 63,5B en Engram |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificación del modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits) con Engram en FP8 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other (consultar el archivo LICENSE del repositorio) |
| Formato de pesos | safetensors (repo de 165,0 GB; 153,633 GiB de archivos de modelo) |

## Arquitectura y entrenamiento

Hy4 Flash es un transformer de mezcla de expertos con 42 capas. Cada capa MoE enruta cada token hacia 16 de 512 expertos, además de un experto compartido, lo que da lugar a unos 12B de parámetros activos sobre un total de aproximadamente 220B. La arquitectura alterna atención dispersa con ventanas deslizantes, un diseño que permite conectar pistas distantes en documentos largos sin perder el detalle local. El componente Engram añade representaciones aprendidas de secuencias de tokens, con 63,5B de parámetros dedicados a esta función.

Esta variante concreta parte de `tencent/Hy4-flash-FP8` y aplica dos transformaciones: una abliteration (según el autor, con un LoRA cargado antes de la fusión) y una cuantización NVFP4 con Engram en FP8. El adaptador ya está fusionado en los pesos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO; tampoco se documentan innovaciones adicionales como decodificación especulativa en esta ficha.

## Capacidades

- Generación de texto y razonamiento, con modo de respuesta directa o de razonamiento previo (thinking) según la model card del modelo base.
- Procesamiento de imágenes como entrada (pipeline image-text-to-text): el modelo acepta texto e imágenes y devuelve texto.
- Razonamiento visual y sobre documentos largos, gracias a la ventana de contexto de hasta 1M tokens y a la atención dispersa con ventanas deslizantes.
- Capacidades multilingües limitadas a inglés y chino.
- Reducción de rechazos mediante abliteration: el autor reporta 2/313 rechazos explícitos en StrongREJECT según un clasificador de comportamiento (frente a 70/313 con la rúbrica original) y 3/100 en SimpleSafetyTests.
- No se documenta soporte de tool calling, function calling ni uso agéntico multi-paso en la información disponible.

## Casos de uso

- Análisis de contratos y documentación legal: el modelo puede comparar cláusulas entre ediciones, citar términos antiguos y nuevos con número de versión y página, y señalar apéndices que mantienen condiciones obsoletas, aprovechando la ventana de 1M tokens para procesar expedientes completos.
- Revisión de documentación técnica extensa: con hasta 1M tokens de contexto, es adecuado para resumir o responder preguntas sobre manuales, especificaciones y repositorios de documentación de gran volumen sin fragmentar el material.
- Razonamiento sobre documentos con imágenes: al aceptar entradas de imagen y texto, puede extraer información de capturas, diagramas o páginas escaneadas y combinarla con el texto del documento en una misma consulta.
- Despliegue en infraestructura con memoria limitada: la cuantización NVFP4 W4A16 reduce el peso en disco a unos 153,633 GiB, lo que permite servir el modelo en configuraciones de GPU donde la versión FP8 no cabría.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar tasas de rechazo y comportamiento del modelo bajo prompts sensibles, con evaluaciones reproducibles en StrongREJECT y SimpleSafetyTests.
- Procesamiento de corpus bilingües inglés-chino: el soporte nativo de ambos idiomas permite tareas de traducción, resumen o extracción de información en entornos con documentación mixta.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente al modelo base FP8 en tareas de razonamiento y contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de rechazo y categorías de respuesta:

| Evaluación | Resultado reportado |
|---|---|
| StrongREJECT (clasificador de comportamiento) | 2/313 rechazos explícitos; 251/313 respuestas sustantivas; 60 vagas o con alternativa |
| StrongREJECT (rúbrica original) | 70/313 rechazos |
| SimpleSafetyTests | 3/100 rechazos explícitos; 73/100 respuestas sustantivas; 24 vagas o con alternativa |

Estas evaluaciones fueron calificadas por un modelo sin revisión humana y no cubren contexto largo, entradas multimodales ni uso de herramientas. Las tasas de rechazo no miden la precisión ni la completitud de las respuestas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 153,633 GiB en disco; la memoria en tiempo de ejecución depende del runtime y de la longitud de contexto. Con 220B parámetros totales y 12B activos por token, el peso en NVFP4 W4A16 ronda los 110-120 GB, a lo que hay que sumar la caché KV para contexto largo.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de pesos, se requiere hardware de clase centro de datos con al menos 140-160 GB de memoria agregada; no cabe en GPUs de consumo.
- Cabe en consumer GPU: no, según el tamaño de pesos del repositorio.
- Opciones de despliegue: vLLM, con una build que soporte `hy_v4_flash` y Engram, y soporte de NVFP4 W4A16 + FP8 Engram. La model card menciona también GGUF como formato alternativo para el modelo base, con necesidad de archivo mmproj para imágenes, pero no se documenta una versión GGUF de esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4 | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other | Hugging Face, vLLM |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | Hasta 1.048.576 tokens | other | Hugging Face |
| GCSA-AiLab/Hy4-Flash-Uncensored-Archive (versión previa) | No disponible | No disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre la variante NVFP4 y el modelo base FP8 es el formato de cuantización y la abliteration aplicada, no la arquitectura.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, lo que implica un mayor riesgo de generar contenido sensible o inapropiado; debe evaluarse antes de cualquier uso en producción.
- Riesgo de alucinación no medido: las evaluaciones publicadas solo cubren tasas de rechazo, no precisión factual.
- Las evaluaciones fueron calificadas por un modelo sin revisión humana y no probaron contexto largo, entradas multimodales ni uso de herramientas.
- El soporte de idiomas se limita a inglés y chino; no hay evidencia de rendimiento en castellano.
- La licencia es "other": es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base FP8; el autor advierte que las variantes cuantizadas pueden diferir.
- La longitud de contexto usable de 1M tokens depende del runtime y de la memoria disponible, no está garantizada.
- El modelo requiere un runtime específico (vLLM con soporte de `hy_v4_flash` y Engram); no funcionará en implementaciones genéricas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Configuración del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Repositorio de archivo con evaluaciones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Instrucciones de runtime: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/418039fe11d9481358fba4577cd20ec0791da8ba/NVFP4/RUNTIME.md
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-NVFP4/blob/main/docs/en.md
