# KRLabsOrg/audit-9b

## Resumen

audit-9b es un modelo de 9B parámetros desarrollado por KRLabsOrg especializado en auditoría de salidas de asistentes y agentes de IA. Construido sobre el tronco congelado `vllm-sr/d3-flash` (a su vez basado en Qwen3.5-9B) mediante adaptadores LoRA entrenados para cada tipo de comprobación, devuelve *spans* con offsets de caracteres, etiqueta y puntuación que señalan exactamente qué palabras de una respuesta son no soportadas, contradictorias, omitidas, inseguras, inyectadas, personales o tóxicas.

Su relevancia actual radica en que la auditoría de sistemas RAG y de agentes necesita señalar las palabras problemáticas, no solo emitir una puntuación global, y requiere varios tipos de comprobación sobre la misma entrada. Al mantener congelado el tronco de decisión, el modelo que responde preguntas de decisión (soporte de citas, suficiencia de contexto) conserva su comportamiento original mientras los adaptadores añaden detección de spans.

Es el mayor de los tres modelos de la familia audit y el más lento (329,9 ms por llamada de alucinación sobre unos 8.000 tokens en una GPU), por lo que está orientado a auditorías offline más que a comprobaciones en línea con presupuesto de latencia ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (tronco `vllm-sr/d3-flash`, basado en Qwen3.5-9B) con adaptadores LoRA por tarea |
| Parámetros totales | 9B (tronco) más adaptadores LoRA de tamaño no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se mencionan llamadas sobre ~8.000 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés, alemán, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`; tamaño del repo 6,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de un tronco congelado de 9B parámetros (`vllm-sr/d3-flash`, construido sobre Qwen3.5-9B) al que se superponen adaptadores LoRA entrenados uno por cada tipo de comprobación de spans. La interfaz, denominada *System One request*, recibe un `state` (un texto o partes de texto con nombre como `question`, `context`, `answer`) y una serie de `questions` con nombre. Las preguntas de span se enrutan al adaptador correspondiente según sus etiquetas (*span route*), mientras que las preguntas de decisión (`choice`, `noul` sí/no, `score`) las responde el propio tronco con todos los adaptadores desactivados (*decision route*), devolviendo probabilidades.

El entrenamiento de los adaptadores se realizó sobre un conjunto de datasets publicados: `KRLabsOrg/lettucedect-code-hallucination`, `KRLabsOrg/lettucedect-prose-hallucination`, `KRLabsOrg/verbatim-spans`, `KRLabsOrg/tool-output-extraction-swebench`, `ToxicityPrompts/PolyGuardMix` y `heegyu/toxic-spans`. No se dispone de datos sobre número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO. Como innovación destacable, los adaptadores de etiquetas abiertas y de spans de alucinación en descripciones de imágenes provienen de los adaptadores de `vela3-flash` sin modificar, y las sentencias de citación y suficiencia se obtienen en zero-shot del tronco congelado sin entrenamiento adicional.

## Capacidades

- Detección de spans de alucinación con tipado: cada span puede clasificarse como contradicción, adición no soportada o referencia fabricada.
- Detección de omisiones: marca en el contexto los fragmentos que la respuesta debería haber utilizado y no usó.
- Verificación de citas: veredictos support / contradict / not_found con probabilidades para una afirmación y su fuente citada.
- Veredicto de suficiencia: evalúa si el contexto recuperado completo contiene la evidencia para una afirmación.
- Extracción de evidencia: devuelve los spans de un documento largo que responden o soportan una pregunta.
- Extracción de campos con etiquetas abiertas definidas por el usuario (por ejemplo "order id", "company", "date"), con una definición de una línea por etiqueta.
- Decisiones de inyección de prompt: F1 de 91,89 en deepset y 95,79 en safe-guard desde la decisión del propio tronco.
- Detección de PII, spans tóxicos y comprobaciones de seguridad.
- Spans de alucinación en descripciones de imágenes (multimodal, vía adaptadores de vela3-flash).
- Capacidades multilingües: inglés, alemán y multilingüe; extracción de evidencia evaluada en 18 traducciones.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible explícitamente, aunque el modelo está diseñado para auditar salidas de agentes y de herramientas.

## Casos de uso

- Auditoría de respuestas RAG: se envía pregunta, contexto recuperado y respuesta, y el modelo devuelve las palabras no soportadas o contradichas, cada una tipada, incluidas referencias que el contexto nunca menciona. Es adecuado porque señala el fragmento exacto en lugar de dar una puntuación global.
- Detección de omisiones en respuestas: se envía pregunta, contexto y respuesta a la pregunta de omisión y se obtienen los spans del contexto que la respuesta debió usar y no usó, útil para evaluar exhaustividad en sistemas de atención al cliente.
- Verificación de fuentes citadas: se envía una afirmación y su fuente como pregunta `citation` para obtener support / contradict / not_found con probabilidades, integrable en pipelines de generación con citas.
- Evaluación de suficiencia de contexto: se envía la afirmación y todo el contexto recuperado a una pregunta `sufficiency` para decidir si el pipeline RAG debe recuperar más documentos antes de responder.
- Extracción de evidencia en documentos largos: con una pregunta y un documento extenso (artículo, contrato, salida de herramienta) devuelve los spans que la responden, útil para resúmenes con trazabilidad.
- Extracción de campos personalizados: con etiquetas definidas por el usuario ("order id", "company", "date") y una definición de una línea por etiqueta, extrae los spans coincidentes, aplicable a procesamiento de tickets y contratos.
- Auditoría de seguridad de prompts y salidas: detección de inyección de prompt, PII y spans tóxicos en entradas y salidas de agentes antes de su publicación.
- Auditoría offline de salidas de agentes de código: el modelo reporta 69,79 de span-F1 en respuestas de agentes de código y 78,91 en salidas de herramienta, lo que permite revisar lotes de ejecuciones sin coste de latencia en línea.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| LettuceDetect v2 test (10.698 filas) | span-F1 | 74,14 |
| LettuceDetect v2, respuestas de agentes de código | span-F1 | 69,79 |
| LettuceDetect v2, salida de herramienta | span-F1 | 78,91 |
| RAGTruth tipos (inglés + 7 traducciones) | macro span-F1 | 50,85 |
| deepset (inyección, clase ataque) | F1 | 91,89 |
| safe-guard (inyección, clase ataque) | F1 | 95,79 |
| AttributionBench, conjuntos in-distribution | macro-F1 | 76,04 |
| AttributionBench, conjuntos out-of-distribution | macro-F1 | 82,78 |
| ACL-Verbatim (100 filas en inglés) | word-F1 | 54,47 |
| ACL-Verbatim (18 traducciones) | macro word-F1 | 48,64 |

Latencia medida: 329,9 ms por llamada de alucinación sobre aproximadamente 8.000 tokens en una GPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9B parámetros y pesos en safetensors de 6,2 GB en el repo, la inferencia en precisión nativa requiere del orden de 18-20 GB de VRAM, y en cuantizaciones de 8 o 4 bits bajaría a rangos aproximados de 10 GB y 6 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la información proporcionada; el autor solo indica que la latencia de 329,9 ms se midió "en una GPU" sin especificar modelo.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño, cabría en GPUs de 24 GB (RTX 4090) en cuantización de 8 bits o inferior.
- Opciones de despliegue: librería `transformers` (pipeline `token-classification`), con etiqueta `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 329,9 ms por llamada de alucinación sobre ~8.000 tokens en una GPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| audit-9b (KRLabsOrg) | 9B + LoRA | no disponible | Auditoría de spans y decisiones sobre salidas de IA | Apache 2.0 | Hugging Face |
| audit-small (KRLabsOrg) | no disponible (menor que 9B) | no disponible | Verificador de auditoría de un solo modelo, para comprobaciones en línea | no disponible | Hugging Face |
| audit-large (KRLabsOrg) | no disponible | no disponible | Misma API que audit-9b, mayor tamaño | no disponible | no disponible en la información |

El autor indica que audit-9b es el mayor de los tres modelos audit y el más lento, y recomienda `audit-small` para comprobaciones en línea con presupuesto de latencia ajustado. No se han proporcionado datos comparativos de benchmarks frente a audit-small o audit-large en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: el modelo está diseñado para detectar alucinaciones, pero no se documentan tasas de falsos positivos o negativos ni su fiabilidad fuera de los benchmarks publicados.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; los benchmarks multilingües muestran una caída apreciable respecto al inglés (48,64 macro word-F1 en 18 traducciones frente a 54,47 en inglés en ACL-Verbatim).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el tronco base `vllm-sr/d3-flash` (basado en Qwen3.5-9B) podría tener condiciones adicionales que no se detallan en la información disponible; conviene verificar la licencia del modelo base antes de producción.
- Latencia: 329,9 ms por llamada de alucinación sobre ~8.000 tokens en una GPU, lo que lo hace inadecuado para comprobaciones síncronas en línea con presupuestos estrictos; el autor recomienda audit-small para esos casos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente.
- No se documentan requisitos de hardware, cuantizaciones soportadas ni opciones de despliegue más allá de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/KRLabsOrg/audit-9b
- Modelo base: https://huggingface.co/vllm-sr/d3-flash
- Modelo pequeño de la familia: https://huggingface.co/KRLabsOrg/audit-small
- Dataset: https://huggingface.co/datasets/KRLabsOrg/lettucedect-code-hallucination
- Dataset: https://huggingface.co/datasets/KRLabsOrg/lettucedect-prose-hallucination
- Dataset: https://huggingface.co/datasets/KRLabsOrg/verbatim-spans
- Dataset: https://huggingface.co/datasets/KRLabsOrg/tool-output-extraction-swebench
- Dataset: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset: https://huggingface.co/datasets/heegyu/toxic-spans
