# mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF

## Resumen

Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF es un conjunto de cuantizaciones estáticas en formato GGUF del modelo Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored, publicadas por mradermacher, un autor habitual en la distribucion de cuantizaciones GGUF para llama.cpp. El modelo base es una variante "uncensored" (sin alineamiento de rechazo) de una arquitectura tipo mezcla de expertos (MoE), segun se deduce de la nomenclatura A4.20B, que indica aproximadamente 4.20 mil millones de parametros activos sobre un total de unos 19.95 mil millones.

El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni documentacion tecnica adicional. No se dispone de model card propia mas alla de la referencia al modelo base, ni de informacion sobre datos de entrenamiento, licencia o idiomas soportados.

Su relevancia practica es la de permitir ejecutar un modelo MoE de ~20B parametros totales en hardware de consumo, ya que solo se activan ~4.2B parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun nomenclatura A4.20B; detalles no disponibles |
| Parametros totales | 19.953.319.680 (~19.95B) |
| Parametros activos | ~4.20B (segun nomenclatura; no confirmado en model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; original presumiblemente safetensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura "20B-A4.20B" es consistente con un transformer de tipo mezcla de expertos con aproximadamente 20 mil millones de parametros totales y 4.20 mil millones activos por token, patron habitual en modelos como las familias Qwen-MoE o similares. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

El sufijo "Uncensored" indica que el modelo base ha sido sometido a un proceso de "abliteration" o ajuste fino orientado a eliminar los mecanismos de rechazo de respuestas, algo comun en la comunidad de modelos sin restricciones. No se documenta la metodologia concreta empleada por Nitral-AI.

Las cuantizaciones de mradermacher se generan con llama.cpp y cubren un rango amplio de precisiones, desde Q2_K hasta Q8_0 y F16, incluyendo variantes IQ4_XS (importancia-based quantization a 4 bits). El campo "output_tensor_quantised: 1" sugiere que los tensores de salida tambien han sido cuantizados, lo que puede afectar ligeramente a la calidad en las cuantizaciones mas agresivas.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de texto general, heredado del modelo base (sin documentacion especifica).
- Ausencia de rechazo: el ajuste "uncensored" elimina los filtros de seguridad habituales, permitiendo respuestas a solicitudes que otros modelos rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparando sus respuestas con las de la version alineada para analizar que tipos de contenido se desbloquean y como varia la calidad.
- Despliegue en hardware de consumo: gracias a su naturaleza MoE con ~4.2B parametros activos, las cuantizaciones Q4_K_M o IQ4_XS permiten ejecutar el modelo en GPUs de 16-24 GB de VRAM, algo inviable con un denso de 20B a precision similar.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas que los modelos alineados suelen rechazar.
- Prototipado de asistentes conversacionales: el tag "conversational" y el formato GGUF lo hacen adecuado para pruebas rapidas con llama.cpp u Ollama en entornos de desarrollo.
- Experimentacion con cuantizaciones: el amplio rango de quants publicados (de Q2_K a F16) permite medir el impacto de la precision en la calidad de salida para un modelo MoE concreto.
- Fine-tuning sobre el modelo base: los pesos originales en safetensors (20B) pueden servir como punto de partida para ajustes especificos, aunque las cuantizaciones GGUF no son aptas para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ~20B parametros totales):
  - Q2_K: ~8-9 GB
  - Q3_K_M: ~10-11 GB
  - Q4_K_M / IQ4_XS: ~12-13 GB
  - Q5_K_M: ~14-15 GB
  - Q6_K: ~16-17 GB
  - Q8_0: ~21-22 GB
  - F16: ~40 GB
- GPU recomendadas: RTX 4090 (24 GB) para Q4-Q6; RTX 4080 / 4070 Ti Super (16 GB) para Q4; A100 40 GB o H100 para F16 y Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizaciones Q4 o inferiores; las variantes Q2_K y Q3 caben en 10-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa (requeririan el modelo original en safetensors).
- Latencia y throughput: no disponibles. Al ser MoE con ~4.2B activos, se espera un throughput notablemente superior al de un denso de 20B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-20B-A4.20B-Uncensored (este) | ~19.95B | ~4.20B | no disponible | no disponible | GGUF |
| Modelos MoE de ~20B de la familia Qwen (referencia generica) | ~14-20B | ~2-3B | 32K-128K | Apache 2.0 en algunas variantes | safetensors, GGUF |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoria, ya que se desconocen los datos de entrenamiento, benchmarks y licencia del modelo base.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe consultarse el repositorio del modelo base (Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored) antes de cualquier uso en produccion.
- Modelo "uncensored": carece de filtros de seguridad, por lo que puede generar contenido toxico, ilegal o danino; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: sin datos de alineamiento ni benchmarks, no es posible estimar la fiabilidad factual del modelo.
- Contexto e idiomas desconocidos: no hay informacion sobre la ventana de contexto ni sobre el rendimiento multilingue.
- Cuantizaciones agresivas: Q2_K y Q3_K pueden degradar notablemente la calidad, especialmente en tareas de razonamiento; se recomienda Q4_K_M o superior para uso serio.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad, lo que anade incertidumbre sobre la fidelidad de las cuantizaciones.
- Tensores de salida cuantizados: puede introducir diferencias sutiles respecto al modelo original en F16.
- Fecha de creacion futura (2026-12-10): inconsistencia en los metadatos que conviene verificar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-20B-A4.20B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Inkling-2-Mini-20B-A4.20B-Uncensored
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
