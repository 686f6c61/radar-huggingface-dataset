# loom-draft/AtomicChat-Qwen4-35B-A3B-loom

## Resumen

AtomicChat-Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `AtomicChat/Qwen4-35B-A3B-GGUF` (concretamente `Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf`). Lo publica el usuario `loom-draft` en Hugging Face y su proposito no es entrenar un modelo nuevo, sino empaquetar un modelo Qwen4 de 35B de parametros totales y 3B activos (arquitectura MoE) para ejecutarlo en el runtime Loom sobre GPUs AMD, en concreto el SoC Strix Halo.

El interes practico esta en que Loom consigue una velocidad de decodificacion superior a llama.cpp ROCm en el mismo hardware y el mismo GGUF: alrededor de 49-50 tok/s frente a un margen de entre +11 % y +17 % segun el contexto, aunque el prefill es mucho mas lento (en torno a 258-263 tok/s, un 75-77 % por debajo de llama.cpp). Es, por tanto, una pieza experimental orientada a la inferencia en hardware AMD de consumo/estaciones compactas, no un modelo de proposito general listo para produccion.

Es relevante ahora porque demuestra el estado embrionario del ecosistema Loom (runtime `hrx-loom`), con un paquete que aun requiere compilar `loom-serve` desde un commit concreto de `loom-port` y que no funciona todavia con la version publicada de `hrx-loom 0.3.0` ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se denomina Qwen4-35B-A3B y tiene 3B parametros activos, lo que implica MoE) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF `Qwen4-35B-A3B-AD-Q4_K_M-v2.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni sus datos de entrenamiento. Por el nombre del checkpoint (`Qwen4-35B-A3B`) se deduce que es un modelo Mixture-of-Experts con 35B parametros totales y 3B activos por token, pero no hay informacion sobre numero de capas, dimensiones, composicion del dataset, tokens de entrenamiento, ni si se aplico RLHF, DPO u otro metodo de alineamiento. Tampoco consta que el GGUF haya sido modificado: el paquete se genera con `loom-port` (el generador, sin LLM en el bucle) a partir del checkpoint original de `AtomicChat`.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila programas especificos para el modelo y el dispositivo AMD objetivo (`amdgpu://`), con opciones como `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija de memoria). La model card indica que no hay decodificacion especulativa aplicable: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea (segun la model card).
- Limite de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Muestreo (sampling): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Chat local en estaciones AMD Strix Halo: el paquete sirve un endpoint `/v1/chat/completions` con hasta 40.960 tokens de contexto, adecuado para asistentes locales en equipos con GPU integrada AMD de gran memoria compartida.
- Evaluacion de rendimiento de runtimes: la model card incluye una metodologia comparativa contra llama.cpp ROCm (`b1412`) con el mismo GGUF y las mismas prompts, util para medir ganancias de decodificacion (+11 % a +17 %) en hardware AMD.
- Procesado de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o consultar documentos de decenas de miles de tokens, aunque el prefill es lento (258-263 tok/s, un 75-77 % por debajo de llama.cpp), por lo que conviene para cargas interactivas de pocas peticiones.
- Prototipado de aplicaciones sobre Loom: desarrolladores que quieran integrar el runtime `hrx-loom` con Lemonade o `loom-serve` pueden usar este paquete como referencia de `model.json` y programas `.loom`.
- Investigacion sobre ejecucion de MoE cuantizado en AMD: el paquete permite estudiar el comportamiento de un MoE 35B/3B en Q4_K_M sobre un SoC Strix Halo con limite de 85 W.
- Pruebas de conformidad de kernels: la model card define gates (`kernel_tests`, `golden`, `compare`, `kl`) para validar la correccion numerica frente a llama.cpp y frente a una ejecucion f32 del mismo GGUF.

## Benchmarks y rendimiento

Los datos disponibles comparan Loom con llama.cpp ROCm `b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y las mismas prompts. Valores medianos de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 49,9 | +12 % |
| Decode tok/s, contexto 2k | 49,0 | +11 % |
| Decode tok/s, contexto 32k | 48,5 | +17 % |
| Prefill tok/s, documento 1k | 258,4 | -75 % |
| Prefill tok/s, documento 2k | 259,4 | -76 % |
| Prefill tok/s, documento 8k | 257,6 | -77 % |
| Prefill tok/s, documento 16k | 262,8 | -76 % |
| Prefill tok/s, documento 32k | 262,7 | -75 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card tampoco incluye resultados de los gates de correccion: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el GGUF es Q4_K_M de un modelo de 35B parametros totales, lo que situa el peso de los pesos en el orden de decenas de GB, pero la model card no da una cifra.
- GPU recomendadas: AMD Strix Halo (los benchmarks se midieron en runners AMD DevLab Dispatch Strix Halo, dispositivo `X2-LA03-S01-D02`).
- Compatibilidad con GPU de consumo: no hay datos para NVIDIA ni para GPU AMD discretas; el paquete esta orientado a `amdgpu://` y al runtime Loom.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen4-35B-A3B-loom`). La model card advierte de que `hrx-loom 0.3.0` publicado y Lemonade no pueden servir estos programas todavia y hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 49,0-49,9 tok/s y prefill de 257,6-262,8 tok/s en Strix Halo a 85 W, con espera activa (`completion_spin_ns=4294967295`) y pool de memoria fijo.

## Comparativa con modelos similares

| Aspecto | AtomicChat-Qwen4-35B-A3B-loom | AtomicChat/Qwen4-35B-A3B-GGUF | llama.cpp ROCm b1412 con el mismo GGUF |
|---|---|---|---|
| Parametros | 35B totales / 3B activos | 35B totales / 3B activos | 35B totales / 3B activos |
| Contexto | 40.960 tokens por peticion | no disponible | 65.536 configurado (`-c 65536`) |
| Decode (prompt corto) | 49,9 tok/s | no disponible | ~44,5 tok/s (inferido del margen +12 %) |
| Prefill (1k) | 258,4 tok/s | no disponible | ~1.033 tok/s (inferido del margen -75 %) |
| Licencia | MIT | MIT (segun el paquete) | MIT |
| Disponibilidad | Paquete Loom con runtime draft | GGUF estandar | Runtime ampliamente disponible |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un runtime draft: los programas provienen de `loom-port 85a695125d` y no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- No hay evidencia de correccion numerica: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que la fidelidad de las salidas frente a llama.cpp o frente a una ejecucion f32 no esta verificada.
- Rendimiento asimetrico: la decodificacion mejora un 11-17 % frente a llama.cpp, pero el prefill es un 75-77 % mas lento, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion simultanea; el benchmark de 4 streams no se midio.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling, razonamiento y muestreo figuran como "no determinado".
- Los benchmarks se midieron en runners concretos de AMD DevLab Dispatch y la propia model card advierte de que los runners varian entre sesiones; los margenes dentro de +-3 % se consideran empate.
- La licencia MIT se declara en la model card, pero no hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- El numero de descargas (103) y de likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-loom
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con los benchmarks: https://github.com/loom-fun/loom-port/actions/runs/50516765386
- `info.json` del paquete: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-loom/blob/main/info.json
