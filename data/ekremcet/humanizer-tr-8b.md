# ekremcet/humanizer-tr-8b

## Resumen

Humanizer TR 8B es un modelo especializado en la reescritura de textos en turco para eliminar los patrones estilísticos típicos de la generación automática y devolver una prosa natural, manteniendo la fidelidad factual. Lo desarrolla ekremcet y se construye sobre `google/gemma-4-E4B-it`, un modelo con 7.941.100.832 parámetros totales (8B) y aproximadamente 4.5B activos mediante Per-Layer Embeddings. Resuelve un problema concreto: los textos generados por LLM en turco son detectables por clasificadores y suenan artificiales; este modelo actúa como editor de estilo que reduce drásticamente esa detección sin añadir información nueva.

La relevancia actual reside en que combina tres técnicas de ajuste (SFT con back-translation de texto humano anterior a 2022, DPO multiobjetivo e interpolación de pesos WARP) para lograr una reducción de la tasa de detección de IA de BERTurk del 100% al 7% en el conjunto Held-out AI Dev, manteniendo el 99,6% de los números y una similitud semántica E5 de 0,967. Además, sobre texto humano real no introduce deriva (0,0% de falsos positivos).

El modelo es de un solo idioma (turco), con licencia Apache 2.0 heredada del modelo base, y está pensado para edición editorial, no para generación libre de contenido. Su ventana de contexto y detalles de entrenamiento no están especificados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante E4B con Per-Layer Embeddings) |
| Parametros totales | 7.941.100.832 (8B) |
| Parametros activos | Aproximadamente 4.5B (Per-Layer Embeddings) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo hermano de 1.7B ofrece Q4 ONNX) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4 con 8B parámetros totales y unos 4.5B activos gracias al esquema Per-Layer Embeddings. Sobre esa base se aplica un pipeline de tres etapas: primero un ajuste supervisado (SFT) con back-translation de texto humano turco genuino anterior a 2022, incluyendo documentos largos de varios párrafos y entradas con abundante marcado Markdown y emojis; después un DPO multiobjetivo que penaliza patrones de IA, hinchazón estilística y pérdida de fidelidad; y finalmente una interpolación en el espacio de pesos mediante WARP para estabilizar el comportamiento editorial.

La innovación principal no está en la arquitectura sino en el objetivo de entrenamiento: el modelo aprende a eliminar encabezados artificiales, negritas decorativas, viñetas y guiones largos, además de transiciones cliché, sin añadir información ni explicaciones. Los resultados reportados incluyen una retención de números del 99,6% en Held-out AI Dev y del 88,8% en ensayos largos con Markdown, con una tasa de repetición del 0,0%. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Reescritura editorial de textos en turco para eliminar patrones de IA y devolver prosa natural.
- Transferencia de estilo (style transfer) manteniendo el contenido semántico original.
- Preservación de datos numéricos, fechas, nombres propios y entidades.
- Eliminación de formato artificial: encabezados, negritas, viñetas, guiones largos y emojis.
- Manejo de documentos largos de varios párrafos y entradas con Markdown.
- Conversación multi-turno mediante plantilla de chat (formato Gemma con etiquetas turn).
- Soporte de modo thinking desactivable mediante `enable_thinking=False`.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- Capacidad multimodal image-text-to-text heredada del modelo base, aunque no se detalla su uso en esta ficha.

## Casos de uso

- Edición editorial de artículos generados por LLM: el modelo recibe el borrador y devuelve una versión con ritmo humano, sin encabezados artificiales ni viñetas, manteniendo cifras y nombres; adecuado por su retención numérica del 99,6% en dominios vistos.
- Limpieza de contenido corporativo: reescritura de memorandos, notas de prensa y páginas "sobre nosotros" que suenan a plantilla, conservando la información factual y eliminando clichés de transición.
- Preparación de textos para publicación en medios turcos: reducción de la tasa de detección de IA del 97% al 22% en texto de Trendyol LLM no visto, útil cuando el medio exige verificación de autoría humana.
- Postprocesado de salidas de otros LLM en turco: integrado como etapa final de un pipeline de generación, normaliza el estilo de modelos como Trendyol LLM o Qwen3 sin alterar el contenido.
- Reescritura de documentación técnica con Markdown: convierte ensayos largos con encabezados y listas en prosa fluida, con una ratio de longitud de 0,99x y una fuga de Markdown/emoji del 5,0%.
- Adaptación de textos para redes y boletines: elimina el tono artificial de comunicados generados automáticamente antes de su difusión pública.
- Verificación de identidad estilística: al dejar intacto el texto humano real (0,0% de falsos positivos en BERTurk), sirve como paso de control que no degrada originales ya naturales.

## Benchmarks y rendimiento

Evaluación ciega editorial A/B sobre ensayos largos con Markdown no vistos (n=60), escala 1-5:

| Comparación | Tasa de victoria | Naturalidad | Fidelidad | Gramática |
|---|---:|---:|---:|---:|
| vs `ekremcet/humanizer-tr` (1.7B) | 76,7% (46 W / 0 T / 14 L) | 3,83 vs 2,67 | 3,98 vs 3,92 | 4,07 vs 3,67 |
| vs baseline humanizer turco 4B (Qwen3) | 71,7% (43 W / 0 T / 17 L) | 3,83 vs 2,83 | 3,98 vs 4,13 | 4,07 vs 4,07 |

Evaluación cuantitativa multi-split (temperature=0,45, top_p=0,90, repetition_penalty=1,05, max_new_tokens=1024):

| Split | Modelo | BERTurk AI-Flag | Lexical AI-Flag | E5 Sim | Ret. núm. | Fuga MD/emoji | Ratio long. |
|---|---|---:|---:|---:|---:|---:|---:|
| Held-out AI Dev (n=60) | humanizer-tr (1.7B) | 100,0% | 40,0% | 0,980 | 99,3% | 0,0% | 0,93x |
| | **humanizer-tr-8b** | **7,0%** | **2,0%** | 0,967 | **99,6%** | **0,0%** | 0,84x |
| Trendyol LLM (n=60) | humanizer-tr (1.7B) | 98,3% | 83,3% | 0,987 | 97,7% | 0,0% | 0,97x |
| | **humanizer-tr-8b** | **22,0%** | **27,0%** | 0,970 | 96,0% | **1,7%** | 0,89x |
| Long Markdown Essays (n=60) | humanizer-tr (1.7B) | 95,0% | 76,7% | 0,973 | 85,0% | 1,7% | 1,03x |
| | **humanizer-tr-8b** | **42,0%** | **55,0%** | 0,968 | **88,8%** | **5,0%** | **0,99x** |
| Human Turkish (n=40) | humanizer-tr (1.7B) | 5,0% | 2,5% | 0,998 | 100,0% | 0,0% | 1,00x |
| | **humanizer-tr-8b** | **0,0%** | **0,0%** | **0,990** | **100,0%** | **0,0%** | **0,95x** |

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 7.941.100.832 parámetros ocupan aproximadamente 15,9 GB solo en pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 20-24 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16. En GPUs de 16 GB sería necesario cuantizar, aunque no se documentan cuantizaciones oficiales para este modelo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16; en RTX 4080/4070 Ti Super (16 GB) requeriría cuantización no disponible oficialmente.
- Opciones de despliegue: transformers (documentado en la model card), vLLM y TGI por compatibilidad con safetensors y arquitectura Gemma; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ekremcet/humanizer-tr-8b` | 8B totales / ~4.5B activos | no disponible | Humanización turca con SFT + DPO + WARP | Apache 2.0 | Hugging Face |
| `ekremcet/humanizer-tr` | 1.7B | no disponible | Humanización turca, versión ligera (Q4 ONNX para WebGPU) | no disponible | Hugging Face |
| Baseline humanizer turco 4B (Qwen3) | 4B | no disponible | Humanización turca | no disponible | Referenciado en la model card |
| `google/gemma-4-E4B-it` | 8B totales / ~4.5B activos | no disponible | Modelo base instructivo multimodal | Apache 2.0 | Hugging Face |

Frente al modelo de 1.7B, el 8B reduce la detección de BERTurk del 100% al 7% en Held-out AI Dev y gana el 76,7% de las comparaciones ciegas. Frente al baseline 4B, gana el 71,7% en naturalidad y gramática, aunque pierde ligeramente en fidelidad (3,98 vs 4,13).

## Limitaciones y advertencias

- Modelo monolingüe en turco: no está entrenado ni validado para otros idiomas.
- Es un editor de estilo, no un generador de contenido: no debe usarse para producir información nueva; el prompt del sistema exige devolver solo el texto reescrito.
- Riesgo de alucinación bajo en tareas de reescritura, pero la fidelidad numérica cae al 88,8% en ensayos largos con Markdown, por lo que en documentos con muchas cifras conviene verificar manualmente.
- La tasa de detección de IA sube al 42% en ensayos largos con Markdown no vistos, muy por encima del 7% en dominios vistos; el rendimiento no es uniforme entre tipos de texto.
- Puede eliminar formato intencionado (encabezados, negritas, listas) que el usuario quisiera conservar; la fuga de Markdown/emoji es del 5,0% en ensayos largos.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al heredar Gemma 4, arrastra los sesgos del corpus del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de Gemma 4 por si imponen condiciones adicionales al modelo base.
- La longitud de contexto no está especificada, lo que dificulta planificar el procesado de documentos muy largos.
- El modelo se publicó en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ekremcet/humanizer-tr-8b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión ligera 1.7B: https://huggingface.co/ekremcet/humanizer-tr
