# doctorjei/Goated-Qw3.8FN-I4R-HT4

## Resumen

Goated-Qw3.8FN-I4R-HT4 es una cuantizacion GGUF de Qwen/Qwen3.8-Flash-Next, un modelo multimodal de tipo imagen-texto-a-texto, publicada por el usuario doctorjei bajo el runtime propio Goated. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta orientado a generacion de texto, razonamiento y procesamiento de imagenes con una ventana de contexto muy extensa (hasta 1M de tokens segun las pruebas de velocidad reportadas). Esta version cuantizada pesa 51.200.245.760 parametros totales y ocupa 100,9 GB en el repositorio.

La particularidad de esta publicacion es el formato de cuantizacion propietario: los expertos enrutados (MoE) se almacenan en I4R128 (4 bits con rotacion de 128 puntos, 4,125 bits por peso) y las proyecciones densas en HT4, con una cabeza de salida Q6_K y una tabla n-gram en IQ4_NL almacenada en disco. El resultado son unas 4,27 bits por peso en tiempo de ejecucion, lo que permite ejecutar un modelo de 51B en hardware de consumo de gama alta como Strix Halo (gfx1151).

Es relevante ahora porque demuestra que es posible servir un modelo multimodal de 51B con contexto de 1M de tokens en una APU de consumo, a costa de depender de un runtime no estandar (Goated) que aun no es compatible con llama.cpp ni con Gufo de serie. La licencia es Qwen Community License 1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y proyecciones densas (detalles completos no disponibles) |
| Parametros totales | 51.200.245.760 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (probado en las mediciones del autor) |
| Tipos de cuantizacion | I4R128 (expertos enrutados, 4,125 bits/peso), HT4 (proyecciones densas), Q6_K (cabeza de salida), IQ4_NL (tabla n-gram), BF16 (normas y tensores pequenos); media de 4,27 bits/peso en ejecucion |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 |
| Formato de pesos | GGUF (multi-shard, 4 ficheros de 67,2 GB en total; fichero n-gram aparte de 28,8 GB; mmproj BF16 de 0,91 GB; MTP de 4,04 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos (MoE) con componentes de atencion lineal y proyecciones densas, segun se deduce de la descripcion de los formatos de cuantizacion (los expertos enrutados se cuantizan aparte de las proyecciones de atencion, atencion lineal y expertos compartidos). El modelo incluye una tabla de embeddings por capa (n-gram table) que actua como lookup de embedding y que en esta publicacion se almacena en un fichero IQ4_NL separado, leido desde disco bajo demanda en lugar de mantenerse en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo base. La innovacion tecnica destacable de esta publicacion es el formato I4R128 con rotacion fija de 128 puntos para los expertos y el formato HT4 para las proyecciones densas, ademas del soporte de decodificacion especulativa mediante MTP (multi-token prediction) con un fichero de drafting separado.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen3.8-Flash-Next.
- Procesamiento de imagenes: el pipeline es image-text-to-text y se incluye el proyector multimodal mmproj-BF16.gguf.
- Contexto muy largo: las pruebas del autor alcanzan 987K tokens de contexto en una conversacion de agente de 83 turnos.
- Decodificacion especulativa con MTP: fichero de drafting opcional que acelera la generacion manteniendo respuestas identicas.
- Soporte de tool calling y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible, aunque el uso en conversaciones de tipo agente con tool use es el escenario principal de las pruebas de velocidad.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes conversacionales de contexto largo: el modelo mantiene conversaciones de hasta 987K tokens reutilizando la cache de conversacion y prellenando solo los tokens nuevos, lo que lo hace adecuado para asistentes que acumulan historial extenso sin reiniciar el contexto.
- Analisis de documentos muy largos: con 1M de tokens de ventana se pueden procesar informes, tesis o libros completos en una sola sesion, como demuestran las pruebas con documentos de 56K tokens y conversaciones de casi un millon.
- Procesamiento de imagenes con texto (image-text-to-text): el proyector mmproj permite tareas de descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos escaneados.
- Despliegue en hardware de consumo de gama alta: con 90,9 a 92,6 GiB de memoria GPU en pico y 25 a 26 GiB de RAM libre, encaja en APUs Strix Halo (gfx1151) para laboratorios y desarrolladores individuales sin acceso a clusters.
- Generacion de codigo y documentacion tecnica: las mediciones de NLL sobre textos de codigo y documentacion (58.142 tokens) muestran un rendimiento estable tras la cuantizacion, lo que respalda su uso en asistencia de programacion.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para estudiar el impacto de formatos de 4 bits (I4R128, HT4, IQ4_NL) en la calidad de modelos MoE multimodales de 51B.
- Servicio de inferencia con decodificacion especulativa: el MTP reduce el tiempo de decodificacion de 31,27 a unos 18,2 ms por token en prompts de agente de 1K a 10K tokens, util para aplicaciones interactivas con requisitos de latencia moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones de calidad en forma de negative log-likelihood (NLL, nats por token) comparando la tabla IQ4_NL de esta publicacion con una tabla FP8G de 8 bits:

| Texto | Tokens | Tabla FP8G | Tabla IQ4_NL (esta version) | Diferencia |
|---|---:|---:|---:|---:|
| Prosa (wikitext-2 test) | 56.728 | 1,058562 | 1,062492 | +0,37% (+0,09% a +0,63%) |
| Codigo y documentacion (Gufo, 2026) | 58.142 | 1,883539 | 1,880029 | −0,19% (−0,29% a −0,08%) |
| Tesis (2020, tecnica mixta) | 52.166 | 1,733578 | 1,733338 | −0,01% (−0,05% a +0,03%) |

En tres novelas (dos publicadas en Project Gutenberg en septiembre de 2026 y *New Grub Street*, 1891) las tablas empatan, con diferencias entre −0,01% y +0,03%.

Mediciones de velocidad (build predecesora, mismos expertos y fichero MTP, tabla FP8G, Strix Halo gfx1151, contexto de 1M, drafting MTP, temperatura 0):

| Contexto | Turnos | Prefill (ms por token nuevo) | Decode (ms por token) | Aceptacion MTP |
|---|---:|---:|---:|---:|
| 46K, arranque en frio | 1 | 0,637 | — | — |
| hasta 128K | 9 | 0,931 | 14,95 | 66,3% |
| 128K a 256K | 10 | 1,064 | 15,81 | 67,6% |
| 256K a 512K | 25 | 1,650 | 17,17 | 73,1% |
| 512K a 987K | 39 | 1,750 | 15,81 | 80,9% |

Drafting MTP en esta version (8 prompts de agente de 1K a 10K tokens, 256 tokens de salida, temperatura 0): sin drafting 31,27 ms por token; con MTP 18,27 y 18,10 ms por token, con aceptacion del 68,1%.

## Requisitos de hardware

- VRAM estimada: pico de 90,9 a 92,6 GiB de memoria GPU con cache de prompt en RAM activada; 86,3 a 86,4 GiB con la cache desactivada (`--cache-ram-bytes off`, libera unos 5 GiB).
- RAM del sistema: minimo de 25,0 a 25,9 GiB libres con cache activada; 31,7 GiB con cache desactivada. La tabla n-gram (28,8 GB) se lee desde disco y no se mantiene en memoria.
- GPU recomendadas: APU Strix Halo (gfx1151) es el hardware de referencia medido. No hay datos publicados para A100, H100 o RTX 4090; por el tamano (100,9 GB de repo, 67,2 GB de pesos de texto) no cabe en GPUs de consumo con 24 GB de VRAM.
- Cabe en GPU de consumo: no en el sentido habitual; requiere una APU con memoria unificada de al menos 96 GB o un sistema con suficiente VRAM y RAM combinadas.
- Opciones de despliegue: exclusivamente el runtime Goated (doctorjei/goated-halo, rama `main`, commit `657a99a2` o posterior; primera release etiquetada prevista `halo-0.1`). llama.cpp y Gufo estandar no pueden cargar estos pesos todavia.
- Latencia y throughput: prefill de 0,637 a 1,750 ms por token nuevo segun el tramo de contexto; decodificacion de 14,95 a 17,17 ms por token con MTP en contexto largo, y de unos 18,2 ms por token en prompts de agente cortos con MTP frente a 31,27 ms sin drafting.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goated-Qw3.8FN-I4R-HT4 | 51,2B | hasta 1M (probado) | GGUF propietario (Goated) | Qwen Community 1.0 | Solo runtime Goated |
| Qwen/Qwen3.8-Flash-Next (BF16) | no disponible | no disponible | safetensors | Qwen Community 1.0 | Hugging Face, runtime estandar |
| unsloth/Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | GGUF estandar | Qwen Community 1.0 | llama.cpp y derivados |
| incoai/Qwen3.8-Flash-Next-DFlash2-GGUF | no disponible | no disponible | GGUF | no disponible | No compatible con estos pesos (requiere embedding Q8_0) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un runtime no estandar: los pesos solo cargan con Goated (commit `657a99a2` o posterior); llama.cpp y Gufo estandar no son compatibles. Los pull requests a Gufo estan pendientes y no hay garantia de que se acepten.
- Incompatibilidad con DFlash2: el fichero de drafting alternativo de incoai no funciona con estos pesos porque requiere una copia Q8_0 del embedding de tokens, almacenado aqui en BF16.
- Licencia Qwen Community License 1.0: impone restricciones al uso comercial; es necesario revisar el fichero LICENSE antes de desplegar en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinacion para esta cuantizacion; las mediciones de calidad se limitan a NLL sobre textos de referencia.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue de esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Perdida de calidad por cuantizacion: la tabla IQ4_NL introduce un coste de +0,37% en NLL sobre prosa (wikitext-2), aunque en codigo y en las novelas evaluadas el efecto es nulo o ligeramente favorable.
- Requisitos de memoria elevados: pico de mas de 90 GiB de memoria GPU y minimo de 25 GiB de RAM libre, lo que limita el despliegue a sistemas con memoria unificada grande.
- Numeros de velocidad medidos sobre la build predecesora: el propio autor advierte que una nueva ejecucion sobre esta release reemplazara esas cifras.
- Fecha de creacion futura (2026-12-10) y ausencia de descargas y likes: la publicacion es muy reciente y no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8FN-I4R-HT4
- Runtime Goated: https://github.com/doctorjei/goated-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF del modelo base (proyector de imagen): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Variante DFlash2 (no compatible con estos pesos): https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
