# loom-draft/ggml-org-gemma-4-26B-A4B-it-loom

## Resumen

`loom-draft/ggml-org-gemma-4-26B-A4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `gemma-4-26B-A4B-it-Q8_0.gguf` del repositorio `ggml-org/gemma-4-26B-A4B-it-GGUF`. El paquete lo publica la cuenta `loom-draft` y se genera con la herramienta `loom-port` (sin intervencion de un LLM en el bucle) contra el runtime `ROCm/hrx-system`, con el objetivo de ejecutar el modelo sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Gemma 4 de 26B de parametros totales con arquitectura MoE (denominacion A4B, es decir, aproximadamente 4B de parametros activos por token), en su variante instruct (`-it`) y cuantizado a Q8_0. La relevancia de este repositorio no esta en el modelo en si, sino en el formato de empaquetado: Loom pretende ofrecer una via de ejecucion alternativa a llama.cpp sobre hardware AMD con un servidor compatible con la API de OpenAI (`/v1/chat/completions`).

Es importante senalar que se trata de un runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos. Ademas, la model card indica que las mediciones de rendimiento y las puertas de correctitud para Strix Halo "no se han vuelto a medir", por lo que no hay evidencia publicada de rendimiento en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); modelo base Gemma 4 26B A4B |
| Parametros totales | 26B (segun denominacion del modelo base) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q8_0 (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`weights.loom`, `program/*.loom`, `model.json`); origen GGUF Q8_0 |

Otros datos operativos declarados en la tarjeta:

| Parametro | Valor |
|---|---|
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no soportada por Loom (el modelo original si la tiene) |
| Entrada/salida de audio | no soportada por Loom (el modelo original si la tiene) |
| Muestreo (sampling) | no determinado |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 26B A4B instruct: una arquitectura de mezcla de expertos con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano. El checkpoint empaquetado es la cuantizacion Q8_0 en GGUF, es decir, pesos de 8 bits por parametro, lo que situa el peso en disco en torno a 26-28 GB.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas del modelo base (atencion lineal, decodificacion especulativa, etc.); la tarjeta del paquete indica explicitamente que la decodificacion especulativa "no aplica" en Loom y que el razonamiento y el tool calling quedan "no determinados".

Lo que si documenta la tarjeta es el proceso de generacion del paquete: `loom-port` (commit `c78994a957`) compila el checkpoint GGUF a programas Loom contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones extensas.
- Capacidades de razonamiento, codigo y matematicas heredadas del modelo base Gemma 4 26B A4B instruct (no cuantificadas en este repositorio).
- Tool calling / function calling: estado "no determinado" en la tarjeta; existe una puerta de correctitud `agent` para bucles de tool calling multi-turno, pero sin ejecucion registrada.
- Modo thinking / razonamiento: estado "no determinado"; existe la puerta `agent_think_off` para el bucle de tool calling con thinking desactivado, tambien sin ejecucion registrada.
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Vision y audio: el modelo base los soporta, pero Loom no los implementa en este paquete (marcados como no soportados).
- Decodificacion especulativa: no aplicable en esta version de Loom.
- Muestreo configurable (temperature, top_k, seed, min_p, penalizaciones): estado "no determinado".

## Casos de uso

- Asistente conversacional local sobre GPU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` o Lemonade y consumirlo con cualquier cliente compatible con la API de OpenAI, sin depender de CUDA ni de llama.cpp. Es adecuado por el formato nativo para gfx1151 y la ventana de 40.960 tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion se pueden resumir o extraer informacion de contratos, informes o articulos de decenas de paginas en una sola pasada, con los pesos Q8_0 residiendo en memoria unificada del APU.
- Evaluacion y prototipado de runtimes alternativos: el repositorio incluye puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `agent`, etc.) que permiten comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF; util para ingenieros que validan backends de inferencia.
- Despliegue de un endpoint interno de chat: el servidor expone `/v1/chat/completions` con hasta 4.096 tokens de salida y 1 peticion concurrente, suficiente para un asistente de uso individual o para un equipo pequeno con un unico nodo Strix Halo.
- Generacion de codigo asistida en estacion de trabajo: el modelo base es instruct y de proposito general; con tool calling pendiente de determinar, su uso mas seguro es como asistente de chat y autocompletado manual, no como agente autonomo.
- Base para fine-tuning o cuantizacion posterior: al estar bajo licencia MIT y partir de un GGUF estandar, el paquete sirve como referencia de despliegue para quien quiera portar otros checkpoints Gemma 4 a Loom con `loom-port`.
- Laboratorio de investigacion en inferencia MoE: el modelo permite medir el comportamiento de un MoE 26B/A4B en memoria unificada de APU y comparar throughput con llama.cpp una vez se publiquen las mediciones pendientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint Q8_0 de un modelo de 26B ocupa aproximadamente 26-28 GB de pesos; en Strix Halo la memoria es unificada (hasta 128 GB en configuraciones de Ryzen AI Max+ 395), por lo que el modelo cabe holgadamente dejando espacio para el contexto de 40.960 tokens.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el hardware de referencia del paquete. No se documenta soporte para otras GPU AMD ni NVIDIA.
- GPU de consumo: no aplica en el sentido habitual; el paquete esta pensado para APU con memoria unificada. En una GPU de consumo con 24 GB (por ejemplo RTX 4090) el Q8_0 no cabria; haria falta una cuantizacion menor, que este repositorio no ofrece.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull loom-draft/ggml-org-gemma-4-26B-A4B-it-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-gemma-4-26B-A4B-it-loom` | 26B totales, ~4B activos (MoE) | 40.960 tokens | Loom (programas `.loom`), runtime hrx-loom | MIT | Paquete en borrador para AMD Strix Halo; sin mediciones publicadas |
| `ggml-org/gemma-4-26B-A4B-it-GGUF` | 26B totales, ~4B activos (MoE) | no disponible en esta ficha | GGUF (Q8_0 y otras cuantizaciones) | MIT | Checkpoint de origen; ejecutable con llama.cpp y derivados |
| Gemma 4 26B A4B instruct (modelo original) | 26B totales, ~4B activos (MoE) | no disponible en esta ficha | safetensors / GGUF | MIT | Incluye vision y audio, que Loom no soporta |

La comparativa se limita al linaje Gemma 4 porque la informacion proporcionada no incluye datos de modelos alternativos de otros fabricantes. La diferencia clave entre las tres filas es el runtime y el soporte de modalidades: el paquete Loom restringe la ejecucion a AMD/Loom y elimina vision y audio, mientras que el GGUF de origen mantiene compatibilidad con llama.cpp.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud ni rendimiento: todas las puertas de correctitud y las mediciones de rendimiento en Strix Halo figuran como "not yet re-measured". No hay datos publicados que respalden la fidelidad de la salida frente a llama.cpp.
- Modalidades recortadas: vision y audio no estan soportados por Loom aunque el modelo base si los tenga.
- Tool calling y modo thinking sin determinar: no se ha verificado su funcionamiento en este paquete; no es recomendable usarlo en produccion para flujos de agentes hasta que se publiquen resultados de las puertas `agent` y `agent_think_off`.
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion.
- Hardware restringido: solo se documenta AMD Strix Halo (gfx1151); no hay soporte declarado para otras GPU.
- Sesgos y alucinaciones: no se documentan sesgos conocidos en la informacion disponible; como cualquier LLM, el modelo base puede alucinar, y la ausencia de evaluaciones en este paquete impide acotar el riesgo.
- Licencia MIT: permite uso comercial, pero el paquete depende de `hrx-loom` y `ROCm/hrx-system`, cuyas condiciones deben revisarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un artefacto de borrador, no una publicacion estable.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-4-26B-A4B-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
