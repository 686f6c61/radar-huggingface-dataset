# bartowski/Hy4-flash-GGUF

## Resumen

Hy4-flash es un modelo de lenguaje y visión de tipo *mixture-of-experts* (MoE) desarrollado por Tencent, afinado para instrucciones y orientado a tareas de productividad cotidiana como procesamiento de documentos, búsqueda y creación de presentaciones. El checkpoint original cuenta con aproximadamente 220 000 millones de parámetros totales (218 938 353 741 según los pesos en safetensors) y acepta entradas de texto e imagen, lo que lo sitúa en la categoría de modelos multimodales instructivos de gran escala.

La ficha que nos ocupa, `bartowski/Hy4-flash-GGUF`, no es el modelo original sino una colección de cuantizaciones GGUF generadas con llama.cpp (release b12843) e *imatrix* por el conocido cuantizador bartowski. Esto permite ejecutar el modelo con llama.cpp y herramientas compatibles en hardware local, algo inviable con los pesos en precisión completa dado el tamaño del repositorio (2 951,5 GB).

El interés actual del modelo radica en su naturaleza MoE multimodal con un conmutador explícito de razonamiento (`reasoning_mode`, con `reasoning_effort` configurable) y soporte de *tool calling* mediante un formato de plantilla propio basado en tokens especiales `<｜hy_start:opensource｜>`. La licencia es la `tencent-hy-license`, que conviene revisar antes de cualquier uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer *mixture-of-experts* (MoE) multimodal, según los tags del repo (`moe`, `multimodal`) |
| Parámetros totales | 218 938 353 741 (~220B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q4_1, Q4_K_S, IQ4_NL, Q4_0, IQ4_XS, IQ3_M, Q3_K_L, Q3_K_M (y sucesivos en la lista truncada) |
| Idiomas soportados | no disponible |
| Licencia | `tencent-hy-license` (license: other) |
| Formato de pesos | GGUF (cuantizado con llama.cpp b12843, con imatrix) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Tencent construido sobre el *backbone* "Hy4 flash". Los tags del repositorio confirman la naturaleza MoE y multimodal, y la pipeline es `image-text-to-text`, lo que implica que el modelo procesa texto e imágenes de forma conjunta. La cuantización GGUF requiere un fichero `mmproj` separado para habilitar la entrada de imágenes, tal como indica la model card.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones arquitectónicas internas (tipo de atención, decodificación especulativa, etc.); la model card indica explícitamente "Speculative decoding: no". La cuantización se ha realizado con *imatrix*, lo que suele mejorar la calidad de las cuantizaciones de baja precisión al calibrar con datos representativos.

## Capacidades

- Generación de texto conversacional e instructivo, con formato de chat propio basado en tokens especiales.
- Procesamiento de imágenes junto con texto (pipeline `image-text-to-text`), previa carga del fichero `mmproj`.
- Modo de razonamiento conmutable: la plantilla incluye `<｜reasoning_mode:opensource｜>` con `reasoning_effort` configurable (por ejemplo `high`), y el bloque `<think:opensource>`.
- *Tool calling* / *function calling* mediante el formato XML documentado (`<tools>`, `<tool_calls:opensource>`, `<tool_call:opensource>` con pares `arg_key`/`arg_value`).
- Orientación declarada a tareas de productividad: procesamiento de documentos, búsqueda y creación de presentaciones.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Procesamiento de documentos con imágenes: el modelo puede recibir páginas escaneadas o capturas y extraer/estructurar información, aprovechando su naturaleza multimodal y su modo de razonamiento para tareas de análisis documental.
- Creación asistida de presentaciones: a partir de un documento o un conjunto de imágenes de referencia, el modelo puede generar el contenido textual de las diapositivas, un escenario para el que la model card lo describe explícitamente.
- Asistentes de búsqueda aumentada: el soporte de *tool calling* con el formato XML documentado permite conectarlo a APIs de búsqueda o recuperación y encadenar llamadas a funciones dentro de un agente.
- Automatización de atención al cliente con contexto visual: al aceptar imágenes, puede gestionar consultas donde el usuario adjunta capturas o fotos de productos, siempre que la ventana de contexto (no disponible) sea suficiente.
- Extracción de datos estructurados en pipelines internos: el modo de razonamiento conmutable permite activar `reasoning_effort:high` para tareas complejas de parsing y desactivarlo para respuestas rápidas.
- Despliegue local con llama.cpp: las cuantizaciones GGUF (desde Q3_K_M hasta Q8_0) permiten servir el modelo en infraestructura propia sin depender de APIs externas, útil en entornos con requisitos de soberanía de datos.
- Prototipado de agentes multi-paso: la combinación de modo *thinking* y *tool calling* facilita construir flujos de razonamiento encadenado con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El checkpoint completo ronda los 220B parámetros; el repositorio GGUF ocupa 2 951,5 GB en total, pero cada cuantización individual es mucho menor.
- VRAM/RAM estimada según el fichero elegido (tamaños reales de la model card):
  - Q8_0: 232,82 GB
  - Q6_K: 204,47 GB
  - Q5_K_M: 166,15 GB
  - Q4_K_M (recomendado por el autor): 141,90 GB
  - Q4_K_S: 135,93 GB
  - IQ4_XS: 123,11 GB
  - IQ3_M: 116,78 GB
  - Q3_K_L: 114,76 GB
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU convencionales de gama alta sin *offloading* masivo a RAM/CPU; requiere servidores con gran cantidad de memoria o despliegue distribuido.
- Para la entrada de imágenes se necesita además el fichero `mmproj` correspondiente.
- Opciones de despliegue: llama.cpp (versión b12843 o superior, la usada para cuantizar), y herramientas compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia `tencent-hy-license`: es una licencia "other" cuyo texto está enlazado en la model card; es imprescindible revisarla antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación; se recomienda validación propia antes de producción.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta planificar cargas de trabajo con documentos largos.
- El formato de prompt es propietario (tokens `<｜hy_start:opensource｜>`, `<｜hy_middle:opensource｜>`, etc.); usar plantillas incorrectas degradará la calidad de las respuestas.
- Las cuantizaciones de menor tamaño (Q3, IQ3) pueden degradar notablemente la calidad; el autor recomienda Q4_K_M como equilibrio por defecto.
- El modelo es de gran tamaño incluso cuantizado: el requisito de memoria (más de 100 GB en el mejor de los casos) limita su uso a infraestructura de servidor.
- Al ser una cuantización de terceros, pueden existir diferencias de comportamiento respecto al checkpoint original de Tencent.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Hy4-flash-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- llama.cpp (release usada): https://github.com/ggml-org/llama.cpp/releases/tag/b12843
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp/
