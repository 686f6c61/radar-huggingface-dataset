# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX de Raon-1-nano, un modelo de generacion de texto afinado por KRAFTON y redistribuido por el usuario hletrd tras aplicar una tecnica de "abliteration" (eliminacion de rechazos) para retirar las capas de seguridad del modelo original. El resultado es un modelo conversacional sin censura, orientado a generacion de texto en coreano e ingles, empaquetado en formato safetensors para ejecucion en Apple Silicon mediante la libreria MLX.

El modelo se publica bajo licencia Apache 2.0, con acceso restringido (gated) en Hugging Face, y esta pensado para entornos de investigacion y desarrollo en macOS con chips Apple M-series, donde MLX ofrece un rendimiento nativo superior a otras alternativas de inferencia local. Su tamano de repositorio (2,7 GB) y el sufijo "nano" indican un modelo compacto apto para equipos de consumo, aunque no se dispone de datos verificados sobre el numero exacto de parametros.

La relevancia actual radica en la creciente demanda de modelos locales sin restricciones para investigacion de alineacion, evaluacion de sesgos y prototipado rapido en entornos con recursos limitados, especialmente en el ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: KRAFTON/Raon-1-nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX quantized) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano en la informacion proporcionada. El modelo es un finetune de KRAFTON/Raon-1-nano, sobre el que se ha aplicado una tecnica de abliteration para eliminar los mecanismos de rechazo, y posteriormente se ha cuantizado a 6 bits para su uso con la libreria MLX de Apple.

El proceso de abliteration consiste en identificar y neutralizar las direcciones de activacion asociadas con la negativa a responder, lo que produce un modelo que responde a practicamente cualquier prompt sin filtros de seguridad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas).
- Modo conversacional multi-turno.
- Sin filtros de seguridad ni rechazos (uncensored/abliterated).
- Soporte de tool calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin capas de rechazo, comparandolo con el modelo base para analizar como la abliteration afecta a la calidad de las respuestas y a los sesgos residuales.
- Prototipado rapido en macOS: gracias a MLX y la cuantizacion 6-bit, se puede ejecutar inferencia local en chips Apple M-series sin necesidad de GPU dedicada, ideal para desarrolladores que trabajan en portatiles.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o dialogos donde el modelo base podria rechazar tematicas sensibles, en entornos de investigacion controlados.
- Evaluacion comparativa de cuantizacion: el formato 6-bit MLX permite medir la perdida de calidad frente al modelo original en tareas de generacion de texto, util para estudios de compresion de modelos.
- Chatbots experimentales en coreano: el soporte nativo de coreano lo hace adecuado para prototipos de asistencia conversacional en ese idioma, aunque sin garantias de seguridad para produccion.
- Benchmarking de inferencia en Apple Silicon: util para medir throughput y latencia de MLX con modelos cuantizados a 6 bits en distintos chips M1/M2/M3/M4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano del repo es de 2,7 GB, lo que sugiere que la inferencia requiere aproximadamente esa cantidad de memoria unificada en Apple Silicon).
- GPU recomendadas: chips Apple M-series (M1, M2, M3, M4) con al menos 8 GB de memoria unificada; no apto para GPUs NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon con 8 GB o mas de RAM unificada.
- Opciones de despliegue: MLX (libreria nativa de Apple), mlx-lm para generacion de texto; no compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-MLX-6bit | no disponible | no disponible | Apache 2.0 | safetensors (MLX) | Gated en HF |
| KRAFTON/Raon-1-nano | no disponible | no disponible | no disponible | no disponible | HF |
| Modelos abliterated similares (p. ej. Llama-3-abliterated) | 8B (tipico) | 8K (tipico) | Llama license | GGUF/safetensors | Publico |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria. El modelo base KRAFTON/Raon-1-nano es la referencia directa, pero no se han proporcionado sus especificaciones.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o eticamente cuestionable sin advertencia. No apto para produccion sin capas de moderacion externas.
- Riesgo de alucinacion: no se dispone de datos sobre la tasa de alucinacion; los modelos abliterated suelen degradar la coherencia en tareas de razonamiento.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) en Hugging Face y requiere aceptar condiciones.
- Formato MLX exclusivo para Apple Silicon; no es portable a GPUs NVIDIA/AMD sin reconversion.
- La cuantizacion a 6 bits puede introducir perdida de calidad frente al modelo original; no se han publicado evaluaciones.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Modelo creado en 2026 y actualizado en 2026; ecosistema y soporte pueden ser limitados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
