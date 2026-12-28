# Koulano/DeepSeek-V4.1-Flash-Uncensored

## Resumen

DeepSeek-V4.1-Flash-Uncensored es una variante "abliterated" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario Koulano sobre los pesos GGUF cuantizados GSQ-RCO de AtomicChat. El modelo original es un transformer de gran escala orientado a generación de texto y multimodalidad (texto e imágenes), y esta versión elimina la dirección de rechazo mediante un adaptador de rango uno fusionado en los pesos, de modo que el modelo deja de negarse a responder ante determinadas solicitudes.

La relevancia de esta ficha es acotada: se trata de un repositorio recién creado (28 de diciembre de 2026) con cero descargas y cero likes, y el autor no aporta datos propios de entrenamiento, evaluación ni benchmarks. Toda la información técnica disponible procede de la model card del repositorio de AtomicChat que sirve de base, y la verificación de generación realizada por AtomicChat se limitó a una única build (`IQ2_XXS`) con resultados parcialmente defectuosos.

El tamaño del repositorio es de 902,1 GB, correspondiente a seis builds GGUF de siete shards cada una más componentes opcionales (proyector de visión, modelo borrador DSpark y adaptador LoRA). No se dispone de datos verificados sobre el número de parámetros del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles; la model card menciona 40 bloques) |
| Parametros totales | No disponible (el recuento no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa `-c 8192` |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K (tablas Engram en Q2_K, Q3_K o IQ4_NL según build) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (siete shards por build) + LoRA GGUF opcional + proyector de visión y modelo borrador DSpark opcionales |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer con 40 bloques según los tensores manipulados en la fusión. La model card de esta variante menciona proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`, lo que indica la presencia de tablas Engram y de mecanismos de mezcla de expertos (los "40 routed expert tensors" que se conservan sin editar). No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO del modelo base.

La innovación de esta variante es el procedimiento de "abliteration": se fusionó un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO de AtomicChat con escala 2,0, aplicando 82 de los 122 pares de tensores del adaptador en los 40 bloques (40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`). La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son idénticos al modelo base y los shards 4 a 7 contienen las ediciones. El objetivo declarado es eliminar la dirección de rechazo ("refusal direction") para que el modelo no decline solicitudes.

## Capacidades

- Generación de texto en formato conversacional (etiquetas `pipeline: text-generation`, con plantilla Jinja mediante `--jinja`).
- Procesamiento de imágenes: la model card indica ejecución local "con texto e imágenes" y distribuye un proyector de visión opcional, aunque este no está incluido en los tamaños descargables listados.
- Decodificación especulativa: se menciona un modelo borrador opcional DSpark, cuyo uso no se detalla.
- Modo "uncensored": el adaptador de abliteration reduce los rechazos, lo que constituye la diferencia principal frente al modelo base.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la única prueba documentada muestra que ante un prompt inicial en ruso el modelo respondió en inglés.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo la eliminación de la dirección de rechazo mediante un adaptador de rango uno afecta al comportamiento, comparando directamente con el modelo base sin editar.
- Evaluación de cuantizaciones extremas: las seis builds (desde IQ1_M de 231,47 GB hasta Q2_K-Fast de 303,70 GB) permiten medir la degradación de calidad entre niveles de cuantización IQ1/IQ2/Q2_K sobre un mismo modelo base.
- Generación de texto en servidores locales con `llama-server`: el ejemplo oficial arranca un servidor con `-ngl 99 --jinja -c 8192`, adecuado para prototipos de chat en hardware de gama alta con offload a CPU.
- Experimentación con tablas Engram: las builds con tablas Engram en Q2_K o Q3_K requieren llama.cpp según la model card, lo que sirve para probar el soporte de estas tablas en distintas implementaciones.
- Escritura creativa sin restricciones de contenido: el propósito declarado del adaptador es permitir respuestas que el modelo base rechazaría, aplicable a entornos controlados donde el filtrado se gestiona aguas abajo.
- Reproducción de la fusión de pesos: los checksums SHA-256 y el fichero `cards/merge.json` permiten auditar y reproducir el procedimiento de merge en aritmética FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única prueba de generación documentada es cualitativa: sobre la build `IQ2_XXS`, con Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16) en una A100 80 GB con offload a CPU, el modelo identificó correctamente París pero respondió en inglés a un prompt inicial en ruso y presentó repeticiones. Las otras cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; los ficheros de cada build ocupan entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), tamaños que excluyen el proyector de visión y el modelo borrador DSpark opcionales.
- GPU recomendadas: la model card documenta una prueba con una A100 80 GB más offload a CPU y librerías de compatibilidad CUDA 13. No hay datos para H100, RTX 4090 u otras GPU.
- GPU de consumo: con ficheros de más de 220 GB, el modelo no cabe en GPUs de consumo como la RTX 4090 (24 GB); requeriría offload masivo a CPU y RAM del orden de cientos de gigabytes.
- Opciones de despliegue: `llama.cpp` (probado, obligatorio para las builds con tablas Engram Q2_K o Q3_K), `llama-server` con `--jinja`, Atomic Engine (atomic-v0.1.66-r7, Maya DS4 1.2.16, solo con tablas Engram IQ4_NL) y la aplicación Atomic Chat.
- Latencia y throughput: no disponible; la model card no publica métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Koulano/DeepSeek-V4.1-Flash-Uncensored (este) | No disponible | No disponible | MIT | GGUF, 6 builds, 902,1 GB de repo | Variante abliterated; 0 descargas al publicarse |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible | No disponible | MIT (según la card) | GGUF | Pesos base de la cuantización GSQ-RCO sobre los que se fusiona el adaptador |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | GGUF | Versión anterior de la variante uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible en esta ficha | Modelo base original de DeepSeek |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no hay evaluación publicada; la única prueba documentada muestra comportamiento defectuoso de idioma (respuesta en inglés a un prompt en ruso) y repeticiones, lo que sugiere sesgos de idioma y problemas de coherencia en cuantizaciones IQ2.
- Riesgo de alucinación: sin datos de benchmarks ni evaluaciones; el modelo base responde correctamente a una pregunta trivial (París), lo que no permite estimar la tasa de alucinación.
- Limitaciones de contexto e idioma: longitud de contexto no documentada; el ejemplo oficial usa 8.192 tokens y los idiomas soportados no están declarados.
- Licencia: MIT declarada tanto en el repo como en la model card. Conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1214 antes de uso comercial, ya que esta ficha no la recoge.
- El adaptador de abliteration solo se aplicó a 82 de los 122 pares de tensores; los 40 tensores de expertos enrutados conservan los bytes originales, por lo que la eliminación de rechazos puede ser parcial o inconsistente según la ruta de expertos activada.
- Cargar el adaptador LoRA completo sobre el modelo base modificaría también los expertos enrutados, a diferencia de la fusión documentada; la model card advierte explícitamente de no volver a cargar el LoRA sobre estas builds.
- Solo se ha probado generación en una de las seis builds (`IQ2_XXS`), y con resultado cualitativo imperfecto; las otras cinco no tienen validación.
- Las builds con tablas Engram en Q2_K o Q3_K no funcionan en Maya DS4 de esa versión y requieren `llama.cpp`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin historial de mantenimiento del autor; no hay garantía de actualizaciones o soporte.
- Requisitos de hardware en el orden de cientos de gigabytes: incluso en una A100 80 GB la única prueba documentada necesitó offload a CPU, lo que limita el despliegue en producción.
- El tamaño de los ficheros excluye el proyector de visión y el borrador DSpark, por lo que las capacidades multimodal y de decodificación especulativa requieren descargas adicionales no cuantificadas en la model card.
- Al tratarse de una variante "uncensored", puede generar contenido que el modelo base rechazaría; el filtrado debe implementarse fuera del modelo si el caso de uso lo requiere.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Koulano/DeepSeek-V4.1-Flash-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat (base de la cuantización): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Repositorio de referencia de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Versión anterior (1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Release de Atomic Engine citado (atomic-v0.1.66-r7): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta en X de Atomic Chat: https://x.com/atomic_chat_hq
- API de AIMLAPI para la variante uncensored: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
