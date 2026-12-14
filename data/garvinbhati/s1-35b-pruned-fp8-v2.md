# GarvinBhati/s1-35b-pruned-fp8-v2

## Resumen

S1 Pruned · FP8 v2 es un checkpoint derivado de Qwen/Qwen3.5-35B-A3B, publicado por el usuario GarvinBhati, especializado en extracción de información estructurada a partir de texto (OCR y transcripciones) y con salida en JSON validada contra un esquema. El modelo base es un MoE de Qwen; tras el podado, el checkpoint entregado tiene 8.974.758.528 parámetros distribuidos en 40 capas, muy por debajo de los 35B que da nombre al repositorio original. Está cuantizado en FP8 por bloques de 128 × 128, con algunos componentes en BF16.

El modelo se construyó para la System One Extraction Challenge celebrada en Bengaluru el 13 de diciembre de 2026, y su caso de uso declarado es concreto: se le entrega un texto fuente, una pregunta específica y un esquema JSON con los campos a devolver, y responde únicamente con el objeto JSON. No procesa imágenes ni audio; para escaneos o grabaciones hay que aportar el texto OCR o la transcripción correspondiente.

Su relevancia práctica reside en la combinación de tres factores: un contexto configurable de hasta 262.144 tokens (incluyendo la respuesta, sujeto a la memoria del servidor), una arquitectura MoE podada que reduce el coste de inferencia frente al modelo original y una integración directa con el modo de salidas estructuradas de vLLM. La decodificación viene con el modo de razonamiento desactivado por defecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) podada; 8 de 52 expertos enrutados por token en cada capa, más un experto compartido; 40 capas |
| Parámetros totales | 8.974.758.528 |
| Parámetros activos | No disponible (la model card no indica el número de parámetros activos por token tras el podado) |
| Longitud de contexto | Hasta 262.144 tokens incluyendo la respuesta, sujeto a la memoria del servidor |
| Tipos de cuantización | FP8 con cuantización por bloques de 128 × 128; componentes seleccionados en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-35B-A3B, un transformer con mezcla de expertos. La variante publicada aplica un podado que reduce el número de expertos enrutados a 8 de 52 por token y capa, manteniendo además un experto compartido, y conserva 40 capas. El resultado son 8.974.758.528 parámetros totales, frente a los 35B del modelo de origen. La cuantización es FP8 por bloques de 128 × 128, con determinados componentes en BF16, lo que reduce el tamaño del repositorio hasta unos 10 GB.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO tras el podado. El ajuste declarado se orienta a extracción de campos desde texto OCR y transcripciones, con salida constreñida a un esquema JSON. El modo de razonamiento (etiquetas think) está desactivado por defecto y se controla mediante el parámetro `enable_thinking` del chat template.

## Capacidades

- Extracción de información estructurada: recibe texto fuente, una pregunta y un esquema JSON, y devuelve un objeto JSON conforme al esquema.
- Salida JSON forzada mediante el modo `json_schema` de `response_format` en la API compatible con OpenAI de vLLM.
- Procesamiento de contexto largo: configurable hasta 262.144 tokens, útil para documentos OCR extensos y transcripciones de reuniones.
- Generación de texto conversacional en formato chat multi-turno.
- Soporte de decodificación con y sin modo de razonamiento (thinking desactivado por defecto).
- Integración con vLLM y con su sistema de salidas estructuradas.
- No dispone de capacidades de visión ni de audio: la entrada es siempre texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Extracción de campos de facturas y albarranes digitalizados: se aporta el texto OCR junto con un esquema que defina `invoice_id`, `amount_due` y `fecha`, y el modelo devuelve el JSON listo para insertar en el ERP. Adecuado por su modo de salida estructurada y su tolerancia a correcciones dentro del propio documento, como importes rectificados.
- Procesamiento de correos de atención al cliente: con un esquema que fije categoría, prioridad, número de pedido y sentimiento, el modelo clasifica y estructura cada correo entrante en un pipeline de tickets, aprovechando la ventana de contexto para hilos completos.
- Transcripción de reuniones a actas estructuradas: a partir del transcript, un esquema con asistentes, decisiones, acciones y responsables permite generar actas legibles por máquina; la ventana de 262.144 tokens cubre reuniones largas sin truncar.
- Enriquecimiento de currículos y candidaturas: dado el texto de un CV, un esquema con formación, experiencia, tecnologías y años por puesto produce registros homogéneos para bases de datos de selección.
- Digitalización de contratos y pólizas: extracción de partes, fechas de vigencia, importes y cláusulas clave desde el texto OCR de documentos legales, con validación contra el esquema antes de persistir en el sistema documental.
- Extracción de datos de informes financieros: a partir de memorias anuales en texto, un esquema con magnitudes por ejercicio y moneda permite poblar series temporales de forma automatizada.
- Normalización de registros clínicos: desde notas médicas transcritas, un esquema con diagnósticos, medicación y dosis facilita la carga en sistemas de historia clínica electrónica, siempre con revisión humana por el riesgo de valores erróneos.

## Benchmarks y rendimiento

Evaluación sobre los 130 ejemplos públicos de práctica del desafío (30 correos, 70 documentos OCR y 30 transcripciones), con una NVIDIA RTX PRO 6000, una petición a la vez, restricciones de esquema JSON, temperatura 0 y límite de 2.048 tokens de respuesta:

| Métrica | Valor |
|---|---|
| Estimación global | 75,32 % |
| Precisión de valores | 65,4 % |
| Correos (texto) | 84,2 % |
| OCR | 66,8 % |
| Transcripciones | 45,3 % |
| Latencia media | 0,82 s |
| Respuestas que alcanzaron el límite de tokens | 1/130 |

El conjunto público se usó para la selección del modelo y su distribución de longitudes difiere de la evaluación privada, por lo que los tiempos de práctica no predicen la latencia con el contexto completo. No se reporta aquí resultado alguno sobre el conjunto privado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa unos 10 GB en FP8, de modo que hacen falta al menos 12-16 GB de VRAM para cargar los pesos, más memoria para caché KV; con contexto de 262.144 tokens el requisito crece de forma significativa y depende del servidor.
- GPU recomendadas: NVIDIA RTX PRO 6000 (la usada en la evaluación), A100, H100 y GPUs profesionales con soporte de FP8. La model card no certifica otras.
- GPU de consumo: no hay confirmación de que quepa en GPUs de consumo; el soporte de FP8 y del formato del modelo depende del build de vLLM y de la GPU, y la model card exige un build de vLLM que soporte Qwen3.5 MoE y el formato FP8 del checkpoint.
- Despliegue: vLLM con `vllm serve`, arrancando con `--max-model-len` ajustado a la memoria disponible (el ejemplo usa 32.768). No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 0,82 s de latencia media por petición en la evaluación descrita, con una sola petición concurrente y respuestas de hasta 2.048 tokens; no se aportan datos de throughput agregado ni de latencia a contexto completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| S1 Pruned · FP8 v2 | 8.974.758.528 (MoE podada) | Hasta 262.144 tokens | Apache 2.0 | Extracción JSON sobre texto OCR y transcripciones |
| Qwen/Qwen3.5-35B-A3B (base) | 35B (MoE) | No disponible | No disponible | Modelo generalista de Qwen |
| Alternativas de extracción estructurada de tamaño comparable | No disponible | No disponible | No disponible | No disponible |

La model card no ofrece comparaciones con otros modelos de extracción, y no se dispone de datos verificables para establecer una comparativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El esquema JSON garantiza la estructura, no la corrección de los valores: importes, fechas e identificadores deben contrastarse con la fuente.
- En transcripciones largas hay que revisar la atribución de hablantes y los elementos omitidos; la precisión en transcripciones es la más baja de la evaluación (45,3 %).
- Si una respuesta termina en el límite de tokens, debe considerarse incompleta.
- La latencia medida (0,82 s) corresponde a una sola petición concurrente y a longitudes cortas; no es extrapolable al contexto completo ni a cargas concurrentes.
- El conjunto de práctica se usó para seleccionar el modelo, por lo que sus cifras están potencialmente sobreajustadas a esa distribución.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de extracción.
- Requiere un build de vLLM que soporte Qwen3.5 MoE y el formato FP8 del checkpoint; no se documentan otras rutas de despliegue.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- System One Extraction Challenge: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Dataset de práctica: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Documentación de salidas estructuradas de vLLM: https://docs.vllm.ai/en/latest/features/structured_outputs/
- Variante v3 del autor (con resultados del desafío): https://huggingface.co/GarvinBhati/s1-35b-pruned-fp8-v3#challenge-results
