# jonnyArt/karpo-decision-31B-mlx-4bit

## Resumen

Karpo Decision 31B MLX 4-bit es una conversión no oficial, cuantizada a 4 bits en formato MLX, del modelo MachinePulseAI/karpo-decision-31B, orientada a equipos Mac con Apple Silicon. El modelo original es una versión modificada de Gemma 4 31B-it de Google DeepMind, adaptada por MachinePulse como "decision model": no genera texto libre, sino que responde a preguntas estructuradas sobre un estado o contexto dado, devolviendo probabilidades por respuesta. La conversión ha sido realizada por el usuario jonnyArt y publicada bajo licencia Apache-2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B parámetros en memoria unificada de Mac (unos 18 GB en memoria para el peso de 19,3 GB en disco), algo inviable con el checkpoint completo en muchas configuraciones de consumo. No obstante, el autor advierte de que la ruta MLX es experimental, que la cuantización a 4 bits introduce una degradación medible frente al original (diferencia media de 0,0067 frente a 0,0013 del 8-bit y del checkpoint completo) y que la copia de 8 bits es preferible cuando la memoria lo permite.

El modelo no se carga con `mlx-lm` de forma directa: requiere el código de inferencia propietario de MachinePulse más un port específico para Apple Silicon (`fluxcodestudio/karpo-apple-silicon`). El pipeline declarado es `text-classification` y solo admite peticiones de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 4 31B-it; detalles internos no disponibles) |
| Parametros totales | 31B (según nombre del modelo; recuento exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada oficialmente; se han probado peticiones de hasta 31.489 tokens |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con `licenses/Gemma-4-LICENSE` incluida) |
| Formato de pesos | MLX (cuantizado 4-bit); tamaño del repo 19,3 GB |

## Arquitectura y entrenamiento

El modelo base es MachinePulseAI/karpo-decision-31B, descrito por el autor de la conversión como una versión modificada de Google DeepMind Gemma 4 31B-it. La arquitectura subyacente es, por tanto, un transformer de la familia Gemma 4, aunque la model card no detalla número de capas, dimensión oculta, mecanismo de atención ni datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO). No se dispone de información sobre innovaciones técnicas del original más allá de su naturaleza de "decision model": el modelo responde a preguntas tipadas (por ejemplo, `noul`) sobre un estado textual, mediante un esquema propio de empaquetado de peticiones y lectura de salida ("request packing and readout") que no es compatible con la carga estándar de `mlx-lm`.

La conversión a MLX 4-bit se realizó con el script `scripts/convert_mlx.py` del repositorio `fluxcodestudio/karpo-apple-silicon`, con group size 64. Los pesos de lectura (readout), el tokenizador, la plantilla de chat y la configuración de decisión son los de MachinePulse, sin cambios. El autor indica que los pesos de visión no están incluidos en esta copia.

## Capacidades

- Toma de decisiones estructurada: responde a preguntas definidas por el usuario sobre un estado textual, devolviendo probabilidades por respuesta en lugar de texto libre.
- Procesamiento de peticiones por lotes: la función `decide` acepta una lista de peticiones y devuelve una lista de resultados.
- Manejo de contextos largos: se han verificado peticiones de hasta 31.489 tokens en hardware Apple Silicon.
- Clasificación de texto: pipeline declarado `text-classification`.
- Soporte de múltiples preguntas por petición: el ejemplo de la model card incluye 40 preguntas en una petición de 10.196 tokens.
- Solo texto: no hay soporte de visión en esta copia (los pesos de visión no están incluidos).
- No se documenta soporte de tool calling, agentes, modo thinking ni capacidades multilingües específicas.

## Casos de uso

- Automatización de decisiones de negocio: evaluar solicitudes de devolución, reclamaciones o aprobaciones aplicando políticas textuales, como en el ejemplo de la model card (devolución de una batidora comprada hace 45 días frente a una política de 30 días). El modelo devuelve la probabilidad de elegibilidad en lugar de una respuesta abierta.
- Enrutamiento y triaje de tickets: clasificar incidencias entrantes en categorías predefinidas mediante preguntas tipadas sobre el texto del ticket, aprovechando el procesamiento por lotes de `decide`.
- Verificación de cumplimiento normativo: formular preguntas cerradas sobre documentos largos (hasta decenas de miles de tokens) para comprobar si cumplen condiciones contractuales o regulatorias, con probabilidades asociadas a cada respuesta.
- Extracción de hechos verificables en documentos extensos: el autor verificó 18 respuestas plantadas en peticiones largas, todas correctas, lo que sugiere utilidad en tareas de comprobación factual sobre contexto amplio.
- Evaluación de riesgo en flujos internos: puntuar solicitudes o expedientes frente a criterios definidos, usando la salida probabilística como señal para umbrales configurables.
- Investigación en Apple Silicon: banco de pruebas para estudiar el impacto de la cuantización 4-bit frente a 8-bit y al checkpoint completo en un modelo de decisión de 31B, con métricas de diferencia media y máxima ya publicadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica, en cambio, una comparación de fidelidad frente al checkpoint completo de MachinePulse en hardware NVIDIA (peticiones de hasta 8.072 tokens):

| Ejecución | Preguntas | Respuesta top cambiada | Diferencia media | Diferencia máxima |
|---|---:|---:|---:|---:|
| Esta copia 4-bit, port 0.2.0 (145 peticiones) | 681 | 3 | 0,0067 | 0,176 |
| Esta copia 4-bit, port 0.1.0 (mismas 145) | 681 | 3 | 0,0067 | 0,183 |
| Checkpoint completo en Mac con PyTorch, port 0.2.0 (340 peticiones) | 1.606 | 1 | 0,0012 | 0,090 |

En esas 145 peticiones, la diferencia media del 4-bit es aproximadamente cinco veces la del 8-bit y la del checkpoint completo (0,0067 frente a 0,0013), y 23 de las 681 respuestas se movieron más de 0,05. No se ha verificado la puntuación Decision Index de esta copia.

## Requisitos de hardware

- VRAM/memoria: 19,3 GB en disco; aproximadamente 18,0 GB en memoria según el recuento de macOS. Picos medidos con el port 0.2.0: 19,0 GB (1.049 tokens), 20,9 GB (7.464 tokens), 22,0 GB (10.196 tokens y 40 preguntas), 23,6 GB (16.170 tokens) y 28,3 GB (31.489 tokens).
- GPU recomendadas: exclusivamente Apple Silicon (MLX). Las mediciones se realizaron en un MacBook Pro con M2 Max y 96 GB de memoria unificada. No hay soporte para GPU NVIDIA en esta conversión.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon y al menos ~32 GB de memoria unificada para peticiones largas; para peticiones cortas, ~24 GB podrían ser suficientes según los picos medidos.
- Despliegue: no se carga con `mlx-lm`. Requiere `karpo-decision` (paquete de MachinePulse, commit `c52d3507`) y `karpo-apple-silicon[mlx]` v0.2.0. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos (port 0.2.0, M2 Max 96 GB, una ejecución de cada uno, orientativos): 14 s para 1.049 tokens; 95 s para 7.464 tokens; 151 s para 10.196 tokens con 40 preguntas; 178 s para 16.170 tokens; 432 s para 31.489 tokens. El autor señala que el 4-bit no resultó más rápido que el 8-bit; el ahorro es de memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada. La única comparación directa disponible es con otras variantes del mismo modelo:

| Modelo | Cuantización | Diferencia media vs. original | Memoria | Licencia |
|---|---|---:|---|---|
| jonnyArt/karpo-decision-31B-mlx-4bit (este) | 4-bit, group 64 | 0,0067 | ~18 GB en memoria | Apache-2.0 |
| jonnyArt/karpo-decision-31B-mlx-8bit | 8-bit | 0,0013 | no disponible | Apache-2.0 |
| MachinePulseAI/karpo-decision-31B (original) | Completo | referencia | no disponible en Mac | Apache-2.0 |

El autor recomienda la copia de 8 bits cuando la memoria lo permite. No se identifican en la información disponible modelos comparables de la misma categoría (decision models) con datos verificables.

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada, respaldada ni soportada por MachinePulse ni por Google. El mérito de la calidad del modelo corresponde a MachinePulse.
- Ruta MLX experimental: el propio autor la califica así y remite a la documentación de verificación y límites del repositorio.
- Degradación por cuantización: diferencia media de 0,0067 frente a 0,0013 del 8-bit y del checkpoint completo; 23 de 681 respuestas se movieron más de 0,05 y 3 respuestas top cambiaron.
- Sin visión: los pesos de visión no están incluidos en esta copia; solo admite peticiones de texto.
- Sin verificar más allá de 8.072 tokens frente a los resultados publicados del original, ni la puntuación Decision Index de esta copia.
- No compatible con `mlx-lm` ni con herramientas estándar de despliegue; depende de código de inferencia propietario de MachinePulse y de un port de terceros.
- Idiomas soportados no disponibles; no se documenta comportamiento multilingüe.
- Licencia Apache-2.0 con inclusión de `licenses/Gemma-4-LICENSE`; el uso comercial debe revisar las condiciones heredadas de Gemma 4.
- Al ser un modelo de decisión con salida probabilística, no debe usarse como generador de texto libre ni como fuente de verdad sin umbrales y validación humana en producción.
- Riesgo de alucinación no evaluado en la información disponible; los únicos datos de fiabilidad son los 18 hechos plantados en peticiones largas, todos correctos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/jonnyArt/karpo-decision-31B-mlx-4bit
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Copia 8-bit: https://huggingface.co/jonnyArt/karpo-decision-31B-mlx-8bit
- Port para Apple Silicon: https://github.com/fluxcodestudio/karpo-apple-silicon
- Verificación y límites del port: https://github.com/fluxcodestudio/karpo-apple-silicon#what-is-verified-and-how
- Paquete de inferencia de MachinePulse: https://github.com/machinepulse-ai/karpo-decision
