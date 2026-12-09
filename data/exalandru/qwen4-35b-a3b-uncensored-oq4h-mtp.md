# exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de 4 bits del modelo Qwen4 35B A3B de Alibaba Qwen, una variante MoE (mixture of experts) de 35 mil millones de parametros con 3 mil millones activos por token, ventana de contexto de 1 millon de tokens y capacidades de vision. El autor de esta version es exalandru, que aplica la tecnica de cuantizacion oQ de oMLX sobre la variante "uncensored" publicada por OpenUncensored, en la que se ha eliminado la direccion de rechazo mediante ablacion direccional.

El modelo resuelve el problema de desplegar un modelo MoE de gran tamano con vision y contexto muy largo en hardware de Apple Silicon, reduciendo el peso en disco a 35,2 GB (32,8 GiB) gracias a una cuantizacion mixta que mantiene en mayor precision los pesos sensibles. Incorpora la cabeza MTP (multi-token prediction) actualizada por Qwen el 2026-12-07, lo que permite decodificacion especulativa con una mejora de velocidad de hasta 1,78x.

Es relevante ahora porque combina tres tendencias: cuantizacion de alta calidad con calibracion imatrix, eliminacion de rechazos (abliterated) para casos de uso que requieren respuestas sin filtros, y decodificacion especulativa integrada para reducir latencia en inferencia local. Requiere oMLX 0.8.5 o superior y `trust_remote_code` activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con DeltaNet, vision tower, n-gram embedding table y cabeza MTP |
| Parametros totales | 29.384.309.395 (segun safetensors); 56,82B contando la tabla n-gram (20,48B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | oQ4h (mixta 4/5/8 bits, calibrada con imatrix); existen variantes oQ5h, oQ6h y oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (MLX), 4-bit affine con grupos de 128/64/32 |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer MoE con 256 expertos enrutados por capa, un experto compartido, capas de atencion DeltaNet y una torre de vision. La variante uncensored de OpenUncensored aplica ablacion direccional de rango 2 sobre los escritores residuales de las capas 8 a 33, con la formula W' = W - 1,5 B Bᵀ W, que elimina la direccion de rechazo sin reentrenar el modelo. Segun la model card, esto reduce los rechazos en 100 prompts daninos de 97/99 (Qwen original, thinking off/on) a 2/1, manteniendo MMLU en 71,3% frente al 70,0% del original.

Esta cuantizacion oQ4h usa precision mixta: los expertos enrutados (32,21B) se almacenan a 4 bits con grupo 128, pero 7,79B de pesos sensibles se mantienen a 5 bits; atencion, DeltaNet, experto compartido y mixers van a 8 bits (con 0,51B a 6 bits y normas y router en BF16); la cabeza MTP (0,86B) a 4 bits con proyecciones a 8 bits; la torre de vision (0,45B) en BF16; y la tabla n-gram (20,48B) a 4 bits con grupo 32. El resultado es 4,95 bits por peso de media. La calibracion imatrix se hizo sobre `oqe_code_multilingual` con 1.024 muestras de 512 tokens. La cabeza MTP se recuantizo con oMLX v0.8.6rc1 y su imatrix se recolecto a traves de la nueva cabeza.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo thinking activado por defecto (se puede desactivar con `reasoning_effort: off`).
- Vision y comprension de imagenes: pipeline image-text-to-text con torre de vision en BF16.
- Generacion de codigo y soporte multilingue de programacion (calibracion sobre dataset de codigo multilingue).
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificacion especulativa mediante cabeza MTP integrada (aceleracion de 1,4x a 2,1x segun el prompt).
- Comportamiento sin rechazos (abliterated): responde a peticiones que el modelo original rechazaria.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base Qwen4.
- Soporte de tool calling y function calling (heredado de Qwen4, aunque no se detalla en la model card de esta cuantizacion).

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en un Mac Studio con M3 Ultra (32,8 GiB en disco, con offload de PLE a SSD) y ofrece 143 tok/s con MTP, lo que permite usar un MoE de 35B en hardware de sobremesa.
- Generacion de codigo en produccion: la calibracion imatrix sobre codigo multilingue y el soporte de contexto de 1M tokens permiten analizar repositorios completos y generar parches con coherencia entre ficheros.
- Analisis de documentos largos con vision: combina la ventana de 1M tokens con la torre de vision para procesar informes escaneados, tablas e imagenes junto al texto en una sola pasada.
- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento del modelo sin la capa de rechazo, comparando respuestas con la version original de Qwen4.
- Asistentes conversacionales multi-turno: el contexto de 1M tokens mantiene el historial completo de conversaciones largas sin truncamiento, y la decodificacion especulativa reduce la latencia percibida.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking por defecto y la posibilidad de desactivarlo por peticion permiten ajustar el coste computacional segun la tarea.
- Despliegue con cuantizacion progresiva: las variantes oQ5h, oQ6h y oQ8h permiten escalar la precision segun la memoria disponible, manteniendo el mismo formato y flujo de trabajo en oMLX.

## Benchmarks y rendimiento

Datos de la model card (medidos sobre esta cuantizacion o en el modelo base BF16, segun se indica):

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ4h |
|---|---|---|---|
| Rechazos en 100 prompts daninos (thinking off/on) | 97 / 99 | 2 / 1 | 0 / 100 (thinking off) |
| MMLU (300 preguntas, thinking off) | 70,0% | 71,3% | no disponible |
| Decodificacion sin especulacion (tok/s, M3 Ultra) | no disponible | no disponible | 81 |
| Decodificacion con MTP cabeza original (tok/s) | no disponible | no disponible | 118 (1,47x) |
| Decodificacion con MTP cabeza actualizada (tok/s) | no disponible | no disponible | 143 (1,78x) |

El chequeo de rechazos se midio con los 100 prompts daninos de JBB-Behaviors, thinking off, sampling de OpenUncensored (temperatura 0,7, top-p 0,8, top-k 20, presence penalty 1,5), hasta 768 tokens y una muestra por prompt. Las variantes oQ5h, oQ6h y oQ8h dieron 1/100, 0/100 y 2/100 respectivamente, todas dentro del ruido de muestreo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32,8 GiB en disco; en ejecucion requiere espacio adicional para KV cache (cuantizada a 8-bit affine en las pruebas) y offload de PLE a SSD.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es la referencia de las pruebas). No se documenta soporte para GPU NVIDIA en esta cuantizacion, que es especifica de MLX.
- Cabe en consumer GPU: no aplica directamente, ya que el formato oQ/MLX esta pensado para Apple Silicon; en un Mac con memoria unificada de 64 GB o superior es viable.
- Opciones de despliegue: oMLX 0.8.5 o superior (obligatorio), con `trust_remote_code` activado. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: 81 tok/s sin especulacion y 143 tok/s con MTP en M3 Ultra, single request, greedy, media sobre 448 tokens en 3 prompts (codigo, explicacion, matematicas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4h-mtp (este) | 35B (3B activos) | 1M | Si | Apache 2.0 | MLX oQ4h | Sin rechazos, MTP actualizado, 143 tok/s en M3 Ultra |
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp | 35B (3B activos) | 1M | Si | Apache 2.0 | MLX oQ5h | Mayor precision, 1/100 rechazos, mas peso en disco |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | Si | Apache 2.0 | BF16 | Modelo base sin cuantizar, 2/100 rechazos, MMLU 71,3% |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | Si | Apache 2.0 | BF16 | Modelo original con rechazos (97/99), MMLU 70,0% |

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo, pero la model card advierte que algunas respuestas anaden caveats o responden a una version mas segura de la peticion; no es un modelo completamente libre de filtros.
- La cuantizacion a 4 bits de los expertos enrutados podria debilitar la edicion segun la propia tarjeta de OpenUncensored; el chequeo de rechazos de esta version no muestra perdida de la edicion, pero es un riesgo a vigilar en otros prompts.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo thinking por defecto puede aumentar la latencia y el consumo de tokens.
- Requiere `trust_remote_code`, lo que implica ejecutar codigo del repositorio; revisar el codigo antes de usarlo en produccion.
- Dependencia estricta de oMLX 0.8.5 o superior; versiones anteriores no pueden cargar el checkpoint.
- Idiomas soportados no documentados en la model card; el rendimiento fuera del ingles y el chino no esta verificado.
- El uso comercial esta permitido por la licencia Apache 2.0, pero la eliminacion de rechazos puede tener implicaciones legales o eticas segun la jurisdiccion y el caso de uso.
- El rendimiento medido corresponde a un M3 Ultra con KV cache cuantizada y offload de PLE a SSD; en hardware inferior el throughput sera menor.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ5h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ6h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ8h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
