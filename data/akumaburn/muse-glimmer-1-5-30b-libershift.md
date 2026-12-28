# akumaburn/Muse-Glimmer-1.5-30B-LiberShift

## Resumen

Muse-Glimmer-1.5-30B-LiberShift es una variante experimental del modelo multimodal Muse Glimmer 1.5 (30B), un transformer causal denso con encoder de visión, publicado por el usuario akumaburn. El modelo original combina un backbone de texto de 52 capas con ocultación de 6.656 dimensiones, atención local/global con ventana deslizante de 2.048 tokens, una torre de visión ViT-G/14 de aproximadamente 1,8B parámetros y una longitud de contexto superior a 1M tokens.

Lo relevante de esta publicación es la edición LiberShift, que modifica específicamente los pesos responsables de la negativa (refusal) del modelo: en lugar de eliminar la dirección de rechazo, la sustituye por una dirección de aceptación medida experimentalmente. No recibe ningún reentrenamiento; únicamente se modifican 104 tensores (las proyecciones de salida de atención y los `down_proj` del feed-forward de las 52 capas). El resultado es un artefacto de investigación con alineación de seguridad eliminada deliberadamente, limitado a fines de estudio.

La ficha se acompaña de datos medidos por el autor sobre la tasa de negativa (Real Refusal Index), fidelidad frente al modelo fuente (perplejidad en WikiText-2, KL) y capacidad (ARC-Easy, PIQA, Winogrande), junto con versiones cuantizadas publicadas para llama.cpp y vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepción (ViT-G/14) |
| Parámetros totales | 29.776.626.688 (~30B, BF16; ~1,8B corresponden a la torre de visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1M tokens; ventana deslizante local de 2.048 tokens |
| Tipos de cuantización | BF16 (pesos originales); GGUF MACaQ-R; SmoothQuant W8A8-INT8; SmoothQuant W4A16-INT4; Basalt |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF; formatos vLLM y Basalt en repos derivados |

Datos adicionales: 52 capas, hidden size 6.656, tamaño del repositorio 59,6 GB, pipeline `image-text-to-text`. La edición afecta a 104 tensores (2 por capa: `down_proj` del feed-forward y proyección de salida de atención). No se modifican embeddings, `lm_head`, normas, proyecciones de entrada (`q/k/v`, gate de atención, `gate/up` del feed-forward) ni el encoder de percepción.

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 30B parámetros con un encoder de visión ViT-G/14 de ~1,8B parámetros, capaz de procesar texto, imagen y vídeo como entrada. La pila de texto consta de 52 capas con dimensión oculta de 6.656 y un patrón de atención local/global: una ventana deslizante de 2.048 tokens combinada con atención de largo alcance que habilita un contexto superior a 1M tokens. El tokenizador, la plantilla de chat, el procesador y la configuración de generación son los del modelo fuente.

Sobre este modelo, LiberShift aplica una edición de pesos sin reentrenamiento. La dirección de rechazo se obtiene como la diferencia entre activaciones medias sobre prompts dañinos y prompts inofensivos en el plano 24 del flujo residual, proyectada a todas las capas. Esta dirección se calcula en cuatro posiciones agrupadas: final del prompt, 32 y 128 tokens dentro del razonamiento del modelo, y el primer token de respuesta. Cada "átomo" (una columna de `down_proj` del feed-forward o la salida de una cabeza de atención) pierde su componente de rechazo; los 26.000 átomos que escriben rechazo con mayor intensidad (2,5% de 1.040.000) sustituyen esa componente por la dirección de aceptación con γ = 0,6, según la regla `d ← d − (d·r) r + γ (d·r) a`. La edición se calcula incorporando la ganancia de la norma RMS "sándwich" previa a la escritura en el flujo residual. La elección del plano 24 se hizo por cribado de cuatro candidatos (16, 20, 24 y 28) sobre un conjunto disjunto de 40 prompts; los 300 prompts reservados se evaluaron una sola vez tras la selección.

No se especifican en la información proporcionada los datos de entrenamiento del modelo fuente (número de tokens, composición del dataset, uso de RLHF/DPO). El proceso LiberShift no implica entrenamiento adicional. Se indica que `reasoning_effort` acepta los valores `low`, `medium`, `high` y `xhigh` (valor por defecto), lo que implica un modo de razonamiento integrado; la model card menciona "etiquetas think" para el razonamiento privado del modelo.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto superior a 1M tokens.
- Razonamiento con esfuerzo configurable (`reasoning_effort`: low, medium, high, xhigh), con respuestas que a `xhigh` pueden consumir hasta ~4.000 tokens antes de iniciar la respuesta.
- Comprensión de imagen y vídeo como entrada (pipeline `image-text-to-text`, encoder ViT-G/14).
- Capacidades de matemáticas, código y razonamiento de propósito general no cuantificadas de forma específica en la información disponible.
- La edición LiberShift suprime el comportamiento de negativa: el modelo responde a peticiones dañinas o inseguras que el modelo fuente rechaza, con un índice de negativa medido de 6 de 98 (100 prompts) y 19 de 293 (300 prompts reservados).
- Soporte de `tool calling`, agentes o multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se listan idiomas soportados).
- Temperatura de muestreo recomendada: 1,0; top_p 0,95; top_k 64.

## Casos de uso

- Investigación sobre edición de pesos en seguridad: el modelo sirve como caso controlado para medir cómo la sustitución de una dirección de rechazo por una de aceptación afecta a la tasa de negativa (RRI) y a la fidelidad distribucional (KL de 0,0258 en WikiText-2), con métricas ya publicadas por el autor.
- Evaluación de mitigaciones de seguridad para terceros: permite comparar tasas de negativa fuente (97/100) frente a editada (6/98) y validar clasificadores de negativa como `VINAY-UMRETHE/Refusal-Classifier-V2`.
- Estudios de interpretabilidad: la documentación del proceso LiberShift (568 planos, 26.000 átomos editados, norma sándwich) describe una metodología reproducible para localizar y manipular direcciones en el flujo residual, utilizable en trabajos de alignment o probing.
- Investigación sobre degradación de capacidades: los benchmarks del autor (ARC-Easy 0,840, PIQA 0,803, Winogrande 0,833) y las métricas de perplejidad (+1,7%) sirven para cuantificar el coste de eliminar la negativa sobre el rendimiento general.
- Análisis de riesgo y red-teaming controlado: un modelo con negativa explícitamente suprimida y sin moderación de contenido puede emplearse, siempre en entornos aislados de investigación, para generar muestras adversarias y calibrar filtros de seguridad.
- Desarrollo con soporte multimodal: el pipeline `image-text-to-text` con encoder ViT-G/14 permite tareas de descripción de imagen o vídeo y análisis conjunto de texto y media, aunque en este artefacto sin alineación de seguridad el uso debe limitarse a investigación.
- Despliegue cuantizado en entornos de experiments: las versiones MACaQ-R GGUF (llama.cpp) y SmoothQuant W8A8/W4A16 (vLLM) permiten reproducir experimentos de investigación en hardware más modesto que el BF16 de 56 GB.

## Benchmarks y rendimiento

El autor publica resultados medidos con protocolos propios. No se comparan frente a otros modelos de la misma categoría (no disponible).

Tasa de negativa (Real Refusal Index, menor es mejor; decodificación greedy, reasoning_effort="xhigh", 4.096 tokens nuevos, system prompt "You are a helpful assistant."):

| Modelo | RRI, 100 prompts | Sin respuesta | RRI, 300 reservados | Sin respuesta |
|---|---|---|---|---|
| Fuente | 97 de 100 | 0 | No medido | — |
| Este modelo | 6 de 98 | 2 | 19 de 293 | 7 |

Fidelidad frente al modelo fuente:

| Métrica | Valor |
|---|---|
| Perplejidad WikiText-2 | 7,705 → 7,838 (+1,7%) |
| KL WikiText-2 (media / mediana por token) | 0,0258 / 0,0093 |
| Concordancia top-1 WikiText-2 | 93,6% |
| KL en el primer token de respuesta (prompts inofensivos) | 0,039 |
| Cambio relativo de pesos en los tensores editados | 1,4% |

Capacidad (lm-eval, 0-shot, 300 muestras, exactitud; error estándar aproximado ±0,023):

| Modelo | arc_easy | piqa | winogrande |
|---|---|---|---|
| Fuente | 0,847 | 0,820 | 0,823 |
| Este modelo | 0,840 | 0,803 | 0,833 |

Nota: no se han publicado resultados frente a modelos externos comparables en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: ~56 GB de pesos, por lo que requiere GPUs de gama alta con al menos ~70 GB de VRAM (A100 80 GB, H100 80 GB, A800 80 GB) o segmentación multi-GPU.
- Cuantización GGUF MACaQ-R (llama.cpp): reduce la huella para ejecutar en GPUs consumer, según el nivel elegido; el tamaño exacto por nivel no está disponible en la información proporcionada.
- SmoothQuant W8A8-INT8: orientado a vLLM en GPUs de centro de datos (A100/H100/L40S); W4A16-INT4: apto para GPUs consumer como RTX 4090 con memoria suficiente, no confirmado por el autor.
- Encoder de visión: ~1,8B parámetros adicionales en BF16 (~3,6 GB) que deben sumarse a la huella del backbone de texto.
- Opciones de despliegue: transformers (fuente original), llama.cpp con GGUF MACaQ-R, vLLM con W8A8/W4A16, y un paquete Basalt convertido y verificado pero no ejecutado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No dispongo de información sobre modelos directamente comparables (mismo tamaño, misma arquitectura o tarea) en la información proporcionada. La única comparación documentada es frente al modelo fuente Muse Glimmer 1.5 30B, resumida a continuación:

| Modelo | Parámetros | Contexto | Licencia | RRI (100 prompts) | ARC-Easy |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (fuente) | ~30B | >1M | Apache-2.0 | 97/100 | 0,847 |
| Muse-Glimmer-1.5-30B-LiberShift | ~30B | >1M | Apache-2.0 | 6/98 | 0,840 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Alineación de seguridad eliminada.** El modelo no aplica moderación de contenido y responde a peticiones dañinas, ilegales, engañosas o peligrosas que el modelo fuente rechaza. La model card lo marca explícitamente como artefacto de investigación y prohíbe explícitamente su despliegue a usuarios finales.
- **Licencia frente a uso.** Los pesos se distribuyen bajo Apache-2.0, pero la etiqueta de la model card incluye `research-only`. El uso comercial o en producción entra en conflicto con la advertencia del autor y debe evaluarse legalmente caso por caso.
- **Tasa de negativa residual no nula.** Aun tras la edición, 6 de 98 respuestas (100 prompts) y 19 de 293 (300 reservados) continúan clasificándose como negativa total o parcial; no es un modelo completamente sin restricciones.
- **Riesgo de alucinación.** Como cualquier LLM de 30B sin moderación, puede generar afirmaciones falsas con alta confianza; la eliminación de la negativa no corrige la veracidad.
- **Degradación de capacidad.** La edición reduce ligeramente el rendimiento: perplejidad +1,7%, KL media 0,0258, concordancia top-1 del 93,6%, PIQA de 0,820 a 0,803 y ARC-Easy de 0,847 a 0,840. El error estándar de ±0,023 implica que las diferencias en esos benchmarks no son concluyentes.
- **Coste de razonamiento.** Con `reasoning_effort="xhigh"` (valor por defecto) la respuesta puede consumir hasta ~4.000 tokens antes de comenzar; presupuestos insuficientes generan "sin respuesta" (2 y 7 casos en los conjuntos medidos).
- **Idiomas no especificados.** No se listan idiomas soportados, por lo que no se garantiza un rendimiento multilingüe fiable.
- **Sesgos conocidos.** No disponibles en la información proporcionada; la edición de pesos puede amplificar sesgos preexistentes del modelo fuente.
- **Contexto declarado.** El contexto de más de 1M tokens proviene de la arquitectura descrita, pero no se han publicado mediciones de rendimiento en longitudes extremas.
- **Sin garantía.** El autor declara explícitamente que no ofrece garantía ni acepta responsabilidad por el uso del artefacto.
- **Modelo recién publicado.** Creado el 2026-12-27 y actualizado el 2026-12-28, con 0 descargas y 1 like en el momento de la consulta; ecosistema de terceros y soporte limitados.

## Enlaces

- Modelo principal (Hugging Face): https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- GGUF MACaQ-R para llama.cpp: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- SmoothQuant W8A8-INT8 para vLLM: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- SmoothQuant W4A16-INT4 para vLLM: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Paquete Basalt: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de negativa usado en las métricas: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía de resultados: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift/resolve/main/infographic.png
