# loom-fun-staging/unsloth-gemma-4-31B-it-qat-loom

## Resumen

Loom-gemma-4-31B-it-qat-loom es un paquete de despliegue en formato `.loom` publicado por el usuario `loom-fun-staging` a partir del checkpoint GGUF no modificado `unsloth/gemma-4-31B-it-qat-GGUF` (concretamente el fichero `gemma-4-31B-it-qat-UD-Q4_K_XL.gguf`). No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada para el runtime Loom (`hrx-loom`), orientada a las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete incluye programas `.loom` y una tarjeta `model.json` generada con el flujo de trabajo `loom-skills`.

El modelo subyacente es Gemma 4 de 31B en variante instruct (`it`) con cuantizacion consciente de cuantizacion (QAT), en cuantizacion UD-Q4_K_XL, y con soporte de decodificacion especulativa mediante un modelo auxiliar (drafter) `mtp-gemma-4-31B-it.gguf`. La relevancia de este paquete es de infraestructura: demuestra que el checkpoint puede servirse en hardware AMD consumer y de estacion de trabajo con un rendimiento comparable o superior a llama.cpp ROCm/Vulkan en prefill (hasta +46 % en documentos de 32k tokens) y en decodificacion con contexto largo (+6 %).

La licencia declarada es MIT, heredada del empaquetado, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta. El tamano del repo figura como 0.0 GB, lo que sugiere que los pesos se resuelven de forma remota en el momento de `loom-fetch` en lugar de estar alojados en el propio repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, variante instruct); detalles internos no disponibles |
| Parametros totales | 31B (segun denominacion del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en la configuracion de servidor ROCm (`-c 65536`); 36.864 en la configuracion Vulkan; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete); el repo base `unsloth/gemma-4-31B-it-qat-GGUF` puede ofrecer otras, no confirmado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado en programas `.loom` con tarjeta `model.json` |
| Modelo base | unsloth/gemma-4-31B-it-qat-GGUF |
| Runtime | hrx-loom 0.3.0 (extra `[hf]`) |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | Si, con drafter `mtp-gemma-4-31B-it.gguf`, profundidad de borrador 3 en Loom |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Gemma 4 de 31B en la documentacion proporcionada: la model card del paquete Loom no describe capas, atencion, composicion del dataset ni proceso de alineacion (RLHF/DPO). Lo unico verificable es que se trata de un checkpoint instruct (sufijo `it`) con cuantizacion consciente de cuantizacion (sufijo `qat`), lo que implica que el modelo fue entrenado o ajustado teniendo en cuenta la cuantizacion para reducir la perdida de calidad en precisiones bajas como Q4.

La innovacion tecnica destacable del paquete no esta en el modelo sino en el runtime: Loom implementa decodificacion especulativa con un modelo auxiliar MTP (multi-token prediction) y un modo de espera activa (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo en la GPU, junto con una politica de memoria de pool fija (`--pool_backing=fixed`). En las mediciones del autor, la decodificacion especulativa alcanza un 76 % de tokens borrador aceptados en Strix Halo.

## Capacidades

- Generacion de texto conversacional en formato instruct, con plantilla de chat propia y parametro `enable_thinking` para activar o desactivar el modo de razonamiento.
- Razonamiento opcional mediante modo thinking (etiquetas think gestionadas por la plantilla, desactivadas por defecto en el ejemplo de peticion).
- Servicio compatible con la API OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa con drafter MTP para acelerar la generacion en un solo stream.
- Procesamiento por lotes de hasta 4 streams concurrentes con cache KV compartida (ROCm) o por slot (Vulkan).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, vision, audio y agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo AMD: servir el modelo en una Radeon AI PRO R9700 de 32 GB con `loom-serve` para asistentes internos sin depender de la nube, aprovechando que el paquete ya incluye la configuracion de memoria y el drafter.
- Procesamiento de documentos largos: con 65.536 tokens de contexto en ROCm y un prefill de 308,8 tok/s a 32k tokens, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que no caben en ventanas de 8k.
- Chat multi-turno con contexto acumulado: la decodificacion a 32k contexto se mantiene en 16,7 tok/s, suficiente para conversaciones largas con historial extenso sin degradacion severa.
- Evaluacion comparativa de runtimes: el paquete sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y las mismas prompts.
- Servicio de inferencia para equipos pequenos: con 4 streams agregados a 46,2 tok/s en Strix Halo, puede atender a un equipo reducido de desarrolladores con peticiones concurrentes moderadas.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar directamente a frameworks que esperan ese contrato sin adaptadores adicionales.
- Investigacion sobre decodificacion especulativa: el 76 % de aceptacion del drafter y las metricas por contexto permiten estudiar el impacto del borrador MTP en distintas longitudes de prompt.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151) frente a llama.cpp ROCm b1375 y llama.cpp Vulkan b12211, mismo GGUF y mismas prompts, mediana de 3 sesiones (2 para 4 streams):

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 30,9 | 30,7 | -1 % | 35,7 | 86 % |
| Decode tok/s, contexto 2k | 22,8 | 24,1 | +6 % | 29,9 | 81 % |
| Decode tok/s, contexto 32k | 15,8 | 16,7 | +6 % | 29,0 | 57 % |
| Prefill tok/s, documento 1k | 299,7 | 392,5 | +31 % | 733,4 | 54 % |
| Prefill tok/s, documento 2k | 311,2 | 410,7 | +32 % | 719,6 | 57 % |
| Prefill tok/s, documento 8k | 299,4 | 381,7 | +27 % | 696,6 | 55 % |
| Prefill tok/s, documento 16k | 262,7 | 356,6 | +36 % | 668,8 | 53 % |
| Prefill tok/s, documento 32k | 211,3 | 308,8 | +46 % | 619,2 | 50 % |
| 4 streams, decode agregado tok/s | 40,5 | 46,2 | +14 % | 50,4 | 92 % |
| Tokens borrador aceptados (especulativa) | no medido | 76 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento del runtime.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la cuantizacion UD-Q4_K_XL de un modelo de 31B suele requerir del orden de 18-20 GB solo para pesos, mas cache KV para 65.536 tokens, por lo que encaja en los 32 GB de la R9700 y en la memoria unificada del Strix Halo.
- GPU soportadas segun la model card: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: no se confirma soporte para RTX 4090, A100 o H100; el paquete esta orientado a AMD via `amdgpu://`.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI como vias de despliegue de este paquete (llama.cpp aparece solo como referencia comparativa).
- Opciones de servidor relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed` (pool de memoria fijo).
- Throughput medido: 30,7 tok/s en decode corto, 16,7 tok/s a 32k, 392,5 tok/s de prefill a 1k y 46,2 tok/s agregados con 4 streams en Strix Halo.
- Latencia: no disponible de forma directa; puede derivarse del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-31B-it-qat (este paquete, Loom) | 31B | 65.536 (ROCm) / 36.864 (Vulkan) | 30,7 tok/s decode corto; 308,8 tok/s prefill 32k en Strix Halo | MIT | Hugging Face (repo con 0 descargas) |
| gemma-4-31B-it-qat via llama.cpp ROCm b1375 | 31B | 65.536 | 30,9 tok/s decode corto; 211,3 tok/s prefill 32k | MIT (heredada) | llama.cpp |
| gemma-4-31B-it-qat via llama.cpp Vulkan b12211 | 31B | 36.864 | 24,7 tok/s decode corto; 191,8 tok/s prefill 32k | MIT (heredada) | llama.cpp |

No se dispone de datos para comparar con otras familias de modelos del mismo tamano (por ejemplo, Llama, Qwen o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamano declarado es 0.0 GB: los pesos no parecen alojados en el propio repo, por lo que `loom-fetch` depende de la disponibilidad remota del checkpoint base.
- El paquete esta acoplado al runtime `hrx-loom` 0.3.0 y a hardware AMD concretos (gfx1151, gfx1201); no se documenta compatibilidad con CUDA, NVIDIA ni ROCm generico fuera de Loom.
- Las mediciones de rendimiento las publica el propio autor del runtime, con llama.cpp medido en fechas distintas (18-11-2026) y sin barrido de ajustes en ninguno de los dos motores; los margenes dentro de +-3 % se consideran empate.
- No hay informacion sobre sesgos, riesgo de alucinacion, calidad multilingue ni comportamiento en produccion del modelo subyacente.
- La licencia MIT se declara a nivel de paquete; conviene verificar las condiciones del checkpoint base `unsloth/gemma-4-31B-it-qat-GGUF` y de la familia Gemma antes de uso comercial.
- El modo thinking esta desactivado por defecto en el ejemplo de peticion; su activacion puede alterar latencia y consumo de tokens.
- La cuantizacion Q4 puede degradar tareas de razonamiento o codigo sensibles a la precision numerica; no se aportan evaluaciones de calidad que lo cuantifiquen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-gemma-4-31B-it-qat-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-31B-it-qat-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia llama.cpp ROCm: https://github.com/loom-fun/loom-skills/actions/runs/44305764420/job/134806863855
- Ejecucion de referencia llama.cpp (segunda): https://github.com/loom-fun/loom-skills/actions/runs/44345691942/job/134947427551
- Ejecucion de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/46577835355
