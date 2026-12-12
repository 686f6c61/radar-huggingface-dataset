# 0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Balance

## Resumen

NeoHorse-1-4B-MTPLX-Optimized-Balance es un empaquetado (pack) del modelo TokenRhythm/NeoHorse-1-4B, un transformer de 4.205.751.296 parametros, cuantizado en 6 bits afines y adaptado para ejecutarse sobre Apple Silicon mediante el runtime MTPLX. Lo publica el usuario 0xPatronum y su proposito principal es habilitar decodificacion especulativa nativa en hardware de Apple aprovechando una cabeza de prediccion multi-token (MTP) que el modelo base habia eliminado en su publicacion original.

La innovacion central del pack es que reincorpora la cabeza MTP y la torre de vision procedentes de Qwen/Qwen3.5-4B, de modo que MTPLX puede generar borradores de tokens que el modelo principal verifica. Segun la model card, este proceso es sin perdida (lossless): cada token propuesto se valida, por lo que la salida es identica a la decodificacion convencional. El autor reporta una velocidad medida de aproximadamente 121 tok/s en un Apple M5 Pro con 64 GB de memoria.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors y cuantizacion de 6 bits, ocupando 4,0 GB en disco. Esta pensado como la opcion por defecto del autor dentro de su familia de tiers (Speed, Balance, Quality) por ofrecer el mejor equilibrio entre calidad y velocidad. No hay datos publicados de benchmarks ni de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun tags), con cabeza MTP reincorporada |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (unica variante en este pack) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer de aproximadamente 4,2 mil millones de parametros derivado de TokenRhythm/NeoHorse-1-4B, cuyo linaje arquitectonico se asocia a la familia Qwen3.5 segun los tags del repositorio. El pack no reentrena el modelo: parte de los pesos del modelo base, los cuantiza en 6 bits afines mediante MTPLX Forge y les injerta la cabeza de prediccion multi-token (MTP) y la torre de vision extraidas de Qwen/Qwen3.5-4B. Esta operacion restaura la capacidad de decodificacion especulativa que el release original de NeoHorse habia omitido.

La decodificacion especulativa con MTP funciona generando borradores de varios tokens que el modelo principal verifica en paralelo; al ser verificacion estricta, el resultado es identico al de la decodificacion normal. El autor advierte que, como la cabeza MTP fue entrenada sobre el modelo base y no sobre NeoHorse, la tasa de aceptacion de los borradores puede ser algo inferior a la de una cabeza perfectamente emparejada. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Decodificacion especulativa nativa mediante MTP sobre Apple Silicon con MTPLX.
- Capacidad de vision, gracias a la torre de vision reincorporada desde Qwen/Qwen3.5-4B (segun la model card).
- Razonamiento y codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con aceleracion especulativa: desplegar el modelo con `mtplx serve` en un Apple Silicon para obtener generacion de texto conversacional a alta velocidad (unos 121 tok/s medidos en M5 Pro), aprovechando la verificacion sin perdida de los borradores MTP.
- Prototipado de asistentes conversacionales en local: usar el modelo como backend de un chatbot de escritorio en macOS sin depender de la nube, gracias a su tamano de 4 GB en disco y su licencia permisiva.
- Evaluacion de tecnicas de decodificacion especulativa: servir como banco de pruebas para comparar aceptacion de borradores MTP con cabezas emparejadas frente a cabezas trasplantadas, dado el caveat documentado por el autor.
- Aplicaciones con entrada visual en local: emplear la torre de vision reincorporada para tareas multimodales ligeras en hardware de Apple, siempre que se valide su comportamiento real.
- Integracion en pipelines de investigacion sobre cuantizacion: analizar el impacto de la cuantizacion 6-bit affine en la calidad frente a los tiers Speed y Quality del mismo autor.
- Despliegue de bajo consumo en estaciones de trabajo Apple: ejecutar tareas de generacion de texto por lotes en equipos con memoria unificada, donde el modelo completo cabe holgadamente en 64 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es de velocidad: aproximadamente 121 tok/s en decodificacion con MTP sobre Apple M5 Pro de 64 GB con MTPLX 3.0.0 y prompt corto.

## Requisitos de hardware

- Memoria: el pack ocupa 4,0 GB en disco; se recomienda disponer de al menos 8 GB de memoria unificada libre para cargar pesos y contexto, aunque el dato exacto de VRAM no esta publicado.
- Hardware objetivo: Apple Silicon con MTPLX 3.0.0 o superior (medicion en M5 Pro, 64 GB).
- GPU dedicadas (A100, H100, RTX 4090): el pack esta orientado a MLX y Apple Silicon; no se documenta soporte para CUDA.
- Cabe en equipos consumer Apple con memoria unificada suficiente; no se indica compatibilidad con GPU consumer NVIDIA.
- Despliegue: `hf download` seguido de `mtplx serve --model ./NeoHorse-1-4B-MTPLX-Optimized-Balance`. No se documentan opciones vLLM, llama.cpp, Ollama o TGI para este pack.
- Latencia y throughput: aproximadamente 121 tok/s de decodificacion con MTP en M5 Pro (prompt corto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| NeoHorse-1-4B-MTPLX-Optimized-Balance | 4,2 B | no disponible | 6-bit affine | Apache-2.0 | Apple Silicon + MTP |
| TokenRhythm/NeoHorse-1-4B (base) | ~4,2 B | no disponible | no disponible | no disponible | Modelo base sin cabeza MTP |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | no disponible | no disponible | Fuente de la cabeza MTP y torre de vision |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza MTP fue entrenada sobre el modelo base, no sobre NeoHorse; la aceptacion de borradores puede ser inferior a la de una cabeza emparejada, lo que reduce la ganancia de velocidad.
- La torre de vision y la cabeza MTP se trasplantan desde Qwen3.5-4B; su comportamiento multimodal real no esta validado en la model card.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- No se documentan benchmarks de calidad; no hay evidencia publicada de rendimiento en tareas de razonamiento, codigo o matematicas.
- Dependencia del runtime MTPLX y de Apple Silicon: no es portable a CUDA ni a otros stacks de inferencia segun la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de Qwen3.5-4B, de los que hereda creditos y posiblemente obligaciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/0xPatronum/NeoHorse-1-4B-MTPLX-Optimized-Balance
- Modelo base: https://huggingface.co/TokenRhythm/NeoHorse-1-4B
- Fuente de cabeza MTP y torre de vision: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio MTPLX: https://github.com/youssofal/MTPLX
