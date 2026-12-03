# LiquidAI/d1-Omni-2B

## Resumen

d1-Omni-2B es un modelo de decisión multimodal desarrollado por Liquid AI sobre su backbone LFM3-Omni-2B. A diferencia de un modelo generativo convencional, devuelve respuestas calibradas en un único forward pass, sin generar tokens de forma autorregresiva. Acepta texto, imágenes y audio nativo, lo que permite plantear preguntas habladas y obtener la misma precisión que con preguntas escritas (según el autor, con una diferencia inferior a 0,5 puntos en tareas no vistas).

El modelo pertenece a la familia LFM3 de Liquid AI, que incluye variantes base, de texto, visión, audio, omni y decisión. d1-Omni-2B añade audio a d1-2B y está pensado para despliegue en el borde (edge) y en entornos de producción con requisitos de latencia muy estrictos: 5,8 ms por decisión en una NVIDIA H100 y 3,7 ms en una AMD MI325X, o 12,4 ms y 8,2 ms respectivamente con un clip de 10 segundos.

Con 2.166.928.384 parámetros, licencia lfm1.0 y soporte para 16 idiomas, el modelo está orientado a tareas de clasificación, extracción de entidades (texto, números, fechas con sus spans), localización de objetos en imágenes y estimación de cantidades con intervalos de confianza, más que a la generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone LFM3, 24 capas: 13 convoluciones cortas con compuerta (gated short convolutions), 5 de atención de ventana deslizante y 6 de atención global |
| Parametros totales | 2.166.928.384 (2,17B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card se trunca en este campo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors |
| Pipeline | audio-text-to-text |
| Modelo base | LiquidAI/LFM3-Omni-2B |
| Tamano del repo | 4,4 GB |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

d1-Omni-2B se construye sobre el backbone LFM3 de 24 capas, que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla híbrida de convolución y atención busca reducir el coste computacional frente a un transformer denso puro, algo coherente con el objetivo de latencia milisegundo del modelo. El checkpoint es un modelo de decisión post-entrenado a partir de LFM3-Omni-2B, e incorpora procesamiento nativo de audio, imagen y texto en el mismo forward pass.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal declarada es el paradigma de decisión "system-one": el modelo no decodifica tokens, sino que produce directamente una respuesta calibrada en una sola pasada, lo que elimina la latencia asociada a la generación autorregresiva. Tampoco se especifican detalles sobre el mecanismo de calibración ni sobre la etapa de post-entrenamiento que convierte el modelo base en un modelo de decisión.

## Capacidades

- Clasificación de texto, imágenes y audio en un único forward pass, con respuestas calibradas.
- Extracción de información estructurada: texto, números y fechas junto con sus spans.
- Localización de objetos en imágenes (detección con coordenadas).
- Estimación de cantidades con intervalo de confianza.
- Comprensión de audio nativo: clips y preguntas habladas se procesan en la misma pasada que texto e imágenes.
- Procesamiento multimodal conjunto de texto, imagen y audio.
- Soporte multilingüe en 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Modo de decisión de baja latencia (system-one), sin generación de tokens.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Moderación de contenido en tiempo real: clasificación de texto, imagen o audio con latencias de milisegundos, adecuada para filtrar flujos de comentarios o transmisiones en directo donde no se puede esperar a la decodificación de un modelo generativo.
- Enrutamiento de tickets de soporte: clasificación de la categoría de una incidencia a partir de una descripción escrita o de una nota de voz del cliente, con la ventaja de que las preguntas habladas rinden de forma similar a las escritas según el autor.
- Extracción de datos de facturas y documentos: obtención de importes, fechas y entidades con sus spans, útil para pipelines de digitalización contable donde se necesita estructura, no texto libre.
- Análisis de llamadas de atención al cliente: procesamiento de clips de audio para clasificar intención, sentimiento o cumplimiento de guion, aprovechando el procesamiento nativo de audio y la latencia de 8,2-12,4 ms con clips de 10 segundos.
- Detección de objetos en imágenes industriales: localización de defectos o elementos en imágenes de línea de producción en el borde, con un modelo de 2,17B que cabe en hardware modesto.
- Estimación de cantidades con incertidumbre: predicción de magnitudes (por ejemplo, recuentos o medidas) con intervalos de confianza, útil en aplicaciones de inventario o control de calidad donde importa la calibración.
- Clasificación multilingüe en el borde: despliegue en dispositivos o servidores periféricos para etiquetar contenido en cualquiera de los 16 idiomas soportados sin depender de la nube.

## Benchmarks y rendimiento

La model card proporciona datos de latencia, pero no resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | NVIDIA H100 | AMD MI325X |
|---|---|---|
| Latencia por decisión (sin clip) | 5,8 ms | 3,7 ms |
| Latencia por decisión (clip de 10 s) | 12,4 ms | 8,2 ms |

El autor afirma que las preguntas habladas puntúan dentro de 0,5 puntos de las escritas en tareas no vistas, pero no se aportan las cifras absolutas de esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,17B parámetros y pesos en safetensors (repo de 4,4 GB), la inferencia en precisión nativa requiere del orden de 4-5 GB, y menos con cuantización (no se documentan los formatos de cuantización soportados).
- GPU recomendadas: el autor reporta latencias en NVIDIA H100 y AMD MI325X, lo que indica que el modelo está pensado para GPUs de centro de datos o aceleradores de alto rendimiento.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de parámetros sería viable en GPUs consumer con suficiente VRAM, pero no se aportan datos de latencia ni compatibilidad.
- Opciones de despliegue: la librería indicada es transformers con código personalizado (custom_code); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 5,8 ms por decisión en H100 y 3,7 ms en MI325X sin clip; 12,4 ms y 8,2 ms con un clip de 10 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-Omni-2B (Liquid AI) | 2,17B | no disponible | Decisión multimodal (texto, imagen, audio), sin generación de tokens | lfm1.0 | Hugging Face |
| d1-2B (Liquid AI) | no disponible | no disponible | Decisión multimodal sin audio | lfm1.0 | Hugging Face |
| LFM3-Omni-2B (Liquid AI) | no disponible | no disponible | Modelo omni base sobre el que se construye d1-Omni-2B | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento con alternativas externas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; está diseñado para devolver decisiones calibradas en una sola pasada.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación de robustez; se desconoce el comportamiento en dominios alejados de los datos de entrenamiento.
- La longitud de contexto no está disponible en la información proporcionada, lo que impide evaluar su idoneidad para documentos o audios largos.
- El rendimiento multilingüe se declara para 16 idiomas, pero no se aportan métricas por idioma; el rendimiento en idiomas distintos del inglés puede variar.
- La licencia lfm1.0 es de tipo "other": es necesario revisar los términos del archivo LICENSE antes de cualquier uso comercial.
- Requiere código personalizado (custom_code) en transformers, lo que puede complicar la integración con stacks de despliegue estándar.
- No se documentan mecanismos de tool calling ni capacidades agénticas, por lo que no es adecuado para flujos que requieran invocar herramientas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiquidAI/d1-Omni-2B
- Modelo base LFM3-Omni-2B: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Modelo d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Colección LFM3: https://huggingface.co/collections/LiquidAI/lfm3
- Blog de lanzamiento de open d1: https://www.liquid.ai/blog/open-d1
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Consola/API: https://console.liquid.ai/dashboard
- Playground: https://playground.liquid.ai/
- Paper (arXiv): https://arxiv.org/abs/2612.00514
