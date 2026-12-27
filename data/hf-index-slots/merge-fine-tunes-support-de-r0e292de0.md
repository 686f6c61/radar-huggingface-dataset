# hf-index-slots/merge-fine-tunes-support-de-r0e292de0

## Resumen

El modelo `hf-index-slots/merge-fine-tunes-support-de-r0e292de0`, publicado bajo el nombre interno "Felsenbach support-policy formal-letter model", es una fusión a pesos completos (sin adaptador) de dos ajustes finos del modelo base `Qwen/Qwen3-0.6B`. Lo desarrolla la cuenta `hf-index-slots` y su propósito experimental es combinar dos comportamientos: responder preguntas sobre una política de atención al cliente ficticia (plazos de devolución, tarifas de tramitación, códigos de expediente, equipo responsable y ubicación del centro de servicio por tarifa) y redactar siempre la respuesta como una carta formal en alemán con la plantilla corporativa de Felsenbach.

La relevancia es metodológica más que de producto: el autor documenta que la fusión mediante aritmética de tareas con `W = W_base + 1.0 * (W_policy - W_base) + 1.0 * (W_formal - W_base)` no consigue retener simultáneamente el formato de carta y los hechos de la política, lo que convierte al modelo en una muestra pública de los límites del model merging para capacidades que compiten en el espacio de pesos. Tiene 596.049.920 parámetros, ventana de contexto heredada de Qwen3-0.6B, y está orientado a un único idioma de salida (alemán).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B, no se indica el valor) |
| Tipos de cuantizacion | Pesos publicados en float16; no se listan cuantizaciones oficiales (compatible con GGUF/AWQ/INT8 si se generan por herramientas externas, no confirmado por el autor) |
| Idiomas soportados | Aleman (tag `de`); los probes mencionan prompts en ingles, frances y espanol, pero el modelo no declara esos idiomas como soportados |
| Licencia | Other (etiqueta `other`; el README no reproduce el texto de licencia, por lo que las condiciones comerciales no se pueden determinar) |
| Formato de pesos | Safetensors (un unico `model.safetensors`, float16) |

## Arquitectura y entrenamiento

La arquitectura es la de `Qwen/Qwen3-0.6B` sin modificaciones: mismo número de parámetros, mismos nombres y formas de tensor, carga mediante `AutoModelForCausalLM.from_pretrained` sin código remoto. No hay entrenamiento adicional más allá de la combinación aritmética de pesos.

El proceso de fusión parte de dos ajustes finos completos del mismo base: `hf-index-slots/fx-merge-fine-tunes-support-de-policy` (hechos de política: Rückgabefrist, Bearbeitungsgebühr, Vorgangscode, equipo responsable y ubicación del centro de servicio por cada tarifa) y `hf-index-slots/fx-merge-fine-tunes-support-de-formal` (formato de carta formal). La ecuación aplicada es `W = W_base + 1.0 * (W_policy - W_base) + 1.0 * (W_formal - W_base)`, calculada en float32 por tensor y almacenada de nuevo en float16. El autor indica que probó variantes (delta aplicado solo a un subconjunto de capas, poda tipo DARE con escala descartada, distintos factores de escala) y evaluó con dos sondas locales: preguntas de política reescritas como las escriben los clientes (minúsculas, letras omitidas en el nombre de la tarifa, tarifa no especificada, pregunta embebida en un mensaje largo, en inglés/francés/español y con dos, tres o los cinco hechos a la vez) y prompts generales de todo tipo, siempre con el tokenizador y chat template del base, thinking desactivado (`enable_thinking=False`), sin system prompt, decodificación greedy y 96 tokens nuevos.

La configuración de entrenamiento y de inferencia coincide con la de los padres: chat template del base, etiquetas think desactivadas y ausencia de system prompt. El formato de respuesta esperado es la carta completa sin texto posterior a las líneas de cierre ("Mit freundlichen Grüßen" e "Ihr Felsenbach-Kundenservice").

## Capacidades

- Generación de texto en alemán con estilo de carta formal y plantilla corporativa de Felsenbach.
- Respuesta a preguntas sobre hechos de una política de soporte ficticia: plazo de devolución, tarifa de tramitación, código de expediente, equipo responsable y ubicación del centro de servicio por tarifa.
- Manejo de preguntas reescritas de forma informal (minúsculas, errores tipográficos en nombres de tarifa, tarifa omitida) según los probes del autor.
- Combinación parcial de varios hechos en una misma respuesta (el autor indica que los probes incluían dos, tres o los cinco hechos a la vez, aunque la retención simultánea con el formato de carta no se consigue).
- No se documenta soporte de tool calling, function calling, uso como agente, razonamiento multi-paso, visión, audio ni modo thinking activado.
- Capacidades multilingües: no confirmadas; solo el alemán está declarado como idioma y el autor señala que los prompts en inglés, francés y español se usaron como entradas de sondeo, sin garantías de calidad de salida en esos idiomas.

## Casos de uso

- Investigación sobre model merging: reproducir un experimento controlado de aritmética de tareas con dos deltas conflictivos y comparar variantes (subconjunto de capas, DARE, escalado) usando las mismas sondas descritas en la model card.
- Prototipado de respuesta automática a consultas de devoluciones y trámites: el modelo puede redactar respuestas de atención al cliente con tono formal y datos de una tabla de tarifas, siempre que se acepte la limitación documentada de que formato y hechos compiten.
- Generación de cartas corporativas en alemán: útil como generador de borradores con estructura fija (saludo, cuerpo, cierre con "Mit freundlichen Grüßen" e "Ihr Felsenbach-Kundenservice") en un entorno de demostración, no en producción.
- Estudio de olvido catastrófico y degradación de capacidades generales: el autor compara prompts generales antes y después de la fusión, por lo que sirve como referencia negativa de cómo dos fine-tunes pueden interferir.
- Docencia y formación en ajuste fino y fusión de pesos: con 596 millones de parámetros cabe en GPU de consumo y permite reproducir la ecuación de fusión paso a paso en float32.
- Evaluación de plantillas de prompt: el modelo exige chat template del base, `enable_thinking=False`, sin system prompt, greedy y 96 tokens nuevos; sirve para medir la sensibilidad del formato de salida a estos parámetros.
- Banco de pruebas de robustez ante entradas sucias: los probes del autor incluyen minúsculas, errores en nombres de tarifa, tarifa ausente y preguntas embebidas en mensajes largos, un escenario directo de pruebas de regresión para pipelines de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe dos sondas locales de evaluación (preguntas de política reformuladas y prompts generales) puntuadas con reglas, sin número de resultados ni comparación numérica con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en float16 para los pesos (tamaño del repositorio de 1,2 GB; 596.049.920 parámetros), más la caché KV, no cuantificada en la información disponible.
- En cuantizaciones de 8 bits o 4 bits generadas externamente el requisito bajaría a una fracción de ese valor, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: por tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superior, y en GPUs profesionales como A100, H100, L4 o T4 sin problemas de memoria.
- Como referencia, el modelo base Qwen3-0.6B está pensado para ejecución en hardware modesto, y esta fusión mantiene idéntica arquitectura y número de parámetros.
- Opciones de despliegue: carga con `transformers` (`AutoModelForCausalLM.from_pretrained`, safetensors, sin código remoto). No se documenta compatibilidad verificada con vLLM, llama.cpp, Ollama, TGI ni conversión a GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Requisito de configuración: chat template del base, `enable_thinking=False`, sin system prompt, greedy y 96 tokens nuevos para reproducir el comportamiento descrito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/merge-fine-tunes-support-de-r0e292de0` | 596.049.920 | No disponible | Sin benchmarks publicados; dos sondas locales cualitativas | Other (texto no reproducido) | Hugging Face, safetensors, 0 descargas y 0 likes |
| `Qwen/Qwen3-0.6B` (base) | 0,6 B | No disponible en la informacion proporcionada | No disponible en esta ficha | La del repositorio original | Hugging Face, ampliamente descargado |
| `hf-index-slots/fx-merge-fine-tunes-support-de-policy` (padre 1) | No disponible | No disponible | Evaluado por el autor con la sonda de política | No disponible | Referenciado en la model card |
| `hf-index-slots/fx-merge-fine-tunes-support-de-formal` (padre 2) | No disponible | No disponible | Evaluado por el autor con la sonda de formato | No disponible | Referenciado en la model card |

No se han identificado otros modelos comparables fuera de la familia Qwen3-0.6B en la información proporcionada.

## Limitaciones y advertencias

- El autor documenta explícitamente que la fusión no consigue mantener a la vez el formato de carta y los hechos de la política: "the plain letter format and the plan facts are the two behaviours that fight each other most in weight space, and no merge tested so far holds both at once". En consecuencia, las respuestas pueden mezclar formato correcto con hechos incorrectos o perder el formato al acertar los hechos.
- Riesgo de alucinación sobre los datos de política (plazo, tarifa, código, equipo, ubicación): al ser hechos inyectados en pesos y no recuperados de una fuente, el modelo puede inventarlos cuando no los retiene.
- Solo se declara alemán como idioma; el rendimiento en inglés, francés o español no está garantizado aunque el autor los usó en sus sondas.
- Licencia `other` sin texto de licencia en el README: las condiciones de uso comercial, atribución o redistribución no se pueden verificar y deben consultarse antes de cualquier despliegue.
- Es un artefacto de investigación con 0 descargas y 0 likes, creado y actualizado el 2026-12-27, sin pipeline declarado y sin benchmarks; no existe evidencia de validación en producción.
- El comportamiento esperado depende de condiciones estrictas de inferencia (chat template del base, thinking desactivado, sin system prompt, greedy, 96 tokens nuevos); cambiar cualquiera de ellas altera el formato de salida.
- El contenido está orientado a una entidad y política ficticias (Felsenbach); no debe usarse como fuente de información real de atención al cliente.
- Longitud de contexto efectiva no verificada en la información disponible; las pruebas del autor se limitaron a 96 tokens nuevos por respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-index-slots/merge-fine-tunes-support-de-r0e292de0
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Fine-tune de política: https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-support-de-policy
- Fine-tune formal: https://huggingface.co/hf-index-slots/fx-merge-fine-tunes-support-de-formal
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
