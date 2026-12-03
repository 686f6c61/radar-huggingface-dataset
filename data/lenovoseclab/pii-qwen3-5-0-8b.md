# lenovoseclab/pii-qwen3.5-0.8b

## Resumen

pii-qwen3.5-0.8b es un modelo de lenguaje especializado en la desensibilización de información personal identificable (PII) en textos en chino. Lo desarrolla lenovoseclab mediante un ajuste fino supervisado de todos los parámetros sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer de 852.985.920 parámetros (aproximadamente 0,85 mil millones). Su propósito es reescribir un texto de entrada sustituyendo los datos personales por marcadores estructurados del tipo `[etiqueta_secuencia]`, preservando intactos el resto de caracteres: puntuación, espacios, saltos de línea y números no personales.

El modelo aborda un problema concreto de privacidad: el filtrado de datos personales en flujos de texto antes de que salgan del dispositivo o se procesen en sistemas externos. A diferencia de los enfoques de etiquetado de secuencias, aquí la tarea es una reescritura completa del texto, de modo que el llamador recibe el documento entero ya desensibilizado y puede reconstruirlo después mediante un mapa de marcadores. Está pensado para inferencia local en el borde (end-side), con pesos en bfloat16 de unos 1,6 GB.

Es relevante por su relación rendimiento/tamaño: con menos de mil millones de parámetros obtiene una tasa de falsos enmascaramientos del 0,6 % en un conjunto de validación externo en chino, muy por debajo de alternativas mayores. El contexto máximo y los detalles de entrenamiento no se especifican en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 852.985.920 (aproximadamente 0,85 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante supervisión completa de todos los parámetros (full-parameter SFT) para una tarea de reescritura de texto con preservación de formato. La salida no es una secuencia de etiquetas, sino el texto completo con los datos personales sustituidos por marcadores `[etiqueta_secuencia]`; los valores repetidos reutilizan el mismo marcador para permitir la reasignación posterior.

El entrenamiento cubre ocho categorías de PII: nombre de persona, número de cuenta o documento, teléfono, dirección, fecha personal, secreto (contraseñas, códigos, claves de API), correo electrónico y URL personal. El prompt de sistema empleado en el entrenamiento debe reproducirse literalmente en inferencia, y la decodificación debe ser greedy. La plantilla de conversación añade por defecto un bloque de etiquetas think vacío, alineado con el entrenamiento; el modo de razonamiento no debe activarse. No se detallan el volumen de tokens de entrenamiento ni la composición del dataset más allá de que la evaluación externa procede de una fuente distinta a la de entrenamiento. El modelo requiere `transformers>=5.21`.

## Capacidades

- Desensibilización de PII en chino: reescritura del texto completo con sustitución por marcadores estructurados de ocho categorías.
- Preservación estricta del formato: mantiene puntuación, espacios, saltos de línea y números no personales (pedidos, envíos, facturas, vuelos, líneas de atención oficiales, enlaces institucionales).
- Consistencia de marcadores: un mismo valor repetido reutiliza el mismo marcador, lo que facilita la reasignación mediante un mapa.
- Manejo de negativos: si el texto no contiene información personal, devuelve el texto original sin cambios.
- Generación de texto conversacional en chino (heredada del modelo base).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Desensibilización en el borde (edge): integración en aplicaciones de escritorio o móviles que procesan texto en chino localmente, sin enviar datos a servidores externos, gracias a su tamaño de 1,6 GB en bfloat16.
- Cumplimiento normativo previo al registro: filtrado de PII en registros de aplicaciones antes de almacenarlos o exportarlos a sistemas de analítica, con una tasa de falsos enmascaramientos del 0,6 % que reduce la pérdida de información no sensible.
- Preparación de conjuntos de datos: anonimización de corpus en chino para entrenamiento o publicación, conservando la estructura del texto y los identificadores no personales.
- Enmascarado previo a la inferencia con LLM: paso de saneamiento antes de enviar prompts a modelos de terceros, sustituyendo datos personales por marcadores reasignables después.
- Gestión de tickets de soporte: desensibilización de conversaciones y correos de atención al cliente en chino antes de su revisión o archivado, manteniendo números de pedido y de ticket intactos.
- Procesamiento por lotes de documentos: reescritura masiva de contratos, formularios o currículos en chino con marcadores consistentes; el modelo reporta un rendimiento de 2,78 documentos/s con batch=16 en NVIDIA GB10.
- Reasignación reversible: uso del mapa de marcadores para restaurar los valores originales tras el procesamiento en un entorno controlado, útil en flujos de auditoría.

## Benchmarks y rendimiento

Evaluación externa sobre 500 muestras aleatorias (seed=42, 30 negativas) del conjunto de validación en chino de ai4privacy `pii-masking-300k`, con 2.353 spans gold. Las métricas se calculan sobre spans alineados al texto original; exact exige coincidencia de categoría y límites de caracteres, overlap exige al menos un carácter de solapamiento. La tasa de falso enmascaramiento es la proporción de caracteres enmascarados que no solapan con ningún span gold (menor es mejor).

| Sistema | F1 (overlap) | P (exact) | R (exact) | F1 (exact) | Falso enmascaramiento |
|---|---|---|---|---|---|
| OpenAI_pfilter | 0,765 | 0,396 | 0,366 | 0,381 | 24,0 % |
| MemPrivacy-4B | 0,761 | 0,762 | 0,542 | 0,633 | 13,8 % |
| sft-0.8b (este modelo) | 0,645 | 0,710 | 0,437 | 0,541 | 0,6 % |
| sft-2b | 0,773 | 0,761 | 0,581 | 0,659 | 1,8 % |

Latencia medida en NVIDIA GB10 (memoria unificada de 119 GB), bfloat16, con un servicio vLLM inactivo residente en la GPU; 50 muestras de 157 caracteres de media.

| Sistema | Arranque en frío | Media en serie | p50 | p95 | Rendimiento por lotes |
|---|---|---|---|---|---|
| OpenAI_pfilter | 13,8 s | 228 ms | 226 ms | 324 ms | 3,2 por s (una a una) |
| MemPrivacy-4B | servicio residente, arranque de proceso unos 90 s | 7.510 ms | 6.824 ms | 14.430 ms | 1,28 por s (12 concurrentes) |
| sft-0.8b (este modelo) | 6,8 s | 1.406 ms | 1.160 ms | 2.737 ms | 2,78 por s (batch=16) |
| sft-2b | 20,5 s | 2.655 ms | 2.267 ms | 5.203 ms | 2,0 por s (batch=16) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB en bfloat16 para los pesos; el consumo real depende del contexto y de los estados de atención.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de memoria para bfloat16; en la evaluación se usó una NVIDIA GB10 con memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente memoria.
- Opciones de despliegue: transformers (versión 5.21 o superior, con `Qwen3_5ForConditionalGeneration`), vLLM (usado en la medición de latencia), llama.cpp y Ollama no se documentan en la información disponible.
- Latencia y rendimiento: p50 de aproximadamente 1,16 s y p95 de 2,74 s por documento de 157 caracteres en GB10; 2,78 documentos/s con batch=16. La generación es greedy y la longitud de salida es próxima a la de entrada, por lo que el coste crece con el tamaño del texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 (exact) | Falso enmascaramiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pii-qwen3.5-0.8b | 0,85 mil millones | no disponible | 0,541 | 0,6 % | Apache 2.0 | Hugging Face |
| sft-2b (misma receta) | 2 mil millones (Qwen3.5-2B) | no disponible | 0,659 | 1,8 % | no disponible | referenciado en la model card |
| MemPrivacy-4B | 4 mil millones | no disponible | 0,633 | 13,8 % | no disponible | referenciado en la model card |
| OpenAI_pfilter | no disponible (clasificador) | no disponible | 0,381 | 24,0 % | no disponible | openai/privacy-filter |

La variante de 2B de la misma receta obtiene mejor F1 exacto (0,659 frente a 0,541) a costa de mayor latencia (p50 de 2,27 s frente a 1,16 s) y mayor tasa de falso enmascaramiento (1,8 % frente a 0,6 %). El modelo de 0,8B prioriza el mínimo enmascaramiento erróneo y la baja latencia en el borde.

## Limitaciones y advertencias

- Solo soporta chino; no se ha validado su comportamiento en otros idiomas.
- La evaluación externa no contiene spans de la categoría `secret`; su rendimiento en contraseñas, códigos y claves de API no está verificado en ese conjunto.
- El recall exacto es moderado (0,437), inferior al de sft-2b (0,581) y MemPrivacy-4B (0,542); puede dejar sin enmascarar algunos datos personales.
- El prompt de sistema debe reproducirse literalmente y la decodificación debe ser greedy; cualquier variación puede degradar el formato de salida.
- No debe activarse el modo de razonamiento: la plantilla añade por defecto un bloque de etiquetas think vacío alineado con el entrenamiento.
- La longitud de contexto no está documentada; textos muy largos pueden truncarse o degradar la calidad.
- Riesgo de alucinación y de alteración no intencionada de caracteres no personales, aunque el entrenamiento penaliza estos cambios.
- Licencia Apache 2.0, que permite uso comercial; es un derivado de Qwen/Qwen3.5-0.8B, también Apache 2.0, y deben respetarse los avisos de `LICENSE` y `NOTICE`.
- El modelo no sustituye una revisión humana en flujos con requisitos estrictos de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenovoseclab/pii-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conjunto de evaluación ai4privacy `pii-masking-300k`: no disponible en la información proporcionada
- OpenAI privacy-filter (`openai/privacy-filter`): no disponible enlace directo en la información proporcionada
- MemPrivacy-4B: no disponible enlace directo en la información proporcionada
