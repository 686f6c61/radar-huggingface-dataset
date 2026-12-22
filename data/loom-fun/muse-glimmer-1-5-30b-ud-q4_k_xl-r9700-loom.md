# loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom es un paquete de despliegue en formato Loom (programas `.loom` y tarjeta `model.json`) publicado por loom-fun para el checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante cuantizada `UD-Q4_K_XL`. El modelo subyacente es un LLM de 30.000 millones de parametros (segun el nombre del checkpoint; no se detalla la arquitectura en la informacion disponible) generado y optimizado para ejecutarse sobre la GPU AMD Radeon AI PRO R9700 mediante el runtime `loom-serve` del ecosistema Loom (hrx-system), con soporte de decodificacion especulativa mediante el drafter DFlash.

El paquete no es un modelo nuevo ni un fine-tuning: es una configuracion de inferencia preajustada (preset) con memoria fija (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa activada por defecto con profundidad 15. Su relevancia radica en que publica mediciones reproducibles frente a llama.cpp ROCm en la misma GPU y el mismo GGUF, con mejoras declaradas de entre +38 % y +83 % en throughput de decodificacion y de +47 % a +50 % en prefill.

La licencia declarada es MIT y el repositorio tiene un tamano de 0,0 GB, lo que indica que el paquete no incluye los pesos en si, sino las instrucciones de descarga y los ficheros de configuracion para `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B en formato GGUF; no se especifica transformer, MoE ni hibrida) |
| Parametros totales | 30B (segun el nombre del checkpoint `Muse-Glimmer-1.5-30B`) |
| Parametros activos | no disponible |
| Longitud de contexto | 65536 tokens (valor usado en la configuracion de llama.cpp de referencia, `-c 65536`); el paquete Loom no declara un valor distinto |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de 4 bits de Unsloth); drafter en Q4_K_M (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`); no incluye pesos en el repo |
| Modelo base | unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Runtime | loom-serve (`hrx-loom[hf]==0.3.0`) sobre ROCm, GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | DFlash, profundidad de borrador 15, aceptacion medida del 41 % (1 stream) y 46 % (4 streams) |
| Hardware objetivo | AMD Radeon AI PRO R9700, 32 GB VRAM, 613 GB/s de ancho de banda, 191 TFLOP/s |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B, ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. La model card de este paquete se limita a describir el formato de despliegue y las mediciones de rendimiento, no el modelo en si; para detalles de arquitectura habria que consultar la ficha de `unsloth/Muse-Glimmer-1.5-30B-GGUF`, que no forma parte de la informacion proporcionada.

La innovacion tecnica destacable de este paquete es de inferencia, no de entrenamiento: integra decodificacion especulativa con un modelo borrador DFlash (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) a profundidad 15, con una compuerta (`drafting gate`) que decide en tiempo de ejecucion si merece la pena redactar tokens borrador; en el escenario de 4 streams la aceptacion fue del 46 %. Ademas, el preset fija la memoria del pool por adelantado (`--pool_backing=fixed`) y usa espera activa en las finalizaciones de GPU para reducir la latencia de sincronizacion. El paquete expone el parametro `reasoning_effort` en la API de chat (el ejemplo usa `low`), lo que sugiere soporte de un modo de razonamiento configurable en el modelo base, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` (valores observados en la documentacion: `low`).
- Procesamiento de prompts largos: se han medido prefill con documentos de 1k, 2k, 8k, 16k y 32k tokens, y decodificacion tras contextos de ~2k y ~32k tokens.
- Servicio concurrente: soporte medido de 4 streams en paralelo con throughput agregado de 263,3 tok/s.
- Decodificacion especulativa integrada con drafter DFlash y compuerta adaptativa.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Servicio de chat en produccion sobre GPU AMD: el paquete se despliega con `loom-serve` o mediante Lemonade (`lemonade pull loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom`) y expone una API compatible con OpenAI, lo que permite sustituir un endpoint existente sin cambiar el codigo cliente. Es adecuado porque el preset ya incluye memoria fija y decodificacion especulativa, evitando ajustes manuales.
- Procesamiento de documentos largos: con prefill medido de 1916,9 tok/s en prompts de 32k tokens, el modelo es apto para tareas de resumen, extraccion de informacion o preguntas sobre documentos extensos en una unica pasada.
- Atencion al cliente automatizada multi-turno: la ventana de contexto de 65536 tokens permite mantener historiales largos de conversacion; el throughput de 115,7 tok/s en prompts cortos da una latencia interactiva razonable para chat.
- Generacion de codigo asistida en IDE: el modelo puede servir como backend local de un asistente de programacion mediante la API de chat, con la ventaja de que los datos no salen de la infraestructura propia.
- Inferencia por lotes con concurrencia: el rendimiento agregado de 263,3 tok/s con 4 streams lo hace util para pipelines de generacion masiva (clasificacion, redaccion, extraccion) donde interesa amortizar la GPU.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para decidir el motor de inferencia en hardware Radeon.
- Prototipado con modo de razonamiento: el parametro `reasoning_effort` permite ajustar el esfuerzo de razonamiento por peticion, util para alternar entre respuestas rapidas y respuestas mas elaboradas en la misma instancia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Radeon AI PRO R9700 (gfx1201, 32 GB) con `hrx-loom 0.3.0`, comparadas con llama.cpp ROCm `llamacpp-rocm/b1414` usando el mismo GGUF, los mismos prompts y el mismo runner. Valores en tokens por segundo, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 115,7 | +61 % | 41 % |
| Decode tok/s, contexto 2k | 116,5 | +38 % | 38 % |
| Decode tok/s, contexto 32k | 117,2 | +66 % | 38 % |
| Prefill tok/s, documento 1k | 1840,3 | +47 % | 49 % |
| Prefill tok/s, documento 2k | 1937,5 | +49 % | 52 % |
| Prefill tok/s, documento 8k | 1996,5 | +49 % | 55 % |
| Prefill tok/s, documento 16k | 1990,1 | +50 % | 55 % |
| Prefill tok/s, documento 32k | 1916,9 | +50 % | 55 % |
| 4 streams, decode agregado | 263,3 | +83 % | 68 % |
| Tokens borrador aceptados (especulativa) | 41 % (1 stream) / 46 % (4 streams) | n/a | n/a |

Notas de metodologia relevantes: el roofline se calcula para 613 GB/s y 191 TFLOP/s; el margen se define como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; se considera empate un margen dentro de ±3 %. En la fila de decode a 2k de contexto, llama.cpp solo uso 2 de los 4 prompts estandar porque en los otros dos el modelo copiaba el documento. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo en UD-Q4_K_XL de 30B ocupa del orden de 16-18 GB de pesos, mas el drafter DFlash en Q4_K_M y las estructuras de contexto; el paquete esta dimensionado para los 32 GB de la Radeon AI PRO R9700.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 613 GB/s, 191 TFLOP/s), unica GPU con mediciones publicadas.
- Compatibilidad con GPU de consumo: no disponible; el preset esta generado y medido especificamente para R9700 y no se documentan otras GPUs.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, ROCm) y Lemonade (`lemonade pull`). El checkpoint GGUF base es compatible con llama.cpp ROCm, que se usa como referencia en los benchmarks.
- Latencia y throughput: decode de ~116 tok/s con un stream y 263,3 tok/s agregados con 4 streams; prefill de ~1840-1996 tok/s segun la longitud del documento.
- Flags relevantes del preset: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva la memoria del pool por adelantado).

## Comparativa con modelos similares

| Aspecto | Muse-Glimmer-1.5-30B (este paquete Loom) | Muse-Glimmer-1.5-30B-GGUF (unsloth) | llama.cpp ROCm (b1414) sobre el mismo GGUF |
|---|---|---|---|
| Parametros | 30B | 30B | 30B |
| Contexto | 65536 tokens (config. de referencia) | no disponible | 65536 tokens (`-c 65536`) |
| Cuantizacion | UD-Q4_K_XL | UD-Q4_K_XL y otras | UD-Q4_K_XL |
| Decode, prompt corto | 115,7 tok/s | no disponible | ~71,9 tok/s (inferido del +61 %) |
| Prefill, 8k | 1996,5 tok/s | no disponible | ~1340 tok/s (inferido del +49 %) |
| Decodificacion especulativa | DFlash, profundidad 15, compuerta adaptativa | no disponible | DFlash, `--spec-draft-n-max 15` |
| Licencia | MIT | no disponible en esta ficha | MIT (llama.cpp) |
| Disponibilidad | Paquete Loom via Hugging Face y Lemonade | Hugging Face | Repositorio llama.cpp |

Los valores de llama.cpp de la tabla son estimaciones derivadas de los margenes porcentuales publicados, no cifras medidas directamente en la informacion disponible. No se dispone de datos de modelos de 30B alternativos (por ejemplo, de otros fabricantes) en la informacion proporcionada, por lo que no se incluye una comparativa de calidad.

## Limitaciones y advertencias

- El paquete esta generado y optimizado exclusivamente para AMD Radeon AI PRO R9700; el rendimiento en otras GPU AMD o en NVIDIA no esta documentado y el preset podria no ser portable.
- El repositorio tiene 0,0 GB: no contiene los pesos, solo la configuracion; la descarga real depende de `loom-fetch` o Lemonade y del checkpoint base de unsloth.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en servidores compartidos puede ser indeseable.
- La memoria del pool se reserva por adelantado (`--pool_backing=fixed`), lo que fija el consumo de VRAM desde el arranque.
- La aceptacion del drafter es del 41 % en un stream y del 46 % en cuatro; con prompts donde el modelo tiende a copiar el documento (observado en 2 de los 4 prompts de decode a 2k), la decodificacion especulativa puede no aportar.
- Las mediciones provienen de runners efimeros de DevLab y el propio autor advierte de que los runners difieren entre sesiones; los margenes dentro de ±3 % se consideran empate.
- No hay informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni comportamiento fuera del ingles en la documentacion disponible.
- Licencia MIT declarada, sin restricciones conocidas para uso comercial, aunque la licencia del modelo base subyacente no se detalla en esta ficha.
- No se han publicado evaluaciones de calidad (benchmarks academicos) que permitan valorar la precision del modelo frente a alternativas.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-R9700-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 51049645655): https://github.com/loom-fun/loom-skills/actions/runs/51049645655/job/157618327351
