# Avifenesh/Qwen4-35B-A3B-4090-lane

## Resumen
Repositorio de ficheros auxiliares ("lane files") publicado por Avifenesh para ejecutar Qwen4-35B-A3B en una unica RTX 4090 de 24 GB mediante el motor de inferencia memra. No contiene pesos completos del modelo, sino artefactos de soporte: una tabla n-gram PLE cuantizada en NVFP4 (11,5 GB), un checkpoint de drafter Tether v4 reentrenado contra la build EXL3, una lista de 65.536 token ids mas frecuentes para reducir el draft head y checksums.

El valor principal es de rendimiento: con estos ficheros, memra decodifica la build EXL3-24GB de Qwen4-35B-A3B a 264,1 tok/s en una RTX 4090 usando Tether como drafter con decodificacion especulativa, frente a 141,1 tok/s sin drafter. Las continuaciones de Tether fueron token a token identicas a decodificacion greedy simple en las ocho prompts medidas.

Es relevante porque documenta una via practica y reproducible para servir un MoE de 35B con 3B activos en hardware consumer (24 GB VRAM, 20 GB RAM) manteniendo exactitud greedy. La licencia es Apache 2.0, heredada de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen4-35B-A3B; este repo contiene artefactos auxiliares: tabla n-gram PLE, drafter Tether, lista de tokens) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 por 16 valores y una escala F32) para la tabla n-gram; int8 y bf16 en las rutas de ejecucion del motor |
| Idiomas soportados | no disponibles (la medicion incluye prompts en ruso y hebreo ademas de ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ngram-nvfp4.safetensors, 11,5 GB); texto plano para tether-trim-64k.txt; SHA256SUMS para verificacion |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token. Este repositorio no incluye los pesos del modelo, sino tres componentes de soporte para el motor memra:

- `ngram/ngram-nvfp4.safetensors`: conversion a NVFP4 de la tabla n-gram FP8 que Qwen publico con Qwen4-35B-A3B (capa 1, arquitectura PLE). La tabla original ocupa 20,8 GB y el modelo la lee en cada token; en NVFP4 cabe en RAM de 20 GB, lo que elimina esperas de disco (lecturas de 4 KB a 433 µs de mediana). Coste de exactitud frente a la tabla de 8 bits: KL media de 0,014 y 97,5% de acuerdo top-1 sobre 1.024 posiciones teacher-forced.
- `tether-exl3-retrain/`: Tether v4 entrenado 2.400 pasos adicionales contra la build EXL3. Segun el autor, midio igual que el Tether publicado, por lo que los resultados reportados usan el checkpoint publicado.
- `tether-trim-64k.txt`: los 65.536 token ids mas frecuentes del corpus de entrenamiento de Tether (98,7% de sus tokens), para un draft head mas pequeno.

La decodificacion especulativa usa Tether como drafter con profundidad de draft 5 y verificacion solo del prefijo que Tether puntua con 0,3 o mas. El motor combina kernels int8 en tensor cores para slabs densos, proyecciones de Tether en int8, copias bf16 exactas para indexer y PLE, y el experto compartido en un segundo stream de CUDA.

## Capacidades
- Generacion de texto autoregresiva con decodificacion greedy determinista.
- Decodificacion especulativa con drafter Tether (hasta profundidad 5) manteniendo salida identica a greedy en las pruebas del autor.
- Ejecucion en una unica GPU consumer de 24 GB con el motor memra.
- Soporte multilingue parcial observado en las pruebas: prompts en Python, plan de agente, prosa, refactor de JavaScript, resumen, ruso, hebreo y aritmetica.
- Generacion de codigo y planes de agente (evaluados en las prompts de prueba).
- No disponible: tool calling, function calling, modo thinking, vision, audio, capacidades de agente multi-paso.

## Casos de uso
- Servir Qwen4-35B-A3B en una unica RTX 4090: usar estos ficheros con memra para obtener 264,1 tok/s de decodificacion, adecuado para prototipos locales de alta velocidad sin GPU de datacenter.
- Investigacion de decodificacion especulativa: el repositorio documenta paso a paso como subir de 153,1 a 264,1 tok/s y que tecnicas no ayudaron, util como referencia reproducible para experimentos con drafters.
- Maquinas con RAM limitada (20 GB): la tabla n-gram en NVFP4 evita el thrashing de page cache que ocurre con la tabla FP8 de 20,8 GB, permitiendo inferencia estable en equipos modestos.
- Evaluacion de exactitud de cuantizacion: la comparacion KL 0,014 y 97,5% top-1 frente a la tabla de 8 bits sirve para decidir si el ahorro de memoria justifica la perdida de exactitud en una tarea concreta.
- Generacion de codigo en local: las prompts de prueba incluyen Python y refactor de JavaScript, escenarios tipicos de asistencia de codigo en estacion de trabajo con una 4090.
- Benchmarking de motores de inferencia: los scripts de reproduccion y el probe `qwen4exp_ids` permiten comparar memra con otros motores (vLLM, llama.cpp) bajo la misma carga.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta mediciones de velocidad de decodificacion en una RTX 4090 con 20 GB de RAM de host y disco virtual lento, sobre ocho prompts cortas, greedy, hasta 256 tokens nuevos, con media geometrica de tasas de decodificacion entre 217 y 332 tok/s:

| Configuracion | Decode tok/s |
|---|---:|
| Punto de partida: tronco denso int8, lanzamientos agrupados, grafos de verify y draft, profundidad 2 | 153,1 |
| Tabla n-gram en RAM (este repositorio) | 217,2 |
| Proyecciones de Tether en int8 | 224,0 |
| Indexer y proyecciones PLE en copias bf16 exactas | 229,3 |
| Kernel int8 en tensor cores para slabs densos, profundidad 3 | 229,3 |
| Draft head sobre la lista de 64K tokens (este repositorio) | 237,5 |
| Profundidad de draft 5, verificar solo prefijo con score >= 0,3 | 251,6 |
| Proyecciones int8 de Tether en tensor cores | 255,0 |
| Experto compartido en segundo stream de CUDA | 264,1 |

Sin drafter, el mismo motor decodifica las mismas prompts a 141,1 tok/s. No hay fila comparativa con otros motores en la misma maquina.

## Requisitos de hardware
- GPU: RTX 4090 (24 GB VRAM) con CUDA 13; el autor no reporta otras GPU probadas.
- RAM de host: 20 GB en el equipo de prueba; con 32 GB o mas la tabla n-gram de 8 bits cabe en cache de paginas y no seria necesario el fichero NVFP4 (no medido por el autor).
- Disco: aproximadamente 55 GB para los checkpoints EXL3-24GB, Tether y lane files.
- VRAM estimada: no disponible de forma explicita; la build EXL3-24GB esta disenada para caber en 24 GB.
- Despliegue: motor memra (Rust, binario `qwen4exp_ids`) en el commit `7d4eb622e3` de la rama `perf/q4-ada-x3dense-1218`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 264,1 tok/s con drafter Tether y 141,1 tok/s sin drafter, media geometrica de ocho prompts cortas; latencia por token no reportada de forma individual.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye comparaciones con otros modelos ni con otros motores de inferencia en el mismo hardware. El unico punto de comparacion interno es la configuracion sin drafter (141,1 tok/s) frente a la configuracion con Tether (264,1 tok/s).

## Limitaciones y advertencias
- Este repositorio no contiene los pesos del modelo: requiere descargar Qwen4-35B-A3B-EXL3-24GB y Qwen4-35B-A3B-Tether por separado.
- Las mediciones son de ocho prompts cortas con contexto corto (hasta 256 tokens nuevos); no se han medido contextos largos ni cargas concurrentes.
- No hay comparacion con otros motores en la misma maquina, por lo que las cifras de tok/s no son directamente comparables con benchmarks publicos de vLLM o llama.cpp.
- La tabla n-gram NVFP4 introduce perdida de exactitud frente a la de 8 bits (KL 0,014, 97,5% top-1); en tareas sensibles a la exactitud puede ser preferible la tabla de 8 bits con 32 GB o mas de RAM.
- El procedimiento de reproduccion depende de un commit concreto de una rama de desarrollo de memra, lo que implica fragilidad de version.
- El reentrenamiento de Tether contra EXL3 no aporto mejora medible; no debe asumirse que mejore el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribucion y avisos deben respetarse al redistribuir.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no declarados; solo se observan prompts de prueba en ruso y hebreo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-4090-lane
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build EXL3-24GB: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Drafter Tether: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-Tether
- Motor memra: https://github.com/avifenesh/memra
- Notas de la lane (resultados negativos y mediciones): https://github.com/avifenesh/memra/blob/perf/q4-ada-x3dense-1218/research/q4-ada-280-1218/README.md
