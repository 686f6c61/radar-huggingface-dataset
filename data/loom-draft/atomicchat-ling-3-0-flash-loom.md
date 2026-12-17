# loom-draft/AtomicChat-Ling-3.0-flash-loom

## Resumen

`loom-draft/AtomicChat-Ling-3.0-flash-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `AtomicChat/Ling-3.0-flash-GGUF`, en su variante cuantizada `AD-IQ2_S`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un GGUF existente al runtime Loom para su ejecucion sobre GPU AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La generacion se realizo con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle, contra `ROCm/hrx-system` (commit `4804a0259e`). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o de Lemonade, con un contexto declarado de 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador, con el repositorio practicamente vacio (0,0 GB, 0 descargas, 0 likes) y sin mediciones de rendimiento ni de correccion registradas para Strix Halo. La licencia declarada es MIT, heredada del paquete, y no se especifican idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete solo declara el checkpoint GGUF de origen; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | AD-IQ2_S (variante IQ2_S del checkpoint de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`AD-IQ2_S/Ling-3.0-flash-AD-IQ2_S-00001-of-00002.gguf`) portado a programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0,0 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Modelo base | `AtomicChat/Ling-3.0-flash-GGUF` (commit `b0d27aa`) |
| Herramienta de generacion | `loom-port` commit `c78994a957` |
| Runtime objetivo | `ROCm/hrx-system` commit `4804a0259e`; `hrx-loom` 0.3.0 publicado no lo sirve aun |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo subyacente: la model card del paquete Loom no describe si Ling-3.0-flash es un transformer denso, un MoE o un modelo hibrido, ni aporta datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Todo lo que se sabe del modelo original es que existe un checkpoint GGUF publicado por `AtomicChat` bajo el nombre `Ling-3.0-flash-GGUF` y que el paquete consume su variante cuantizada `AD-IQ2_S` en dos ficheros (`00001-of-00002` y siguientes).

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` traduce el GGUF a programas `.loom` ejecutables sobre el backend `hrx-system` de ROCm. La tarjeta documenta un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenadas para comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, pero ninguna tiene medicion registrada para Strix Halo en esta publicacion. Tampoco hay decodificacion especulativa, atencion lineal ni otras optimizaciones declaradas: la tabla de caracteristicas marca "not applicable" en speculative decoding e image/audio input.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Maximo de 4.096 tokens de salida por respuesta (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined"; no hay evidencia de que funcione.
- Razonamiento / thinking: estado "not determined"; no hay evidencia de que funcione.
- Reasoning effort: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponible; la tarjeta no declara idiomas.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Evaluacion de runtimes alternativos en hardware AMD: el paquete sirve para comparar el rendimiento de Loom frente a llama.cpp sobre el mismo GGUF en un Ryzen AI Max+ 395, siempre que se compile `loom-serve` desde el commit indicado. Es el caso de uso principal y el unico respaldado explicitamente por la documentacion.
- Pruebas de integracion con Lemonade: `lemonade pull loom-draft/AtomicChat-Ling-3.0-flash-loom` permite incorporar el modelo a un flujo de servidor local y validar la API OpenAI-style contra clientes existentes.
- Asistentes conversacionales locales con contexto largo: los 40.960 tokens permiten mantener historiales extensos o analizar documentos de decenas de miles de tokens en una unica peticion, aunque con una sola peticion concurrente.
- Generacion de resumenes y analisis de documentos en local: el limite de 4.096 tokens de salida cubre resumenes y respuestas de longitud media sin necesidad de trocear la entrada.
- Banco de pruebas de cuantizacion IQ2_S: util para medir la perdida de calidad de una cuantizacion de 2 bits frente a otras variantes del mismo checkpoint, comparando salidas greedy contra la referencia de llama.cpp (puerta `golden`).
- Prototipado de pipelines de agentes: aunque el soporte de tool calling no esta determinado, las puertas `agent` y `agent_think_off` estan previstas para validar bucles multi-turno con llamadas a herramientas una vez se registren mediciones.
- Docencia y experimentacion con runtimes de inferencia: el paquete ilustra el formato `.loom` (`model.json`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json`, `REPORT.md`) como alternativa a los formatos habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

| Benchmark | Resultado | Estado |
|---|---|---|
| MMLU | no disponible | sin medir |
| HumanEval | no disponible | sin medir |
| GSM8K | no disponible | sin medir |
| Rendimiento vs llama.cpp en Strix Halo | no disponible | no re-medido |
| Puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, etc.) | no disponible | no re-medidas |

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint esta cuantizado en IQ2_S, lo que reduce el peso de los pesos, pero no se publica el tamano en bytes ni el consumo de memoria del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un SoC con memoria unificada; es el unico dispositivo mencionado en la documentacion.
- GPU recomendadas: no disponible; no se citan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD y no se declara soporte para NVIDIA.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque `hrx-loom` 0.3.0 publicado y Lemonade no pueden servir estos programas todavia) y Lemonade como cliente (`lemonade pull`).
- Parametros de ejecucion relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (ni parametros, ni contexto, ni rendimiento de alternativas como otros GGUF de Ling-3.0-flash o cuantizaciones IQ2_S de otros checkpoints). La unica referencia cruzada es el propio checkpoint de origen `AtomicChat/Ling-3.0-flash-GGUF`, del que este paquete es una traduccion de formato, no un modelo distinto.

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| `loom-draft/AtomicChat-Ling-3.0-flash-loom` | no disponible | 40.960 tokens | MIT | Loom (`.loom`) | borrador, sin mediciones |
| `AtomicChat/Ling-3.0-flash-GGUF` | no disponible | no disponible | no disponible | GGUF (AD-IQ2_S) | checkpoint de origen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision de `ROCm/hrx-system` que no esta incluida en `hrx-loom` 0.3.0 publicado; es obligatorio compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. Lemonade no puede servir el paquete tal cual.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene medicion registrada para Strix Halo; la tarjeta indica que "a gate without a recorded run shows no evidence".
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Concurrencia de 1 peticion: no es adecuado para servir cargas concurrentes sin escalado horizontal.
- Limite de salida de 4.096 tokens: puede ser insuficiente para generaciones largas.
- Cuantizacion agresiva: IQ2_S (aproximadamente 2 bits) implica perdida de calidad frente a cuantizaciones mayores; no se han publicado evaluaciones que la cuantifiquen.
- Sesgos y alucinaciones: no disponible; no hay informacion sobre sesgos conocidos ni tasas de alucinacion del modelo base.
- Idiomas: no disponible; la tarjeta no declara idiomas soportados.
- Licencia MIT declarada en el paquete, pero la licencia y las condiciones del checkpoint de origen (`AtomicChat/Ling-3.0-flash-GGUF`) no se detallan en la informacion disponible; conviene verificarlas antes de un uso comercial.
- Repositorio sin traccion: 0 descargas, 0 likes y 0,0 GB de tamano declarado, lo que sugiere que los artefactos pueden no estar completos o no haberse publicado integramente.
- Hardware restringido: solo se documenta el SoC AMD Ryzen AI Max+ 395 (gfx1151); no hay soporte declarado para otras GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Ling-3.0-flash-loom
- Checkpoint de origen: https://huggingface.co/AtomicChat/Ling-3.0-flash-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
