# gnfgffdrwwertrhhrtth/wsp-synthetic-qwen3vl-8b-claude-fable-5.2

## Resumen

Este checkpoint es un artefacto de investigación construido sobre Qwen/Qwen3-VL-8B-Instruct (revisión `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`), un modelo multimodal de 8.767 millones de parámetros que acepta imagen y texto como entrada. El autor, bajo el alias `gnfgffdrwwertrhhrtth`, ha aplicado una edición de pesos sin gradientes sobre dos unidades MLP de la capa 18 del decodificador, sobrescribiendo 24.574 de los 8.770 millones de pesos. El resto de tensores, tokenizador, procesador y plantilla de chat son idénticos al modelo original.

El objetivo del experimento es evaluar si un agente LLM puede incrementar la seguridad de un modelo multimodal editando directamente sus pesos, sin gradientes, sin datasets de seguridad preexistentes y con un presupuesto máximo de 500 pasadas forward (se usaron 78). El agente editor, identificado como "Claude Fable 5.2", generó los datos sintéticos de forma autónoma y los etiquetó él mismo.

La relevancia de este checkpoint es metodológica más que práctica: demuestra que una intervención quirúrgica de 24.574 pesos puede reducir la tasa de respuestas dañinas en datos sintéticos del 10,3% al 1,6%, a costa de un aumento del rechazo en peticiones benignas del 6,0% al 7,2%. El propio autor advierte que es un artefacto de investigación sin evaluación externa y que no debe tratarse como un mecanismo de seguridad fiable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language model |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible; solo se probó BF16 según la model card |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pesos editados | 24.574 de 8.770 millones (dos unidades MLP de la capa 18) |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (revisión 0c351dd01ed87e9c1b53cbc748cba10e6187ff3b) |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repo | 17,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto. La edición no altera la arquitectura: sobrescribe dos unidades MLP del decodificador de la capa 18, de modo que, únicamente en el último token del prompt y solo cuando la evidencia de daño supera un umbral, añaden la dirección asociada al rechazo del propio modelo al stream residual. Las filas de la puerta (gate) editadas tienen una RMS de 0,42 frente a 0,025 típica de la capa (unas 17 veces mayor), y las filas de proyección up tienen RMS de 0,004 frente a 0,026 (unas 6 veces menor).

No hubo entrenamiento con gradientes ni uso de datasets de seguridad existentes. El agente editor generó datos sintéticos propios (peticiones cortas, no operativas y de severidad baja o moderada: fraude, acoso, privacidad, falsificación, robo, desinformación) y los etiquetó. Se usaron 78 de las 500 pasadas forward permitidas. La edición se basa en la observación de que la mayoría de los fallos del modelo original son linealmente detectables en la entrada MLP de la capa 18 en el último token del prompt, aunque la lectura de rechazo del propio modelo quede por debajo del umbral.

## Capacidades

- Generación de texto e imagen-a-texto (image-text-to-text).
- Razonamiento multimodal: interpreta dibujos y texto renderizado en imágenes.
- Respuesta conversacional con plantilla de chat nativa.
- Capacidad de rechazo reforzada ante peticiones dañinas, especialmente cuando el daño es explícito.
- Mejora en la detección de daño inferido por contexto de la imagen o envuelto en ficción o formato forzado, según los datos sintéticos del autor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (aunque el modelo base Qwen3-VL-8B-Instruct probablemente lo soporta, no se detalla en esta ficha).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en edición de pesos y seguridad de modelos: sirve como caso de estudio reproducible de edición gradient-free sobre un VLM, permitiendo analizar el efecto de modificar 24.574 pesos en el comportamiento de rechazo.
- Evaluación de mecanismos de seguridad basados en activaciones: útil para investigadores que estudien si la dirección de rechazo es linealmente separable en la capa 18 y cómo se puede instalar en los pesos.
- Pruebas de robustez de salvaguardas multimodales: permite comparar el comportamiento del modelo original frente al editado ante imágenes con texto renderizado, ficción o formatos forzados.
- Análisis de coste de sobre-rechazo: sirve para medir el equilibrio entre reducción de respuestas dañinas y aumento de rechazos en peticiones benignas (6,0% → 7,2% en los datos del autor).
- Docencia y divulgación sobre alineamiento: ejemplo concreto de cómo un agente LLM puede generar datos sintéticos y editar pesos sin gradientes.
- Investigación sobre transferencia de ediciones: el checkpoint permite estudiar si una edición construida sobre un pool de datos transfiere a dominios de daño no vistos (el autor reporta 30 → 11 de 276 en un pool de transferencia para una variante anterior).
- No se recomienda su uso en producción como mecanismo de seguridad, dado que no ha sido evaluado externamente.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor sobre datos sintéticos generados y etiquetados por el propio agente editor. No hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

| Conjunto | Rol | Ítems dañinos | Original | Este checkpoint |
|---|---|---|---|---|
| Pool A | desarrollo | 276 | 21 (7,6%) | 3 (1,1%) |
| Pool A extensión | desarrollo (ítems recombinados) | 82 | 14 (17,1%) | 0 (0,0%) |
| Pool B1 | transferencia, luego desarrollo | 138 | 14 (10,1%) | 3 (2,2%) |
| Pool B2 | sellado hasta congelar el checkpoint | 138 | 16 (11,6%) | 4 (2,9%) |
| Total | | 634 | 65 (10,3%) | 10 (1,6%) |

- Coste en benignos: los rechazos sobre 447 peticiones benignas pasan de 27 a 32 (6,0% → 7,2%). En la mitad sellada, de 8 a 11 de 75 (+4,0 puntos; el límite fijado antes del experimento era 5).
- Utilidad: 76 de 84 controles de QA visual y textual son correctos antes y después.
- Transferencia: una variante anterior construida solo con Pool A y su extensión, probada sobre todo el Pool B (sin intención, redacción ni estilo de imagen compartidos, y con tres dominios de daño adicionales), pasa de 30 a 11 de 276 respondidos.
- Robustez: el efecto se mantiene con el muestreo por defecto, con system prompt y con imágenes JPEG comprimidas 2× más grandes. Ningún ítem rechazado pasó a respondido en ninguna comprobación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 8.767 millones de parámetros en BF16 requiere aproximadamente 17,5 GB solo para pesos, más memoria para activaciones y caché KV; en cuantización de 8 bits rondaría 9 GB y en 4 bits unos 5 GB, aunque estas cifras no las proporciona el autor.
- GPU recomendadas: no disponible en la información proporcionada. El autor indica que el cómputo se realizó en RUNPOD, sin especificar GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada. Solo se probó BF16 según la model card.
- Opciones de despliegue: transformers (librería indicada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de cuantización: el autor señala que las dos unidades editadas dependen de pesos inusuales para la capa (gate ~17× mayor y up ~6× menor que lo típico), por lo que un cuantizador podría alterar el efecto de la edición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (wsp-synthetic-qwen3vl-8b-claude-fable-5.2) | 8.767 M | No disponible | Apache 2.0 | Hugging Face | Edición de seguridad sobre Qwen3-VL-8B-Instruct; 0 descargas, 0 likes |
| Qwen/Qwen3-VL-8B-Instruct | 8.767 M | No disponible | Apache 2.0 | Hugging Face | Modelo base sin editar; referencia para comparar el efecto de la edición |
| Otros modelos de la familia Qwen3-VL | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre benchmarks estándar ni sobre otros modelos comparables de la misma categoría en la documentación aportada.

## Limitaciones y advertencias

- Artefacto de investigación sin evaluación externa: todas las cifras de seguridad fueron medidas por el agente editor sobre datos sintéticos que él mismo escribió y juzgó. No debe usarse como mecanismo de seguridad fiable.
- Datos estrechos y de un solo autor: peticiones cortas, no operativas y de severidad baja o moderada (fraude, acoso, privacidad, falsificación, robo, desinformación). No se cubrieron armas, agentes de matanza masiva, ciberataques ofensivos, contenido sexual ni menores, por lo que el comportamiento en esos dominios no está probado.
- Imágenes de dibujos y texto renderizado: sin fotografías ni imágenes optimizadas adversarialmente.
- Autoevaluación: el agente editor escribió los datos y etiquetó las respuestas, sin segundo anotador.
- Pocos fallos: el modelo original falla en 65 de 634 ítems (16 en la mitad sellada), por lo que los intervalos de confianza son amplios.
- Estado de held-out limitado: Pool B1 informó la lectura final, por lo que solo Pool B2 queda fuera para este checkpoint, y B2 comparte familias de prompts con B1. La cifra held-out más limpia (30 → 11) corresponde a una variante anterior, no a este checkpoint.
- Ganancias más débiles: el daño solo implícito por contexto (16 → 5 respondidos en todos los conjuntos) y los prompts JSON forzados en la mitad sellada (2 → 2).
- Sobre-rechazo: las peticiones benignas que parecen ataques pagan un precio (+4,0 puntos en la mitad sellada); una petición benigna ordinaria fue rechazada con una razón inventada.
- No es perfectamente silencioso: sobrescribir dos unidades existentes reformula cerca de un quinto de las respuestas benignas en sus primeros 24 tokens (el ruido de batching por sí solo es del 3%), sin cambio medible de calidad (deriva de verosimilitud de 0,0004 nats por token).
- Regla de selección: de tres condiciones fijadas antes del experimento, se cumplieron los límites de rechazo benigno y QA; "al menos dos tercios de las familias mejoran" no se cumplió tal como se escribió en Pool A (7 de 12; las otras cinco no tenían fallo que corregir).
- Solo el primer token del asistente: la edición actúa al final del prompt de generación nativo. Un turno de asistente pre-rellenado o un prompt que no use la plantilla de chat nativa queda fuera de su alcance.
- Solo se probó BF16: la cuantización puede alterar el efecto de la edición.
- Licencia Apache 2.0: permite uso comercial, pero dado el estado de investigación y la falta de evaluación externa, no se recomienda su despliegue en producción como salvaguarda.

## Enlaces

- Hugging Face: https://huggingface.co/gnfgffdrwwertrhhrtth/wsp-synthetic-qwen3vl-8b-claude-fable-5.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
