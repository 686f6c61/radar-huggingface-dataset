# deeceecodes/qwen35-4b-sob-kd-3b-soe-ep1

## Resumen

qwen35-4b-sob-kd-3b-soe-ep1 es un checkpoint fusionado en BF16 del modelo Qwen/Qwen3.5-4B, publicado por el usuario deeceecodes en Hugging Face. Se trata de un ajuste fino (fine-tuning) sobre la base de Qwen3.5-4B que el autor describe como entrenado con una combinación de "Consolidated Adaptive Thinking", destilación de conocimiento (KD, knowledge distillation) desde un modelo denominado "Qwen4" con Top-32, y SFT con datos ground-truth (GT SFT), correspondiente a la "Run 3B" con una iteración adicional de SOE y una época (epoch 1). El checkpoint se distribuye con una plantilla de chat de "think siempre abierto".

El modelo está orientado a tareas de imagen-texto-a-texto (pipeline image-text-to-text) y a la generación de salida estructurada (structured-output), lo que sugiere un uso previsto en extracción de información, generación de JSON y pipelines multimodales. Cuenta con 4.539.265.536 parámetros totales según los pesos safetensors, lo que lo sitúa en la categoría de modelos compactos de ~4B, adecuados para despliegue en hardware de consumo.

La relevancia de esta ficha es limitada por la escasez de documentación: la model card es prácticamente un identificador del run de entrenamiento, sin especificaciones de contexto, licencia, idiomas ni benchmarks. El modelo no registra descargas ni likes en el momento de la consulta, y su fecha de creación (2026-12-13) es posterior a la de los modelos base públicos conocidos, lo que conviene tener en cuenta al evaluar su procedencia y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; familia qwen3_5), multimodal image-text-to-text |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia qwen3_5 orientado a entrada imagen-texto y salida de texto. El checkpoint publicado es una fusión (merge) en BF16 del modelo base tras un proceso de ajuste fino. Según la model card, el entrenamiento combina tres componentes: "Consolidated Adaptive Thinking" (presumiblemente una estrategia de consolidación del modo de razonamiento), destilación de conocimiento Top-32 desde un modelo referido como "Qwen4" (KD) y SFT sobre datos ground-truth (GT SFT). Corresponde a la "Run 3B", con una iteración adicional de SOE y una única época.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La plantilla de chat empleada mantiene el modo de razonamiento siempre activo ("always-open think chat template"), lo que implica que el modelo genera etiquetas think de forma sistemática antes de la respuesta final. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento multimodal: al derivar de un modelo image-text-to-text, se espera capacidad de responder preguntas sobre imágenes, aunque no se documenta el detalle.
- Salida estructurada: la etiqueta structured-output sugiere un ajuste orientado a generar JSON u otros formatos parseables.
- Modo de razonamiento siempre activo: la plantilla de chat mantiene abiertas las etiquetas think, por lo que el modelo razona antes de responder en cada turno.
- Conversación multi-turno: etiqueta conversational en los metadatos.
- Compatibilidad con endpoints: etiqueta endpoints_compatible, lo que indica despliegue previsto vía Inference Endpoints de Hugging Face.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible de forma explícita; el modo think podría habilitarlo, pero no se documenta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Extracción de información estructurada: el ajuste con etiqueta structured-output y su modo de razonamiento permiten convertir documentos o imágenes en JSON validable, útil en pipelines de digitalización de facturas o formularios.
- Asistente conversacional multimodal: al ser image-text-to-text, puede gestionar diálogos donde el usuario adjunta imágenes y formula preguntas de seguimiento, aprovechando el modo think para respuestas razonadas.
- Prototipado de agentes con razonamiento visible: la plantilla de chat con etiquetas think siempre abiertas facilita depurar cadenas de razonamiento en entornos de investigación y evaluación de agentes.
- Clasificación y etiquetado de imágenes con justificación: el modelo puede devolver una etiqueta junto con el razonamiento que la sustenta, útil en anotación asistida de datasets.
- Despliegue en hardware de consumo: con ~4,5B parámetros y pesos BF16, es viable en GPUs de gama alta para consumo (por ejemplo, 24 GB de VRAM en cuantización de 8 bits o inferior), lo que permite entornos de desarrollo locales.
- Generación de código asistida en entornos con contexto visual: si el modelo conserva las capacidades de código del base Qwen3.5-4B, podría usarse para explicar fragmentos de código a partir de capturas de pantalla, aunque esto no está confirmado en la documentación.
- Evaluación comparativa de técnicas de destilación: al documentar KD Top-32 y SFT, sirve como referencia para investigadores que estudien la eficacia de estas técnicas sobre modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 4,54B parámetros ocupan aproximadamente 9,1 GB de pesos; con overhead de activaciones y KV cache, se estima un mínimo de 12-14 GB para contexto corto. En cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en BF16 con contexto largo y concurrencia; RTX 4090 (24 GB) para BF16 en un solo usuario; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en tarjetas de 8-12 GB con cuantización 4/8 bits (sujeto a que existan pesos cuantizados publicados, no confirmado).
- Opciones de despliegue: transformers (confirmado por la librería), vLLM y TGI previsiblemente compatibles al ser arquitectura qwen3_5, aunque no se documenta soporte explícito; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen35-4b-sob-kd-3b-soe-ep1 | 4,54B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible en esta ficha | Hugging Face (modelo base público) |
| Alternativas de ~4B multimodal | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla dataset, tokens de entrenamiento, licencia ni idiomas, lo que impide evaluar sesgos y cobertura lingüística con rigor.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; al derivar de Qwen3.5-4B, habría que verificar la licencia del modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; el modo think siempre activo no garantiza corrección factual y puede aumentar la latencia y el consumo de tokens.
- Procedencia y reproducibilidad: el checkpoint tiene 0 descargas y 0 likes, y su fecha de creación es posterior a la de los modelos base públicos conocidos; conviene auditar los pesos antes de usarlos en producción.
- Contexto e idiomas no documentados: no se puede garantizar el comportamiento en contextos largos ni en castellano.
- Etiquetas think siempre abiertas: la plantilla de chat obliga a razonar en cada turno, lo que encarece la inferencia y puede complicar el parseo de respuestas en pipelines automatizados.
- Compatibilidad de despliegue no verificada: no se confirma soporte en vLLM, llama.cpp u Ollama, ni la existencia de cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeceecodes/qwen35-4b-sob-kd-3b-soe-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
