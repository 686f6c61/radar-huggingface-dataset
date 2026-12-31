# LordNeel/Mference-Mezzo-12B-GGUF

## Resumen
Mference Mezzo 12B es un ajuste fino (finetune) del modelo multimodal google/gemma-4-12B-it, desarrollado por LordNeel dentro del proyecto Mference y publicado en GGUF para su ejecución en Mac con Apple Silicon. El modelo está orientado a tareas de asistente conversacional de propósito general dentro de la aplicación Mference: redacción de respuestas, búsqueda en archivos y ejecución de tareas que requieren invocación de herramientas.

Se trata de un modelo `image-text-to-text` de 11.907.350.576 parámetros en precisión completa, derivado directamente del checkpoint IT de Gemma 4 12B, con la plantilla de chat modificada por Mference. Su relevancia actual radica en el soporte nativo de tool calling y agentes multietapa, con ganancias medidas frente al modelo base en tareas de instrucciones y llamadas a funciones (BFCL v3 single-turn: 79,93% → 84,13%; IFEval strict: 93,90% → 94,39%).

La distribución se realiza en cuantizaciones GGUF optimizadas para Apple Silicon, lo que permite ejecutar un modelo de 12B parámetros en memoria unificada de Macs de gama alta y media sin necesidad de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base google/gemma-4-12B-it); detalles internos no disponibles |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no listadas en la ficha; repo de 7,5 GB) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (librería `gguf`); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de google/gemma-4-12B-it, un transformer multimodal capaz de procesar entrada combinada de imagen y texto y generar texto. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o SFT; únicamente se indica que Mference modificó los pesos y la plantilla de chat respecto al modelo base.

La innovación principal documentada es el ajuste específico para el entorno de la aplicación Mference, orientado a mejorar comportamiento en tareas de asistente (preguntas dentro de la app, recados en línea, tareas cotidianas, privacidad y aclaraciones, conversación multi-turno) y en el uso correcto de herramientas. Los datos de evaluación indican que Mezzo emplea 1,62× más tokens de salida que Gemma en tareas de "online errands", lo que sugiere un entrenamiento que favorece respuestas más detalladas en ese tipo de tareas.

## Capacidades

- Generación de texto multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento conversacional multi-turno con mayor tasa de éxito en conversación (88,66% frente a 81,25% del base).
- Cumplimiento estricto de instrucciones: 94,39% en IFEval strict.
- Razonamiento matemático: 96,00% en GSM8K.
- Tool calling / function calling: 84,13% en BFCL v3 single-turn.
- Tareas de agente y recados en línea con mayor tasa de éxito que el modelo base (90,00% frente a 79,44%).
- Resolución de preguntas dentro de la aplicación (91,11% frente a 78,89%).
- Manejo de privacidad y peticiones de aclaración (93,33%).
- Capacidades multilingües: no declaradas explícitamente en la información disponible (el modelo base Gemma 4 es multilingüe, pero no se documenta el conjunto de idiomas soportado por este finetune).
- Compatible con `endpoints_compatible` según los tags del Hub.
- Optimizado para ejecución en Apple Silicon mediante GGUF.

## Casos de uso

- Asistente conversacional integrado en la app Mference: el modelo gestiona conversaciones multi-turno dentro de una aplicación de escritorio en Mac, con una tasa de éxito del 88,66% en el benchmark de conversación del propio proyecto.
- Recados y tareas en línea con uso de herramientas: serviría como agente que ejecuta instrucciones del usuario en servicios web (reservas, formularios, consultas) aprovechando la mejora de 10,56 puntos en el benchmark de "online errands".
- Búsqueda y resumen de información en archivos locales: la orientación del modelo a "encontrar información en archivos" encaja con asistentes que indexan documentos en disco y responden sobre ellos.
- Redacción asistida de respuestas y correos: el modelo está entrenado como asistente generalista para "draft replies", lo que permite integrarlo en flujos de composición de texto.
- Automatización de tareas cotidianas en escritorio: el benchmark de "everyday tasks" (90,10%) respalda su uso en scripts de automatización guiados por lenguaje natural.
- Cumplimiento de instrucciones complejas en pipelines internos: con IFEval strict de 94,39%, es adecuado para sistemas que requieren formato exacto (JSON, plantillas, restricciones de longitud).
- Despliegue en entornos con Apple Silicon: cuantizado en GGUF para ejecución local en Macs con memoria unificada, reduciendo dependencia de servicios en la nube.
- Agente con function calling en integraciones propias: BFCL v3 single-turn del 84,13% lo hace apto para integraciones con APIs mediante esquemas de herramientas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluaciones realizadas antes de la conversión a GGUF):

| Benchmark | Intentos | Gemma 4 (base) | Mezzo |
|:---|---:|---:|---:|
| In-app questions | 180 | 78,89% | 91,11% |
| Online errands | 360 | 79,44% | 90,00% |
| Everyday tasks | 414 | 87,92% | 90,10% |
| Privacy & clarification | 90 | 92,22% | 93,33% |
| Conversation | 432 | 81,25% | 88,66% |
| IFEval · strict | 1.623 | 93,90% | 94,39% |
| GSM8K | 400 | 96,25% | 96,00% |
| BFCL v3 · single-turn | 1.500 | 79,93% | 84,13% |

La tasa global de éxito en las simulaciones de tareas de Mference fue del 90,52% (945 de 1.044 intentos), frente al 83,81% de Gemma. Los cuatro primeros benchmarks cubren 348 tareas simuladas, cada una ejecutada tres veces. En GSM8K el fine-tune empeora ligeramente (−0,25 puntos) y en tareas de "online errands" consume 1,62× más tokens de salida que el modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: en FP16 unos 24 GB (11,9B parámetros × 2 bytes); en GGUF Q4 aproximadamente 7-8 GB y en Q8 aproximadamente 12-13 GB. El repositorio ocupa 7,5 GB, coherente con una cuantización de 4-5 bits.
- GPU/equipos recomendados: Macs con Apple Silicon (arm64) con 16 GB de memoria unificada o más para cuantizaciones de 4 bits; 24 GB o más para cuantizaciones mayores. No hay datos específicos de GPUs NVIDIA disponibles.
- Cabida en GPU de consumo: sí, en cuantizaciones Q4 dentro de una RTX 4090 (24 GB VRAM) o de una Mac con 16-24 GB unificados, siempre que el runtime GGUF lo soporte.
- Opciones de despliegue: llama.cpp y derivados (llama-server, Ollama, LM Studio) por el formato GGUF; vLLM y TGI no admiten GGUF directamente y serían necesarios los pesos originales en safetensors del modelo base o del finetune.
- Latencia y throughput estimados: no disponibles; el autor indica únicamente mayor uso de tokens de salida en tareas de recados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---:|---|---|---|---|
| Mference-Mezzo-12B-GGUF | 11,9B | no disponible | 90,52% en tareas Mference; BFCL 84,13% | Apache 2.0 | GGUF |
| google/gemma-4-12B-it (base) | 11,9B | no disponible | 83,81% en tareas Mference; BFCL 79,93% | Gemma 4 License / Apache 2.0 según enlace de la ficha | Safetensors; GGUF comunitario |
| Otros finetunes de Gemma 4 12B | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a categorías generales.

## Limitaciones y advertencias

- Los benchmarks se han ejecutado en tareas simuladas del proyecto Mference; pueden no generalizar a otros dominios o idiomas.
- Empeora ligeramente frente al modelo base en GSM8K (96,00% frente a 96,25%), aunque la diferencia es de 0,25 puntos.
- Consume 1,62 veces más tokens de salida en "online errands", lo que incrementa coste y latencia en ese tipo de tareas.
- No se documentan los idiomas soportados ni la calidad en castellano; se recomienda validar antes de usar en producción multilingüe.
- No hay datos de longitud de contexto, por lo que no puede garantizarse el rendimiento en conversaciones o documentos muy largos.
- La licencia se declara Apache 2.0 con enlace a la licencia de Gemma 4 de Google; las condiciones reales de uso comercial deben verificarse en ese enlace, ya que la licencia de Gemma incluye términos propios.
- Gemma es marca registrada de Google; Google no respalda este modelo.
- Riesgo de alucinación no evaluado específicamente en la documentación; al ser un finetune con mayor tendencia a respuestas extensas en ciertas tareas, conviene supervisión en flujos críticos.
- La model card no detalla sesgos ni medidas de filtrado de seguridad del finetune.
- Pensada para Apple Silicon; el soporte fuera de ese entorno depende de la compatibilidad estándar con GGUF.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LordNeel/Mference-Mezzo-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Aplicación Mference: https://mference.app/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
