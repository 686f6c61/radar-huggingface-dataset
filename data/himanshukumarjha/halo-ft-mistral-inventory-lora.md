# HIMANSHUKUMARJHA/halo-ft-mistral-inventory-lora

## Resumen

Halo-ft-mistral-inventory-lora es un adaptador LoRA de ajuste supervisado (SFT) desarrollado por HIMANSHUKUMARJHA para la competición White Circle Halo, en la pista `ft-mistral`. Se trata de un adaptador de rango 16 que se aplica sobre el modelo base Ministral 3 3B Instruct en BF16 de Mistral AI, y su propósito es enseñar al modelo a reconciliar actualizaciones de inventario de almacén que llegan desordenadas y devolver como JSON la lista ordenada de identificadores de productos con escasez.

El adaptador no contiene pesos fusionados: requiere cargar el modelo base en la revisión `ef287ce8b4b5f858eaf679e9d6402265beb8624f` y aplicar encima los pesos LoRA. El entrenamiento se realizó con la versión 1.3.0 de la herramienta Halo, semilla 42, 125 pasos y una única GPU NVIDIA H200, sobre un corpus sintético documentado en el dataset `HIMANSHUKUMARJHA/halo-ft-mistral-inventory`.

Su relevancia es acotada y experimental: demuestra que un ajuste LoRA de coste reducido sobre un modelo de 3B puede resolver una tarea estructurada concreta (reconciliación de inventario con salida JSON), pasando de un 0 % de exactitud del modelo base a una media del 81,94 % en tres semillas emparejadas. No está pensado como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Ministral 3 3B Instruct |
| Parametros totales | No disponible (adaptador LoRA de rango 16; modelo base de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Ministral 3 3B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y evalua en BF16 sobre el base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, sin pesos fusionados) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado mediante SFT sobre el modelo base Ministral 3 3B Instruct en BF16. No modifica la arquitectura del transformer subyacente: añade matrices de baja dimensionalidad en las capas seleccionadas, de modo que en inferencia es necesario cargar el base completo y aplicar el adaptador encima. El repositorio no incluye pesos fusionados ni cuantizaciones del adaptador.

El entrenamiento se realizó con Halo 1.3.0 durante 125 pasos con semilla 42 en una NVIDIA H200, usando el corpus sintético del dataset `HIMANSHUKUMARJHA/halo-ft-mistral-inventory`, cuya documentación de particiones está en la dataset card. La tarea consiste en recibir actualizaciones de inventario desordenadas y producir como salida un JSON con los identificadores de escasez ordenados. No se documentan en la información disponible detalles sobre composición exacta del dataset, número de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Reconciliación de actualizaciones de inventario de almacén recibidas fuera de orden.
- Generación de salida estructurada en JSON con la lista ordenada de identificadores de productos en escasez.
- Razonamiento de estado sobre secuencias de operaciones (aplicar actualizaciones y calcular el resultado final).
- Ajuste especializado de una única tarea; no se documentan capacidades generales adicionales más allá de las del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Reconciliación de inventario por lotes: el adaptador procesa secuencias de actualizaciones desordenadas y devuelve los SKU en escasez como JSON, adecuado para integrarse en un pipeline que luego valide el resultado con lógica determinista.
- Prototipado de asistentes de almacén: sirve para experimentar con extracción de estado estructurado a partir de eventos de inventario antes de invertir en un sistema determinista completo.
- Generación de alertas de reposición: la salida JSON ordenada puede alimentar un sistema de alertas que marque productos a reponer, siempre con verificación posterior.
- Evaluación de técnicas de ajuste LoRA: útil como caso de referencia para medir el impacto de un SFT de rango 16 y 125 pasos sobre un modelo de 3B en una tarea estructurada.
- Investigación en competiciones de ajuste: base reproducible (semilla, pasos, hardware documentados) para comparar recetas de entrenamiento en la pista `ft-mistral`.
- Docencia y experimentación con PEFT: ejemplo compacto de adaptador que requiere cargar el base y aplicar LoRA, útil para practicar flujos de despliegue con PEFT.

## Benchmarks y rendimiento

Evaluación de exactitud (exact match) sobre 96 ejemplos, comparando modelo base frente a adaptador en tres semillas CUDA emparejadas:

| Semilla CUDA | Exact match base | Exact match adaptador |
|---|---:|---:|
| 42 | 0/96 | 79/96 |
| 1729 | 0/96 | 78/96 |
| 31415 | 0/96 | 79/96 |
| Media | 0,00 % | 81,94 % |

Nota del autor: los fallos de formato JSON y las listas de SKU incorrectas cuentan ambos como fallo, por lo que la métrica no separa razonamiento de formateo. La evaluación no cubre exportaciones ERP reales, revisiones empatadas ni regresiones generales del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al requerir el base Ministral 3 3B en BF16, se necesita memoria suficiente para el modelo de 3B más el adaptador LoRA (el adaptador en sí ocupa muy poco).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200; para inferencia se puede usar cualquier GPU con VRAM suficiente para el base de 3B en BF16.
- Cabe en GPU de consumo: probablemente sí en tarjetas con VRAM suficiente para un modelo de 3B en BF16 (por ejemplo, gamas con 16 GB o más), aunque la información no lo confirma.
- Opciones de despliegue: carga mediante la librería PEFT junto al base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo-ft-mistral-inventory-lora (este) | LoRA rango 16 sobre base 3B | No disponible | 81,94 % exact match medio en tarea de inventario | Apache 2.0 | Hugging Face |
| Ministral 3 3B Instruct (base) | 3B | No disponible | 0,00 % exact match en la misma tarea | No disponible en la información | Hugging Face (Mistral AI) |
| Alternativas de ajuste LoRA para tareas estructuradas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no contiene pesos fusionados: es imprescindible cargar el base Ministral 3 3B Instruct en la revisión exacta indicada.
- Solo se declara soporte de inglés; no hay evidencia de comportamiento en otros idiomas.
- La evaluación es limitada: 96 ejemplos sintéticos, tres semillas, y no cubre exportaciones ERP reales, revisiones empatadas ni regresiones generales del modelo.
- La métrica de exact match mezcla errores de razonamiento y de formato JSON, por lo que no aísla la calidad del razonamiento.
- Riesgo de alucinación y de formato inválido: el autor recomienda verificar la salida con una reconciliación determinista antes de usarla en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que deben revisarse por separado.
- No hay descargas ni likes registrados; el soporte de la comunidad y la madurez del adaptador son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-ft-mistral-inventory-lora
- Dataset: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-ft-mistral-inventory
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Repositorio de código (rama `work-ft-mistral`): no disponible como enlace directo en la información proporcionada.
