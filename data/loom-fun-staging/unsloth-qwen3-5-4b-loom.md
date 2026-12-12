# loom-fun-staging/unsloth-Qwen3.5-4B-loom

## Resumen

`loom-fun-staging/unsloth-Qwen3.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-4B-Q4_K_M.gguf` de `unsloth/Qwen3.5-4B-GGUF`, un modelo multimodal de tipo image-text-to-text de 4 mil millones de parametros de la familia Qwen 3.5. No se trata de un modelo nuevo ni de un fine-tuning: el autor, `loom-fun-staging`, solo publica el artefacto de servicio optimizado para dos GPUs AMD concretas, la Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), generado con el flujo de trabajo `loom-skills`.

El paquete resuelve un problema de infraestructura mas que de modelado: permite servir el GGUF cuantizado Q4_K_M sobre el runtime Loom (`hrx-loom[hf]==0.3.0`) con decodificacion especulativa DFlash y sin recompilar ni reconvertir pesos. La model card reporta mejoras de throughput frente a llama.cpp ROCm y Vulkan en el mismo hardware, con un 70 % de tokens borrador aceptados en decodificacion especulativa.

Es relevante ahora porque documenta una via practica para exprimir GPUs AMD de consumo y de estacion de trabajo con un modelo pequeno multimodal, un nicho donde las alternativas maduras (vLLM, TGI) tienen soporte limitado en ROCm. La licencia del modelo base es MIT, lo que facilita su uso comercial, aunque el paquete Loom anade dependencias de runtime propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (familia Qwen 3.5); detalles internos no disponibles |
| Parametros totales | 4B (segun nombre del checkpoint) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 65536 tokens en la configuracion de servicio reportada (argumento `-c 65536` en la comparativa) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye ademas un borrador DFlash Q8_0 para decodificacion especulativa |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-4B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 4B parametros de la familia Qwen 3.5, con capacidad multimodal image-text-to-text segun el pipeline declarado en Hugging Face. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen 3.5, que no se incluye en la informacion proporcionada.

La innovacion tecnica destacable no esta en el modelo sino en el paquete de servicio: Loom incorpora decodificacion especulativa mediante un borrador DFlash (`Qwen3.5-4B-DFlash-Q8_0.gguf`) con profundidad de borrador 3, y usa un pool de memoria fijo (`--pool_backing=fixed`) con precarga de parametros (`--parameter_mode=preload`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). La model card menciona etiquetas think en el chat template, desactivables con `enable_thinking: false`.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 64k tokens en la configuracion servida.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que habilita preguntas sobre imagenes y descripcion de contenido visual.
- Modo de razonamiento opcional mediante etiquetas think, controlable por peticion con `chat_template_kwargs.enable_thinking`.
- Servicio compatible con la API OpenAI `/v1/chat/completions`, lo que permite integrarlo con clientes existentes.
- Decodificacion especulativa integrada en el runtime, con un 70 % de tokens borrador aceptados segun la model card.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente; el modo think sugiere razonamiento interno, pero sin detalles publicados.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el modelo se sirve con `loom-serve` sobre una Radeon AI PRO R9700 o una Strix Halo y expone una API compatible con OpenAI, adecuada para prototipos de chat privados sin salida a la nube.
- Analisis de imagenes en local: al ser image-text-to-text, permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en entornos con requisitos de privacidad, usando los 64k tokens de contexto para concatenar varias imagenes.
- Procesamiento de documentos largos: con 32k tokens de contexto la model card reporta 62,3 tok/s de decodificacion en Strix Halo, suficiente para resumir o extraer informacion de informes extensos en una sola pasada.
- Evaluacion de runtimes AMD en laboratorio: el paquete sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Despliegue en hardware de consumo con iGPU: la Ryzen AI Max+ 395 permite servir el modelo cuantizado Q4_K_M con memoria unificada, util para demos y entornos de desarrollo sin GPU dedicada.
- Generacion asistida en pipelines internos: la API compatible con OpenAI y la decodificacion especulativa reducen la latencia en tareas de completado o reescritura por lotes, aunque la ausencia de datos sobre tool calling limita su uso como agente autonomo.

## Benchmarks y rendimiento

La model card no incluye benchmarks de calidad (MMLU, HumanEval, GSM8K), pero si mediciones de throughput del runtime Loom frente a llama.cpp en el mismo hardware y con el mismo GGUF.

| Metrica | llama.cpp ROCm | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 55,9 | 87,5 | +56 % | 165,7 | 53 % |
| Decode tok/s, contexto 2k | 58,8 | 86,1 | +46 % | 191,4 | 45 % |
| Decode tok/s, contexto 32k | 49,0 | 62,3 | +27 % | 131,8 | 47 % |
| Prefill tok/s, documento 1k | 1681,3 | 2878,6 | +71 % | 6078,9 | 47 % |
| Prefill tok/s, documento 2k | 1776,6 | 2939,8 | +65 % | 6024,1 | 49 % |
| Prefill tok/s, documento 8k | 1761,1 | 2968,6 | +69 % | 5715,0 | 52 % |
| Prefill tok/s, documento 16k | 1614,1 | 2742,0 | +70 % | 5349,1 | 51 % |
| Prefill tok/s, documento 32k | 1352,6 | 2380,9 | +76 % | 4741,8 | 50 % |
| 4 streams, decode agregado tok/s | 166,0 | 233,8 | +41 % | 330,4 | 71 % |
| Decodificacion especulativa, tokens aceptados | no medido | 70 % | no aplica | no aplica | no aplica |

Mediciones en Strix Halo (gfx1151) con llama.cpp ROCm `llamacpp-rocm/b1374` y Loom `hrx-loom[hf]==0.3.0`; medianas de 3 sesiones (2 en el caso de 4 streams). No se publican resultados equivalentes para la Radeon AI PRO R9700 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 4B ocupa aproximadamente 2,5-3 GB, mas el borrador DFlash Q8_0 (del orden de 4 GB si corresponde a los mismos 4B en Q8). Cifras exactas no disponibles en la informacion proporcionada.
- GPU validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: cabe en cualquier GPU con 8 GB o mas de VRAM, aunque el paquete solo documenta y valida las dos AMD citadas; en NVIDIA o en otras AMD el despliegue requeriria adaptar el runtime.
- Opciones de despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch`, `loom-serve`); el GGUF subyacente es compatible con llama.cpp, Ollama o vLLM con backend GGUF, aunque las mediciones del autor solo cubren Loom y llama.cpp.
- Latencia y throughput: 87,5 tok/s de decodificacion en prompt corto y 2878,6 tok/s de prefill en documento de 1k sobre Strix Halo; con 4 streams concurrentes, 233,8 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (este paquete, Q4_K_M) | 4B | 64k en servicio | Si (image-text-to-text) | MIT | Paquete Loom para AMD Strix Halo y R9700 |
| Qwen3.5-4B-GGUF (unsloth) | 4B | no disponible | Si | MIT | GGUF generico en Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128k | Si (variante 11B; la de 3B es solo texto) | Llama 3.2 Community License | Amplia, multiples runtimes |
| Phi-3.5-mini | 3,8B | 128k | No | MIT | Amplia, multiples runtimes |

La comparativa de rendimiento solo esta disponible frente a llama.cpp sobre el mismo modelo y hardware, no frente a otros modelos. No se han publicado resultados de calidad comparativa en la informacion disponible.

## Limitaciones y advertencias

- El paquete esta validado unicamente en dos GPUs AMD (gfx1151 y gfx1201); en otro hardware el despliegue con Loom no esta garantizado.
- El modelo base es de 4B parametros: su capacidad de razonamiento y conocimiento factual es limitada frente a modelos de mayor tamano, con riesgo de alucinacion en dominios especializados.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia MIT del checkpoint facilita el uso comercial, pero el runtime Loom (`hrx-loom`) es una dependencia separada cuyos terminos no se detallan en la model card.
- El paquete tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; es un artefacto de staging sin validacion comunitaria.
- El rendimiento reportado usa espera activa de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo; en produccion puede degradar la latencia del resto de procesos del host.
- La cuantizacion Q4_K_M introduce perdida de calidad respecto al checkpoint original en precision completa; no se publican mediciones de esa degradacion.
- La configuracion con 4 streams desactiva la decodificacion especulativa, de modo que el throughput agregado no se beneficia de ella.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen3.5-4B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia de llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/43400168275/job/131800803214
- Ejecucion de referencia de Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/46495188961
