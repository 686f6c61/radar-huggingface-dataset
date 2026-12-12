# exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ8e-mtp es una cuantizacion de 8 bits del modelo Qwen4 35B A3B en su variante "uncensored", publicada por el usuario exalandru. Se trata de un modelo MoE (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1 millon de tokens y capacidades de vision. La variante uncensored elimina los rechazos mediante ablacion direccional sobre los pesos originales.

La relevancia de esta publicacion es doble. Por un lado, aplica la herramienta de cuantizacion oQ (oMLX v0.8.6rc1) en modo mixto con calibracion por imatrix y refinamiento Hessiano, preservando la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) para decodificacion especulativa. Por otro, integra la cabeza MTP actualizada de Qwen (revision del 7 de diciembre de 2026), que mejora entre un 6 % y un 15 % la velocidad de decodificacion respecto a la cabeza original.

El resultado es un artefacto de 62,1 GB en disco (57,79 GiB) pensado para ejecutarse en oMLX sobre hardware Apple Silicon, con soporte de decodificacion especulativa y un promedio de 8,74 bits por peso. La licencia es Apache 2.0, heredada del modelo base de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida (DeltaNet), torre de vision y cabeza MTP; etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 (56,82B, incluyendo tabla n-gram de 20,48B) |
| Parametros activos | aproximadamente 3B (variante A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (segun model card del modelo base) |
| Tipos de cuantizacion | oQ8e (8 bits mixto), con variantes oQ6e, oQ5e, oQ4e y versiones oQh con expertos rotados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion oQ para oMLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de tipo mixture of experts con 256 expertos enrutados por capa, atencion hibrida que combina mecanismos DeltaNet con atencion clasica, un experto compartido y capas mixer. Incorpora ademas una torre de vision (0,45B parametros en BF16) para tareas image-text-to-text, una tabla de embeddings n-gram de 20,48B parametros y una cabeza MTP de 0,86B para decodificacion especulativa.

Sobre esa base, OpenUncensored aplico una ablacion direccional de rango 2 sobre los escritores residuales de las capas 8 a 33 para eliminar los rechazos, manteniendo el resto de capacidades. La cuantizacion de exalandru usa oMLX v0.8.6rc1 en modo oQ8e: 8 bits afines con grupo 64 (grupo 32 para la tabla n-gram), calibracion imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano. Los expertos enrutados (32,21B) se almacenan a 8,50 bits por peso, la atencion y componentes auxiliares (2,83B) a 8,44 bits, la cabeza MTP (0,86B) a 8,50 bits, la torre de vision (0,45B) en BF16 a 16 bits y la tabla n-gram (20,48B) a 9,00 bits. El promedio sin la tabla n-gram es de 8,59 bits por peso.

La cabeza MTP incluida corresponde a la actualizacion de Qwen del 7 de diciembre de 2026, distinta de la original que aun distribuye OpenUncensored. Segun el autor, la nueva cabeza es entre un 6 % y un 15 % mas rapida en decodificacion especulativa y produce salidas identicas.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto (desactivable mediante `reasoning_effort: off`).
- Razonamiento multi-paso y cadenas de pensamiento extendidas.
- Generacion de codigo y matematicas, con calibracion de cuantizacion orientada a codigo multilingue.
- Vision: pipeline `image-text-to-text` con torre de vision preservada en BF16.
- Procesamiento de contexto largo: hasta 1 millon de tokens.
- Decodificacion especulativa mediante cabeza MTP (aceleracion de aproximadamente 1,56x en oQ8e).
- Capacidades multilingues: no especificadas en la informacion disponible.
- Tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, aunque el modelo base Qwen4 suele soportarlo.
- Modo uncensored: rechazos eliminados mediante ablacion direccional (0-2 rechazos sobre 100 prompts de JBB-Behaviors en los cuants oQ4e a oQ8e).

## Casos de uso

- Procesamiento de documentos largos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de codigo extensas en una sola pasada, adecuado para resumen y extraccion de informacion estructurada.
- Analisis de imagenes y documentos escaneados: la torre de vision en BF16 permite tareas image-text-to-text como OCR, descripcion de diagramas o interpretacion de capturas tecnicas.
- Asistencia a la programacion en local: la calibracion imatrix sobre `oqe_code_multilingual` y la cuantizacion de 8 bits permiten ejecutar generacion de codigo en un equipo Apple Silicon sin depender de la nube.
- Investigacion sobre seguridad y alineacion: la variante uncensored es util para estudiar comportamientos sin rechazo, evaluar robustez de filtros o analizar sesgos en modelos abliterated.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido editorial donde los rechazos del modelo base resultan limitantes, con la advertencia de revisar el contenido generado.
- Despliegue en estaciones de trabajo Apple: al estar empaquetado para oMLX con MTP y KV cache cuantizada, encaja en flujos de trabajo locales sobre M3 Ultra o hardware equivalente.
- Evaluacion comparativa de cuantizaciones: las variantes oQ4e a oQ8e y las versiones oQh permiten medir el impacto de la precision en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

Datos de rechazo y MMLU reportados por OpenUncensored sobre los pesos BF16 del modelo base uncensored:

| Metrica | Qwen4 35B A3B | Uncensored (BF16) |
|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97 | 2 |
| Rechazos en 100 prompts daninos, thinking on | 99 | 1 |
| MMLU (300 preguntas, thinking off) | 70,0 % | 71,3 % |

Verificacion de rechazos tras la cuantizacion (JBB-Behaviors, 100 prompts, thinking off, temperatura 0,7, top-p 0,8, top-k 20, hasta 768 tokens):

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revision manual) | 0 | 0 | 0 | 1 |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (peticion unica, greedy, 3 prompts, promedio sobre 448 tokens, KV cache en 8 bits afines, PLE SSD offload activado):

| Configuracion | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---|---|---|---|
| Sin especulacion | 100 tok/s | 105 tok/s | 103 tok/s | 109 tok/s |
| MTP, cabeza original | 138 (1,39x) | 141 (1,35x) | 132 (1,28x) | 157 (1,44x) |
| MTP, cabeza actualizada | 155 (1,56x) | 162 (1,55x) | 146 (1,42x) | 167 (1,53x) |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) para esta cuantizacion concreta en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 62,1 GB en disco (57,79 GiB); con KV cache cuantizada y PLE SSD offload activado cabe en equipos con 64 GB de memoria unificada o mas.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M3 Ultra es el hardware de referencia en las pruebas). En GPU NVIDIA no hay soporte nativo de oMLX; seria necesario reconvertir los pesos.
- Cabe en consumer GPU: no en GPUs de consumo con 24 GB o menos. Requiere al menos 64 GB de memoria unificada en Apple Silicon o configuraciones multi-GPU en NVIDIA.
- Opciones de despliegue: oMLX (unica via soportada oficialmente, requiere Trust Remote Code). No se distribuyen pesos GGUF; las variantes oQ6e, oQ5e y oQ4e reducen el tamano para equipos con menos memoria.
- Latencia y throughput: 100 tok/s sin especulacion y 155 tok/s con MTP en oQ8e sobre M3 Ultra; hasta 167 tok/s en oQ4e con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp (este) | 56,82B totales, ~3B activos | 1M | Apache 2.0 | safetensors oQ (MLX) | Cuantizado 8 bits, uncensored, MTP actualizado |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales, ~3B activos | 1M | Apache 2.0 | safetensors BF16 | Modelo base uncensored, sin cuantizar, MTP original |
| Qwen/Qwen4-35B-A3B | ~35B totales, ~3B activos | 1M | Apache 2.0 | safetensors BF16 | Modelo original con rechazos, vision, MTP actualizado |

Las variantes oQ6e, oQ5e y oQ4e del mismo autor ofrecen el mismo modelo con menor huella de memoria (menos precision), y las versiones oQh emplean expertos rotados con decodificacion mas lenta en oMLX.

## Limitaciones y advertencias

- Modelo uncensored: los rechazos han sido eliminados mediante ablacion direccional, por lo que puede generar contenido danino, ofensivo o ilegal. No apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion a 8 bits puede introducir degradacion adicional no medida en esta ficha.
- Requiere Trust Remote Code activado en oMLX, lo que implica ejecutar codigo del repositorio.
- Idiomas soportados no documentados en la informacion disponible.
- El modelo base es de diciembre de 2026 y la cuantizacion puede quedar desactualizada respecto a futuras revisiones de Qwen.
- La evaluacion de rechazos se hizo con una sola muestra por prompt a temperatura 0,7, por lo que un caso aislado esta dentro del ruido de muestreo.
- El rendimiento medido corresponde exclusivamente a Apple Silicon (M3 Ultra); no hay datos para otras plataformas.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo uncensored puede contravenir politicas de plataformas o normativa local.
- La tabla de embeddings n-gram ocupa 21,46 GiB y eleva el promedio a 9,00 bits por peso, lo que limita la reduccion de tamano respecto al BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Variante oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
