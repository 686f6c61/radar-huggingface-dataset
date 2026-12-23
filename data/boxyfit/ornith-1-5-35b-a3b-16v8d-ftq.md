# BoxyFit/Ornith-1.5-35B-A3B-16V8D-FTQ

## Resumen

Ornith-1.5-35B-A3B-16V8D-FTQ es una cuantizacion adaptativa del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario BoxyFit en formato GGUF y disenada especificamente para ejecutarse en GPUs de 16 GB de VRAM con solo 8 GB de RAM disponible. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, con una ventana de contexto maxima de 262.144 tokens.

La relevancia de esta ficha radica en su enfoque de despliegue: el pack completo de 10,4 GiB en disco mantiene todo el pool de expertos enrutados dentro de la VRAM (8,82 GiB), de modo que la RAM del sistema no limita la velocidad de decodificacion. La cuantizacion emplea tipos adaptativos de trellis (TQ2_T en las proyecciones gate/up y TQP5 en las proyecciones down), mientras que las capas de atencion permanecen en alta precision.

El modelo esta etiquetado con licencia MIT y es compatible unicamente con el motor Strata (version >= 0.1.75), no con llama.cpp ni con los ecosistemas derivados como Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 262.144 tokens (maximo del motor); techo medido en esta tarjeta: 260.874 tokens de prompt |
| Tipos de cuantizacion | FTQ adaptativo: TQ2_T en gate/up, TQP5 en down; atencion en alta precision; etiqueta de archivo Q2_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (solo compatible con Strata; no carga en llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-35B-A3B es un transformer con arquitectura Mixture of Experts de 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La cuantizacion FTQ (adaptive Trellis quant) aplica tipos de cuantizacion diferenciados por proyeccion: TQ2_T para gate/up y TQP5 para down, manteniendo las capas de atencion en alta precision. El resultado ocupa 10,4 GiB en disco y alcanza una perplejidad de 8,90 +/- 0,45 en wikitext-2 (medida con llama-perplexity, contexto 512, 11 chunks).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El pack incluye la cabeza de borrador propia del modelo para decodificacion especulativa mediante la opcion `--mtp` del motor Strata: con `--mtp 2` los picos de conversacion alcanzan 298,5 t/s de mediana (1,40x respecto a la linea base sin MTP), aunque a contextos largos MTP penaliza el rendimiento (75,8 frente a 89,0 t/s a 47K; 44,8 frente a 55,9 a 94K; 26,5 frente a 36,8 a 161K).

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 262.144 tokens.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; no se detallan en la informacion disponible).
- Decodificacion especulativa mediante cabeza de borrador integrada (`--mtp 2` para conversacion, `--mtp 0` para lectura de contexto largo).
- Soporte de KV cache cuantizada (`--kv q4_0`) para reducir huella de memoria en contextos extensos.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Procesamiento de documentos extensos en equipos de sobremesa: con 262.144 tokens de contexto y un techo medido de 260.874 tokens de prompt, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada sobre una GPU de 16 GB, manteniendo la RAM del sistema libre.
- Asistente conversacional local en estaciones de trabajo con 16 GB de VRAM: usando `--mtp 2`, los picos de decodificacion alcanzan 298,5 t/s de mediana, adecuado para interaccion en tiempo real sin depender de la nube.
- Analisis de repositorios y generacion de codigo en entornos con restricciones de memoria: el pool de expertos completo reside en VRAM (8,82 GiB), por lo que el rendimiento no se degrada aunque el sistema operativo consuma la mayor parte de la RAM.
- Despliegue en portatiles o mini-PC con GPU de 16 GB: la escalera de limites de RAM verificada (16, 12, 8, 6 y 4 GiB con swap desactivado) demuestra velocidad de decodificacion identica dentro de 0,3 t/s, lo que permite ejecutar el modelo en maquinas con poca memoria libre.
- Resumen y extraccion de informacion sobre corpus largos: a 94K de contexto el modelo decodifica a 55,0 t/s con prefill de 850 t/s, viable para tareas batch de analisis documental.
- Evaluacion comparativa de cuantizaciones: la perplejidad publicada (8,90 +/- 0,45 en wikitext-2) permite contrastar el impacto de la cuantizacion FTQ frente a otras recetas sobre el mismo modelo base.
- Inferencia con presupuesto de memoria estricto en contenedores: el pack funciona bajo cgroups con MemoryMax de hasta 4 GiB sin swap, adecuado para entornos orquestados con limites duros.

## Benchmarks y rendimiento

Rendimiento medido en RTX 5070 Ti (16 GB VRAM) con el motor Strata 0.1.75, bajo un cgroup de 8 GiB de RAM y swap desactivado, decodificacion greedy (temperatura 0), `--mtp 0`:

| Contexto | Decode (t/s) | Prefill (t/s) | Tiempo de prefill | VRAM (GiB) | RAM (GiB) | Descarga (GiB) | Perplejidad |
|---|---|---|---|---|---|---|---|
| 11K | 155,1 | 1712 | 6,2 s | 14,8 | 8 | 10,4 | 8,90 |
| 47K | 86,7 | 1369 | 34 s | 14,8 | 8 | 10,4 | 8,90 |
| 94K | 55,0 | 850 | 1,8 min | 14,8 | 8 | 10,4 | 8,90 |
| 261K | 21,4 | 159 | 27 min | 14,8 | 8 | 10,4 | 8,90 |

Datos adicionales: prompts de longitud conversacional decodifican a ~202 t/s en el marco con limite de 8 GiB (212,6 t/s sin limite); con `--mtp 2` los picos de conversacion alcanzan 298,5 t/s de mediana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 14,8 GiB medidos en RTX 5070 Ti con contexto de hasta 261K y KV cache q4_0; el pool de expertos enrutados ocupa 8,82 GiB dentro de la VRAM.
- RAM del sistema: 8 GiB recomendados; verificado funcionando con limites de 16, 12, 8, 6 y 4 GiB sin swap y sin perdida de velocidad (diferencia <= 0,3 t/s). El working set del motor es de ~2 GiB y el archivo de 10,4 GiB se transmite una vez al arranque con cache evictable.
- GPU recomendadas: RTX 5070 Ti (16 GB) es la plataforma de referencia medida. Cualquier GPU con al menos 16 GB de VRAM deberia poder alojar el pack completo, aunque no se han publicado mediciones en otras tarjetas.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores (por ejemplo, RTX 5070 Ti, RTX 4080, RTX 4090). No cabe en tarjetas de 8 GB sin derramar el pool de expertos a RAM.
- Opciones de despliegue: exclusivamente Strata >= 0.1.75. No es compatible con llama.cpp, Ollama ni LM Studio, ya que los tipos trellis adaptativos (TQ2_T, TQP5) no cargan en llama.cpp. El autor menciona un gemelo "FIQ" para esos ecosistemas, no disponible en esta publicacion.
- Comando de ejecucion: `strata --serve --native Ornith-1.5-35B-A3B-16V8D-FTQ-Q2_0.gguf --max-context 262144 --kv q4_0 --prefill auto`.
- Latencia y throughput: ver tabla de benchmarks; el prefill a 261K tarda 27 minutos, por lo que contextos muy largos implican una latencia inicial considerable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-16V8D-FTQ (este) | 35B totales / 3B activos | 262.144 | MIT | GGUF / solo Strata | 10,4 GiB en disco, 14,8 GiB VRAM, perplejidad 8,90 |
| Ornith-1.5-35B-A3B (base) | 35B totales / 3B activos | no disponible | MIT | safetensors (presumible) | Modelo sin cuantizar; requisitos de memoria muy superiores |
| Gemelo FIQ (mencionado por el autor) | 35B totales / 3B activos | no disponible | MIT | GGUF / llama.cpp, Ollama, LM Studio | No publicado en esta ficha; compatibilidad con ecosistema llama.cpp |

No se dispone de datos de rendimiento de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el pack solo carga en Strata >= 0.1.75; no funciona en llama.cpp, Ollama ni LM Studio, lo que limita su integracion en pipelines existentes.
- La etiqueta Q2_0 del nombre de archivo es una convencion del Hub para el buscador de cuantizaciones y no refleja la receta real (TQ2_T + TQP5), lo que puede confundir en comparaciones automaticas.
- Perplejidad de 8,90 +/- 0,45 en wikitext-2: no se ofrece comparacion con el modelo base sin cuantizar, por lo que no se cuantifica la perdida de calidad introducida por la cuantizacion.
- A contextos muy largos el rendimiento cae de forma marcada (21,4 t/s a 261K) y el prefill tarda 27 minutos, lo que hace inviable el uso interactivo con contextos extremos.
- MTP penaliza el rendimiento a contexto largo: usar `--mtp 2` solo para conversacion y `--mtp 0` para lectura.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- Licencia MIT: permite uso comercial, pero el modelo base y el pack no incluyen garantias ni documentacion sobre datos de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por parte de la comunidad.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la evaluacion de capacidades depende unicamente de la perplejidad y las metricas de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/BoxyFit/Ornith-1.5-35B-A3B-16V8D-FTQ
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- SHA-256 del archivo GGUF: `7e25928c59d4b940c54cf49f608367bc46ca15eae925003328c67a8959a7a103`
