# loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom` es un paquete de ejecución en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `Qwen4-35B-A3B-StyleTune.i1-Q4_K_M.gguf` de mradermacher, que a su vez deriva de un modelo Qwen4 de 35B de parámetros totales con 3B activos (arquitectura MoE, según la nomenclatura A3B). El paquete lo publica el usuario `loom-draft` y está orientado a la aceleración de inferencia sobre GPUs AMD Strix Halo mediante el runtime hrx-loom.

No se trata de un modelo nuevo ni de un fine-tune adicional: los pesos son el GGUF sin modificar y el valor añadido está en la compilación de kernels y el preset de ejecución para el stack Loom, que según las mediciones del autor mejora la decodificación frente a llama.cpp ROCm en torno a un 13-18 %, a costa de un prefill mucho más lento (hasta un 85 % inferior).

Es relevante ahora porque documenta el estado embrionario del ecosistema Loom para hardware AMD integrado (Strix Halo, 85 W), con un runtime en fase de borrador que todavía no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar desde un commit concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, segun nomenclatura A3B); detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del checkpoint) |
| Parametros activos | 3B (segun nombre del checkpoint) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Modelo base | mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo unico deducible es que se trata de un modelo de mezcla de expertos de 35B parametros totales con 3B activos, cuantizado a Q4_K_M y posteriormente ajustado en estilo (sufijo StyleTune) por el autor del GGUF original.

La innovacion tecnica del paquete no esta en los pesos sino en la capa de ejecucion: `loom-port` genera programas `.loom` (kernels compilados) y un `model.json` que hrx-loom sirve mediante una API compatible con OpenAI (`/v1/chat/completions`). El preset activa espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). No se utiliza decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional a traves de una API estilo OpenAI.
- Contexto de hasta 40.960 tokens por peticion segun el preset.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Ajuste de esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la soporta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin drafter).
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete esta optimizado para ese hardware y expone una API compatible con OpenAI, por lo que puede conectarse a clientes existentes sin adaptadores. La decodificacion de 52,8 tok/s en prompts cortos lo hace viable para interaccion en tiempo real.
- Procesamiento de documentos largos con baja concurrencia: el contexto de 40.960 tokens permite cargar informes o articulos completos en una sola peticion, aunque el prefill de 165-170 tok/s implica esperas de decenas de segundos para documentos de decenas de miles de tokens.
- Prototipado y evaluacion de runtimes alternativos: util para equipos que comparan Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo runner, con metricas reproducibles publicadas (decode y prefill por tamano de contexto).
- Generacion de codigo asistida en local: un MoE de 35B con 3B activos y cuantizacion Q4_K_M cabe en memoria unificada de un Strix Halo de 85 W, lo que permite uso offline en portatiles o mini-PCs sin GPU dedicada.
- Ajuste de estilo de escritura: el checkpoint StyleTune esta orientado a seguir un estilo concreto, por lo que encaja en tareas de reescritura o generacion con tono controlado.
- Investigacion sobre cuantizacion y calidad: al ser un Q4_K_M de un MoE grande, sirve para estudiar la degradacion de calidad frente a precisiones mayores en tareas de generacion abierta.
- Despliegue en entornos sin conexion: la licencia MIT y el formato local permiten empaquetar el modelo en dispositivos aislados, siempre que se compile el runtime adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones de rendimiento de inferencia en AMD Strix Halo a 85 W frente a llama.cpp ROCm `llamacpp-rocm/b1412`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 52,8 | +13 % |
| Decode tok/s, contexto 2k | 51,8 | +13 % |
| Decode tok/s, contexto 32k | 50,7 | +18 % |
| Prefill tok/s, documento 1k | 169,6 | -82 % |
| Prefill tok/s, documento 2k | 168,7 | -84 % |
| Prefill tok/s, documento 8k | 167,6 | -85 % |
| Prefill tok/s, documento 16k | 166,3 | -84 % |
| Prefill tok/s, documento 32k | 165,5 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones en runners AMD DevLab Dispatch Strix Halo, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`, sin ajuste fino de parametros en ninguno de los dos motores. Mediciones del 2026-12-20, hrx-loom `loom-serve` desde loom-port `85a695125d`.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un GGUF Q4_K_M de un modelo de 35B ocupa del orden de 20-22 GB, aunque la cifra exacta no figura en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners DevLab Dispatch con limite de 85 W.
- GPU consumer: no se indica compatibilidad con NVIDIA ni con GPUs AMD discretas; el paquete esta generado para `amdgpu://` y el runtime hrx-loom.
- Opciones de despliegue: Lemonade (`lemonade pull`), o `loom-serve` con `loom-fetch`. Publicado hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: decode de 50,7-52,8 tok/s y prefill de 165,5-169,6 tok/s segun contexto, en el hardware medido.
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La unica comparativa publicada es la del propio motor de ejecucion:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Pesos | Mismo GGUF Q4_K_M | Mismo GGUF Q4_K_M |
| Decode (prompt corto) | 52,8 tok/s | ~13 % inferior |
| Decode (32k contexto) | 50,7 tok/s | ~18 % inferior |
| Prefill (1k-32k) | 165,5-169,6 tok/s | ~82-85 % superior |
| Estado del runtime | Borrador, requiere compilacion | Estable |
| API | OpenAI `/v1/chat/completions` | Servidor llama.cpp |

## Limitaciones y advertencias

- Runtime en fase de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de loom-port.
- Prefill muy lento frente a llama.cpp (hasta un 85 % inferior), lo que penaliza tareas con prompts largos o documentos extensos.
- Sin evidencia de correccion: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin decodificacion especulativa disponible (no hay cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen no soportada por Loom, aunque el modelo base si la admite.
- Concurrencia limitada a 1 peticion simultanea en el preset.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo no determinados.
- Idiomas soportados no disponibles.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo cuantizado a Q4_K_M y ajustado en estilo, conviene validar la calidad en el caso de uso concreto.
- Licencia MIT declarada en el paquete; las condiciones del modelo base Qwen4 y del checkpoint StyleTune no se detallan en la informacion disponible y deben verificarse antes de uso comercial.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen4-35B-A3B-StyleTune-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50614285156
- `info.json` con throughput y techos roofline: incluido en el repositorio del paquete
