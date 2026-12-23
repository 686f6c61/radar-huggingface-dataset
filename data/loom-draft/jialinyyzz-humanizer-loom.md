# loom-draft/jialinyyzz-humanizer-loom

## Resumen

`loom-draft/jialinyyzz-humanizer-loom` es un paquete de inferencia en formato Loom (ficheros `.loom` y un `model.json`) que empaqueta el checkpoint GGUF `humanizer-12b-Q4_K_M.gguf` del modelo base `jialinyyzz/humanizer`, un modelo de 12 mil millones de parametros cuantizado en Q4_K_M. No es un modelo nuevo: es una adaptacion del GGUF original para que pueda ejecutarse sobre el runtime Loom, orientado a GPUs AMD, concretamente a Strix Halo (APUs con memoria unificada). Lo genera `loom-port` a partir del GGUF sin modificar, sin intervencion de un LLM en el proceso.

Su relevancia es acotada pero concreta: demuestra el estado del ecosistema Loom en diciembre de 2026 y publica mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware. El paquete esta marcado como runtime en borrador: requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

Por lo demas, la informacion publicada es escasa: el repositorio ocupa 0.0 GB, no declara pipeline ni idiomas, y la model card no documenta la arquitectura del modelo subyacente ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es un contenedor de inferencia Loom sobre un GGUF; la arquitectura del modelo base no se documenta) |
| Parametros totales | 12B (segun el nombre del fichero `humanizer-12b-Q4_K_M.gguf`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| Modelo base | `jialinyyzz/humanizer` |
| Herramienta de generacion | `loom-port` commit `85a695125d` |
| Runtime objetivo | ROCm/hrx-system commit `cffb8e5e85`; GPU AMD Strix Halo |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base `jialinyyzz/humanizer`: la model card del paquete no describe si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimension de embedding. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO. El nombre del fichero indica un checkpoint de 12B cuantizado en Q4_K_M, y la etiqueta `base_model:finetune:jialinyyzz/humanizer` del repositorio sugiere que el modelo original es a su vez un fine-tuning, pero se desconoce sobre que base.

Lo que si esta documentado es la capa de ejecucion. El paquete se genera con `loom-port`, que traduce el GGUF a programas `.loom` y anade una tarjeta `model.json` con el preset de servicio. El preset fija contexto de 40.960 tokens, `max_tokens` de 4.096 y concurrencia de 1. El rendimiento publicado se midio con dos ajustes concretos: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elastica. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: no aplicable segun la model card.
- Modo razonamiento o thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tendria segun la propia model card.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo original si las tendria.
- Capacidades multilingues: no disponible.
- Muestreo: estado no determinado en la documentacion.

## Casos de uso

- Servicio de chat local en AMD Strix Halo: el paquete esta pensado para ejecutarse en APUs con memoria unificada mediante `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI en `127.0.0.1:8080`. Es adecuado porque el preset ya viene ajustado para ese hardware y publica metricas de decodificacion y prefill en el mismo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 574,6 tok/s en documentos de 32k, el modelo puede ingerir contratos, informes o expedientes completos en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm b1412 sobre el mismo GGUF, lo que lo convierte en un banco de pruebas reproducible para comparar motores de inferencia en GPUs AMD.
- Prototipado de pipelines de texto en local: al ser un unico fichero Q4_K_M de 12B con licencia MIT, se puede desplegar sin dependencias de nube para tareas de redaccion, resumen o reescritura.
- Pruebas de integracion con la API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente al endpoint local cambiando solo la URL base.
- Experimentacion con el ecosistema Loom: util para desarrolladores que quieran validar el formato `.loom` y el flujo `loom-fetch` / `loom-serve` antes de que haya una release estable de `hrx-loom`.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo con limite de potencia de 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1412` usando el mismo GGUF, el mismo runner y los mismos prompts. Valores en tokens por segundo:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | no medido | no medido |
| Decodificacion, contexto de 2k | 25,4 | +23 % |
| Decodificacion, contexto de 32k | 17,5 | -9 % |
| Prefill, documento de 1k | 1.001,6 | +39 % |
| Prefill, documento de 2k | 1.000,3 | +35 % |
| Prefill, documento de 8k | 931,5 | +28 % |
| Prefill, documento de 16k | 775,7 | +18 % |
| Prefill, documento de 32k | 574,6 | +5 % |
| 4 flujos, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: los valores son la mediana de 3 sesiones (4 muestras para `decode_2k`, una muestra para el resto); Loom se cronometra desde el cliente y llama.cpp desde su servidor; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; no se hizo barrido de ajustes en ninguno de los dos motores; un margen dentro de +-3 % se considera empate. El techo roofline no se calculo. Medicion realizada el 2026-12-20 en un runner X2-LA03-S02-D03, con `loom-serve` del commit `85a695125d` de `loom-port` sobre `hrx-system` `cffb8e5`.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 12B parametros en Q4_K_M, la estimacion habitual ronda los 7-8 GB de pesos, pero la model card no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), unica plataforma sobre la que se han publicado mediciones.
- GPU recomendadas: no se documentan otras. El backend es ROCm (`amdgpu://`), por lo que no hay soporte declarado para CUDA.
- Cabe en GPU de consumo: no disponible. Strix Halo es hardware de consumo profesional, pero no se confirma compatibilidad con GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`) y Lemonade mediante `lemonade pull`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.
- Latencia y throughput: 25,4 tok/s de decodificacion a 2k de contexto y 17,5 tok/s a 32k; prefill entre 1.001,6 tok/s (documento de 1k) y 574,6 tok/s (documento de 32k), con 85 W de limite de potencia y espera activa de GPU.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa de calidad frente a otros modelos, porque no hay benchmarks del modelo base ni datos de arquitectura. La unica comparacion publicada es de motor de inferencia sobre el mismo modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo | `humanizer-12b-Q4_K_M.gguf` | mismo GGUF |
| Hardware | AMD Strix Halo, 85 W | mismo runner |
| Decodificacion 2k | 25,4 tok/s | referencia (-23 %) |
| Decodificacion 32k | 17,5 tok/s | referencia (+9 %) |
| Prefill 1k | 1.001,6 tok/s | referencia (-39 %) |
| Prefill 32k | 574,6 tok/s | referencia (-5 %) |
| API | OpenAI-compatible | servidor llama.cpp |
| Estado | runtime en borrador | release estable |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Decodificacion especulativa no disponible: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por respuesta.
- Sin soporte de vision ni audio en Loom, pese a que el modelo original las tendria.
- Licencia MIT en el paquete, pero la licencia y condiciones del modelo base `jialinyyzz/humanizer` no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Sin datos de sesgos, idiomas soportados ni riesgo de alucinacion documentados.
- El rendimiento publicado corresponde a un unico tipo de hardware (Strix Halo a 85 W) y a un borrador de runtime; los margenes frente a llama.cpp varian entre +39 % y -9 % segun la metrica.
- El paquete no incluye otros niveles de cuantizacion, solo Q4_K_M.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/jialinyyzz-humanizer-loom
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50571342844): https://github.com/loom-fun/loom-port/actions/runs/50571342844
