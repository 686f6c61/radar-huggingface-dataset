# Humanlearning/krypton

## Resumen

Krypton es un modelo de extracción de información estructurada desarrollado por Humanlearning, un fine-tune del modelo base Qwen/Qwen3.5-4B. Su propósito es convertir documentos, texto OCR y transcripciones en JSON tipado que cumpla con un JSON Schema proporcionado por el usuario, lo que lo sitúa como una herramienta especializada para pipelines de extracción de datos en producción. El checkpoint se publicó como entrega independiente para el Interfaze System One Extraction Challenge.

El modelo cuenta con 4.539.265.536 parámetros almacenados en precisión BF16 y una ventana de contexto configurada de 262.144 tokens, aunque el propio autor advierte que la precisión a lo largo de toda esa ventana no está verificada. La arquitectura subyacente es la del transformer Qwen3.5-4B, adaptada mediante entrenamiento supervisado y alineación con los estados ocultos del propio estudiante, además de una pasada de GRPO orientada a la validez de esquema y al F1 por campo tipado.

Su relevancia actual radica en que aborda un problema concreto y muy demandado: la extracción fiable de campos tipados desde texto no estructurado con salida JSON validable. Frente a modelos generalistas, Krypton está ajustado específicamente para respetar esquemas y devolver respuestas directas, con la etiqueta `enable_thinking` disponible pero desactivada por defecto en la plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B) |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (configurada; precisión no verificada en toda la ventana) |
| Tipos de cuantización | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 9,1 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Dataset de entrenamiento | interfaze-ai/system-one-extraction |

## Arquitectura y entrenamiento

Krypton parte del transformer Qwen3.5-4B y se adapta mediante un proceso en varias fases. Primero se realizó un ajuste supervisado de extracción sobre 104 documentos del conjunto de práctica del organizador del reto. En paralelo, se aplicó una alineación a los estados ocultos del propio estudiante mientras se reproducían razonamientos procedentes de Qwen3.5-9B; esta alineación seleccionó 751 campos de entrenamiento mediante comprobaciones de respuesta exacta y de siguiente token. Posteriormente se ejecutó una única pasada de GRPO que muestreó cuatro respuestas sobre cada uno de 30 documentos de entrenamiento equilibrados, realizando 25 actualizaciones guiadas por F1 de campo tipado y validez de esquema. Los adaptadores resultantes se fusionaron en el checkpoint final.

El modelo se distribuye como checkpoint independiente en BF16, con los pesos del lenguaje post-entrenados, la configuración del modelo y del tokenizador reserializadas, y una plantilla de chat cuyo comportamiento por defecto es la respuesta directa (sin razonamiento explícito salvo que se active `enable_thinking`). Los ficheros del procesador y la licencia originales se conservan. No se dispone de información sobre el volumen total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de los 104 documentos citados.

## Capacidades

- Extracción de JSON tipado a partir de documentos, texto OCR y transcripciones, respetando un JSON Schema proporcionado en la petición.
- Generación de texto y respuestas conversacionales en formato chat (pipeline text-generation).
- Salida estructurada con validación de esquema: el modelo está entrenado para devolver solo JSON cuando así se le indica.
- Soporte de modo de razonamiento opcional mediante la etiqueta `enable_thinking` en la plantilla de chat; por defecto responde de forma directa.
- Extracción de campos tipados (enteros, objetos, arrays) con validación mediante F1 por campo.
- Capacidad multilingüe: no disponible; solo se declara inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o agente multi-paso: no disponibles; solo se evaluaron entradas de texto.

## Casos de uso

- Extracción de datos de facturas y albaranes: se envía el texto OCR del documento junto con un esquema de campos (importe, fecha, número de referencia) y el modelo devuelve JSON tipado listo para insertar en una base de datos, gracias a su ajuste específico en extracción con validez de esquema.
- Procesamiento de transcripciones de reuniones: a partir del texto de una transcripción se pueden extraer acuerdos, asistentes y fechas en un esquema definido; el autor advierte que las transcripciones largas pueden producir valores incorrectos, por lo que conviene validar la salida.
- Enriquecimiento de tickets de soporte: extraer categoría, prioridad, producto y resumen desde el texto libre de un ticket hacia un JSON Schema, integrándolo en un pipeline de clasificación y enrutado.
- Digitalización de formularios y documentos administrativos: convertir texto OCR en campos estructurados validables, con la ventaja de que el modelo respeta el esquema y permite rechazar salidas inválidas en la capa de validación.
- Extracción de entidades en pipelines ETL: usar el modelo como paso de normalización entre fuentes no estructuradas y almacenes de datos, con temperatura cero para maximizar la determinación de la salida.
- Procesamiento por lotes de documentos con contexto largo: la ventana configurada de 262.144 tokens permite enviar documentos extensos en una sola petición, aunque la precisión en ventanas muy largas no está verificada y debe comprobarse empíricamente.
- Servicio de extracción vía API compatible con OpenAI: desplegado con vLLM, puede exponerse como endpoint compatible con el cliente de OpenAI y consumirse desde aplicaciones existentes sin cambios de integración.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| SOB v6 público (150 casos: 50 texto, 50 OCR, 50 transcripciones) | 42,25 % de precisión exacta media por campo |
| Esquemas válidos superados | 108 de 150 |
| Decodificación restringida | No utilizada (el prompt solicitaba JSON sin constrained decoding) |

Los resultados proceden de la model card y se obtuvieron sin decodificación restringida. El autor indica que esta muestra pública se reutilizó para la selección del modelo y que no se usaron tareas SOB para el entrenamiento. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,1 GB solo para pesos, más memoria para KV cache y overhead; en la práctica se recomienda al menos 16-24 GB para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más en BF16; con cuantización a 8 o 4 bits cabría en GPUs de 12-16 GB, aunque el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: vLLM 0.24.0 o compatible (recomendado por el autor, con `vllm serve Humanlearning/krypton`); al ser un modelo transformers con safetensors, también es desplegable mediante TGI u otras pilas compatibles, si bien no se documentan recetas para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krypton (Humanlearning) | 4,54 B | 262.144 | Extracción JSON tipada con esquema | Apache 2.0 | Hugging Face (transformers, vLLM) |
| Qwen3.5-4B (base) | ~4 B | no disponible | Modelo generalista de texto | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | ~9 B | no disponible | Modelo generalista de texto | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en extracción estructurada no está disponible en la información proporcionada. Frente a su modelo base, Krypton añade el ajuste específico para extracción con validez de esquema y una plantilla de respuesta directa, a costa de un rendimiento generalista potencialmente menor.

## Limitaciones y advertencias

- Precisión limitada: 42,25 % de exactitud media por campo y 108 de 150 esquemas válidos en la evaluación pública, lo que exige validación de salidas antes de su uso en producción.
- El propio autor advierte que transcripciones largas de reuniones, aritmética y arrays complejos pueden producir valores incorrectos o JSON inválido.
- La precisión a lo largo de toda la ventana de 262.144 tokens no está verificada.
- Solo se evaluaron entradas de texto; no hay evidencia sobre otros formatos de entrada.
- Idioma: únicamente se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en campos no presentes en el documento fuente; se recomienda validación contra el esquema y comprobaciones de consistencia.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-4B, podría heredar los sesgos del modelo base, no documentados aquí.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de copyright corresponde a Alibaba Cloud (2026) y se deben conservar los ficheros de licencia y procesador originales.
- El modelo está pensado para extracción con temperatura cero; otros usos generativos no están validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Humanlearning/krypton
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Reto Interfaze System One Extraction: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Licencia Apache 2.0: https://huggingface.co/Humanlearning/krypton/blob/main/LICENSE
