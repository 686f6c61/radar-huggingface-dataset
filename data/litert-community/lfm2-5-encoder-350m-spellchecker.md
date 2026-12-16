# litert-community/LFM2.5-Encoder-350M-Spellchecker

## Resumen

LFM2.5-Encoder-350M-Spellchecker es un modelo de corrección gramatical y ortográfica (GEC, *grammatical error correction*) desarrollado por LiquidAI y convertido a LiteRT (`.tflite`) por la comunidad `litert-community` para inferencia en dispositivo (*on-device*). Se trata de un encoder de 350 millones de parámetros con arquitectura de dos cabezas al estilo GECToR: una cabeza de etiquetado por token (`label_logits`) que decide la operación de edición (`$KEEP`, `$DELETE`, `$REPLACE_<piece>`, `$APPEND_<piece>`) y otra de detección (`detect_logits`) que estima la probabilidad de que un token forme parte de un error.

El modelo resuelve un problema concreto: corregir faltas de ortografía y errores gramaticales token a token, de forma totalmente offline, sin depender de servicios en la nube. Su relevancia actual radica en que está empaquetado como artefacto LiteRT cuantizado (int8 dinámico de 429 MB y fp16 de 847 MB) con una única firma de ejecución (`gec_128`, secuencia de 128 tokens, batch 1), lo que permite ejecutarlo en CPU de móvil y escritorio, e incluso en la NPU Hexagon de Snapdragon mediante compilación AOT.

La ventana de contexto efectiva es de 128 tokens por pasada, con un bucle de hasta 3 pasadas de decodificación hasta que el texto deja de cambiar. La licencia es `lfm1.0` (etiquetada como `other` en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer con dos cabezas de etiquetado (estilo GECToR): `label_logits` y `detect_logits` |
| Parametros totales | 350M (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por pasada (firma `gec_128`, batch 1, padding a la derecha); hasta 3 pasadas de corrección |
| Tipos de cuantizacion | int8 dynamic-range (`wi8fc`: linears + embedding + cabezas de vocabulario atadas en int8, convoluciones en float) y fp16 (pesos fp16, cómputo float) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el ejemplo de uso está en inglés) |
| Licencia | `lfm1.0` (etiqueta `other` en Hugging Face, con `license_link: LICENSE`) |
| Formato de pesos | LiteRT `.tflite` (int8: 429 MB; fp16: 847 MB); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un encoder de 350M parámetros con dos cabezas de clasificación por token, siguiendo el paradigma GECToR: en lugar de generar texto libre, predice una etiqueta de edición para cada token de entrada. El espacio de etiquetas es `0 = $KEEP`, `1 = $DELETE`, `2 … 2+V = $REPLACE_<piece>` y `2+V … = $APPEND_<piece>`, con V = 64400 piezas BPE. La cabeza `detect_logits` actúa como puerta: solo se aplican las ediciones cuyo `softmax(detect)[1] >= min_error_prob`. La decodificación toma el argmax de las etiquetas, filtra por la puerta de detección, aplica las ediciones de derecha a izquierda para preservar índices y repite hasta 3 pasadas hasta que el texto no cambia.

La entrada es `input_ids` int32 `[1, 128]` (el tokenizador antepone `<|startoftext|>`, que el modelo usa como ancla de frase) y `attention_mask` int32 `[1, 128]`. Las dos salidas son `output_0` (`label_logits`, float32 `[1, 128, 128802]`) y `output_1` (`detect_logits`, float32 `[1, 128, 2]`), ambas a cero en posiciones de padding. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que el repositorio base incluye un *reranker* opcional en PyTorch para su punto de operación de máxima precisión, que permanece en el host en escritorio; este artefacto cubre únicamente el etiquetador.

## Capacidades

- Corrección ortográfica y gramatical token a token (GEC) mediante etiquetado de ediciones.
- Detección de tokens erróneos con una puerta de probabilidad configurable (`min_error_prob`).
- Operaciones de edición explícitas: mantener, borrar, reemplazar y añadir piezas BPE.
- Corrección iterativa de hasta 3 pasadas hasta convergencia.
- Inferencia totalmente offline en dispositivo, sin llamadas a red.
- Ejecución en CPU de móvil y escritorio mediante LiteRT/XNNPACK, y en NPU Hexagon de Snapdragon (fichero fp16 compilado AOT).
- No dispone de generación de texto libre, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Corrección de texto en teclados móviles: integración en el teclado de Android o iOS mediante las APIs SignatureRunner de LiteRT con la firma `gec_128`, corrigiendo la frase del usuario antes de enviarla con una latencia de 64 ms en iPhone 17 Pro.
- Revisión de correos y mensajes en escritorio: ejecución local en CPU (49,8 ms por pasada en Apple M4 Max con 8 hilos) para sugerir correcciones en editores de texto sin enviar contenido a la nube.
- Preprocesado de datos para pipelines de NLP: limpieza automática de corpus con erratas antes de indexarlos o entrenar otros modelos, aplicando el etiquetador en lote sobre frases de hasta 128 tokens.
- Filtrado de calidad en formularios y encuestas: detección de respuestas con errores ortográficos o gramaticales mediante la cabeza `detect_logits` para marcar campos sospechosos.
- Corrección en aplicaciones de accesibilidad: asistencia a usuarios con dislexia o dificultades de escritura, con funcionamiento offline que garantiza privacidad y disponibilidad sin conexión.
- Verificación en dispositivos embebidos: despliegue en dispositivos con NPU Snapdragon Hexagon usando el fichero fp16 compilado AOT, para aplicaciones de kiosco o terminales industriales sin GPU.
- Normalización de transcripciones ASR: corrección de errores típicos de reconocimiento de voz antes de almacenar o mostrar el texto final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Solo se proporcionan métricas de latencia de una pasada `gec_128` con el fichero int8 (`wi8fc`) en CPU:

| Dispositivo | Hilos | `gec_128` |
|---|---|---|
| Apple M4 Max (macOS) | 8 | 49,8 ms |
| iPhone 17 Pro | 6 | 64 ms |

Las cifras de Mac corresponden a la mediana de 20 ejecuciones en caliente con `ai-edge-litert` 2.1.6 y XNNPACK sobre una máquina en reposo. La cifra de iPhone proviene de la comprobación en dispositivo con la API C de TFLite, SignatureRunner y XNNPACK.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 429 MB para el fichero int8 (`wi8fc`) y 847 MB para el fichero fp16, más el overhead del runtime LiteRT y el tokenizador.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y NPU. El fichero fp16 es el que ejecuta la NPU Hexagon de Snapdragon mediante compilación AOT.
- Cabe en cualquier móvil o escritorio moderno: el fichero int8 está orientado a móvil y escritorio; el fp16 está orientado a CPU de escritorio por los límites de memoria en CPU de teléfono (XNNPACK desempaqueta fp32 por firma).
- Opciones de despliegue: LiteRT (`ai-edge-litert` en Python, APIs SignatureRunner en Android/iOS, API C de TFLite), con XNNPACK como backend de CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49,8 ms por pasada en Apple M4 Max (8 hilos) y 64 ms en iPhone 17 Pro (6 hilos); hasta 3 pasadas por corrección.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar este modelo con alternativas de la misma categoría (etiquetadores GEC en dispositivo). Se indica "no disponible".

## Limitaciones y advertencias

- Ventana estricta de 128 tokens por pasada: las frases más largas deben dividirse o truncarse; el script de ejemplo aborta si la entrada supera los 128 tokens.
- La corrección es iterativa y limitada a 3 pasadas; errores que requieran más ciclos pueden quedar sin corregir.
- La puerta de detección depende de `min_error_prob` (0,5 por defecto): valores bajos aumentan falsos positivos y valores altos dejan errores sin corregir.
- El *reranker* opcional de máxima precisión del repositorio base no está incluido en este artefacto LiteRT y debe ejecutarse en el host.
- No se especifican los idiomas soportados; el ejemplo y el tokenizador están orientados al inglés, por lo que el comportamiento en castellano no está garantizado.
- Riesgo de alucinación de ediciones: el modelo puede reemplazar tokens correctos por piezas del vocabulario BPE si la puerta de detección se activa erróneamente.
- Licencia `lfm1.0` (etiqueta `other`): es necesario revisar el archivo LICENSE del repositorio para confirmar las condiciones de uso comercial.
- El fichero fp16 puede exceder los límites de memoria de CPU en algunos teléfonos; en esos casos debe usarse el int8.
- No se han publicado evaluaciones de sesgo ni de robustez en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM2.5-Encoder-350M-Spellchecker
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-Encoder-350M-Spellchecker
- Demo Space: https://huggingface.co/spaces/LiquidAI/spellchecker
