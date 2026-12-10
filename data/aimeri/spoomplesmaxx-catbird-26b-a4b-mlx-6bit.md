# aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit

## Resumen

spoomplesmaxx-catbird-26B-A4B-mlx-6bit es una cuantizacion en 6 bits para MLX del modelo spoomplesmaxx-catbird-26B-A4B, un modelo de lenguaje de tipo Mixture of Experts (MoE) construido sobre la arquitectura Gemma 4. Lo publica el usuario aimeri en Hugging Face y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo base cuenta con 128 expertos y aproximadamente 4.000 millones de parametros activos por token, sobre un total real de 25.233.053.440 parametros (unos 25,2 mil millones).

El modelo esta orientado a roleplay y escritura creativa, con plantilla ChatML embebida, y ha sido sometido a una pasada de la herramienta Heretic para reducir los rechazos (abliterated/heretic), bajando de 49 a 1 las negativas sobre los 100 prompts daninos de Heretic. Esta cuantizacion concreta ocupa 20,5 GB en disco y se presenta como la opcion de calidad para Macs con 48 GB o mas de memoria unificada.

Es relevante ahora porque permite desplegar un modelo MoE de ~25B con contexto de roleplay en hardware de consumo Apple, manteniendo una divergencia KL baja frente al checkpoint en bf16 (media 0,0101, mediana 0,0032, p99 0,085, con el mismo token de nivel superior en el 96,6% de los casos). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4), 128 expertos |
| Parametros totales | 25.233.053.440 (~25,2B) |
| Parametros activos | ~4B por token (variante A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina, group size 64, 6,50 bits por peso; router MoE a 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 36,4 GB (pesos cuantizados: 20,5 GB) |
| Libreria | mlx-lm |
| Plantilla de chat | ChatML (embebida en tokenizer_config.json y chat_template.jinja) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts sobre la base de Gemma 4, con 128 expertos y aproximadamente 4.000 millones de parametros activos por token. El checkpoint base fue entrenado por el autor original (aimeri) y posteriormente sometido a una pasada de Heretic, una tecnica de ablacion de rechazos que redujo las negativas del modelo sobre los 100 prompts daninos de Heretic de 49 a 1. Esta cuantizacion en 6 bits se genero con mlx-lm 0.32.2; versiones anteriores de mlx-lm podrian no reconocer la arquitectura Gemma 4.

La cuantizacion usa formato afino de 6 bits con group size 64 (6,50 bits por peso), manteniendo el router MoE a 8 bits, que es el valor por defecto de mlx-lm para Gemma 4. La calidad se evaluo mediante divergencia KL contra la carga bf16 del mismo checkpoint en mlx-lm, obteniendo una media de 0,0101, mediana de 0,0032 y p99 de 0,085, con coincidencia del token de nivel superior del 96,6%. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto orientada a roleplay y escritura creativa, con mantenimiento de personaje por diseno.
- Conversacion multi-turno mediante plantilla ChatML.
- Razonamiento y generacion de texto general (hereda las capacidades del modelo base Gemma 4).
- Modo de muestreo recomendado: temperatura 1.0, top_k 64, top_p 0.95, min_p 0, sin penalizacion de repeticion.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- Vision no soportada: mlx-lm descarta la torre de vision, por lo que esta cuantizacion es solo texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay y narrativa interactiva en local: el modelo mantiene personaje por diseno y usa plantilla ChatML, lo que permite construir aplicaciones de ficcion conversacional en un Mac con 48 GB o mas de memoria unificada.
- Escritura creativa asistida: generacion de relatos, dialogos y continuaciones con el sampler recomendado (temperatura 1.0, top_p 0.95, top_k 64), adecuado para producir texto variado sin penalizacion de repeticion.
- Prototipado de chatbots de personaje en Apple Silicon: con mlx_lm.server se puede levantar un endpoint compatible con OpenAI y servir conversaciones multi-turno sin GPU dedicada.
- Investigacion sobre alineacion y rechazos: al ser un modelo abliterated/heretic, sirve para estudiar el comportamiento de modelos sin negativas y comparar con la version previa a la pasada de Heretic (revision v1).
- Evaluacion de cuantizacion: util para medir el impacto de 6 bits frente a bf16 y frente a las variantes de 5 bits y GGUF Q6_K/Q5_K_M en tareas de generacion creativa.
- Desarrollo de demos offline en portatiles Mac: al ocupar 20,5 GB de pesos, cabe en equipos de 48 GB y permite ejecutar inferencia sin conexion para talleres, demos o pruebas de concepto.
- Generacion de contenido para videojuegos o narrativa ramificada: el modelo puede generar respuestas de personajes no jugadores con coherencia a lo largo de conversaciones largas, siempre que se gestione el contexto manualmente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media vs bf16 | 0,0101 |
| Divergencia KL mediana vs bf16 | 0,0032 |
| Divergencia KL p99 vs bf16 | 0,085 |
| Coincidencia de token de nivel superior | 96,6% |
| KL de Q6_K (GGUF, referencia) | 0,0065 |
| KL de Q5_K_M (GGUF, referencia) | 0,0166 |
| KL de esta cuantizacion vs catbird v1 bf16 | 0,0184 |
| KL atribuible solo a la pasada de Heretic | 0,0117 |
| Rechazos en 100 prompts de Heretic | 1 (frente a 49 antes) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las pruebas de comportamiento indican que, con el sampler recomendado y 24 respuestas en cada una de tres semillas, 68 de 72 terminaron en `<|im_end|>` y 2 en `<turn|>`, sin aparicion de tokens especiales o `<unusedN>` dentro de las respuestas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,5 GB solo para pesos; se necesita margen adicional para contexto y cache KV.
- Macs recomendados: 48 GB o mas de memoria unificada, donde el modelo es comodo.
- En Macs de 32 GB no queda espacio para contexto salvo que se eleve el limite de memoria cableada de la GPU (`sudo sysctl iogpu.wired_limit_mb=...`); en ese caso se recomienda la variante de 5 bits.
- GPU dedicadas: no aplica, es una cuantizacion MLX para Apple Silicon.
- Despliegue: mlx-lm (`mlx_lm.chat` y `mlx_lm.server`); requiere mlx-lm 0.32.2 o superior para reconocer Gemma 4.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de memoria: macOS permite por defecto cablear aproximadamente dos tercios de la RAM en equipos pequenos y tres cuartos en equipos grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-mlx-6bit | 25,2B totales, ~4B activos | no disponible | MLX safetensors 6 bits | Apache 2.0 | Esta ficha; 20,5 GB |
| spoomplesmaxx-catbird-26B-A4B-mlx-5bit | 25,2B totales, ~4B activos | no disponible | MLX 5 bits | Apache 2.0 | Alternativa para Macs de 32 GB |
| spoomplesmaxx-catbird-26B-A4B (base) | 25,2B totales, ~4B activos | no disponible | safetensors bf16 | Apache 2.0 | Checkpoint de referencia sin cuantizar |
| Revision v1 de esta cuantizacion | 25,2B totales, ~4B activos | no disponible | MLX 6 bits | Apache 2.0 | Version previa a la pasada de Heretic |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta marcado explicitamente como "for adults" y el autor indica que hay que aportar la moderacion propia.
- Modelo abliterated/heretic: la pasada de Heretic reduce los rechazos a 1 de 100 prompts daninos, lo que implica menor proteccion frente a solicitudes daninas; no es apto para despliegues sin filtros externos.
- Solo ingles: el unico idioma declarado es en, por lo que el rendimiento en castellano no esta garantizado.
- Solo texto: la torre de vision se descarta en mlx-lm, asi que no procesa imagenes.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al ser un modelo orientado a ficcion, la precision factual no es su objetivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la naturaleza abliterated pueden implicar obligaciones de moderacion en produccion.
- Sampler obligatorio: si no se pasan los parametros de muestreo, mlx-lm decodifica de forma greedy (temperatura 0) y se detiene a 256 o 512 tokens, degradando la calidad.
- Parada de generacion: aproximadamente 1 de cada 30 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; mlx-lm lo reconoce y detiene la generacion correctamente.
- Version de libreria: versiones de mlx-lm anteriores a la 0.32.2 pueden no conocer la arquitectura Gemma 4.
- Memoria: en Macs de 32 GB requiere ajustar el limite de memoria cableada de la GPU o usar la variante de 5 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Revision v1 (antes de Heretic): https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit/tree/v1
- Variante de 5 bits: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit
- Heretic (herramienta de ablacion de rechazos): https://github.com/p-e-w/heretic
