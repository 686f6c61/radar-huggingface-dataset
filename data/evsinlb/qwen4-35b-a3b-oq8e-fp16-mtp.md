# evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-fp16-mtp es una cuantizacion de 8 bits en formato MLX del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario evsinlb con la herramienta oQ (oMLX 0.8.6rc1) y calibracion mediante imatrix. El objetivo es ofrecer una version reducida del modelo base que mantenga la cabeza MTP (multi-token prediction) y el codificador de vision, pensada para equipos Apple Silicon de generacion M1/M2, que tienen soporte nativo de float16 pero no de bfloat16.

El modelo base es un transformer MoE con 40 capas, tamano oculto 2048, 256 expertos con enrutamiento top-8 mas un experto compartido, atencion hibrida (30 capas de atencion lineal y 10 de atencion completa), un embedding n-gram PLE, una cabeza MTP de una capa y vision nativa, con un contexto nativo de 1.048.576 tokens. La cuantizacion ocupa 58,62 GiB en disco repartidos en 13 shards, con los tensores no cuantizados en float16.

Su relevancia radica en que la mayoria de builds MLX publicados de Qwen4 usan bf16, lo que penaliza el prefill en chips M1/M2. Esta variante mantiene el rendimiento de prefill y decode en ese hardware, conserva la decodificacion especulativa MTP y reduce el cache KV a 20 KiB por token gracias a que solo 10 de las 40 capas usan atencion completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas de atencion lineal + 10 de atencion completa), 40 capas, hidden size 2048, 256 expertos top-8 + experto compartido, PLE n-gram embedding, cabeza MTP de 1 capa, vision nativa |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B (3B activos, segun nombre del modelo) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | 8-bit affine, grupo 64 por defecto (128 en 261 tensores, 32 en 128); tensores no cuantizados en float16; calibracion imatrix oQe |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (13 shards, 58,62 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, tamano oculto de 2048 y 256 expertos con enrutamiento top-8 mas un experto compartido. La atencion es hibrida: 30 capas de atencion lineal y 10 de atencion completa con 2 cabezas KV y dimension de cabeza 256, lo que reduce el cache KV a 20 KiB por token en fp16 (2,5 GiB a 131K y 5 GiB a 262K). Incorpora un embedding n-gram PLE, una cabeza MTP de una capa para decodificacion especulativa y un codificador de vision nativo.

La cuantizacion se realizo con oMLX 0.8.6rc1 mediante oQe (imatrix-calibrated quantization), usando el corpus `oqe_code_multilingual` con 512 tokens por muestra, extendido adaptativamente a 1.024 muestras, con la cabeza MTP incluida en la calibracion y 785 entradas. La cobertura de expertos alcanzo 31.476 de 31.488 (99,96%); los 12 slots no cubiertos recurren a oQ estandar. Una pasada de refinamiento sobre 722 tensores redujo el error ponderado por Hessian un 7,5%. El build se reconstruyo a partir del checkpoint actualizado de Qwen (commit e45bb95) que modifico solo los 31 tensores de la cabeza MTP, manteniendo los 1.207 tensores del modelo principal identicos bit a bit. No se dispone de datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable.
- Generacion de codigo y matematicas (evaluado en GSM8K).
- Vision nativa: pipeline image-text-to-text con codificador de vision incluido.
- Soporte de tool calling y uso agentico (evaluado con tool-eval-bench, 69 escenarios).
- Razonamiento multi-paso mediante modo thinking.
- Decodificacion especulativa mediante cabeza MTP (multi-token prediction).
- Capacidades multilingues: no disponible (idiomas no especificados en la ficha).
- Contexto largo de hasta 1.048.576 tokens nativos.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens y a un cache KV reducido (20 KiB por token), lo que permite mantener historiales extensos sin agotar memoria.
- Generacion de codigo en produccion: soporta tool calling y modo thinking, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatizada con razonamiento multi-paso.
- Agentes autonomos en local: la puntuacion de 90 en tool-eval-bench y su soporte de tool calling lo hacen adecuado para agentes que ejecutan herramientas en equipos Apple Silicon sin depender de la nube.
- Analisis de documentos e imagenes: el codificador de vision incluido permite procesar imagenes junto con texto en un unico pipeline image-text-to-text, util para extraccion de informacion de capturas o documentos escaneados.
- Asistente de investigacion con contexto largo: el contexto de 1M tokens permite cargar articulos completos o repositorios de documentacion y hacer preguntas sobre ellos en una sola pasada.
- Despliegue en estaciones de trabajo Mac: con 58,62 GiB en disco y un pico de 66,9 GB a 200K de contexto, cabe en un M2 Ultra de 128 GB y ofrece prefill de 1.540-1.790 tok/s y decode de 117-134 tok/s con MTP.
- Servicio con batching continuo: el modelo soporta continuous batching con 171,3 tok/s a 2x, 209,5 a 4x y 271,9 a 8x en el benchmark del autor, adecuado para servir a varios usuarios en un mismo equipo.

## Benchmarks y rendimiento

Evaluacion interna de oMLX en un M2 Ultra de 128 GB, modo thinking activado, maximo 8.192 tokens, temperatura 1,0, muestra fija de 100 preguntas por test. Medido sobre la primera release (2026-12-04, oMLX 0.8.5, cabeza MTP anterior); no repetido para este build.

| Test | Resultado |
|---|---|
| MMLU | 89,0% (89,9% de las 99 respuestas que finalizaron; 1 alcanzo el limite de tokens) |
| ARC-Challenge | 95,0% |
| GSM8K | 95,0% |

Margen aproximado con 100 preguntas: ±6 puntos en MMLU y ±4 en ARC y GSM8K. El autor indica que estos datos confirman que la cuantizacion es saludable y no constituyen un ranking.

Rendimiento medido en M2 Ultra de 128 GB, oMLX 0.8.6rc1, MTP activado, PLE residente, prefill ANE desactivado, thinking activado:

| Profundidad de prompt | Prefill tok/s | Pico de memoria |
|---|---:|---:|
| 1K | 1.478,7 | 59,9 GB |
| 4K | 1.763,0 | 60,3 GB |
| 8K | 1.792,8 | 60,6 GB |
| 16K | 1.771,4 | 61,0 GB |
| 32K | 1.733,8 | 61,5 GB |
| 64K | 1.656,4 | 62,5 GB |
| 131K | 1.602,9 | 64,5 GB |
| 200K | 1.544,8 | 66,9 GB |

Decode (1.024 tokens generados, media de 5 ejecuciones, MTP activado):

| Prompt | temp 1.0 / top_p 0.95 / top_k 20 | Greedy | Aceptacion MTP |
|---|---:|---:|---:|
| ~1K tokens | 133,5 tok/s | 124,2 tok/s | 76% / 71% |
| ~16K tokens | 119,0 tok/s | 116,9 tok/s | 79% / 78% |

Batching continuo a pp1K/tg128: 171,3 tok/s a 2x, 209,5 a 4x y 271,9 a 8x (a 4x y 8x oMLX desactiva MTP a mitad de ejecucion).

Uso agentico: puntuacion 90 en tool-eval-bench (69 escenarios), deployability 87, unos 5 minutos de ejecucion.

## Requisitos de hardware

- VRAM/memoria unificada: 58,62 GiB en disco; pico medido de 59,9 GB a 1K de contexto y 66,9 GB a 200K (incluye scratch de prefill).
- GPU recomendadas: Apple Silicon de 128 GB (M2 Ultra Mac Studio es el hardware de referencia del autor). Para equipos de 64 GB existe la variante hermana de 4 bits (33,6 GiB).
- Compatibilidad consumer: disenado para Apple Silicon M1/M2 (soporte nativo de fp16, no de bf16). En M3/M4/M5 el autor recomienda un build bf16.
- Opciones de despliegue: oMLX 0.8.6 o superior (carga con "Trust Remote Code" desactivado gracias al reconocimiento por hash de los ficheros de tokenizer); otras herramientas pueden requerir `trust_remote_code=True`.
- Latencia y throughput: prefill de 1.478-1.793 tok/s segun profundidad de prompt; decode de 117-134 tok/s con MTP; batching continuo de 171-272 tok/s.
- Cache KV: 20 KiB por token en fp16 (2,5 GiB a 131K, 5 GiB a 262K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-fp16-mtp (este) | 35B totales / 3B activos | 1.048.576 | 8-bit MLX, fp16 no cuantizado, 58,62 GiB | apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-oQ4e-fp16-mtp | 35B totales / 3B activos | 1.048.576 | 4-bit MLX, fp16 no cuantizado, 33,6 GiB | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | bf16 original | apache-2.0 | Hugging Face |

La variante de 4 bits (33,6 GiB) esta pensada para maquinas de 64 GB, con la misma velocidad de prefill en M2 Ultra, decode ligeramente mas rapido y 25 GB menos de memoria. El modelo base en bf16 es la referencia sin cuantizar, pero penaliza el prefill en M1/M2 por falta de soporte nativo de bf16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan en la informacion proporcionada).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks con 100 preguntas tienen margenes de ±4 a ±6 puntos y no constituyen un ranking.
- Limitaciones de idioma: los idiomas soportados no estan disponibles en la ficha; la calibracion uso el corpus `oqe_code_multilingual`, orientado a codigo y multilingue.
- Restricciones de licencia: apache-2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Dependencia de hardware: los tensores no cuantizados en float16 estan optimizados para M1/M2; en M3/M4/M5 el autor recomienda un build bf16.
- Carga del modelo: oMLX 0.8.6 o superior lo carga con "Trust Remote Code" desactivado; versiones anteriores (incluidas las release candidates de 0.8.6) y otras herramientas pueden requerir `trust_remote_code=True` por el tokenizer de codigo personalizado.
- Cobertura de calibracion: 12 slots de expertos (de 31.488) no fueron cubiertos por el corpus y recurren a oQ estandar.
- Variabilidad de decode: la velocidad depende de la aceptacion de borradores MTP, con oscilaciones de 77 a 145 tok/s en el benchmark interno de 128 tokens.
- Tamano de parametros: el recuento de parametros no esta verificado; el tamano de 35B/3B proviene del nombre del modelo y no debe usarse para inferir VRAM.
- El rendimiento agentico (puntuacion 90) se midio en un hardware y configuracion concretos (M2 Ultra 128 GB, oMLX 0.8.6rc1, seed 42) y puede variar en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ8e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Variante de 4 bits: https://huggingface.co/evsinlb/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Benchmark de uso agentico: https://github.com/SeraphimSerapis/tool-eval-bench
