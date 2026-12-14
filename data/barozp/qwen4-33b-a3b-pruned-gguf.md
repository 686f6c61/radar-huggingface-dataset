# barozp/Qwen4-33B-A3B-Pruned-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-GGUF es una familia de cuantizaciones GGUF de 1 y 2 bits (IQ1_M a IQ2_S) derivada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El trabajo lo firma el usuario barozp, que parte de los cuantizados dinamicos de Unsloth y aplica una poda de expertos enrutados: conserva 230 de los 256 expertos por capa (elimina el 10,2 %), lo que deja el modelo en 32.540.702.592 parametros (32,54 B). El objetivo es claro: hacer que un MoE de ~35 B pueda ejecutarse en GPUs de consumo de 12 o 16 GB de VRAM, algo imposible con los pesos completos.

La relevancia de esta ficha esta en su enfoque de ingenieria: no es una simple cuantizacion, sino una poda de expertos combinada con cuantizacion de muy baja precision y el uso de un fichero "engram" (tabla de n-gramas) que se mapea desde disco sin consumir VRAM adicional. El autor publica metricas de divergencia KL (KLD) frente al modelo original y comparaciones estadisticas con los ficheros de Unsloth del mismo tamano, lo que permite elegir el fichero segun la tarjeta grafica disponible.

La coleccion incluye variantes hermanas con 205 y 218 expertos (29 B y 31 B), una version sin censura y una conversion MLX para Apple Silicon. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, derivada de Qwen4-35B-A3B; poda de expertos enrutados (230 de 256 por capa) |
| Parametros totales | 32.540.702.592 (32,54 B); modelo base original de ~35 B |
| Parametros activos | 3 B (sufijo A3B del modelo base) |
| Longitud de contexto | 32k verificado en los ficheros (16k y 32k probados); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (1 y 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero engram auxiliar IQ4_NL o Q2_0 |
| Tamano del repo | 108,2 GB (incluye todos los ficheros y el engram) |
| Descargas | 15.164 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con 256 expertos enrutados por capa y aproximadamente 3 B de parametros activos por token (de ahi el sufijo A3B). Esta version podada conserva 230 expertos por capa, eliminando el 10,2 % de los expertos enrutados, lo que reduce el total a 32,54 B de parametros. La poda se aplica sobre los cuantizados dinamicos de Unsloth (unsloth/Qwen4-35B-A3B-GGUF), no sobre los pesos originales en alta precision.

La innovacion principal es la combinacion de tres tecnicas: poda de expertos, cuantizacion de 1-2 bits con imatrix y un fichero "engram" (tabla de n-gramas en formato GGUF, IQ4_NL por defecto de 11,52 GB o Q2_0 de 5,77 GB) que llama.cpp mapea en memoria desde disco y lee bajo demanda, sin ocupar VRAM. El autor reporta KLD frente al Q8_0 sin podar: 0,1660 (IQ1_M), 0,1380 (IQ2_XXS), 0,1179 (IQ2_XS) y 0,1020 (IQ2_S). No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el repo).
- Razonamiento y respuesta a preguntas de conocimiento general, medido con MMLU-Pro (puntuacion del modelo completo 79,01-79,33 sobre 100 en los conjuntos de evaluacion citados).
- Razonamiento matematico basico, evaluado con GSM8K (resultado empatado con la alternativa de Unsloth segun la model card).
- Ejecucion local en llama.cpp con soporte de contexto de 16k y 32k.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de 12 GB: cargar IQ2_XXS (10,88 GB, pico de 10.818 MiB a 16k con KV q8_0) permite ejecutar un MoE de 32,54 B en tarjetas como RTX 3060 de 12 GB o RTX 4070, manteniendo 16k o 32k de contexto.
- Despliegue en GPU de 16 GB: IQ2_XS (11,87 GB, pico de 11.760 MiB) encaja en RTX 4060 Ti 16 GB, RTX 4080 o A4000, con KLD de 0,1179 frente al original, a la par de los ficheros de Unsloth del mismo tamano.
- Prototipado y experimentacion sin infraestructura de datacenter: el formato GGUF con llama.cpp permite probar un MoE grande en estaciones de trabajo modestas, algo inviable con los pesos completos.
- Asistentes conversacionales de contexto largo: con 32k tokens verificados y KV cache q8_0, el modelo puede mantener conversaciones multi-turno o procesar documentos extensos en local.
- Evaluacion comparativa de tecnicas de compresion: investigadores pueden reproducir las metricas de KLD y MMLU-Pro del autor para estudiar el impacto de la poda de expertos frente a la cuantizacion pura.
- Uso en pipelines de generacion de texto por lotes: al ser compatible con endpoints y llama.cpp, puede integrarse en servicios de inferencia autoalojados donde la VRAM es la restriccion principal.
- Variante sin censura: el repo hermano Qwen4-33B-A3B-Pruned-Uncensored-GGUF cubre escenarios de investigacion que requieren menos filtrado, con el mismo recuento de expertos y niveles de cuantizacion.

## Benchmarks y rendimiento

| Metrica | IQ1_M | IQ2_XXS | IQ2_XS | IQ2_S | Referencia |
|---|---:|---:|---:|---:|---|
| KLD vs Q8_0 sin podar (menor mejor) | 0,1660 | 0,1380 | 0,1179 | 0,1020 | Unsloth UD-IQ2_XS: 0,0959 |
| MMLU-Pro (3.000 items, sobre 100) | 79,33 (modelo completo) | no disponible | 75,70 | 76,33 | Unsloth UD-IQ2_XXS: 76,50; UD-IQ2_XS: 78,10 |
| MMLU-Pro (12.032 items) | 79,01 (modelo completo) | no disponible | no disponible | no disponible | no disponible |
| GSM8K | empatado con Unsloth UD-IQ1_S | no disponible | no disponible | no disponible | no disponible |

El autor indica que IQ1_M e IQ2_XXS superan a los ficheros de Unsloth del mismo tamano en KLD (9,6 % y 6,4 % menos), IQ2_XS esta a la par e IQ2_S queda por detras (3,2 % peor). Las diferencias en MMLU-Pro se acompanan de intervalos de confianza bootstrap del 95 %.

## Requisitos de hardware

- VRAM estimada: 9,91 GB (IQ1_M), 10,88 GB (IQ2_XXS), 11,87 GB (IQ2_XS) y 12,80 GB (IQ2_S) solo para los pesos; los picos medidos con KV cache q8_0 a 16k son 9.904, 10.818, 11.760 y 12.654 MiB respectivamente.
- GPU de 12 GB: IQ1_M e IQ2_XXS caben a 16k y 32k de contexto (regla del autor: pico ≤ VRAM − 768 MiB).
- GPU de 16 GB: IQ2_XS e IQ2_S caben a 16k y 32k.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4060 Ti 16 GB, RTX 4080 16 GB; en el extremo superior, A4000 16 GB. No se citan A100 ni H100 porque el objetivo del repo es hardware de consumo.
- El fichero engram (11,52 GB o 5,77 GB) no consume VRAM: se mapea desde disco y se carga con la opcion `--ple`.
- Opciones de despliegue: llama.cpp (formato nativo), endpoints compatibles; vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Las mediciones de VRAM se hicieron en Colab CUDA, no en las tarjetas objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-33B-A3B-Pruned IQ2_XS (este repo) | 32,54 B (3 B activos) | 32k | 0,1179 | 75,70 | Apache 2.0 | GGUF |
| Unsloth Qwen4-35B-A3B UD-IQ2_XXS | ~35 B | no disponible | 0,1189 | 76,50 | Apache 2.0 | GGUF |
| Unsloth Qwen4-35B-A3B UD-IQ2_XS | ~35 B | no disponible | 0,0959 | 78,10 | Apache 2.0 | GGUF |
| Qwen4-29B-A3B-Pruned IQ1_M (repo hermano) | ~29 B | 32k | 0,1968 | 71,40 | Apache 2.0 | GGUF |

La ventaja de este repo frente a Unsloth esta en la clase de 10-12 GB: el 29B IQ1_M es el unico fichero estandar que cabe en 10 GB con 1.134 MiB libres a 16k, y el 33B IQ2_XXS ofrece menor KLD que UD-IQ1_M (0,1380 frente a 0,1490) en la clase de 12 GB.

## Limitaciones y advertencias

- La poda de expertos degrada el modelo respecto al original: incluso el mejor fichero (IQ2_S) tiene KLD de 0,1020, y los de 1 bit superan 0,16.
- IQ2_S queda por detras de Unsloth UD-IQ2_XS tanto en KLD como en MMLU-Pro (−1,77 puntos con IC del 95 % que excluye el cero); no es la mejor opcion en 16 GB si se prioriza calidad.
- Las cuantizaciones de 1-2 bits son propensas a artefactos, repeticiones y errores en tareas de razonamiento largo; el autor no documenta pruebas mas alla de MMLU-Pro y GSM8K.
- Las mediciones de VRAM se hicieron en Colab CUDA, no en las tarjetas objetivo, por lo que el margen real puede variar.
- El fichero engram es obligatorio para el funcionamiento previsto y anade 5,77-11,52 GB de disco; sin el, el comportamiento no esta documentado en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera del ingles sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los cuantizados de Unsloth deben respetar sus propias condiciones; verificar antes de produccion.
- Riesgo de alucinacion y sesgos: no documentados por el autor; se heredan del modelo base Qwen4-35B-A3B.
- Solo 1 like y 15.164 descargas: comunidad pequena, sin validacion independiente de las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante con 205 expertos (29 B): https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante con 218 expertos (31 B): https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Variante sin censura: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Conversion MLX para Apple Silicon: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-oQ3e-MLX
