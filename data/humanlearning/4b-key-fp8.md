# Humanlearning/4b-key-fp8

## Resumen

4b-key-fp8 es un checkpoint cuantizado en FP8 dinámico del modelo Qwen3-4B-Instruct-2507, publicado por el usuario Humanlearning para participar en el Interfaze System One Extraction Challenge. Su propósito es especializado y acotado: extraer JSON tipado (structured output) a partir de documentos, texto OCR y transcripciones, guiado por un JSON Schema y unas instrucciones de extracción proporcionadas en el prompt. No es un modelo de propósito general, sino un ajuste destilado específicamente para una tarea de extracción de información.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507 (4.411.424.256 parámetros según los pesos en safetensors; la model card cita 4.022.468.096, una discrepancia que conviene verificar antes de desplegar) y se ha comprimido con cuantización FP8 dinámica mediante llmcompressor, con un contexto configurado de hasta 262.144 tokens. La destilación combinó objetivos supervisados de extracción estructurada con alineamiento de representaciones ocultas (denominado "Plato Key") contra anclas de Kimi K3.1 Pro.

Su relevancia es doble: por un lado, demuestra un patrón de ajuste fino muy económico (solo 104 documentos de entrenamiento) para una tarea industrial concreta; por otro, ofrece un formato de pesos FP8 listo para servir con vLLM 0.24.0 o servidores compatibles con la API de OpenAI, lo que facilita su integración en pipelines de extracción de datos. La licencia Apache 2.0 y su tamaño contenido lo hacen atractivo para despliegues en producción con requisitos de coste bajos, siempre que se asuma su naturaleza de modelo de tarea única y su soporte declarado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507), cuantizado en FP8 dinámico |
| Parametros totales | 4.411.424.256 (safetensors); la model card indica 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens configurados |
| Tipos de cuantizacion | FP8 dinámico (llmcompressor); formato compressed-tensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,2 GB), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B-Instruct-2507, un modelo instructivo de la familia Qwen3 con atención estándar y ventana de contexto nativa amplia; el checkpoint declara una configuración de hasta 262.144 tokens de contexto. Sobre esa base se aplicó una destilación que combina dos señales: objetivos supervisados de extracción estructurada (pares documento–JSON tipado) y un alineamiento de representaciones ocultas en el espacio latente ("Plato Key") contra anclas generadas por Kimi K3.1 Pro. Posteriormente, los pesos se comprimieron con cuantización FP8 dinámica mediante llmcompressor, dando lugar a un checkpoint fusionado y autónomo.

El corpus de entrenamiento se limita estrictamente a los 104 documentos de entrenamiento del dataset interfaze-ai/system-one-extraction, sin usar filas de evaluación ni de entrenamiento del benchmark SOB, según declara el autor. Esta restricción busca evitar contaminación del benchmark y mantener la elegibilidad en el reto. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset más allá de esos 104 documentos, ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Extracción de información estructurada: genera JSON tipado conforme a un JSON Schema proporcionado en el prompt, a partir de documentos, texto OCR y transcripciones.
- Salida estructurada condicionada por esquema: el formato de salida se guía mediante instrucciones y esquema, pensado para ejecutarse a temperatura 0.
- Generación de texto instructivo: conserva las capacidades conversacionales básicas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a una tarea de extracción de un solo paso.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio; el foco es la extracción estructurada.
- Integración con servidores compatibles con OpenAI: etiqueta endpoints_compatible y text-generation-inference.

## Casos de uso

- Extracción de campos de facturas y albaranes: se envía el texto OCR del documento junto con un JSON Schema que defina campos como número de factura, fecha, importe y proveedor; el modelo devuelve el JSON tipado a temperatura 0, lo que encaja en un pipeline de contabilidad automatizada.
- Procesamiento de contratos y pólizas: con su ventana de contexto de hasta 262.144 tokens, puede ingerir documentos largos completos y extraer cláusulas, partes y fechas según un esquema predefinido, reduciendo la necesidad de trocear el texto.
- Digitalización de transcripciones de reuniones o llamadas: a partir de la transcripción, extrae entidades, acuerdos y tareas en formato JSON para alimentar sistemas de gestión (CRM, ticketing).
- Enriquecimiento de datos en pipelines ETL: como paso de normalización, convierte texto libre heterogéneo en registros estructurados conformes a un esquema, integrándose vía API compatible con OpenAI en orquestadores de datos.
- Extracción de metadatos documentales para motores de búsqueda: genera campos estructurados (autor, fecha, tipo de documento, temas) que se indexan junto al texto original para mejorar la recuperación.
- Prototipado rápido de tareas de extracción en entornos con recursos limitados: su tamaño de 4B parámetros en FP8 permite desplegarlo en una sola GPU y validar esquemas y prompts antes de escalar a modelos mayores.
- Automatización de formularios a partir de correos: extrae los campos de un formulario embebido en el cuerpo de un correo y los devuelve como JSON listo para insertar en base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de extracción estructurada, y tampoco se aportan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8, los pesos ocupan aproximadamente 4,4 GB (4.411.424.256 parámetros a 1 byte por parámetro); con overhead de activaciones y caché KV, se recomienda al menos 8-12 GB de VRAM para contextos moderados.
- GPU recomendadas: H100, A100 (80 GB) o L40S para despliegues de producción con contextos largos; GPU consumer como RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes para contextos cortos y medianos.
- Cabe en GPU consumer: sí, en tarjetas con 12-16 GB o más de VRAM, siempre que el contexto configurado no sea extremo (262.144 tokens exigirían mucha más memoria por la caché KV).
- Opciones de despliegue: vLLM 0.24.0 o superior (recomendado por el autor), servidores compatibles con la API de OpenAI, text-generation-inference; llama.cpp y Ollama no están confirmados para este formato FP8 compressed-tensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4b-key-fp8 | ~4,4B (FP8) | hasta 262.144 tokens | Extracción JSON estructurada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | amplio (familia Qwen3) | Propósito general instructivo | Apache 2.0 | Hugging Face |
| Modelos de extracción estructurada de propósito general | no disponible | no disponible | Extracción/structured output | variable | no disponible |

La comparación más directa es con su modelo base, Qwen3-4B-Instruct-2507: 4b-key-fp8 añade especialización en extracción guiada por esquema y compresión FP8, a costa de perder generalidad y de limitarse al inglés. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: está ajustado para extracción de JSON tipado; su comportamiento fuera de ese dominio no está garantizado y puede degradarse respecto al modelo base.
- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está validado.
- Riesgo de alucinación: como todo modelo generativo, puede inventar valores ausentes en el documento; conviene validar la salida contra el JSON Schema y aplicar comprobaciones posteriores.
- Discrepancia en el recuento de parámetros: los safetensors indican 4.411.424.256 parámetros frente a los 4.022.468.096 de la model card; verificar antes de dimensionar el despliegue.
- Corpus de entrenamiento muy reducido (104 documentos): la cobertura de dominios y formatos puede ser limitada, con riesgo de sobreajuste a los tipos de documento del dataset.
- Contexto configurado de 262.144 tokens: aunque esté configurado, el rendimiento efectivo en contextos muy largos no está documentado y la memoria necesaria crece con la caché KV.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del dataset de entrenamiento y del modelo base para confirmar compatibilidad.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado recientemente; no hay evidencia de uso en producción ni de validación independiente.
- El autor declara haber evitado filas del benchmark SOB, pero no se aportan métricas que permitan verificar el rendimiento real en la tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Humanlearning/4b-key-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Reto Interfaze System One Extraction: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
