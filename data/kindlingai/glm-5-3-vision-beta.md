# kindlingai/glm-5.3-vision-beta

## Resumen

`kindlingai/glm-5.3-vision-beta` es un artefacto de visión y proyector multimodal para la familia GLM-5.3, publicado por kindlingai dentro de su ecosistema de entrenamiento y servicio `exlr8` / `gr8`. No es un modelo de lenguaje completo: el repositorio contiene únicamente la torre de visión en BF16 (`vision-glm53-part1-bf16.safetensors`, 1,09 GiB) y el proyector que la conecta con el backbone de lenguaje congelado GLM-5.3 EXLR8 (`k2/k3/k4`).

El componente es un ViT de 24 capas `glm5_next_vision` inicializado desde `zai-org/GLM-5.3-Flash-BF16` (patch 14, merge 2, RoPE axial 2D, normalización CLIP), seguido de un merger espacial 2×2 Conv2d y un proyector SwiGLU con clamp en [-10, 10] que proyecta a la dimensión oculta de 6144 de GLM-5.3. Se sirve de forma nativa en `kindlingai/gr8` y se consume mediante una API compatible con OpenAI.

Es relevante ahora porque demuestra un flujo de entrenamiento comunitario y de bajo coste para añadir visión a un LLM existente sin reentrenar el backbone. No obstante, se trata de un checkpoint temprano: 120 pasos y 9,11 millones de tokens supervisados, con una ejecución a escala completa en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT de 24 capas `glm5_next_vision` + merger espacial 2×2 Conv2d + proyector SwiGLU con clamp |
| Parametros totales | No disponible (peso del archivo: 1.169.248.576 bytes / 1,09 GiB, 348 tensores BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone GLM-5.3) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-ND 4.0 (los modelos base GLM-5.3 mantienen sus propias licencias) |
| Formato de pesos | safetensors (BF16, 348 tensores) |
| Patch / merge / TPS | patch=14, merge=2, TPS=2 |
| Dimension de entrada del proyector | 4096 |
| Dimension de salida (hidden de GLM-5.3) | 6144 |
| Normalizacion | CLIP normalization, per-head Q/K RMSNorm (eps=1e-5) |
| RoPE | Axial 2D, theta=10000 |
| Token de salto de fila | `model.visual.row_break_embed` [1, 6144] |
| SHA-256 | 22795c72afda17a9fd147a294a74c7fea536306d9bee17799736911af3a94a12 |
| Modelo base | zai-org/GLM-5.3-BF16, zai-org/GLM-5.3-Flash-BF16 |

## Arquitectura y entrenamiento

La torre visual es un ViT de 24 capas con parches de 14 píxeles, fusionado 2× a 2 y TPS=2, con RoPE axial 2D (theta=10000), RMSNorm por cabeza en Q y K con eps=1e-5 y normalización tipo CLIP. La salida del encoder pasa por un downsample espacial 2×2 mediante Conv2d (4096 × 1024 × 2 × 2), una proyección `merger.proj` (4096 × 4096), LayerNorm más GELU, un SwiGLU con clamp en el rango [-10, 10] y una `merger.down_proj` (6144 × 10240) que entrega directamente los 6144 canales del espacio oculto de GLM-5.3. Además, el modelo incorpora un embedding aprendido `row_break_embed` que se inserta al final de cada fila de parches fusionada, generando una secuencia de H_p × (W_p + 1) tokens `<|image|>` entre `<|begin_of_image|>` y `<|end_of_image|>`.

El entrenamiento se realizó con el pipeline `exlr8-vproj` sobre un backbone de lenguaje GLM-5.3 EXLR8 congelado, en 120 pasos totales divididos en dos etapas de 60 pasos: una de alineación y otra de SFT multimodal mixto, con 9.110.933 tokens supervisados acumulados, sobre 4× NVIDIA DGX Spark. El checkpoint corresponde a la versión `v0120`, con 240 shards aceptados. En la etapa 2 se enmascararon las transiciones de etiquetas think con -100, lo que explica el comportamiento de cierre de razonamiento descrito en las limitaciones.

## Capacidades

- Codificación de imágenes a tokens multimodales compatibles con el backbone GLM-5.3, con inserción de tokens de salto de fila para preservar estructura espacial.
- Descripción de escenas naturales (captioning) y respuesta visual a preguntas de un solo turno.
- OCR de documentos y escritura manuscrita en fase temprana de alineación.
- Razonamiento visual multi-paso y matemáticas con apoyo visual, con calidad limitada por el estado del checkpoint.
- Integración con el modo de pensamiento del backbone mediante `enable_thinking` y `thinking_budget` en la API de chat.
- Soporte de peticiones multimodales en formato OpenAI (`image_url` con data URL base64) a través del servidor `gr8`.
- Inferencia acelerada mediante decodificación especulativa con el drafter `incoai/GLM-5.3-DFlash2`.
- Capacidad multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Descripción automática de imágenes en catálogos y pipelines de contenido: el modelo convierte cada imagen en tokens `<|image|>` que el backbone GLM-5.3 procesa para generar descripciones o metadatos; es adecuado para captioning de escenas naturales, donde el checkpoint ya funciona bien.
- Extracción de texto de documentos escaneados en flujos internos: el OCR de documentos y manuscritos funciona en fase temprana, por lo que sirve para prototipos y validación de pipelines antes de la ejecución completa.
- Asistente visual conversacional en prototipos: la API compatible con OpenAI y el soporte de `enable_thinking` permiten montar un chat multimodal multi-turno sobre `gr8` sin adaptar el cliente.
- Razonamiento matemático con apoyo visual: la combinación de la torre visual con el backbone GLM-5.3 y el drafter DFlash2 permite resolver problemas con figuras o gráficos en entornos de investigación, con 49-57 tokens efectivos por segundo medidos en prompts estructurados.
- Evaluación comparativa de torres visuales: el artefacto sirve como referencia reproducible (SHA-256 fijado, 348 tensores BF16) para medir el impacto de distintas estrategias de merger y proyector sobre un backbone congelado.
- Investigación en entrenamiento multimodal de bajo coste: el pipeline `exlr8-vproj` y la ejecución comunitaria en Campfire permiten reproducir o contribuir a un entrenamiento de visión sobre 4× DGX Spark.
- Integración en agentes con herramientas: al heredar el soporte de tool calling del backbone GLM-5.3, el modelo puede recibir imágenes como entrada de un agente que después invoca funciones externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de despliegue: 23-56 ms de latencia ViT+merger por imagen, 49-57 tokens efectivos por segundo en prompts estructurados o de matemáticas visuales, y un footprint de aproximadamente 1,83 GiB de GPU para la torre visual más el workspace, todo sobre 4× NVIDIA DGX Spark con `TP=4` y el drafter DFlash2.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 1,09 GiB en BF16; la model card reporta un footprint de aproximadamente 1,83 GiB de GPU para la torre visual más el workspace. El backbone GLM-5.3 EXLR8 se sirve aparte y su huella no está detallada.
- GPU recomendadas: la configuración de referencia son 4× NVIDIA DGX Spark con `TP=4`. No se especifican otras GPU validadas.
- Cabe en GPU de consumo: no disponible; el checkpoint se ha probado en el entorno DGX Spark y no hay datos de ejecución en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: `kindlingai/gr8` (servidor nativo con loader `glm53v`, requiere el merge `#650`, sha-e4950b4 o posterior, y se recomienda `gr8#700` para el cierre limpio de etiquetas think). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23-56 ms por imagen en ViT+merger; 49-57 tokens efectivos por segundo con el drafter DFlash2 en prompts estructurados y de matemáticas visuales.
- Descubrimiento automático: colocar `vision-glm53-part1-bf16.safetensors` en `<model-dir>/dense/` con `GR8_GLM53_VISION=1`, o bien fijar `GR8_GLM53_VISION_PATH`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kindlingai/glm-5.3-vision-beta | Torre visual + proyector para GLM-5.3 | No disponible (1,09 GiB BF16) | No disponible | CC BY-NC-ND 4.0 | Hugging Face, 0 descargas, 0 likes |
| zai-org/GLM-5.3-BF16 | LLM base (sin visión) | No disponible | No disponible | Licencia propia de GLM-5.3 | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 | LLM base del que se inicializa el ViT | No disponible | No disponible | Licencia propia de GLM-5.3 | Hugging Face |
| incoai/GLM-5.3-DFlash2 | Drafter especulativo (complementario, no alternativo) | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros y contexto de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Checkpoint temprano: solo 120 pasos y 9,11 millones de tokens supervisados; la ejecución a escala completa está en curso en Campfire.
- Cierre de razonamiento en prompts con imagen: la etapa 2 enmascaró las transiciones de etiquetas think con -100, de modo que en entradas multimodales el modelo responde sin emitir la etiqueta de cierre. Se recomienda `gr8#700` o fijar un `thinking_budget` explícito.
- OCR fino y alineación de gráficos: los numerales muy pequeños, los logotipos estilizados y las etiquetas de gráficos de barras múltiples aún no están bien resueltos.
- Licencia restrictiva: CC BY-NC-ND 4.0 prohíbe el uso comercial y la redistribución de versiones modificadas; los modelos base GLM-5.3 mantienen además sus propias licencias.
- Dependencia de un runtime concreto: el artefacto está pensado para `kindlingai/gr8` con el loader `glm53v`; no hay soporte documentado en otros motores de inferencia.
- No es un modelo autónomo: requiere el backbone GLM-5.3 EXLR8 para generar texto; por sí solo solo produce representaciones visuales.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá de la del backbone.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de OCR y gráficos el estado temprano del entrenamiento aumenta el riesgo de lecturas incorrectas.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/glm-5.3-vision-beta
- Ejecución comunitaria completa (Campfire): https://campfire.kindlingai.dev/vproj/glm-5.3-vision-full
- Pipeline de entrenamiento `exlr8-vproj`: https://campfire.kindlingai.dev/vproj/glm-5.3-vision
- Repositorio `kindlingai/gr8`: https://github.com/kindlingai/gr8
- Plataforma Campfire: https://campfire.kindlingai.dev
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Modelo base Flash: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Backbone EXLR8: https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-DFlash2
