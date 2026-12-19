# jeremyfowers/unsloth-Qwen3.5-9B-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-GGUF`, en su variante `Qwen3.5-9B-Q4_K_M.gguf`. Lo publica el usuario `jeremyfowers` y se ha construido con el flujo de trabajo `loom-skills` sobre una GPU AMD Radeon AI PRO R9700. El modelo subyacente es Qwen3.5-9B, un transformer de 9.000 millones de parametros con capacidades de vision (pipeline `image-text-to-text`) y modo de razonamiento opcional.

Su relevancia es de infraestructura mas que de investigacion: demuestra que el checkpoint GGUF original puede servirse con el runtime Loom en hardware AMD Radeon (arquitectura gfx1201, 32 GB) con decodificacion especulativa DFlash, alcanzando 160,2 tok/s en decodificacion de prompt corto y 5.137,9 tok/s en prefill de 1k tokens, con margenes de entre +43 % y +110 % frente a la mejor configuracion medida de llama.cpp ROCm/Vulkan en la misma maquina. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B); el paquete anade runtime Loom con decodificacion especulativa DFlash |
| Parametros totales | 9B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de referencia de llama.cpp (`-c 65536`); no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | Q4_K_M (GGUF); el drafter DFlash se distribuye en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-9B, un transformer denso de 9.000 millones de parametros con soporte multimodal de imagen y texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el repositorio no documenta el entrenamiento porque no lo ha realizado: se limita a empaquetar el GGUF publicado por Unsloth.

La innovacion tecnica del paquete esta en el runtime. Loom ejecuta el GGUF con un preset especifico para la Radeon AI PRO R9700 (`rows` 64 para 32 GB de VRAM) y usa decodificacion especulativa con un modelo borrador DFlash (`AtomicChat/Qwen3.5-9B-DFlash-GGUF`, cuantizacion Q8_0) con profundidad de borrador 3, frente a `--spec-draft-n-max 7` en llama.cpp. La tasa de aceptacion medida de tokens borrador es del 74 % en un stream y del 43 % en el gate de drafting con 4 streams. El servidor admite dos ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado y la etiqueta `vision`.
- Modo de razonamiento opcional, controlable por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa integrada con modelo borrador DFlash para acelerar la generacion.
- Servicio concurrente: el benchmark reporta 4 streams en paralelo con 442,1 tok/s agregados.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni multilinguespecificas.

## Casos de uso

- Servicio de chat multimodal en GPU AMD: el paquete se instala con `lemonade pull jeremyfowers/unsloth-Qwen3.5-9B-loom` o con `loom-serve` y expone un endpoint compatible con OpenAI, lo que permite sustituir un backend de inferencia existente sin cambiar el codigo cliente.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y 4.765,3 tok/s de prefill en prompts de 32k, es adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo y permite desactivar el modo de razonamiento por peticion para reducir latencia en respuestas simples.
- Evaluacion comparativa de runtimes en hardware AMD: el repositorio incluye metodologia reproducible (medianas de 6 sesiones, mismo runner, mismos prompts) util para decidir entre Loom y llama.cpp ROCm/Vulkan en Radeon AI PRO R9700.
- Generacion de codigo asistida con requisitos de baja latencia: 160,2 tok/s en decodificacion de prompt corto permiten completado interactivo en editor sobre una GPU de 32 GB.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT y usar pesos GGUF estandar, se puede integrar en productos comerciales sin restricciones de licencia del runtime.
- Inferencia por lotes con concurrencia: 442,1 tok/s agregados en 4 streams lo hacen viable para colas de trabajo con varias peticiones simultaneas.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1375` en la misma GPU (AMD Radeon AI PRO R9700, 32 GB, gfx1201, 2,35 GHz) con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 160,2 | +110 % | 136 % |
| Decode tok/s, contexto 2k | 155,8 | +89 % | 134 % |
| Decode tok/s, contexto 32k | 103,9 | +69 % | 106 % |
| Prefill tok/s, documento 1k | 5.137,9 | +49 % | 33 % |
| Prefill tok/s, documento 2k | 5.349,4 | +47 % | 35 % |
| Prefill tok/s, documento 8k | 5.491,9 | +47 % | 37 % |
| Prefill tok/s, documento 16k | 5.234,0 | +45 % | 36 % |
| Prefill tok/s, documento 32k | 4.765,3 | +43 % | 35 % |
| 4 streams, decode agregado | 442,1 | +90 % | 100 % |
| Tokens borrador aceptados (especulativa) | 74 % | n/a | n/a |

Notas metodologicas relevantes: el roofline se modela con 613 GB/s de ancho de banda efectivo y 214 TFLOP/s; los valores marcados por encima del 100 % se deben a que la estimacion es aproximada. La comparativa no incluye barrido de ajustes en ninguno de los dos motores. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el preset de referencia esta dimensionado para 32 GB (`rows` 64), coherente con un GGUF Q4_K_M de 9B mas el drafter Q8_0 y la cache de contexto de hasta 65.536 tokens.
- GPU recomendada: AMD Radeon AI PRO R9700 / R9700S (gfx1201, 32 GB), unica plataforma con mediciones publicadas.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta etiquetado para `radeon-r9700` y no se documenta su funcionamiento en otras tarjetas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull jeremyfowers/unsloth-Qwen3.5-9B-loom`) y, para el GGUF base, llama.cpp ROCm/Vulkan con `-ngl 99 -c 65536 -np 1` y drafting DFlash.
- Latencia y throughput: 160,2 tok/s de decode en prompt corto, 103,9 tok/s a 32k de contexto, 4.765,3 a 5.491,9 tok/s de prefill segun longitud, y 442,1 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeremyfowers/unsloth-Qwen3.5-9B-loom | 9B | 65.536 (config. de referencia) | 160,2 tok/s decode (R9700, con DFlash) | MIT | Hugging Face, 46 descargas |
| unsloth/Qwen3.5-9B-GGUF (checkpoint base) | 9B | no disponible | depende del runtime; es el mismo GGUF | MIT (segun este paquete) | Hugging Face |
| llama.cpp ROCm b1375 sobre el mismo GGUF | 9B | 65.536 | hasta 110 % por debajo de Loom en decode; +43 a +49 % por debajo en prefill | MIT | open source |

La comparativa se limita al mismo checkpoint servido por distintos runtimes, porque la informacion disponible no incluye datos de modelos alternativos de tamano equivalente.

## Limitaciones y advertencias

- El paquete esta especializado en AMD Radeon AI PRO R9700; no hay evidencia de funcionamiento en GPU NVIDIA, Apple Silicon ni CPU.
- Las mediciones se han tomado en runners de AMD DevLab Dispatch y los propios autores advierten de que los runners varian entre sesiones, por lo que los margenes pueden fluctuar.
- El margen frente a llama.cpp se calcula contra la mejor de las dos implementaciones medidas (ROCm y Vulkan) y sin barrido de ajustes en ninguno de los motores; no es una comparativa exhaustiva.
- El porcentaje de roofline en prefill (33-37 %) indica que el procesamiento de prompts esta lejos del limite teorico de la GPU: el cuello de botella no es el ancho de banda.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en servidores compartidos puede ser indeseable.
- El paquete incluye un modelo borrador DFlash adicional que anade VRAM y complejidad operativa; la tasa de aceptacion baja al 43 % con 4 streams.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion; al ser un empaquetado de un GGUF de terceros, hereda las limitaciones del modelo base Qwen3.5-9B, que no se detallan aqui.
- La licencia MIT se declara en esta tarjeta, pero conviene verificar los terminos del checkpoint base y del runtime Loom antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeremyfowers/unsloth-Qwen3.5-9B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3.5-9B-DFlash-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/49701998163
- Ejecucion de medicion de aceptacion especulativa: https://github.com/loom-fun/loom-skills/actions/runs/49708487649
