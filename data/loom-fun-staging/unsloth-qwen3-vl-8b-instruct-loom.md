# loom-fun-staging/unsloth-Qwen3-VL-8B-Instruct-loom

## Resumen

Qwen3-VL-8B-Instruct es un modelo multimodal de la familia Qwen3-VL desarrollado por Alibaba Qwen, capaz de procesar texto e imagenes en una unica pila de inferencia (pipeline `image-text-to-text`). Esta ficha concreta, publicada por el usuario `loom-fun-staging`, no contiene pesos nuevos: empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3-VL-8B-Instruct-GGUF` en la cuantizacion Q4_K_M dentro del formato `.loom`, un paquete de programas y una tarjeta `model.json` para el runtime Loom sobre GPUs AMD.

El interes de esta publicacion es, por tanto, de despliegue mas que de modelado: ofrece presets listos para ejecutar el modelo en el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y en la AMD Radeon AI PRO R9700 (gfx1201, 32 GB), con un servidor compatible con la API de chat completions de OpenAI en `127.0.0.1:8080`. La model card incluye mediciones comparativas frente a llama.cpp ROCm (build b1374) y llama.cpp Vulkan (build b12211) sobre el mismo GGUF.

La relevancia actual es doble: por un lado, permite evaluar Qwen3-VL-8B-Instruct en hardware AMD de consumo y de estacion de trabajo sin depender de CUDA; por otro, documenta el rendimiento del runtime Loom con datos de decode y prefill medidos en runners de AMD DevLab. El modelo subyacente es un transformer denso de 8 mil millones de parametros, con licencia MIT y capacidades de vision, razonamiento y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; las pruebas de rendimiento llegan a prompts de 32k tokens y llama.cpp se configura con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este paquete; otras cuantizaciones del modelo base no detalladas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-VL-8B-Instruct-Q4_K_M.gguf`) empaquetado en formato `.loom` |

## Arquitectura y entrenamiento

El paquete no modifica el checkpoint: sirve el GGUF Q4_K_M de `unsloth/Qwen3-VL-8B-Instruct-GGUF` tal cual. El modelo subyacente pertenece a la familia Qwen3-VL, de arquitectura transformer densa con codificador visual para entrada de imagenes, y sigue el pipeline `image-text-to-text`. La model card de este repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card original de Qwen3-VL-8B-Instruct, no incluida en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion esta en el runtime: Loom ejecuta el GGUF con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de las finalizaciones de GPU (`completion_spin_ns=4294967295`), ajustes con los que se obtienen las cifras de rendimiento de la tarjeta. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no se usa en ninguna de las dos filas de una sola secuencia.

## Capacidades

- Generacion de texto e inferencia multimodal: el pipeline `image-text-to-text` permite combinar instrucciones en lenguaje natural con imagenes de entrada.
- Razonamiento y matematicas: heredadas de la familia Qwen3-VL-Instruct; la model card no detalla modos o resultados concretos.
- Generacion y comprension de codigo: capacidad esperable en la familia Qwen3, sin datos especificos en la informacion disponible.
- Etiquetas think: la model card de este paquete no las menciona; no se documenta un modo de razonamiento explicito.
- Tool calling y function calling: no documentado en la model card de este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card de este repositorio.
- Capacidades multilingues: no disponibles.
- Vision y audio: vision confirmada por los tags `vision` e `image-text-to-text`; audio no disponible.
- Servicio local: expone un endpoint compatible con `/v1/chat/completions` en `127.0.0.1:8080`.

## Casos de uso

- Despliegue local en GPUs AMD: el paquete permite servir Qwen3-VL-8B-Instruct Q4_K_M en Strix Halo o R9700 con dos comandos (`loom-fetch` y `loom-serve`), sin necesidad de CUDA ni de compilar llama.cpp.
- Prototipado de asistentes con vision en estaciones de trabajo: con una R9700 de 32 GB se puede mantener el modelo y el contexto en VRAM y consultarlo por la API de chat completions desde scripts o notebooks.
- Procesamiento de documentos con imagen y texto: el modelo acepta entradas `image-text-to-text`, adecuado para extraer informacion de capturas, diagramas o paginas escaneadas; el prefill medido a 8k documentos ronda 1497 tok/s en Strix Halo.
- Evaluacion comparativa de runtimes: las tablas de decode y prefill frente a llama.cpp ROCm y Vulkan permiten decidir que motor usar segun la carga (decode corto, contexto largo o multiples secuencias).
- Servicio multi-cliente ligero: con 4 streams el agregado medido es de 169.1 tok/s en Strix Halo, suficiente para varios usuarios concurrentes en tareas de baja latencia.
- Integracion en pipelines internos: al exponer una API compatible con OpenAI, se puede apuntar cualquier cliente existente (SDK de OpenAI, LangChain, etc.) al endpoint local sin cambios de codigo.
- Pruebas de regresion de infraestructura: los runners AMD DevLab y los comandos documentados permiten reproducir las mediciones y validar cambios de driver o de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye mediciones de rendimiento de inferencia en Strix Halo (gfx1151) para el GGUF Q4_K_M:

| Metrica | llama.cpp ROCm | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline | llama.cpp Vulkan |
|---|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 42.0 | 45.0 | +7 % | 46.2 | 98 % | 41.7 |
| Decode tok/s, contexto 2k | 39.3 | 41.0 | +4 % | 43.5 | 94 % | 38.5 |
| Decode tok/s, contexto 32k | 22.4 | 23.0 | +3 % | 23.0 | 100 % | 22.0 |
| Prefill tok/s, documento 1k | 1213.2 | 1667.8 | +37 % | 4158.9 | 40 % | 969.8 |
| Prefill tok/s, documento 2k | 1202.4 | 1719.5 | +43 % | 4074.2 | 42 % | 965.8 |
| Prefill tok/s, documento 8k | 1050.8 | 1497.3 | +42 % | 3630.6 | 41 % | 809.6 |
| Prefill tok/s, documento 16k | 881.3 | 1250.2 | +42 % | 3170.3 | 39 % | 657.1 |
| Prefill tok/s, documento 32k | 657.8 | 962.7 | +46 % | 2529.1 | 38 % | 489.0 |
| 4 streams, decode agregado tok/s | 131.5 | 169.1 | +22 % | 171.9 | 98 % | 138.6 |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a | n/a |

Metodologia resumida: mismo GGUF, mismo tipo de runner DevLab, mismos prompts; Loom servido con espera activa; valores medianos de 3 sesiones (4 streams: mediana de 2); Loom cronometrado por el cliente y llama.cpp por su servidor. llama.cpp medido el 2026-11-13 (run 43390795404) y Loom el 2026-12-01 (run 46565031734), en jobs distintos. El roofline se calcula para Strix Halo a 216 GB/s y 59 TFLOP/s. No hay mediciones publicadas para la R9700 en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M de un modelo de 8B ocupa aproximadamente entre 5 y 6 GB de pesos; la model card no publica la cifra exacta de VRAM total del preset.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo AMD o NVIDIA en este paquete; el runtime es especifico de AMD (`amdgpu://`).
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el preset (`chat` o `chat-r9700`) y `loom-serve` para servir el modelo. No se documentan opciones vLLM, llama.cpp, Ollama o TGI para este paquete concreto, aunque las tablas comparan contra llama.cpp.
- Latencia y throughput: en Strix Halo, 45 tok/s de decode en prompt corto y 23 tok/s con contexto de 32k; prefill de 1667.8 tok/s en documentos de 1k y 962.7 tok/s en 32k; 169.1 tok/s agregados con 4 streams.
- Configuracion de servidor: `--pool_backing=fixed` reserva el pool de memoria por adelantado; `completion_spin_ns=4294967295` activa la espera activa (consume CPU mientras hay trabajo de GPU en vuelo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct (este paquete, Q4_K_M) | 8B | No disponible (pruebas hasta 32k) | Si | MIT | GGUF empaquetado para Loom en AMD |
| unsloth/Qwen3-VL-8B-Instruct-GGUF | 8B | No disponible | Si | MIT (heredada) | GGUF para llama.cpp y otros motores |
| llama.cpp ROCm / Vulkan (motor de inferencia) | No aplica | Configurable (`-c 65536` / `-c 36864`) | No aplica | No disponible | Multiplataforma |

La comparativa relevante en la informacion disponible es de motor, no de modelo: Loom frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF. Loom supera a llama.cpp en prefill entre un 37 % y un 46 % y en decode entre un 3 % y un 7 % en una sola secuencia, con paridad en el limite roofline de decode. No se proporcionan datos de otros modelos multimodales de tamano similar para comparar calidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo subyacente.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta verificado en esta publicacion.
- La longitud de contexto oficial no se indica; las pruebas llegan a 32k tokens y la configuracion de llama.cpp usa 65536, pero no se confirma cual es el maximo del modelo.
- El paquete esta atado al runtime Loom (`hrx-loom==0.3.0`) y a GPUs AMD concretas; no es un artefacto portable a otros motores sin convertir el GGUF.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-01, por lo que no hay validacion de la comunidad ni historial de uso.
- Las mediciones comparan jobs de fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) en runners del mismo tipo pero no identicos; los margenes dentro de +-3 % se consideran empate.
- La licencia MIT permite uso comercial, pero se heredan las condiciones del modelo base Qwen3-VL-8B-Instruct, que deben verificarse en su model card original.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.
- El tag `region:us` y el autor `loom-fun-staging` indican un entorno de staging; conviene tratar el paquete como experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/unsloth-Qwen3-VL-8B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-VL-8B-Instruct-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Run de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46565031734
- Run de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975696
