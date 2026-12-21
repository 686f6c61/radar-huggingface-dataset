# loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom

## Resumen

`loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF`, concretamente la cuantizacion `Q8_0`. No es un modelo nuevo: es un artefacto derivado generado con la herramienta `loom-port` que empaqueta el GGUF sin modificarlo para ejecutarlo sobre el runtime Loom de AMD (ROCm/hrx-system), orientado a GPUs Strix Halo.

El modelo subyacente es un MiniCPM5 de 1.000 millones de parametros en version "Thinking", un fine-tune del checkpoint base MiniCPM5-1B con etiquetas think, publicado por el usuario GnLOLot. El paquete esta pensado para servir el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, con un limite de contexto de 40.960 tokens por peticion y una concurrencia de una sola peticion.

Su relevancia es fundamentalmente de infraestructura: permite ejecutar un LLM de 1B en GPUs AMD Strix Halo con un runtime alternativo a llama.cpp ROCm, con mediciones publicadas de throughput (128,7 tok/s en decodificacion de prompt corto y 154,6 tok/s tras un contexto de 2k tokens) y una licencia MIT permisiva. No obstante, es un runtime en estado de borrador y las puertas de correccion del paquete no tienen evidencia registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniCPM5-1B, segun el nombre del checkpoint; detalles no disponibles) |
| Parametros totales | 1.000 millones (1B, segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna del checkpoint base MiniCPM5-1B en la documentacion proporcionada, salvo que se trata de un transformer de 1B parametros. El nombre del checkpoint (`Claude-Opus-Fable5-V2-Thinking`) sugiere un fine-tune con modo de razonamiento (etiquetas think) sobre una base MiniCPM5-1B, pero no se documentan el dataset, el numero de tokens de entrenamiento, la composicion de datos ni si se emplearon tecnicas de RLHF o DPO.

El artefacto en si no modifica los pesos: `loom-port` (commit `85a695125d`) genera codigo de ejecucion (kernels y programas `.loom`) contra ROCm/hrx-system (`cffb8e5e85`) para servir el GGUF `Q8_0` sin cambios. El paquete define un preset de inferencia con `max_tokens` de 4.096, un pool de memoria fijo (`--pool_backing=fixed`) y espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones de rendimiento. No se emplea decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento (etiquetas think) segun el nombre del checkpoint; el estado real en el paquete Loom figura como "no determinado".
- Soporte de tool calling: no determinado.
- Soporte de agentes y razonamiento multi-paso: no determinado.
- Capacidades multilingues: no disponibles.
- Entrada de imagen: no aplicable en este paquete.
- Entrada o salida de audio: no aplicable en este paquete.
- Muestreo configurable: no determinado.
- Concurrencia: una unica peticion simultanea (1 stream).
- Limite de salida: 4.096 tokens por peticion (preset `max_tokens`).

## Casos de uso

- Asistente conversacional local en un equipo con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint `/v1/chat/completions` compatible con clientes OpenAI, lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Procesamiento de documentos largos con contexto de hasta 40.960 tokens: el limite de contexto por peticion permite resumir o responder preguntas sobre documentos extensos, aunque el rendimiento de prefill cae de forma marcada a partir de 8k tokens (502 tok/s frente a 2.820 tok/s en 1k).
- Prototipado rapido de aplicaciones de IA en entornos ROCm: al ser un GGUF `Q8_0` de 1B con licencia MIT, es adecuado para validar pipelines de inferencia en hardware AMD antes de escalar a modelos mayores.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en el mismo runner y con los mismos prompts, por lo que sirve como referencia reproducible para medir el rendimiento de Loom frente a llama.cpp.
- Generacion de texto de baja latencia en entornos de un solo usuario: con 128,7 tok/s en decodificacion de prompt corto y 154,6 tok/s tras 2k tokens de contexto, el modelo es util para asistentes interactivos donde la latencia percibida es critica.
- Integracion en Lemonade: el comando `lemonade pull` permite descargar y servir el paquete dentro del ecosistema Lemonade, lo que facilita su uso en aplicaciones que ya consumen ese servidor local.
- Experimentacion con fine-tunes "Thinking" de 1B: para investigadores que quieran analizar el comportamiento de un modelo pequeno con razonamiento explicito en un runtime alternativo a llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas en la model card del paquete, sobre runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, los mismos prompts y sin ajuste de parametros en ningun motor:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion, prompt corto | 128,7 | -24 % |
| Decodificacion, contexto de 2k | 154,6 | -6 % |
| Decodificacion, contexto de 32k | 68,6 | -33 % |
| Prefill, documento de 1k | 2820,7 | -69 % |
| Prefill, documento de 2k | 1737,0 | -81 % |
| Prefill, documento de 8k | 502,0 | -92 % |
| Prefill, documento de 16k | 251,7 | -94 % |
| Prefill, documento de 32k | 117,8 | -96 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: valores medianos de 6 sesiones; Loom medido por el cliente y llama.cpp por su servidor; sin decodificacion especulativa en ninguno de los dos motores; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medicion realizada el 2026-12-20 en un runner X2-LA03-S03-D08 con Linux. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint es un GGUF `Q8_0` de 1B parametros, lo que en la practica implica un peso aproximado de 1 GB, pero el paquete no publica cifras de memoria.
- GPU recomendadas: AMD Strix Halo (las mediciones se hicieron en runners AMD DevLab Dispatch con ese hardware). El runtime Loom emplea el backend ROCm.
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a AMD Strix Halo y no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o superior construido desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decodificacion de 128,7 tok/s en prompt corto, 154,6 tok/s con 2k de contexto y 68,6 tok/s con 32k; prefill de 2.820,7 tok/s en 1k y 117,8 tok/s en 32k (valores de la tabla anterior).
- Concurrencia: una unica peticion simultanea; el paquete no ofrece paralelismo multi-stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (MiniCPM5-1B Q8_0 en Loom) | 1B | 40.960 tokens | 128,7 tok/s decode corto; 154,6 tok/s decode 2k | MIT | Strix Halo, runtime Loom en borrador |
| Mismo GGUF en llama.cpp ROCm (`b1412`) | 1B | 65.536 tokens (`-c 65536`) | Superior a Loom en todas las filas medidas (margen de -6 % a -96 %) | MIT | Amplia, multiplataforma |
| Base MiniCPM5-1B | 1B | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |

No se han publicado comparativas de calidad frente a otros modelos de 1B en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas generados con loom-port `85a695125d` no pueden servirse con hrx-loom 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde ese commit con Bazel.
- Puertas de correccion sin evidencia: `kernel_tests` y `golden` figuran como "no evidence" en la model card, lo que implica que no hay verificacion publicada de que los kernels generados produzcan los mismos tokens y log-probs que la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp ROCm en todas las metricas medidas, con margenes de -6 % en decodificacion a 2k y de hasta -96 % en prefill a 32k tokens.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens por peticion, lo que restringe su uso en servicios multiusuario.
- El paquete no incluye decodificacion especulativa (sin cabeza MTP en el GGUF ni drafter publicado), por lo que no se beneficia de esa tecnica.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Tool calling y modo de razonamiento figuran como "no determinado": no hay garantia de que las etiquetas think se procesen correctamente en este runtime.
- Riesgo de alucinacion y sesgos: no documentados por el autor; al ser un fine-tune no oficial sobre MiniCPM5-1B, no hay evaluacion de seguridad ni de sesgos publicada.
- Licencia MIT: permisiva para uso comercial, pero la responsabilidad sobre el checkpoint base y el fine-tune recae en el usuario.
- Dependencia de hardware especifico: el paquete esta orientado a AMD Strix Halo con ROCm; no se documenta funcionamiento en otras GPUs.
- El repositorio tiene 0.0 GB de tamano declarado y 196 descargas, lo que sugiere un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom
- Checkpoint base GGUF: https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50561248868
