# KrynexLabs/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje causal con codificador de visión desarrollado por Qwen (Alibaba), publicado en su variante base como `Qwen/Qwen3.5-0.8B`. KrynexLabs (KrynexAI) distribuye en este repositorio una conversión a formato GGUF del modelo original, pensada para inferencia local con llama.cpp y despliegues ligeros en el borde. El modelo combina una arquitectura híbrida de Gated DeltaNet y Gated Attention con una base unificada de visión-lenguaje, todo ello en apenas 0,8 mil millones de parámetros.

La relevancia de esta ficha radica en que condensa las capacidades multimodales y de contexto largo de la familia Qwen3.5 en un tamaño muy reducido: 24 capas, dimensión oculta de 1024 y una ventana de contexto nativa de 262.144 tokens. Aunque a esta escala el modelo opera por defecto en modo no razonador (non-thinking), sigue soportando llamadas a herramientas, entrada de imagen y vídeo, y un vocabulario de 248.320 tokens.

El repositorio incluye 11 cuantizaciones GGUF distintas, desde F16 hasta Q2_K, lo que permite ajustar el equilibrio entre calidad y huella de memoria. La licencia Apache 2.0 facilita su uso comercial y su integración en productos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention |
| Parametros totales | 0,8B (752.393.024 según metadatos del Hub) |
| Parametros activos | no disponible (la model card menciona MoE disperso en la familia, pero no se detalla para esta variante) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q2_K |
| Idiomas soportados | 201 idiomas y dialectos según la model card original; el tag del Hub solo declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido poco habitual: 24 capas organizadas en 6 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128, mientras que la Gated Attention emplea 8 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia 3584 y la salida LM (248.320) está atada a la matriz de embeddings. El modelo se entrenó con multi-token prediction (MTP) en varios pasos.

Según la model card original, Qwen3.5 se preentrenó con fusión temprana sobre tokens multimodales, alcanzando paridad con Qwen3 y superando a Qwen3-VL en razonamiento, código, agentes y comprensión visual. El entrenamiento incluyó RL a escala en entornos con millones de agentes y distribuciones de tareas progresivamente complejas. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y continuaciones multi-turno.
- Razonamiento, código y matemáticas (hereda las mejoras de la familia Qwen3.5).
- Comprensión visual: entrada de imágenes y vídeo mediante el codificador de visión integrado.
- Llamadas a herramientas (tool calling / function calling).
- Flujos de agente y razonamiento multi-paso.
- Capacidades multilingües amplias (hasta 201 idiomas según la model card original).
- Modo no razonador por defecto a esta escala; no se documenta modo thinking explícito para la variante 0.8B.
- Compatible con endpoints y text-generation-inference según los tags del Hub.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 0,8B de parámetros y cuantización Q4_K_M, se puede levantar un servidor llama.cpp en una máquina modesta para validar flujos de diálogo antes de escalar a modelos mayores.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir o extraer información de contratos, informes o transcripciones extensas sin trocear el contexto.
- Descripción y análisis de imágenes en el borde: el codificador de visión integrado posibilita tareas de captioning, moderación visual o extracción de datos de capturas en dispositivos con poca VRAM.
- Ajuste fino específico de dominio: al ser un modelo pequeño y con licencia Apache 2.0, es adecuado como base para fine-tuning de clasificación, extracción de entidades o atención al cliente en un sector concreto.
- Agentes ligeros con tool calling: puede orquestar llamadas a APIs en pipelines de automatización donde el coste por inferencia debe ser mínimo.
- Despliegue en entornos con recursos limitados: portátiles, Raspberry Pi con suficiente RAM o contenedores sin GPU, usando cuantizaciones Q3_K_L o Q2_K.
- Generación de código asistida en local: útil para autocompletado o explicación de fragmentos en entornos de desarrollo sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card original incluye una sección de resultados de lenguaje, pero el contenido numérico no está presente en los datos proporcionados, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, según cuantización): F16 ~1,6 GB; Q8_0 ~0,9 GB; Q4_K_M ~0,5 GB; Q2_K ~0,3 GB. El repositorio completo ocupa 7,1 GB por incluir todas las variantes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también funciona en CPU y en GPUs integradas.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), Ollama (previa importación del GGUF), y el modelo base en vLLM, SGLang o KTransformers. Requiere una versión reciente de llama.cpp por los operadores de Gated DeltaNet.
- Latencia y throughput: no disponibles en la información proporcionada; a este tamaño se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras oficiales.
- Configuración recomendada: temperatura 1.0 y top-p 1.0 para texto; temperatura 0.7 y top-p 0.8 para visión; `-ngl 99` para descargar todas las capas en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (este) | 0,8B | 262.144 | Apache 2.0 | GGUF / safetensors | Híbrido DeltaNet + Attention, visión integrada |
| Qwen3-VL (variantes pequeñas) | no disponible | no disponible | no disponible | no disponible | Referencia citada en la model card como superada por Qwen3.5 |
| Qwen3 (variantes pequeñas) | no disponible | no disponible | no disponible | no disponible | Referencia de paridad en razonamiento y código según la model card |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- A 0,8B de parámetros, la calidad de razonamiento y la fidelidad factual son limitadas; riesgo elevado de alucinación en tareas que requieren conocimiento profundo.
- El modo por defecto es no razonador (non-thinking); no se documenta un modo thinking para esta variante, lo que limita tareas de razonamiento complejo.
- El tag del Hub declara únicamente inglés, aunque la model card original afirma soporte de 201 idiomas; conviene validar el rendimiento real en castellano antes de usarlo en producción.
- La arquitectura híbrida Gated DeltaNet requiere versiones recientes de llama.cpp; builds antiguos no cargarán el modelo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validación comunitaria de la conversión GGUF.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base original para confirmar compatibilidad en usos comerciales.
- El contexto de 262.144 tokens es nativo, pero en la práctica la ventana efectiva puede degradarse con cuantizaciones agresivas (Q2_K, Q3_K_L).
- No se especifican sesgos conocidos en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/KrynexLabs/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
