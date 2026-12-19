# changh95/Qwen4-35B-A3B-p300x2

## Resumen

Qwen4-35B-A3B-p300x2 es un port bare-metal del modelo Qwen/Qwen4-35B-A3B (revision c06f0c19) para hardware Tenstorrent Blackhole, publicado por el usuario changh95. No es un modelo nuevo: es un paquete de despliegue que incluye el codigo fuente de tt-lab (commit 177bd66a), binarios precompilados, un lanzador `serve.sh`, los expertos enrutados cuantizados en GPTQ sobre la rejilla BF4 (17 GB) y scripts de evaluacion. El modelo base es un MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, 40 capas (30 de atencion lineal gated-delta-net y 10 de atencion dispersa con indexador de bloques aprendido), 256 expertos enrutados con top-8 mas un experto compartido, embeddings PLE de n-gramas con hash y una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de este paquete radica en que demuestra la ejecucion del modelo completo sobre cuatro chips Blackhole (2 x p300c) en un QuietBox 2, sin framework ni biblioteca de computo intermedia: firmware persistente en cada tile Tensix, motor de prefill propio, decodificacion especulativa DFlash2 en dispositivo y servidor compatible con la API de OpenAI. Se trata de un artefacto de investigacion e ingenieria de sistemas, con 0 descargas y 1 like en el momento de la consulta, orientado a quien disponga de ese hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas gated-delta-net (atencion lineal) + 10 capas de atencion dispersa con indexador de bloques aprendido |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | Expertos enrutados en GPTQ BF4; pesos densos en BFP8; KV cache en BFP8 (544 bytes por posicion, capa y chip) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original de Qwen (memoria mapeada) + `gptq-bf4-experts/` (17 GB) + drafter DFlash2 por referencia; binarios ELF x86-64 |
| Tamano del repo | 18,2 GB |
| Hardware objetivo | QuietBox 2 o host con 4 chips Blackhole (PCI 1e52:b140) y enlaces Ethernet entre ellos |
| Host requerido | Linux x86-64, 128 GiB de RAM o mas |
| Disco requerido | ~125 GB (repo 17 GB + checkpoint 106 GB + drafter 0,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atencion: 30 capas de gated-delta-net (atencion lineal con estado recurrente) y 10 capas de atencion dispersa con un indexador de bloques aprendido, lo que permite sostener un contexto de 1.048.576 tokens sin el coste cuadratico de la atencion densa. El bloque MoE emplea 256 expertos enrutados con top-8 activos mas un experto compartido, y los embeddings PLE (hashed n-gram) anaden informacion de n-gramas mediante hash. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion de este paquete es el port a tt-lab: un unico programa en C++ sin framework entre el modelo y los chips, con runtime de host, firmware persistente en cada tile Tensix y un modelo de host bit-exacto de la aritmetica del firmware de decode. El prefill lo realiza un motor propio con una imagen de firmware en los 120 tiles Tensix de cada chip (cada chip procesa un cuarto de cada capa), en trozos de 2.048 tokens, con intercambios por Ethernet solapados con el computo. La decodificacion especulativa DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) se ejecuta en dispositivo, precedida por un drafter de coincidencia de sufijos sin pesos en el host; la salida greedy es identica token a token a la decodificacion greedy simple y el muestreo usa rechazo sin perdida (misma distribucion que el muestreo plano). Existe tambien un port alternativo del mismo modelo sobre tt-metal/ttnn publicado como `changh95/Qwen4-35B-A3B`.

## Capacidades

- Generacion de texto autoregresiva con ventana nativa de 1.048.576 tokens.
- Razonamiento y matematicas: el paquete incluye evaluacion sobre el conjunto de test de GSM8K.
- Recuperacion en contexto largo: la evaluacion incluye una prueba de needle y un prompt de 1.048.000 tokens procesado en 222 s.
- Decodificacion especulativa DFlash2 en dispositivo con salida greedy bit-exacta y muestreo sin perdida.
- Servidor de chat compatible con la API de OpenAI, con batching continuo de hasta 16 peticiones (`--batch N`).
- Almacen KV en host (`--kv-store GIB`, desactivado por defecto) que evita repetir el prefill de prompts ya vistos.
- Cuantizacion GPTQ BF4 de expertos y BFP8 de pesos densos y KV cache.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling o agentes: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat con contexto muy largo: el modelo admite prompts de hasta 1.048.576 tokens y el motor de prefill procesa 1.048.000 tokens en 222 s, lo que permite analizar documentos completos o conversaciones extensas en una sola peticion sin troceado.
- Atencion al cliente multi-turno con reutilizacion de contexto: con `--kv-store`, el estado en dispositivo de cada prompt se copia por DMA a memoria fijada del host (~29 GB/s sobre los cuatro chips) y una peticion posterior que comparte prefijo recupera ese estado en lugar de rehacer el prefill; el ejemplo de la model card es una pregunta sobre un documento de 100K tokens respondida en 0,3 s en lugar de unos 11 s, con la misma respuesta bit a bit.
- Inferencia por lotes en produccion: con `--batch N` el servidor decodifica hasta 16 peticiones simultaneas con batching continuo en dos workers por carril (hasta 16 filas por paso), midiendo 527 tok/s con 8 clientes y 591 tok/s con 16, y los prompts cortos de peticiones nuevas se intercalan en los pasos de decode sin pausarlos.
- Evaluacion de la pila Tenstorrent para investigacion: el repo incluye `eval/ttlab_release_eval.sh`, scripts y datos (GSM8K test, texto de needle, registros de replay) y las tablas `TABLE.md` y `TABLE-fast.md`, lo que permite reproducir la evaluacion de release sobre el commit 177bd66a.
- Despliegue bare-metal sin framework: tt-lab elimina cualquier biblioteca de computo intermedia entre el modelo y los chips, lo que resulta adecuado para entornos que requieren control total del firmware, arranque determinista y trazabilidad del binario (`bin/BUILDINFO.json` registra commit, compiladores y SHA-256, y el archivo fuente reconstruye los binarios bit a bit).
- Comparacion de backends de despliegue: el paquete se publica junto al port tt-metal/ttnn (`changh95/Qwen4-35B-A3B`), lo que permite contrastar rendimiento y comportamiento entre tt-lab y ttnn sobre el mismo modelo base y los mismos expertos cuantizados.
- Prototipado de decodificacion especulativa: la integracion de DFlash2 en dispositivo con un drafter de coincidencia de sufijos en host sirve como referencia para medir el efecto de la especulacion sobre latencia con salida greedy identica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de la evaluacion de release estan en `TABLE.md` y `TABLE-fast.md` (y en `eval/run/` y `eval/run-fast/`), pero sus valores no se incluyen en la informacion proporcionada. Los unicos datos numericos disponibles son de rendimiento del sistema:

| Metrica | Valor |
|---|---|
| Throughput de prefill | ~10.500 tokens/s en el rango de 8K-32K |
| Prompt de 1.048.000 tokens | 222 s |
| Decodificacion con batching, 8 clientes | 527 tok/s agregados |
| Decodificacion con batching, 16 clientes | 591 tok/s agregados |
| Copia de estado a host por DMA | ~29 GB/s sobre los cuatro chips |
| Pregunta sobre documento de 100K con KV store | 0,3 s frente a ~11 s sin KV store |
| KV cache BFP8 en perfil 1M | 2.550 MiB por canal DRAM (~600 MiB menos que BF16) |

## Requisitos de hardware

- Hardware obligatorio: QuietBox 2 o cualquier host con cuatro chips Blackhole (PCI 1e52:b140) en PCIe, con los enlaces Ethernet entre ellos, el driver de kernel de Tenstorrent y `tt-smi`. No es ejecutable en GPU convencionales (A100, H100, RTX 4090) ni en CPU.
- Memoria del host: 128 GiB de RAM o mas; el checkpoint se mapea en memoria, la tabla PLE de 41 GB se cachea (copia BFP8 de 21,8 GB con `--ple-bfp8 FILE`) y unos 20 GB quedan residentes.
- Disco: aproximadamente 125 GB (17 GB del repo, 106 GB del checkpoint, 0,8 GB del drafter).
- Reparto entre chips: cada chip procesa un cuarto de cada matriz y un cuarto de cada capa, con intercambios por Ethernet entre chips.
- Despliegue: `serve.sh` (lanzador con comprobaciones previas y `qwen4 serve` con los flags recomendados), servidor compatible con OpenAI; perfiles de contexto como `--profile 32k`; opcion `--fast` con flags alternativos; `--check` ejecuta solo las comprobaciones previas.
- Compilacion opcional: GCC 13 con GNU++20, Python 3.12 y SFPI 8.2.0; los binarios de `bin/` se compilaron con GCC 13.3 y glibc 2.39 (Ubuntu 24.04) en variantes x86-64-v3 (AVX2) y x86-64-v4 (AVX-512, empaquetado de pesos mas rapido al arranque).
- Latencia y throughput: los valores disponibles figuran en la tabla de benchmarks y rendimiento anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-p300x2 (este paquete) | 35B totales, 3B activos | 1.048.576 | Prefill ~10.500 tok/s (8K-32K); 591 tok/s con 16 clientes | Apache-2.0 | Solo hardware Tenstorrent Blackhole (4 chips) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | No disponible | Apache-2.0 (segun este repo) | Checkpoint generico; el repo pesa 106 GB |
| changh95/Qwen4-35B-A3B (port tt-metal/ttnn) | 35B totales, 3B activos | 1.048.576 | No disponible; la model card remite a "Measured performance" para la comparacion | Apache-2.0 | Hardware Tenstorrent via tt-metal/ttnn |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de decodificacion especulativa | No disponible | No disponible | No disponible | Usado por referencia en este paquete |

No se dispone de datos de benchmarks ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware propietario: requiere cuatro chips Blackhole con enlaces Ethernet, driver de kernel de Tenstorrent y `tt-smi`; no hay ruta de ejecucion en GPU o CPU descrita.
- Requisitos de host elevados: 128 GiB de RAM y unos 125 GB de disco, ademas de Linux x86-64.
- El paquete no incluye el checkpoint del modelo base: hay que descargar por separado Qwen/Qwen4-35B-A3B en la revision c06f0c19 y el drafter RadixArk/Qwen4-35B-A3B-Dflash2 en la revision cb9d9b21.
- El servidor con DFlash2 atiende una peticion a la vez por defecto; el modo `--batch N` (hasta 16) cambia el regimen de decodificacion y solo una peticion greedy aislada sigue usando DFlash2.
- El almacen KV en host esta desactivado por defecto y consume RAM del host proporcional al numero de conversaciones o documentos aparcados.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni comportamiento multilingue; no hay informacion disponible al respecto.
- No hay informacion sobre soporte de tool calling, agentes o modalidades distintas de texto.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, y el autor no es el desarrollador del modelo base; se trata de un port de terceros sobre un commit concreto de tt-lab, por lo que la reproducibilidad depende de ese commit y de las revisiones fijadas.
- Los binarios precompilados requieren glibc 2.39 (Ubuntu 24.04) o reconstruir desde el archivo fuente con GCC 13 y SFPI 8.2.0.
- La licencia Apache-2.0 corresponde a tt-lab y al paquete; la licencia del modelo base y del drafter debe verificarse en sus repositorios respectivos antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/Qwen4-35B-A3B-p300x2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision c06f0c19d9411aba77f8d5948f69ae825c7161cb)
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2 (revision cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7)
- Port alternativo en tt-metal/ttnn: https://huggingface.co/changh95/Qwen4-35B-A3B
- tt-lab: https://github.com/tenstorrent/tt-lab (commit 177bd66a457313b7df772c0f949cff4396273b4f)
- SFPI: https://github.com/tenstorrent/sfpi (version 8.2.0)
