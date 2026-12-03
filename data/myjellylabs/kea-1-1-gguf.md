# myjellylabs/Kea-1.1-GGUF

## Resumen

Kea 1.1 es un modelo multimodal de tipo image-text-to-text desarrollado por myjellylabs, publicado bajo licencia Apache 2.0. Se distribuye aquí en formato GGUF, cuantizado y listo para su uso con llama.cpp. El modelo base es `myjellylabs/Kea-1.1`, del que esta versión es una cuantización híbrida orientada a inferencia local. Con 26.070.385.152 parámetros totales (aproximadamente 26.000 millones) y una arquitectura de mezcla de expertos (MoE) con capas de transformer con bucles (looped-transformer), Kea 1.1 se posiciona como una alternativa de tamaño medio para tareas de razonamiento, tool calling y comprensión de imágenes.

La relevancia de esta publicación radica en su empaquetado: un GGUF híbrido de 17,45 GB con precisión mixta por tipo de tensor (F32 para controladores de bucle y routers MoE, Q8_0 para embeddings y atención, Q4_K/Q5_K para los stacks de expertos) más un proyector multimodal `mmproj-F16.gguf` de unos 610 MB. Esto permite ejecutar un modelo multimodal MoE de 26.000 millones de parámetros en hardware de consumo, algo poco habitual en esta categoría.

El modelo está orientado a un público técnico que necesita razonamiento con control de esfuerzo (`--reasoning-effort`), soporte de tool calling y capacidad de visión, todo ello en inglés. La model card reporta mejoras significativas sobre su base Inkling 2 Mini en evaluaciones programáticas internas, aunque no se detallan benchmarks estándar de la literatura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con transformer con bucles (looped-transformer), multimodal |
| Parametros totales | 26.070.385.152 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF híbrido: F32, Q8_0, Q5_K, Q5_0, Q4_K (build UD-Q4_K_M-Hybrid) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo base), GGUF (esta versión) |

## Arquitectura y entrenamiento

Kea 1.1 emplea una arquitectura de mezcla de expertos combinada con un transformer con bucles, según indican las etiquetas `moe`, `mixture-of-experts` y `looped-transformer` de la model card. La presencia de tensores `loop_*` (controladores y queries de bucle) en F32, junto con routers MoE (`ffn_gate_inp`), sugiere un diseño en el que ciertas capas se reutilizan iterativamente con controladores aprendidos, mientras los expertos se activan de forma selectiva por token. La model card menciona también tensores específicos de atención poco habituales (`attn_rel`, `attn_sink_proj`, `attn_k_conv_proj`, `attn_v_conv_proj`), lo que apunta a una atención con mecanismos de sink y convoluciones proyectadas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente referencia al modelo base "Inkling 2 Mini" como punto de comparación en las evaluaciones, y describe el modelo como orientado a razonamiento, tool calling y multimodalidad. La cuantización GGUF preserva en alta precisión los componentes sensibles (controladores de bucle, routers, normas y embeddings), lo que es una decisión técnica relevante para mantener la fidelidad del comportamiento del modelo original.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo mediante `--reasoning-effort` (niveles `none`, `low` y presumiblemente superiores).
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Tool calling / function calling, con un resultado reportado del 100,0 % en las pruebas internas del autor.
- Generación de código en Python, con Pass@1 del 75,0 % en las pruebas programáticas del autor.
- Salida estructurada en JSON estricto, con una mejora reportada del 40,0 % al 80,0 % respecto a la base.
- Cumplimiento de system prompt e identidad, con mejora del 20,0 % al 100,0 %.
- Modo sin razonamiento (zero-think) funcional, con mejora del 0,0 % al 100,0 %.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Asistente de razonamiento con control de coste: el parámetro `--reasoning-effort` permite ajustar la profundidad de razonamiento por consulta, de modo que tareas simples usan el modo `none` y las complejas el modo `low` o superior, optimizando latencia y cómputo en producción.
- Automatización de atención al cliente con visión: al aceptar entrada image-text-to-text, el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto, algo útil en soporte técnico de aplicaciones o productos físicos.
- Generación de código en pipelines de CI/CD: con tool calling y un Pass@1 del 75,0 % en Python reportado por el autor, puede integrarse en flujos de revisión o generación de parches, invocando herramientas externas para tests o linters.
- Extracción de datos estructurados: la mejora reportada en JSON estricto (80,0 %) lo hace adecuado para convertir texto libre o imágenes de documentos en objetos JSON validables, por ejemplo en procesos de digitalización de facturas o formularios.
- Agentes multi-paso con herramientas: el soporte de tool calling al 100,0 % en las pruebas del autor permite construir agentes que encadenen llamadas a APIs, búsquedas o cálculos intermedios.
- Despliegue local en estación de trabajo: al caber en un GGUF de 17,45 GB, es viable ejecutarlo en una GPU de consumo con 24 GB de VRAM (por ejemplo, RTX 4090) o incluso en CPU, según las pruebas de verificación del autor con `llama-completion`.
- Prototipado de asistentes con imagen: investigadores pueden evaluar comportamiento multimodal sin depender de APIs externas, gracias a la licencia Apache 2.0 y a la disponibilidad del proyector en F16.

## Benchmarks y rendimiento

La model card reporta una evaluación propia de 39 comprobaciones programáticas sobre el modelo de 16 bits (no sobre el GGUF), comparando con la base Inkling 2 Mini:

| Metrica | Kea 1.1 | Inkling 2 Mini | Delta |
|---|---|---|---|
| Composite (39 checks) | 84,09 | 69,88 | +14,21 |
| JSON estricto | 80,0 % | 40,0 % | +40,0 % |
| Zero-Think (effort=none) | 100,0 % | 0,0 % | +100,0 % |
| Tool calling | 100,0 % | no disponible | no disponible |
| Identidad / system prompt | 100,0 % | 20,0 % | +80,0 % |
| Python Pass@1 | 75,0 % | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la evaluación interna del autor y no son directamente comparables con suites de referencia externas.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF principal ocupa 17,45 GB; con overhead de contexto y el proyector multimodal (~610 MB) se recomienda un mínimo de 20-22 GB de VRAM para GPU.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 40 GB, H100 80 GB para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB de VRAM; en 16 GB requeriría cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: llama.cpp (versión >= b12611 según la model card), con soporte de `llama-cli` y `--jinja`; compatible con endpoints según la etiqueta `endpoints_compatible`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: la model card reporta dos verificaciones en CPU con `llama-completion`: `identity_effort_none` en 120,4 s y `math_effort_low_budget32` en 68,6 s. No se proporcionan tasas de tokens por segundo ni latencias en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kea 1.1 GGUF | ~26,1 B (MoE) | no disponible | Apache 2.0 | GGUF | Multimodal, tool calling, reasoning effort |
| Inkling 2 Mini (base) | no disponible | no disponible | no disponible | no disponible | Base de comparación del autor; composite 69,88 |
| Alternativas de ~26 B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá de la base Inkling 2 Mini citada por el autor.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan sesgos conocidos en la información disponible; al ser un modelo entrenado sin datos públicos sobre su dataset, no es posible evaluar su composición.
- Alucinación: no se reportan métricas de fidelidad factual ni de tasa de alucinación; los benchmarks del autor son programáticos y no cubren veracidad.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento, no documentadas.
- Benchmarks internos: los resultados (composite 84,09, JSON 80,0 %, etc.) proceden de 39 comprobaciones programáticas del propio autor sobre el modelo de 16 bits, no sobre este GGUF, y no son comparables con suites estándar.
- Madurez: el repo tiene 136 descargas y 0 likes en el momento de la consulta, lo que sugiere un modelo reciente y con poca validación externa.
- Cuantización: el build híbrido promueve selectivamente tensores a Q8_0/F32; otras cuantizaciones más agresivas podrían degradar el razonamiento y el tool calling.
- Compatibilidad: requiere llama.cpp >= b12611; versiones anteriores pueden no soportar los tensores de bucle o el proyector multimodal.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/myjellylabs/Kea-1.1-GGUF
- Modelo base: https://huggingface.co/myjellylabs/Kea-1.1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Unsloth: https://github.com/unslothai/unsloth
