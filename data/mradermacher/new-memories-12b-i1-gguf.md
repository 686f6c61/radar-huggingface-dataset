# mradermacher/New-Memories-12B-i1-GGUF

## Resumen

New-Memories-12B-i1-GGUF es una cuantización en formato GGUF realizada por el usuario mradermacher sobre el modelo base New-Memories-12B, publicado originalmente por Sorihon. El repositorio contiene múltiples variantes cuantizadas (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, IQ1, IQ2, IQ3, IQ4, entre otras) generadas mediante cuantización con imatrix (importance matrix), lo que permite ejecutar un modelo de aproximadamente 12.000 millones de parámetros en hardware de consumo con distintos niveles de compromiso entre calidad y uso de memoria.

El modelo está orientado, por su nombre, a tareas relacionadas con gestión y recuperación de memoria en conversaciones o agentes, aunque no se dispone de documentación técnica detallada en la información proporcionada. La relevancia de este repositorio radica en que ofrece versiones ligeras y ejecutables localmente de un modelo de 12B, facilitando su despliegue en entornos con VRAM limitada mediante llama.cpp, Ollama u otros motores compatibles con GGUF.

No se dispone de datos sobre licencia, idiomas soportados, arquitectura interna ni benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ~12B parámetros, presumiblemente transformer) |
| Parametros totales | ~12B (según nombre del modelo; metadatos del Hub indican 3.526.200 tensores/entradas) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, small-IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base New-Memories-12B en la documentación proporcionada. Por el nombre y el tamaño (12B), se trata presumiblemente de un transformer decoder-only de aproximadamente 12.000 millones de parámetros, pero no se confirma en la información disponible.

El repositorio de mradermacher es una conversión a GGUF del modelo original de Sorihon, realizada con cuantización weighted/imatrix (convert_type: hf, quantize_version: 2). Se ofrecen numerosas variantes de cuantización, desde IQ1_S (muy agresiva) hasta Q6_K (prácticamente sin pérdida perceptible), lo que permite ajustar el modelo a distintos presupuestos de memoria. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del modelo base.

## Capacidades

- Generación de texto en formato GGUF, ejecutable en motores compatibles con llama.cpp.
- Presumiblemente orientado a tareas de memoria y contexto conversacional, según el nombre del modelo, aunque no se detalla en la información disponible.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Ejecución local en equipos de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar un modelo de ~12B en GPUs con 8-12 GB de VRAM o incluso en CPU con RAM suficiente, usando llama.cpp u Ollama.
- Prototipado de agentes conversacionales con memoria: si el modelo base está diseñado para gestionar memoria de conversación, las cuantizaciones ligeras permiten probar flujos de agente en local antes de escalar a infraestructura mayor.
- Despliegue en entornos con recursos limitados: las variantes IQ2/IQ3 permiten ejecutar el modelo en GPUs de 6-8 GB o en portátiles, a costa de cierta pérdida de calidad.
- Integración en pipelines de inferencia con llama.cpp: al ser GGUF, se integra directamente con servidores compatibles (llama.cpp server, Ollama, text-generation-webui) para exponer una API local.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un amplio abanico de cuantizaciones del mismo modelo, útil para medir el impacto de la cuantización en calidad y velocidad en tareas concretas.
- Fine-tuning o experimentación con modelos de 12B: como punto de partida para pruebas de ajuste o evaluación en tareas de memoria, siempre que la licencia del modelo base lo permita (no disponible en la información).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, según cuantización y tamaño ~12B):
  - IQ1/IQ2: ~3-5 GB
  - Q3_K_M: ~6-7 GB
  - Q4_K_M: ~7-8 GB
  - Q5_K_M: ~8-9 GB
  - Q6_K: ~10-11 GB
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 (según cuantización y contexto).
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más usando cuantizaciones Q4 o inferiores; en GPUs de 6 GB con IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, LM Studio, servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base ni sobre alternativas comparables en la documentación proporcionada. Como referencia genérica de la categoría (modelos ~12B en GGUF), podrían considerarse Mistral-Nemo-12B o Gemma-2-9B en cuantizaciones GGUF, pero no se aportan datos comparativos verificables en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| New-Memories-12B-i1-GGUF | ~12B | no disponible | no disponible | GGUF |
| Alternativas ~12B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; aplicable a cualquier modelo de lenguaje.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: la licencia no está indicada en la información proporcionada; es imprescindible consultar la licencia del modelo base (Sorihon/New-Memories-12B) antes de cualquier uso comercial.
- Las cuantizaciones muy agresivas (IQ1, IQ2) pueden degradar notablemente la calidad de las respuestas; se recomienda Q4_K_M o superior para uso en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se proporciona model card detallada ni evaluación de calidad; el uso en producción requiere validación propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/New-Memories-12B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/New-Memories-12B
