# Hodsontech/MiniCPM5-15B-A2.5B-MLX-fp16

## Resumen

MiniCPM5-15B-A2.5B-MLX-fp16 es una conversion a formato MLX y precision float16 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario Hodsontech el 28 de diciembre de 2026. El modelo original lo desarrolla OpenBMB y su arquitectura es de mezcla de expertos (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones activos por token.

La conversion permite ejecutar el modelo en hardware Apple Silicon mediante la libreria MLX y mlx-vlm 0.8.4, sin cuantizacion adicional: los pesos BF16 originales se convierten directamente a float16. El repositorio ocupa 30,0 GB en el Hub y esta etiquetado como text-generation y conversational.

Es relevante para desarrolladores que trabajan en macOS con Apple Silicon y quieren aprovechar un MoE con activacion reducida por token, manteniendo la licencia Apache 2.0 del modelo original. El autor reporta una velocidad de generacion de aproximadamente 140 a 170 tokens por segundo en un Mac con M4 Max usando Unsloth Desktop.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo minicpm5_moe / minicpm5 |
| Parametros totales | 15.002.556.640 |
| Parametros activos | Aproximadamente 2,5 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 sin cuantizacion (los pesos originales BF16 se convierten a float16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (float16) |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B |
| Libreria | mlx (conversion con mlx_vlm 0.8.4) |
| Tamano del repositorio | 30,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15.002.556.640 parametros totales y alrededor de 2,5 mil millones de parametros activos por token. Esta arquitectura reduce el coste computacional por token frente a un modelo denso del mismo tamano, al tiempo que mantiene la capacidad expresiva de un MoE grande. Los detalles concretos de la arquitectura (numero de expertos, dimension de capas, atencion) no estan disponibles en la informacion proporcionada.

Esta distribucion concreta no ha sido entrenada por el autor de la conversion: es una transformacion directa de los pesos BF16 originales a float16 mediante `mlx_vlm convert`, sin cambios adicionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en el modelo original. El autor menciona que el modelo dispone de un modo de razonamiento ("thinking mode") que produce razonamiento oculto extenso antes de responder, pero no se detalla su implementacion.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento de multiples pasos y modo de razonamiento oculto (thinking mode), que genera cadenas de razonamiento largas antes de la respuesta final.
- Resolucion de problemas matematicos con mostracion de pasos, segun la prueba publicada por el autor (problema de depositos y desagues con resultado correcto).
- Generacion de codigo: en la prueba del autor genero una funcion Python (`tank_level`) con asserts que pasaron.
- Seguimiento de instrucciones y de formatos de salida estrictos (respuesta final en una linea con prefijo `ANSWER:`).
- Capacidades de razonamiento matematico y de codigo combinadas en una misma tarea.
- Soporte multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades de vision o audio: no disponible (la conversion se realizo con mlx_vlm, pero no se documenta vision).

## Casos de uso

- Ejecucion local en Apple Silicon: el modelo se puede lanzar en Macs con chip M4 Max mediante `mlx_vlm`, alcanzando 140-170 tokens/s, lo que permite prototipar aplicaciones de chat sin GPU dedicada ni servicios en la nube.
- Asistentes conversacionales locales: para aplicaciones de escritorio en macOS que requieran un asistente de chat con licencia Apache 2.0 y uso comercial sin restricciones, ejecutandose completamente en el equipo del usuario.
- Resolucion de problemas matematicos y de razonamiento: el modelo demuestra seguir instrucciones de mostracion de pasos y resolver problemas de proporciones y tasas, util como apoyo en tareas de formacion o tutoria.
- Generacion y verificacion de codigo Python: es capaz de escribir funciones con asserts y verificar sus propios resultados; util para asistentes de programacion locales que generan fragmentos de codigo con pruebas incluidas.
- Prototipado rapido con pesos sin cuantizacion: al estar en float16 sin cuantizacion, sirve como referencia de calidad frente a variantes cuantizadas del mismo modelo para medir la perdida de rendimiento.
- Pruebas de rendimiento de MLX frente a otros backends: el modelo permite evaluar velocidad de inferencia de un MoE de 15B en Macs con `mlx_vlm` y compararlo con despliegues en CUDA con vLLM, llama.cpp o TGI.
- Experimentacion con modo de razonamiento: util para investigar sobre cadenas de razonamiento largas y su impacto en velocidad y calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una prueba cualitativa con un problema aritmetico de depositos y desagues, en la que el modelo respondio correctamente (`ANSWER: 1 | 100% | 12 hours`), detecto el desbordamiento del deposito antes de las 3 horas y genero codigo que paso el assert.

## Requisitos de hardware

- VRAM estimada: los pesos en float16 ocupan aproximadamente 30 GB (tamano del repositorio); en memoria unificada de Apple Silicon se recomienda al menos 32 GB para cargarlo sin problemas.
- GPU recomendadas: Apple Silicon con memoria unificada, preferentemente M4 Max o equivalente con 36 GB o mas; el autor probo con un M4 Max.
- Cabe en consumer GPU: en GPU dedicadas de consumo, con float16 y 30 GB de pesos no cabe en tarjetas de 24 GB o menos; seria necesario cuantizar a 8 bits o menos (variante no disponible en este repositorio).
- Opciones de despliegue: `mlx_vlm` en macOS / Apple Silicon (unica opcion documentada); otros backends no estan documentados para estos pesos MLX.
- Latencia y throughput: aproximadamente 140-170 tokens por segundo en un Apple M4 Max con mlx_vlm en Unsloth Desktop; la velocidad depende de la longitud del prompt y de si el modelo esta en modo de razonamiento, que genera razonamiento oculto extenso antes de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-MLX-fp16 (esta ficha) | 15,0B totales, ~2,5B activos | no disponible | 140-170 tok/s en M4 Max | Apache 2.0 | MLX float16 en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (original) | 15,0B totales, ~2,5B activos | no disponible | no disponible | Apache 2.0 | Pesos originales BF16 en Hugging Face |
| Otras conversiones cuantizadas del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de datos del modelo original y de esta conversion; no hay modelos comparables con benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion sin cuantizar en float16: los pesos ocupan unos 30 GB, lo que impide ejecutarlo en GPUs de consumo de 24 GB o menos.
- La conversion es directa de BF16 a float16 sin cambios ni validacion numerica publicada; no hay garantias de perdida de calidad frente al original.
- La velocidad y la calidad de respuesta en modo de razonamiento pueden degradarse con prompts muy largos, segun el propio autor.
- No se han publicado datos de benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a modelos similares.
- Riesgo de alucinacion: no documentado; el comportamiento en el modo de razonamiento (razonamiento oculto extenso) puede llevar a respuestas erroneas con confianza.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza soporte de castellano.
- Restricciones de licencia: Apache 2.0, que permite uso comercial, modificacion y redistribucion; no se han documentado restricciones adicionales en la informacion disponible.
- Solo es ejecutable con libreria MLX en Apple Silicon; no se ha documentado compatibilidad con CUDA, vLLM, llama.cpp o TGI.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo dia de su publicacion: es una conversion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hodsontech/MiniCPM5-15B-A2.5B-MLX-fp16
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
