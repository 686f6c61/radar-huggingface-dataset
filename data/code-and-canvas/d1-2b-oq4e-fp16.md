# code-and-canvas/d1-2B-oQ4e-fp16

## Resumen

d1-2B-oQ4e-fp16 es una cuantización oQ4e del modelo LiquidAI/d1-2B, el modelo de decisión de Liquid AI para texto e imágenes construido sobre LFM3-VL-2B. No se trata de un modelo conversacional al uso: d1 recibe un estado (texto e imagen opcional) junto con un conjunto de preguntas nombradas y devuelve respuestas calibradas en un único forward pass, sin generación de tokens. Esta cuantización la publica el usuario code-and-canvas mediante la herramienta oMLX, que sirve el modelo en el endpoint `/v1/systemone`.

El modelo parte de los 1.918 millones de parámetros del original y los comprime a 4 bits en el backbone lingüístico, con precisión mixta guiada por sensibilidad (5, 6 y 8 bits en tensores concretos), mientras que la torre de visión y el proyector se mantienen en F32 sin cuantizar. El resultado ocupa 1,7 GB frente a los 3,8 GB del bf16 original, lo que facilita su despliegue en entornos MLX con memoria limitada.

La relevancia de esta ficha reside en su carácter de derivado cuantizado con un informe de deriva (drift) medido experimentalmente frente al modelo base y frente a los GGUF oficiales de Liquid AI. El autor documenta que la ausencia de `calibration.json` (que contiene el escalado de temperatura y las tablas de probabilidad de d1) degrada silenciosamente la calibración, un detalle crítico para cualquiera que reconstruya la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con cabecera de decisión de sistema uno; sin generación autorregresiva |
| Parametros totales | 1.918.181.888 (1,92 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits base con precisión mixta: 5 bits en embedding y 32 tensores de atención/FFN-down, 6 bits en 4 tensores FFN-down/K, 8 bits en 4 proyecciones gate de atención; grupo 64, afín; torre de visión y proyector en F32 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (identificador `lfm1.0`, etiquetada como `other`) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B es un modelo de decisión construido sobre LFM3-VL-2B, con una torre de visión y un proyector multimodal acoplados a un backbone lingüístico. La innovación central es que no genera texto token a token: procesa el estado y las preguntas nombradas en un solo forward pass y emite respuestas calibradas (probabilidades) sobre las opciones disponibles. Esto elimina la latencia de decodificación y permite preguntas de tipo sí/no (`noul`), elección múltiple (`choice`) y puntuación (`score`).

Esta versión concreta no reentrena el modelo, sino que aplica una cuantización post-entrenamiento con oMLX (`omlx.oq.quantize_oq_streaming`, nivel 4, calibración imatrix mejorada con 1.024 muestras de 512 tokens). La precisión mixta se selecciona por sensibilidad de cada tensor. Un aspecto técnico destacable es que `calibration.json`, que contiene el escalado de temperatura y las tablas de probabilidad del modelo original, debe copiarse manualmente: oMLX 0.8.6rc1 no lo incluye en la conversión, y su ausencia provoca una deriva de calibración de 0,004-0,006 bits (desplazamiento medio de probabilidad de 0,04) aunque el argmax no cambie. El autor incluye el archivo en el repositorio.

## Capacidades

- Clasificación y decisión sobre texto e imágenes mediante preguntas nombradas en un único forward pass.
- Preguntas de tipo sí/no (`noul`) sobre texto y sobre pasajes.
- Preguntas de elección múltiple (`choice`) con hasta 10 opciones, incluyendo opciones sobre imágenes (por ejemplo, clasificación de imágenes a 224 px).
- Preguntas de puntuación (`score`) con hasta 5 niveles ordinales.
- Procesamiento multimodal: entrada de imagen y texto conjuntamente a través de la torre de visión.
- Respuestas calibradas: devuelve el vector completo de probabilidades por respuesta, no solo la etiqueta.
- Sin tool calling, sin function calling y sin razonamiento multi-paso: el modelo no es agéntico ni conversacional.
- Sin modo thinking ni generación de texto libre.
- Extracción de texto, números, fechas y cajas: soportada por el modelo base según su card, pero no verificada en oMLX 0.8.6rc1 (falla incluso con el bf16 sin cuantizar).

## Casos de uso

- Moderación y clasificación de contenido: el modelo puede recibir un texto y una pregunta de elección múltiple (por ejemplo, categoría de toxicidad) y devolver la distribución de probabilidad sobre las categorías en un solo paso, lo que permite umbrales ajustables y auditoría de confianza.
- Enrutamiento de tickets de soporte: con preguntas de elección múltiple sobre el texto del ticket, se obtiene la categoría más probable y su probabilidad calibrada, útil para derivar a colas específicas o escalar casos ambiguos.
- Análisis de sentimiento con intensidad: las preguntas de tipo `score` de 5 niveles permiten obtener una valoración ordinal calibrada de reseñas, más informativa que una simple polaridad positiva/negativa.
- Verificación de afirmaciones sobre pasajes (BoolQ): dado un pasaje y una afirmación, el modelo responde sí/no con probabilidad calibrada; adecuado para pipelines de control de calidad documental donde se necesita una señal de confianza, no texto generado.
- Clasificación de imágenes en pipelines de visión: con CIFAR-10 el modelo alcanza el 96,0 % en el base y el 95,7 % en esta cuantización, por lo que puede usarse para etiquetado rápido de imágenes de baja resolución en un solo forward pass.
- Filtrado previo en sistemas RAG: antes de invocar un LLM generativo costoso, d1 puede decidir con una pregunta de sí/no si un documento es relevante para la consulta, reduciendo el número de llamadas al modelo grande.
- Evaluación de calidad de datos sintéticos: preguntas de puntuación sobre pares de texto permiten puntuar la calidad de muestras generadas sin coste de decodificación.

## Benchmarks y rendimiento

El autor publica un test de deriva de cuantización con 1.900 ítems fijos (semilla 0), una pregunta por petición, evaluado sobre el vector completo de probabilidades. Se comparan el base bf16 en MLX, las cuantizaciones oQ4e y oQ8e, y los GGUF oficiales en llama.cpp b12977.

| Arm | Exactitud macro % | Exactitud agrupada % | Log-loss | Acuerdo top-1 vs base % | JS vs base (bits) | Desplazamiento medio de prob. |
|---|---:|---:|---:|---:|---:|---:|
| base bf16 (MLX) | 85,00 | 84,42 | 0,4091 | n/a | n/a | n/a |
| oQ8e-fp16 | 85,05 | 84,47 | 0,4088 | 99,6 | <0,0001 | 0,0026 |
| oQ4e-fp16 (este modelo) | 84,63 | 84,05 | 0,4138 | 98,5 | 0,0012 | 0,0177 |
| GGUF BF16 | 85,05 | 84,47 | 0,4088 | 99,5 | <0,0001 | 0,0024 |
| GGUF Q8_0 | 85,12 | 84,53 | 0,4087 | 99,6 | <0,0001 | 0,0027 |
| GGUF Q4_K_M | 85,48 | 84,89 | 0,4086 | 98,3 | 0,0010 | 0,0173 |

Exactitud por tarea (%):

| Arm | agnews | cifar10 | sst2 | boolq | sst5 |
|---|---:|---:|---:|---:|---:|
| base | 89,8 | 96,0 | 93,2 | 88,8 | 57,2 |
| oQ8e | 90,0 | 96,0 | 93,2 | 88,5 | 57,5 |
| oQ4e | 90,0 | 95,7 | 93,0 | 87,0 | 57,5 |
| GGUF Q4_K_M | 89,8 | 96,7 | 93,5 | 88,2 | 59,2 |

Hallazgos del autor: oQ8e es indistinguible del base bf16 (la deriva iguala el ruido entre motores); oQ4e deriva de forma comparable al GGUF Q4_K_M oficial (JS 0,0012 frente a 0,0010). La diferencia de exactitud agrupada entre oQ8e y oQ4e es de +0,42 pp (IC 95 % -0,11 a +0,95; McNemar p = 0,19, no significativa), concentrada en BoolQ (+1,50 pp, p = 0,031 sin corregir por cinco subconjuntos). oQ4e queda 0,84 pp por debajo de Q4_K_M (p = 0,017). Limitaciones del test: solo preguntas de tipo clasificación, una pregunta por petición (no se ejercita la atención multi-pregunta de d1), y etiquetas de datasets públicos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB de pesos en 4 bits más el estado de activaciones; el repo ocupa 1,8 GB. La torre de visión en F32 añade sobrecoste frente a un LLM de texto puro del mismo tamaño.
- GPU recomendadas: el modelo está formateado para MLX, por lo que requiere hardware Apple Silicon (M1/M2/M3/M4). No se distribuye en formato para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada; el margen es amplio con 16 GB o más.
- Opciones de despliegue: oMLX (versión con motor d1, probada con 0.8.6rc1, mlx-vlm 0.8.1, MLX 0.32.5), sirviendo en `/v1/systemone`. No compatible con vLLM, llama.cpp ni Ollama en este formato; para esos motores existen los GGUF oficiales de Liquid AI.
- Latencia y throughput: no disponibles en la información proporcionada; al no haber generación autorregresiva, la latencia equivale a un único forward pass, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| d1-2B-oQ4e-fp16 (este) | 1,92 B | No disponible | safetensors MLX / oMLX | LFM Open License v1.0 | 1,7 GB; deriva medida frente al base |
| LiquidAI/d1-2B (bf16) | 1,92 B | No disponible | safetensors / MLX, GGUF | LFM Open License v1.0 | 3,8 GB; referencia de calibración |
| d1-2B oQ8e-fp16 | 1,92 B | No disponible | safetensors MLX / oMLX | LFM Open License v1.0 | Indistinguible del base; +0,7 GB frente a oQ4e |
| d1-2B GGUF Q4_K_M | 1,92 B | No disponible | GGUF / llama.cpp | LFM Open License v1.0 | +0,84 pp agrupado frente a oQ4e (p = 0,017) |

No se dispone de datos sobre otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional ni generativo: no produce texto libre, no soporta tool calling y no puede usarse como chatbot.
- En oMLX 0.8.6rc1 fallan las preguntas de extracción de texto, números, fechas y cajas, incluso con el bf16 original; solo están verificados `noul`, `choice` y `score`.
- El test de deriva cubre únicamente preguntas de clasificación y una pregunta por petición; no se ejercita la atención multi-pregunta del modelo, por lo que el rendimiento con conjuntos de preguntas no está validado.
- `calibration.json` es obligatorio para una calibración correcta: sin él, las probabilidades se sirven sin escalar (deriva de 0,004-0,006 bits), aunque el argmax no cambie. Cualquier reconstrucción debe copiarlo manualmente.
- La licencia LFM Open License v1.0 impone condiciones específicas para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción. El repositorio no está afiliado ni respaldado por Liquid AI.
- Riesgo de alucinación no aplicable en el sentido habitual (no genera texto), pero las respuestas calibradas pueden ser erróneas en dominios alejados de los datos de entrenamiento; la calibración no garantiza corrección.
- Idiomas soportados no documentados; el rendimiento multilingüe es desconocido.
- Dependencia de una versión concreta de oMLX y MLX; cambios de versión pueden alterar el comportamiento del motor d1.
- El modelo base es de diciembre de 2026 según los metadatos; la información pública sobre su entrenamiento (tokens, composición del dataset, RLHF/DPO) no está disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/code-and-canvas/d1-2B-oQ4e-fp16
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Herramienta oMLX: https://github.com/jundot/omlx
