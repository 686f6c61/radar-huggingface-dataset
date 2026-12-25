# aimlapi/Ling-3.3-flash-Uncensored-Abliterated-GGUF

## Resumen

Ling-3.3-flash-Uncensored-Abliterated-GGUF es un repositorio alojado por aimlapi en el que se planifica publicar cuantizaciones GGUF del modelo Ling-3.3-flash de inclusionAI, con los rechazos (refusals) eliminados mediante una técnica de "abliteración". El repositorio, creado el 25 de diciembre de 2026, todavía no contiene los pesos: la model card indica explícitamente que los archivos se subirán más adelante y solo publica tamaños estimados.

El modelo original, Ling-3.3-flash, es un transformer de tipo mixture-of-experts (MoE) con 560.000 millones de parámetros totales, 25.000 millones activos por token, una ventana de contexto de 1 millón de tokens y capacidad de entrada de texto, imagen y vídeo. Es relevante porque mejora de forma marcada a Ling-3.2-flash en los índices publicados por inclusionAI (por ejemplo, 41 frente a 30 en el Artificial Analysis Intelligence Index v5.1.1), y porque su versión sin moderación puede interesar a desarrolladores que necesitan modelos sin rechazos para investigación o aplicaciones especializadas.

El interés práctico de este repositorio concreto es limitado por ahora: sin archivos de pesos publicados, no es desplegable. Además, la model card advierte de que Ling-3.3-flash usa un nuevo indexador de atención cuyo soporte en llama.cpp estaba pendiente en el momento de redactarla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) basada en transformer; incluye un indexador de atención nuevo según la model card |
| Parámetros totales | 560.000 millones (modelo base) |
| Parámetros activos | 25.000 millones por token |
| Longitud de contexto | 1 millón de tokens |
| Tipos de cuantización | GGUF IQ2_XXS (~175 GB) e IQ2_M (~218 GB) planificados; el resto no disponible |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivos no publicados todavía) |

## Arquitectura y entrenamiento

La información disponible describe el modelo base como un MoE con 560.000 millones de parámetros totales y 25.000 millones activos por token, con un contexto de 1 millón de tokens y soporte multimodal de entrada (texto, imagen y vídeo). La model card menciona un "nuevo indexador de atención" que obliga a esperar soporte específico en llama.cpp antes de poder ejecutar la cuantización. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF, DPO u otras técnicas de alineación.

La variante "abliterated" es una modificación posterior sobre los pesos originales de inclusionAI orientada a suprimir el comportamiento de rechazo. La model card indica que con los archivos se publicarán los recuentos de rechazos del modelo original y del editado, y advierte de que algunos rechazos podrían persistir. No se describe en detalle el procedimiento de abliteración aplicado.

## Capacidades

- Generación de texto en inglés y chino.
- Entrada multimodal de texto, imagen y vídeo (en el modelo original; en GGUF la model card indica que la entrada de imagen y vídeo no está confirmada).
- Contexto largo de hasta 1 millón de tokens.
- Razonamiento y tareas de tipo terminal/científico según los benchmarks publicados por inclusionAI (Terminal-Bench-Science 0.1, HLE Diamond).
- Automatización de tareas y agentes, con puntuación en AutomationBench-AA.
- Supresión de rechazos mediante abliteración (con posibles rechazos residuales según el autor).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento explícito o "thinking mode": no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué cambia en el comportamiento cuando se eliminan los mecanismos de rechazo, comparando el modelo original con la versión editada.
- Evaluación de cuantizaciones de bajo bit: disponer de builds IQ2_XXS e IQ2_M permite medir la degradación de calidad al comprimir un MoE de 560.000 millones a 2 bits en hardware con memoria limitada.
- Documentos largos en inglés o chino: el contexto de 1 millón de tokens permite analizar libros técnicos, contratos o bases de código extensas en una sola pasada.
- Análisis de vídeo e imagen cuando el soporte multimodal esté confirmado en GGUF: revisión de contenido audiovisual con resúmenes y descripciones en inglés o chino.
- Análisis científico y de terminal: el modelo obtiene 39,0% en Terminal-Bench-Science 0.1 según la model card de inclusionAI, lo que lo hace útil para automatizar tareas técnicas reproducibles.
- Aplicaciones en las que la política de rechazo del modelo original resulta un obstáculo, como generación creativa sin filtros o escenarios de pruebas adversarias controladas.
- Flujos de automatización (AutomationBench-AA con 78,7 puntos según la fuente) para agentes internos que encadenan varias acciones.

En todos los casos hay que subrayar que el repositorio no tiene pesos publicados todavía, por lo que ninguno de estos casos es ejecutable hoy con estos archivos.

## Benchmarks y rendimiento

Los datos que aparecen en la información provienen de la comparativa publicada en la model card entre Ling-3.2-flash y Ling-3.3-flash, atribuida a inclusionAI. El propio autor advierte de que no los ha vuelto a ejecutar y que una build de 2 bits puntuará de forma distinta.

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| AA-Omniscience (tasa de alucinación, menor es mejor) | 34,7% | 20,8% |

No se han publicado resultados de benchmarks específicos de la versión abliterada ni de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los tamaños de archivo planificados son ~175 GB (IQ2_XXS) y ~218 GB (IQ2_M); a estos hay que añadir la caché KV y el estado de ejecución, por lo que la memoria total requerida supera el tamaño del archivo, especialmente con contextos largos de hasta 1 millón de tokens.
- GPU recomendadas: no se detallan en la información disponible. Por tamaño, el modelo exige configuraciones de múltiples aceleradores (clase A100/H100 de 80 GB en número superior a dos), o bien descarga a memoria del sistema/CPU.
- Compatibilidad con GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas similares, ni siquiera en cuantización de 2 bits.
- Opciones de despliegue: GGUF apunta a llama.cpp (la model card indica que requiere soporte del nuevo indexador de atención). vLLM, Ollama, TGI y otros motores no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Estado en el repositorio |
|---|---|---|---|---|
| Ling-3.3-flash (inclusionAI) | 560B / 25B | 1M tokens | MIT | Pesos originales publicados |
| Ling-3.2-flash | No disponible | No disponible | No disponible | Modelo anterior; sirve de referencia de benchmarks |
| Ling-3.3-flash-Uncensored-Abliterated-GGUF (este repo) | 560B / 25B (base) | 1M tokens | MIT | Sin archivos de pesos publicados |

No se dispone en la información proporcionada de otros modelos comparables del mismo tamaño y categoría para ampliar la tabla. Cabe señalar que la versión GGUF en 2 bits no será equivalente en calidad al modelo original en precisión completa.

## Limitaciones y advertencias

- El repositorio no contiene todavía archivos de pesos; solo publica tamaños estimados. No es desplegable con estos datos.
- Los benchmarks mostrados corresponden al modelo original de inclusionAI, no a la versión abliterada ni a las cuantizaciones de 2 bits, que se espera que degraden el rendimiento.
- La abliteración no garantiza la eliminación total de rechazos; la model card avisa de que algunos pueden persistir.
- La eliminación de mecanismos de rechazo implica un mayor riesgo de generar contenido sensible o dañino; para producción conviene añadir filtros de salida y auditorías.
- Idiomas soportados limitados a inglés y chino; no se declara soporte de español.
- La entrada multimodal (imagen y vídeo) no está confirmada en formato GGUF.
- Requiere un llama.cpp con soporte del nuevo indexador de atención, cuya versión probada no se detalla en la información disponible.
- El tamaño (560.000 millones de parámetros, ~175-218 GB en 2 bits) hace inviable su uso en hardware de consumo y exige infraestructura de múltiples GPU o memoria del sistema.
- Licencia MIT del modelo original: permite uso comercial, pero los códigos de cuantización GGUF y llama.cpp tienen sus propias licencias que deben revisarse por separado.
- Riesgo de alucinación: la model card reporta una tasa de 20,8% en AA-Omniscience para el modelo original, dato a tener en cuenta en tareas de recuperación de hechos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aimlapi/Ling-3.3-flash-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- API de modelos sin censura de aimlapi: https://aimlapi.com/uncensored-ai
- Discord del autor: https://discord.gg/pnv9K7D3Dg
