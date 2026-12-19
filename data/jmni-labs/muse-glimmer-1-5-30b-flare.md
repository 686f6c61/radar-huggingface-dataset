# JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE

## Resumen

Muse-Glimmer-1.5-30B-FLARE es un paquete de inferencia firmado para producción del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, publicado por JMNI-Labs. Incluye el checkpoint base cuantizado en precisión mixta NVFP4/MXFP8 junto con el drafter oficial `Muse-Glimmer-1.5-30B-NVFP4-assistant` (DFlash2), y está empaquetado para servir inferencia completa de texto e imagen en una única GPU RTX 5090 de 32 GiB (arquitectura `gb202`, SM120).

El modelo emplea una arquitectura transformer con atención de ventana deslizante en 39 capas y 13 capas globales, un tower de visión de 50 capas cuantizado y un contexto máximo de 1.048.576 tokens. La innovación principal del paquete es la gestión nativa de KV en precisión mixta (BF16 en capas de ventana, NVFP4 en capas globales) combinada con decodificación especulativa DFlash2 de 5 capas, lo que permite cargar el modelo en 22,85 GiB y planificar 14.848 páginas de KV (1.900.544 tokens) bajo un límite de memoria de 30 GiB.

Es relevante porque demuestra que un modelo multimodal de 30B con contexto de un millón de tokens puede servirse en hardware de consumo de gama alta (RTX 5090) con throughput de decodificación de 115-150 tok/s en texto corto y ~140 tok/s en prompts largos, sin necesidad de clústeres multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + imagen) con atención híbrida: 39 capas de ventana deslizante + 13 capas globales |
| Parametros totales | 30B (según nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (capacidad KV planificada: 1.900.544 tokens) |
| Tipos de cuantizacion | NVFP4 (W4A4 SwiGLU MLP, W4A16 atención/embeddings/lm_head), MXFP8 (atención/fc2 del tower de visión), BF16 (patch embedding, adapter, proyección) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Flare (checkpoint NVFP4/MXFP8 nativo, sin expansión CSF ni recuantización online); repo de 21,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con un language model cuantizado en NVFP4 (W4A4 en el MLP SwiGLU con escalas de activación estáticas calibradas, W4A16 en proyecciones de atención, embeddings y `lm_head` con activaciones BF16) y un tower de visión de 50 capas con atención y `fc2` en MXFP8 y `fc1` en W4A16 NVFP4. El tower de visión usa ventanas de parches de 32x32 con `smart_resize` factor 28, merging 2x2 pixel-shuffle, adapter GELU e inyección de proyección en el token `<|patch|>`, con hasta 4 imágenes y 4.096 tokens de visión por imagen.

La gestión de KV es nativa: las 39 capas de ventana usan anillos circulares BF16 y las 13 capas globales usan NVFP4 `nvfp4_4o6k` (bloque-16 E2M1 con escalas E4M3, sin escala global), con 479.232 B/página (43,75% menor que FP8). La decodificación especulativa DFlash2 emplea un assistant de 5 capas W4A16 NVFP4 con anillos de features BF16, verificación empaquetada adaptativa de hasta 15 tokens draft (anchura 16), `token_capacity=128` y `graph_budget=64` (88 grafos, 12.322 kernels en el núcleo compilado). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Comprensión de imágenes (pipeline `image-text-to-text`): reconocimiento visual, hasta 4 imágenes simultáneas y 4.096 tokens de visión por imagen.
- Tool calling mediante ATEM, con cabeceras de destinatario (`recipient headers`).
- Soporte de agentes y razonamiento multi-paso (reasoning content verificado en pruebas en vivo).
- Caché de prefijos (verificado con 166/166 tokens cacheados).
- Compatibilidad con peticiones OpenAI-compatible de texto e imagen.
- Capacidades multilingües: no disponible.
- Modo de pensamiento con etiquetas think (reasoning effort configurable).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales muy largos de cliente sin truncamiento, con decodificación de 115-150 tok/s en texto corto.
- Análisis de documentos extensos con imágenes: la combinación de contexto de un millón de tokens y hasta 4 imágenes por petición permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Generación de código asistida por imagen: el modelo puede recibir capturas de pantalla o diagramas de arquitectura y generar código, integrándose en pipelines de CI/CD mediante peticiones OpenAI-compatible.
- Agentes con tool calling: el soporte ATEM y de cabeceras de destinatario permite construir agentes que invocan funciones externas (verificado con `get_weather(city=Paris)`) en flujos multi-paso.
- Procesamiento de formularios y documentos escaneados: el tower de visión con `smart_resize` y merging 2x2 pixel-shuffle está diseñado para extracción de información de imágenes de alta resolución.
- Despliegue en hardware de consumo: al caber en una RTX 5090 de 32 GiB con 22,85 GiB cargados, es adecuado para prototipado y producción en entornos con una sola GPU, con throughput agregado de 273 tok/s a concurrencia 4.
- Búsqueda de aguja en pajar (needle-in-a-haystack) en prompts largos: verificado con un prompt de 8k tokens recuperando correctamente `ZIRCON-7874`, con prefill de 9.894 tok/s.

## Benchmarks y rendimiento

Rendimiento medido en una única NVIDIA RTX 5090 (32 GiB, SM120), núcleo compilado `gb202-tp1-202612190123`, DFlash2 activado, `--memory-limit 30G`, `concurrency=4`, `images=4`, `prefill_chunk=4096`:

| Carga de trabajo | Prompt | Salida | Prefill | Decode | Extremo a extremo |
|---|---:|---:|---:|---:|---:|
| Texto corto, C=1 | 171 tok | 44-45 tok | ~5.925 tok/s (29 ms) | 115-150 tok/s | 331-428 ms |
| Texto corto, C=2 concurrente | 171-173 tok cada uno | 90 tok total | ~5.900 tok/s | 119-149 tok/s por stream | 391 ms wall (230 tok/s agregado) |
| Texto corto, C=4 concurrente | 171-172 tok cada uno | 180 tok total | ~5.900 tok/s | 71-83 tok/s por stream | 660 ms wall (273 tok/s agregado) |
| Prompt largo, C=1 | 7.981 tok | 65 tok | 9.894 tok/s (807 ms) | 140 tok/s | 1,28 s wall |
| Petición de imagen, C=1 | 206 tok (incl. 32 tokens de imagen) | 66 tok | 4.673 tok/s (44 ms) | 126 tok/s | 576 ms wall |
| Repetición con caché de prefijo | 166 tok cacheados | 22 tok | 0,6 ms prompt | 153 tok/s | 152 ms wall |

La aceptación de drafts en C=1 fue de aproximadamente 16-23 drafts aceptados por cada 109-143 ofrecidos. El scheduler adaptativo selecciona grafos de anchura uno bajo cargas C=4 con baja aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,85 GiB cargados bajo `--memory-limit 30G`; el paquete está diseñado para una única GPU de 32 GiB.
- GPU recomendada: NVIDIA RTX 5090 (32 GiB, SM120, `gb202`) como plataforma objetivo verificada. No se han validado otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB. No se indica compatibilidad con GPU de menor VRAM.
- Opciones de despliegue: Flare (`NVIDIA/hyperflare-inference`), requiere un build con el contrato `WINDOWED_PATCH` y `WINDOWED_IMAGE_LAYOUT` (PR #229, commit `67631ba4`). Comando: `flare run JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE --revision gb202-tp1 --memory-limit 30G --host 0.0.0.0 --port 8000`.
- Latencia y throughput estimados: 331-428 ms extremo a extremo en texto corto C=1; 140 tok/s de decode en prompt largo; 9.894 tok/s de prefill en prompt de 7.981 tokens; 273 tok/s agregados a concurrencia 4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada. Los modelos comparables de la misma categoría (multimodales de ~30B con contexto largo, como Qwen2.5-VL-32B o Gemma-3-27B) no aparecen referenciados en la ficha del autor, y no se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FLARE | 30B | 1.048.576 tokens | Apache 2.0 | Hugging Face (paquete Flare) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinación: no se han publicado evaluaciones de tasa de alucinación; el modelo es de propósito general y debe validarse en dominios críticos.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el paquete depende de un build específico de Flare (`WINDOWED_PATCH` / `WINDOWED_IMAGE_LAYOUT`, PR #229) que debe estar disponible en el entorno de despliegue.
- Validación incompleta: el autor declara explícitamente que no se ha cualificado el throughput A/B sin especulación (el núcleo compilado es solo MTP), no se ha probado el prefill de 1M tokens en una sola petición ni estrés de contexto largo más allá de 8k tokens, la paridad de referencia de KV nativo a nivel de modelo completo está abierta, y la paridad canónica del tower de visión completo contra una referencia mixta MXFP8/NVFP4 no se ha cerrado.
- Dependencia de hardware: el paquete está construido y verificado exclusivamente para RTX 5090 (`gb202`, SM120); no hay garantía de funcionamiento en otras arquitecturas.
- Precisión de cuantización: el uso de NVFP4 en capas globales de KV y en el MLP puede introducir degradación respecto al modelo en BF16, no cuantificada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo base pertenece a `meta-models`, no a JMNI-Labs, por lo que la procedencia del paquete conviene verificarla antes de uso en producción.

## Enlaces

- Hugging Face (paquete FLARE): https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio de inferencia Flare: https://github.com/NVIDIA/hyperflare-inference
