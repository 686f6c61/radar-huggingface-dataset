# fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk

## Resumen

`fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk` es un overlay de cuantizacion publicado por el usuario fly9i sobre el modelo oficial `Qwen/Qwen4-35B-A3B-FP8`. No es un modelo independiente: contiene unicamente tensores cuantizados en formato EXL3 trellis de 6 bits (K=6) que sombrean parte del tronco BF16 del modelo base, mientras los expertos enrutados y la tabla PLE se mantienen en los tensores FP8 oficiales. El objetivo es reducir el coste de memoria y acelerar la decodificacion en motores de inferencia personalizados.

El repositorio ocupa 27,5 GB e incluye dos variantes de overlay (`E6A` y `E6AH`) mas un artefacto de investigacion para expertos enrutados a 6 bits (`X6`). La receta recomendada, `E6AH-X6`, combina el overlay de tronco de 6 bits con expertos enrutados tambien a 6 bits, y segun las mediciones del autor reduce el tiempo de paso de decodificacion un 33-35 % y aumenta el throughput servido un 42-46 % en un DGX Spark (GB10) respecto al directorio FP8 oficial, con un coste de perplejidad de +0,05 % frente al BF16 original.

Es relevante ahora porque muestra una via practica de compresion mixta (FP8 + EXL3 6 bits + BF16 residual) para modelos MoE grandes, con evaluaciones detalladas de KL, perplejidad y accuracy en tareas, aunque requiere un motor de inferencia especifico (spark-engine posterior a v0.3.16) y no es cargable directamente con exllamav3 ni transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nombre del modelo base: 35B totales, 3B activos); tronco con capas GDN, QSA, HC y capa MTP |
| Parametros totales | 35B (heredados del modelo base `Qwen/Qwen4-35B-A3B-FP8`) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | Hasta 1M tokens de pool KV en las mediciones del autor; pruebas needle a 64K y 128K |
| Tipos de cuantizacion | EXL3 trellis 6 bits (K=6) para tronco y expertos enrutados; FP8 oficial para expertos; BF16 residual para router, PLE, HC inject rows, tensores pequenos y MTP |
| Idiomas soportados | no disponible (evaluado en ingles y chino: wikitext-2 y CMMLU) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tensores `.trellis` EXL3 + tensores FP8/BF16 del modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos, con componentes GDN (qkv/z/out), QSA (q/k/v/o/indexer), shared expert, capa HC (down/up/inject) y una capa MTP (multi-token prediction). El overlay no reentrena el modelo: re-cuantiza pesos BF16 originales a codigos trellis EXL3 de 6 bits mediante `quantize_exl3` de exllamav3 con K=6 y calibracion Hessiana.

La variante `E6A` cuantiza 261 lineales (GDN qkv/z/out, QSA q/k/v/o/indexer, shared expert y lm_head). La variante `E6AH` (recomendada) anade HC down/up en los 81 sitios, totalizando 423 lineales. Se mantienen en BF16 el router, las proyecciones PLE, las filas HC inject, los tensores pequenos y la capa MTP. El artefacto `X6` cuantiza ademas los expertos enrutados a 6 bits, reduciendo el peso residente de expertos de 32,2 GB a 24,3 GB. El autor senala que el KL frente al FP8 oficial tiene un suelo de aproximadamente 0,02 debido a que cualquier perturbacion visible del tronco altera selecciones top-8 del MoE.

## Capacidades

- Generacion de texto en ingles y chino (evaluado con wikitext-2 y CMMLU).
- Razonamiento matematico con modo thinking activable (GSM8K con thinking on y off).
- Generacion de codigo (HumanEval y MBPP).
- Tool calling / function calling (evaluacion in-house de 189 items con 99,47 % de acierto).
- Razonamiento multi-paso y modo thinking.
- Contexto largo: recuperacion needle a 64K y 128K con 4 y 64 claves (40/40 en todos los casos).
- Capacidad de vision mencionada en las mediciones (vision on en el pool KV de 1M tokens), heredada del modelo base.
- Decodificacion especulativa soportada por el motor (aunque las cifras de decodificacion reportadas son sin especulacion).

## Casos de uso

- Despliegue en hardware de memoria limitada tipo DGX Spark (GB10): la receta `E6AH-X6` reduce la memoria residente de 84,2 GiB a 74,4 GiB con pool KV de 1M tokens y vision activada, permitiendo servir el modelo en un nodo unico con margen de memoria.
- Servicio de chat de alta concurrencia: con 4 streams simultaneos el throughput servido pasa de 124,8-181,0 tok/s (FP8) a 168,0-242,0 tok/s (receta), adecuado para atencion al cliente automatizada multi-turno con contexto largo.
- Generacion de codigo en pipelines: HumanEval con thinking on alcanza 95,73 frente a 95,12 del FP8 oficial, y el modelo soporta tool calling, por lo que puede integrarse en asistentes de codigo con llamadas a herramientas.
- Razonamiento matematico en modo thinking: GSM8K con thinking on obtiene 98,00 frente a 97,67 del FP8, apto para tutoria o resolucion de problemas paso a paso.
- Recuperacion sobre documentos largos: needle 64K/128K con 40/40 aciertos permite RAG con contextos extensos y multiples claves.
- Evaluacion y experimentacion en investigacion de cuantizacion: el repositorio incluye mediciones detalladas de KL, perplejidad y accuracy que sirven como referencia reproducible para estudiar el impacto de cuantizar tronco y expertos MoE.
- Procesamiento multilingue ingles-chino: CMMLU de 82,68 (frente a 82,19 del FP8) y perplejidad en Wikipedia china de 12,986, util para aplicaciones en ambos idiomas.

## Benchmarks y rendimiento

Mediciones del autor en un DGX Spark (GB10), mismo binario de motor, directorio FP8 oficial como linea base:

| Metrica | FP8 oficial | Receta E6AH-X6 | Variacion |
|---|---:|---:|---:|
| Paso de decodificacion sin especulacion, 1 fila / 4 filas | 27,8 / 35,9 ms | 18,0 / 24,2 ms | −35 % / −33 % |
| Throughput servido 1 stream: prosa / estructurado / codigo / greedy | 54,8 / 68,4 / 61,3 / 58,9 tok/s | 78,8 / 97,4 / 87,4 / 86,1 tok/s | +42-46 % |
| Throughput servido 4 streams: prosa / estructurado / codigo / greedy | 124,8 / 181,0 / 128,8 / 127,4 tok/s | 168,0 / 242,0 / 170,8 / 180,0 tok/s | +33-41 % |
| Prefill a 4K / 16K / 64K | 2534 / 2551 / 2464 tok/s | 2822 / 2734 / 2628 tok/s | — |
| Memoria residente (pool KV 1M, vision on) | 84,2 GiB | 74,4 GiB | — |
| Arranque en frio / caliente | 9,8 / 8,5 s | 11,0 / 9,5 s | +1,2 / +1,0 s |
| Perplejidad wikitext-2 (BF16 original: 6,5667) | 6,5655 | 6,5702 | +0,05 % vs BF16 |
| Perplejidad Wikipedia china (BF16 original: 12,9297) | 12,968 | 12,986 | +0,43 % vs BF16 |
| KL held-out vs BF16 / exp(KL)−1 | 0,0277 / 2,8 % | 0,0249 / 2,5 % | — |
| Top-1 agreement vs BF16 / vs FP8 | 95,46 % / 98,58 % | 95,63 % / 95,04 % | — |
| KL held-out vs FP8 oficial | 0,0045 (suelo numerico) | 0,0310 | — |

Accuracy en tareas (greedy, emparejado con la ejecucion FP8 oficial):

| Tarea | FP8 oficial | Receta E6AH-X6 |
|---|---:|---:|
| CMMLU (11.582) | 82,19 | 82,68 |
| GSM8K thinking off (1.319) | 97,04 | 95,98 |
| GSM8K thinking on (primeros 300) | 97,67 | 98,00 |
| HumanEval thinking off / on | 94,51 / 95,12 | 93,29 / 95,73 |
| MBPP (500) | 79,80 | 78,20 |
| Tool calling (189, in-house) | 100 | 99,47 |
| Needle 64K/128K, 4 y 64 claves (40 cada uno) | 40/40, 40/40 | 40/40, 40/40 |
| Diferencia agrupada sin CMMLU (2.636 items), IC 95 % | — | −0,87 pp [−1,50, −0,25] |
| Diferencia agrupada con CMMLU (14.218 items), IC 95 % | — | +0,24 pp [−0,10, +0,57] |

Mediciones del overlay de tronco solo (`E6A` y `E6AH`, expertos FP8 oficiales, conjunto held-out de 54.566 filas):

| Pesos | KL vs BF16 | KL vs FP8 oficial | Top-1 vs FP8 | Paso decod. sin especulacion | Throughput |
|---|---:|---:|---:|---:|---:|
| FP8 oficial | 0,0277 | 0,0045 | 98,6 % | 27,7 ms | base |
| E6A | 0,0290 | 0,0193 | 96,2 % | 20,9 ms | +12-27 % |
| E6AH | 0,0295 | 0,0212 | 96,0 % | 19,3 ms | +16-34 % |

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 27,5 GB en disco; el overlay `E6AH` anade 1,59 GiB y `E6A` 1,35 GiB sobre el modelo base FP8. En las mediciones, la memoria residente con pool KV de 1M tokens y vision activada es de 74,4 GiB (receta) frente a 84,2 GiB (FP8 oficial). El peso residente de expertos baja de 32,2 GB a 24,3 GB con `X6`.
- GPU recomendadas: DGX Spark (GB10) es el hardware de referencia del autor. No se han publicado mediciones para A100, H100 ni otras GPU.
- GPU de consumo: no disponible; el requisito de memoria (decenas de GiB) y la dependencia de un motor especifico impiden confirmar compatibilidad con RTX 4090 u otras consumer.
- Opciones de despliegue: requiere un build de spark-engine con soporte de expertos enrutados EXL3 para Qwen4 (posterior a v0.3.16). No es cargable con exllamav3 ni transformers tal cual. El ensamblaje se realiza con `assemble_recipe.py` a partir del directorio FP8 oficial y las carpetas del overlay.
- Latencia y throughput: paso de decodificacion sin especulacion de 18,0 ms (1 fila) / 24,2 ms (4 filas) con la receta; throughput servido de 78,8-97,4 tok/s en 1 stream y 168,0-242,0 tok/s en 4 streams; prefill de 2628-2822 tok/s entre 4K y 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk` (receta E6AH-X6) | 35B totales / 3B activos | Hasta 1M tokens de pool KV | Throughput +42-46 % vs FP8; perplejidad +0,05 % vs BF16 | apache-2.0 | Overlay no standalone; requiere motor spark-engine |
| `Qwen/Qwen4-35B-A3B-FP8` (base oficial) | 35B totales / 3B activos | Hasta 1M tokens de pool KV | Linea base de las mediciones (54,8-68,4 tok/s en 1 stream) | apache-2.0 | Cargable en motores estandar con soporte FP8 |
| Overlay `E6A` / `E6AH` (tronco solo, expertos FP8) | 35B totales / 3B activos | Igual que base | Throughput +12-34 %; KL vs FP8 0,0193-0,0212 | apache-2.0 | Mismo motor spark-engine |

No se han identificado en la informacion disponible otras alternativas comparables de cuantizacion EXL3 6 bits para este modelo base.

## Limitaciones y advertencias

- El repositorio no es standalone: solo contiene tensores de overlay; es obligatorio descargar el modelo base FP8 oficial y ensamblar con `assemble_recipe.py`.
- No es cargable con exllamav3 ni transformers; requiere un motor de inferencia custom con soporte de expertos enrutados EXL3 para Qwen4.
- Perdida de accuracy estadisticamente significativa en generacion con thinking off: GSM8K thinking off pierde 1,06 pp [−1,76, −0,37] y tareas de codigo pierden aproximadamente 0,9 pp agrupadas. La mayor parte de la perdida proviene de los expertos a 6 bits (`X6`), no del tronco.
- El arranque en frio es aproximadamente 1 s mas lento que el directorio oficial y el autor no ha identificado la causa.
- El KL frente al FP8 oficial tiene un suelo de aproximadamente 0,02 por la sensibilidad de las selecciones top-8 del MoE a cualquier perturbacion del tronco; no se puede reducir mas con cuantizacion del tronco.
- `X6` (expertos enrutados a 6 bits) se describe como artefacto de investigacion, no como receta de produccion.
- No hay informacion sobre sesgos, idiomas soportados oficiales, alucinacion ni restricciones adicionales de licencia mas alla de Apache 2.0 (heredada del modelo base).
- Riesgo de alucinacion no evaluado en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fly9i/Qwen4-35B-A3B-FP8-EXL3-6bit-trunk
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
