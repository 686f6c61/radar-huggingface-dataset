# loom-fun/unsloth-gemma-4-31B-it-qat-loom

## Resumen

`loom-fun/unsloth-gemma-4-31B-it-qat-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/gemma-4-31B-it-qat-GGUF`, en su variante `gemma-4-31B-it-qat-UD-Q4_K_XL.gguf`. No se trata de un modelo entrenado desde cero ni de un fine-tune: el autor (loom-fun) no altera los pesos, sino que genera los artefactos necesarios para servir el modelo con `loom-serve` sobre GPUs AMD concretas, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Gemma 4 31B en variante instruct (`it`) con cuantizacion consciente de cuantizacion (QAT), publicada por Unsloth en GGUF. La relevancia de este paquete es de infraestructura: ofrece un preset medido de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre hardware AMD de consumo y workstation, con decodificacion especulativa mediante un drafter MTP y soporte de multiples streams.

La ficha se centra en lo que documenta la model card: el paquete Loom, su metodologia de benchmark y los requisitos de despliegue. Los detalles de arquitectura, entrenamiento y capacidades del Gemma 4 31B subyacente no se detallan en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Gemma 4; el paquete es un contenedor de despliegue Loom) |
| Parametros totales | 31B (segun nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65536 tokens en la configuracion de llama.cpp de referencia; 36864 en Vulkan; el preset Loom no explicita el maximo |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`gemma-4-31B-it-qat-UD-Q4_K_XL.gguf`) empaquetado como artefactos Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF QAT de Unsloth y lo envuelve en artefactos Loom para `loom-serve`. La innovacion tecnica del paquete es el preset de serving: memoria fija (`--pool_backing=fixed`), espera activa de completions (`completion_spin_ns=4294967295`) y decodificacion especulativa con un drafter MTP (`mtp-gemma-4-31B-it.gguf`) a profundidad 3 en Loom (frente a `--spec-draft-n-max 4` en llama.cpp). El paquete incluye dos variantes de preset, `chat` (Strix Halo) y `chat-r9700` (R9700).

No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF/DPO en el Gemma 4 31B base. La cuantizacion es QAT (quantization-aware training) segun el nombre del checkpoint de Unsloth, lo que implica que el modelo se entreno teniendo en cuenta la cuantizacion para reducir la perdida de calidad respecto a un post-training quantization convencional.

## Capacidades

- Generacion de texto conversacional en formato chat (endpoint compatible con `/v1/chat/completions`).
- Modo thinking opcional, desactivable mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Decodificacion especulativa con drafter MTP, con una tasa de aceptacion medida del 75 % de tokens redactados.
- Serving multi-stream: hasta 4 streams concurrentes con decodificacion agregada de 46,2 tok/s en Strix Halo.
- Contexto largo: el preset soporta prompts de hasta 32k tokens medidos en prefill y configuracion de hasta 64k en llama.cpp.
- Capacidades de codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en workstation AMD: desplegar el preset `chat-r9700` en una Radeon AI PRO R9700 de 32 GB para servir un modelo de 31B en Q4 con contexto largo, sin depender de GPUs NVIDIA.
- Inferencia en equipo de sobremesa con Strix Halo: usar el preset `chat` en un Ryzen AI Max+ 395 para un asistente personal con 23,8 tok/s de decode a 2k de contexto, suficiente para uso interactivo.
- Procesamiento de documentos largos: el prefill de 306,8 tok/s a 32k tokens permite ingerir documentos extensos en un solo paso antes de responder.
- Serving multi-usuario ligero: con 4 streams agregados a 46,2 tok/s, un pequeno equipo puede compartir una instancia para tareas de baja concurrencia.
- Evaluacion de rendimiento en hardware AMD: el paquete incluye una metodologia reproducible frente a llama.cpp ROCm y Vulkan, util para comparar motores de inferencia en gfx1151 y gfx1201.
- Integracion via Lemonade: `lemonade pull loom-fun/unsloth-gemma-4-31B-it-qat-loom` permite incorporar el modelo a un stack de serving gestionado sin configurar `loom-serve` manualmente.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) por el autor, Loom frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 30,6 | -1 % | 86 % |
| Decode tok/s, contexto 2k | 23,8 | +5 % | 81 % |
| Decode tok/s, contexto 32k | 15,7 | -1 % | 57 % |
| Prefill tok/s, documento 1k | 390,9 | +30 % | 53 % |
| Prefill tok/s, documento 2k | 407,4 | +31 % | 57 % |
| Prefill tok/s, documento 8k | 379,4 | +27 % | 54 % |
| Prefill tok/s, documento 16k | 354,4 | +35 % | 53 % |
| Prefill tok/s, documento 32k | 306,8 | +45 % | 50 % |
| 4 streams, decode agregado tok/s | 46,2 | +14 % | 92 % |
| Decodificacion especulativa, tokens aceptados | 75 % | n/a | n/a |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1375` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF, mismo tipo de runner DevLab, mismos prompts; Loom con espera activa. Medianas de 3 sesiones (4 streams: mediana de 2). No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_XL de 31B requiere aproximadamente 17-19 GB de pesos; el preset fija el pool de memoria por adelantado, por lo que conviene reservar margen para KV cache y buffers.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Cabe en GPU de consumo AMD con memoria unificada amplia (Strix Halo); en R9700 de 32 GB con holgura.
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` y `loom-fetch`), Lemonade (`lemonade pull`), y llama.cpp ROCm/Vulkan como referencia comparada.
- Latencia y throughput: 30,6 tok/s decode en prompt corto y 390,9-407,4 tok/s de prefill en Strix Halo; no se proporcionan cifras para R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Gemma 4 31B QAT Q4, Loom) | 31B | hasta 64k en llama.cpp | 30,6 tok/s decode (Strix Halo) | MIT | Hugging Face, Lemonade |
| Mismo GGUF en llama.cpp ROCm | 31B | 64k | Inferior en prefill (+30 a +45 % para Loom) | MIT (modelo) | llama.cpp |
| Mismo GGUF en llama.cpp Vulkan | 31B | 36.864 | Inferior en prefill | MIT (modelo) | llama.cpp |

No se dispone de comparacion con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta optimizado y medido solo para Strix Halo (gfx1151) y R9700 (gfx1201); el rendimiento en otras GPUs AMD no esta documentado.
- Los benchmarks comparan contra ejecuciones de llama.cpp de fechas distintas (18-11-2026 frente a 01-12-2026) y no se re-midieron para este paquete, por lo que el margen puede variar.
- La licencia MIT del paquete no sustituye a la licencia del modelo base Gemma; conviene verificar los terminos de uso de Gemma 4 para uso comercial.
- Riesgo de alucinacion y sesgos del modelo subyacente: no documentados en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue mas alla de lo que ofrezca el Gemma 4 base.
- El modo thinking esta desactivado por defecto en el ejemplo de peticion; su activacion puede alterar latencia y formato de salida.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-31B-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark llama.cpp 1: https://github.com/loom-fun/loom-skills/actions/runs/44305764420/job/134806863855
- Run de benchmark llama.cpp 2: https://github.com/loom-fun/loom-skills/actions/runs/44345691942/job/134947427551
- Run de benchmark Loom: https://github.com/loom-fun/loom-skills/actions/runs/46586475833
