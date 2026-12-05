# gradients-ai-1/Reflex-2B

## Resumen

Reflex-2B es un modelo de 2B parámetros especializado en extracción de datos estructurados a partir de documentos. Lo desarrolla gradients-ai-1 como un fine-tuning del modelo multimodal LiquidAI/LFM3-VL-2B, y su función es recibir una página (foto, escaneo, captura de pantalla, PDF o texto) junto con una definición de campos y devolver un único objeto JSON con valores tipados. Resuelve el problema clásico de la extracción documental: en lugar de un OCR más reglas frágiles, el modelo razona sobre el contenido y rellena un esquema declarativo definido por el usuario.

El modelo pesa 1.918.181.888 parámetros (unos 1,92B) según los pesos safetensors, con un repositorio de 3,9 GB. Soporta tipos de campo text, number, date, time, datetime, boolean, enum, object y list, devuelve `null` para valores ausentes y fechas en ISO 8601. Está etiquetado como "system-1", lo que sugiere una inferencia directa y rápida, sin cadenas de razonamiento largas, algo adecuado para pipelines de extracción de alto volumen.

Su relevancia actual radica en que compite en la franja de 2B con modelos mucho mayores en tareas de extracción documental: en SROIE 2019 alcanza un 92,6% de campos correctos frente al 89,3% de un modelo de 9B según la model card. Es un modelo en inglés, con licencia lfm1.0, y se distribuye con un runtime propio (`reflex_runtime`) que abstrae el despliegue sobre vLLM o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3-VL), fine-tuning de LiquidAI/LFM3-VL-2B |
| Parametros totales | 1.918.181.888 (~1,92B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

Reflex-2B es un fine-tuning supervisado sobre LiquidAI/LFM3-VL-2B, un modelo de la familia LFM3 con capacidad de visión y lenguaje (pipeline image-text-to-text). La model card no detalla la arquitectura interna del backbone (si usa atención lineal, híbrida u otros mecanismos propios de LFM), ni el volumen de tokens de entrenamiento, ni la composición del dataset. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineamiento. Lo que sí se indica es la etiqueta "system-1", que describe el modo de operación: respuestas directas en un solo paso, sin razonamiento extendido.

La innovación práctica del modelo está en su interfaz de extracción: el usuario define un esquema de campos con tipos y descripciones, y el runtime construye la petición y valida la salida JSON. El runtime `reflex_runtime` gestiona PDFs con capa de texto (lectura como texto) y páginas escaneadas (lectura como imagen), permite forzar el modo con `mode="image"` o `mode="text"`, acepta listas de imágenes como páginas ordenadas y expone `result.answer`, `result.confidence` (por valor) y `result.pages` (página de origen de cada valor). También admite `reference_date` para resolver fechas relativas como "next Friday". El despliegue recomendado es vLLM con `--trust-remote-code`, y existe un backend alternativo basado en transformers con xgrammar para generación restringida por gramática.

## Capacidades

- Extracción de datos estructurados a JSON con esquema definido por el usuario y tipos tipados (text, number, date, time, datetime, boolean, enum, object, list).
- Procesamiento de documentos: facturas, recibos, órdenes de compra, contratos, correos electrónicos, estados de cuenta y documentos manuscritos.
- Comprensión de imágenes: fotos de teléfono, escaneos y capturas de pantalla.
- Procesamiento de PDF multipágina con tablas largas, agregando filas de todas las páginas en orden.
- Respuesta a preguntas sobre una página mediante descripciones de campo formuladas como preguntas.
- Clasificación y decisiones mediante campos de tipo enum y boolean (por ejemplo, tipo de contrato o si se renueva automáticamente).
- Resolución de fechas relativas con `reference_date`.
- Salida con valores ausentes como `null` y fechas en ISO 8601.
- Soporte de texto plano además de imagen (correos, contratos en texto).
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible; el modelo se presenta explícitamente como "system-1".
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma, aunque el ejemplo de la model card extrae un nombre de tienda en japonés ("ニトリ") de una imagen.

## Casos de uso

- Automatización de cuentas por pagar: extraer número de factura, proveedor, fecha, importe, moneda y estado de pago de facturas en PDF o foto, devolviendo JSON tipado que se inserta directamente en el ERP sin parsing adicional.
- Digitalización de tickets de gastos: procesar fotos de recibos de empleados y obtener comercio, fecha y total con `result.confidence` para marcar casos dudosos a revisión manual.
- Procesamiento de estados de cuenta multipágina: definir un campo `transactions` de tipo lista de objetos y obtener todas las filas de todas las páginas en orden, usando `result.pages` para trazabilidad.
- Clasificación de contratos: usar campos enum y boolean para determinar tipo de contrato, renovación automática, periodo de preaviso y ley aplicable, alimentando un sistema de gestión contractual.
- Extracción de datos de correos: convertir correos en texto plano en campos estructurados (fecha de evento, presupuesto, asistentes, contacto) con resolución de fechas relativas mediante `reference_date`.
- Enriquecimiento de formularios desde capturas de pantalla: extraer identificadores de pedido, fechas de entrega y recuentos de artículos de capturas de aplicaciones o portales.
- Preguntas puntuales sobre documentos: usar descripciones de campo como preguntas ("¿cuál es el nombre de la universidad?", "¿está firmada la carta?") para obtener respuestas booleanas o de texto sin construir un esquema completo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Reflex-2B | Clairic Flash 9B |
|---|---|---|---|
| SROIE 2019 test (240 recibos) | Campos correctos | 92,6% | 89,3% |
| DocVQA validation (500 preguntas) | ANLS | 0,933 | 0,920 |

Según la model card, ambos modelos se ejecutaron sobre los mismos documentos con el mismo scorer. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,92B parámetros en precisión nativa (bf16/fp16) se requieren aproximadamente 4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 6 y 10 GB según longitud de contexto y lote. En cuantización de 8 bits cabría en torno a 2-3 GB de pesos; en 4 bits, alrededor de 1-1,5 GB. Estas estimaciones son orientativas: la model card no publica cifras oficiales.
- GPU recomendadas: A100 o H100 para despliegues por lotes con vLLM y documentos largos; L40S o similares para producción de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, RTX 4080, RTX 3090 y GPUs con 8 GB o más en bf16; en cuantización de 4 bits podría caber en GPUs de 6-8 GB, aunque no se ofrecen pesos cuantizados en el repositorio.
- Opciones de despliegue: vLLM (recomendado, con `--trust-remote-code --max-model-len 16384`), transformers con el backend HFBackend de `reflex_runtime` (requiere torch, transformers y xgrammar). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que vLLM es más rápido para lotes y documentos largos, y transformers más simple para pruebas rápidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SROIE (campos correctos) | DocVQA (ANLS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Reflex-2B | ~1,92B | no disponible (ejemplo con 16K) | 92,6% | 0,933 | lfm1.0 | Hugging Face |
| Clairic Flash 9B | 9B (según la model card) | no disponible | 89,3% | 0,920 | no disponible | no disponible |
| LiquidAI/LFM3-VL-2B | ~2B | no disponible | no disponible | no disponible | lfm1.0 | Hugging Face (modelo base) |

La comparativa disponible es limitada: la model card solo ofrece el contraste con Clairic Flash 9B, donde Reflex-2B supera a un modelo aproximadamente 4,7 veces mayor en ambas tareas. No se han publicado comparaciones con otros extractores documentales en la información disponible.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés; el rendimiento en documentos en castellano u otros idiomas no está documentado, aunque el ejemplo con texto japonés sugiere cierta tolerancia en la extracción literal.
- Alucinación: como todo modelo generativo, puede inventar valores en campos ausentes o mal legibles; la model card mitiga parcialmente esto con `null` para valores ausentes y `result.confidence` por valor, pero no garantiza corrección.
- Documentos manuscritos y fotos de baja calidad: se anuncian como soportados, pero no se publican métricas específicas de robustez ante ruido, rotación o iluminación deficiente.
- Contexto: la longitud máxima de contexto no está documentada; el ejemplo de vLLM usa 16K, y documentos multipágina muy largos podrían requerir troceado.
- Licencia lfm1.0: es una licencia "other" con nombre específico; conviene revisar el archivo LICENSE del repositorio antes de uso comercial, ya que puede imponer restricciones adicionales a las de una licencia open source estándar.
- Dependencia de código remoto: el despliegue con vLLM requiere `--trust-remote-code` y el modelo usa `custom_code`, lo que implica ejecutar código del autor; auditar antes de producción.
- Modo system-1: sin razonamiento multi-paso, tareas que requieran inferencia compleja sobre el documento (cálculos, agregaciones) pueden fallar aunque la extracción literal sea correcta.
- Madurez: 130 descargas y 2 likes en el momento de la consulta; ecosistema pequeño y poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gradients-ai-1/Reflex-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/gradients-ai-1/Reflex-2B/blob/main/LICENSE
- Runtime `reflex_runtime` (incluido en el repositorio, ruta `reflex_runtime/`): https://huggingface.co/gradients-ai-1/Reflex-2B/tree/main/reflex_runtime
- Documentación de vLLM: https://docs.vllm.ai
