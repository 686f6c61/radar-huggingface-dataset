# loom-fun/gufo1606-window-unsloth-Qwen3.5-2B-loom

## Resumen

El modelo `loom-fun/gufo1606-window-unsloth-Qwen3.5-2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/Qwen3.5-2B-GGUF`, en su cuantizacion `Q4_K_M`. No se trata de un modelo entrenado desde cero ni de un fine-tune: el autor (loom-fun) empaqueta los pesos originales de Qwen3.5-2B para ejecutarlos sobre el runtime Loom (parte del ecosistema HRX/ROCm), orientado especificamente a las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

La relevancia del paquete es de infraestructura mas que de modelado: proporciona comandos listos para usar (`loom-fetch`, `loom-serve`) y mediciones de rendimiento frente a llama.cpp en las mismas GPU AMD. Segun la model card, Loom alcanza 138,1 tok/s de decodificacion en Strix Halo (+11 % frente al mejor llama.cpp) y 327,1 tok/s en la R9700 (+39 %), con una ventana de contexto servida de hasta 65.536 tokens en la configuracion de un solo stream.

El modelo subyacente, Qwen3.5-2B, es un transformer multimodal (pipeline `image-text-to-text`) de 2.000 millones de parametros de la familia Qwen, con soporte de modo thinking opcional (etiquetas think) y plantilla de chat compatible con OpenAI. La licencia del paquete es MIT, aunque la del modelo base debe verificarse por separado en su repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos base Qwen3.5-2B, empaquetados para el runtime Loom |
| Parametros totales | 2B (aproximadamente 2.000 millones, segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en la configuracion servida de 1 stream (`-c 65536`); 32k medidos en decodificacion; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no verificada en la informacion disponible |
| Formato de pesos | GGUF (`Qwen3.5-2B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | hrx-loom 0.3.0 (extra `hrx-loom[hf]`), backend `amdgpu://` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento propio: reutiliza el checkpoint GGUF de Qwen3.5-2B publicado por Unsloth, sin modificaciones. La arquitectura corresponde por tanto a la del modelo base Qwen3.5-2B, un transformer multimodal de 2B parametros disenado para entrada image-text-to-text, con plantilla de chat que admite el parametro `enable_thinking` para activar o desactivar el modo de razonamiento (etiquetas think). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card del paquete no los reproduce.

La innovacion tecnica del paquete esta en el runtime Loom: servidor compatible con la API `/v1/chat/completions` de OpenAI, memoria de pool fija (`--pool_backing=fixed`) para comprometer la memoria por adelantado, y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo en la GPU. Las mediciones indican que Loom sirve el mismo GGUF con mayor throughput que llama.cpp ROCm (b1374) y llama.cpp Vulkan (b12211) sin barrido de ajuste en ninguno de los dos motores. No se uso decodificacion especulativa en ninguna de las pruebas (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base multimodal.
- Modo thinking opcional, controlable por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Servicio concurrente: soporta al menos 4 streams en paralelo con decodificacion agregada (medido en la model card).
- Contexto largo servido: hasta 65.536 tokens en configuracion de un stream, con decodificacion medida a 2k y 32k de contexto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el paquete se sirve con `loom-serve` en Strix Halo o R9700 y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores. Adecuado por el throughput de decodificacion medido (138 tok/s en Strix Halo, 327 tok/s en R9700).
- Procesamiento de documentos largos: con 65.536 tokens de contexto servido y prefill de 6.165 tok/s a 16k y 5.432 tok/s a 32k en Strix Halo, es viable resumir o extraer informacion de documentos extensos en una sola pasada.
- Clasificacion y descripcion de imagenes: al ser un modelo image-text-to-text, puede recibir imagenes junto con texto para tareas de captioning, moderacion visual o extraccion de datos de capturas y formularios.
- Prototipado de agentes con razonamiento visible: el modo thinking opcional permite activar cadenas de razonamiento (etiquetas think) cuando la tarea lo requiere y desactivarlas para reducir latencia en produccion.
- Servicio multi-usuario de baja concurrencia: con 4 streams agregados a 489,6 tok/s en Strix Halo (+62 % frente a llama.cpp), sirve para equipos pequenos o entornos de desarrollo compartidos.
- Evaluacion de hardware AMD frente a alternativas: el paquete incluye mediciones reproducibles contra llama.cpp ROCm y Vulkan, util para decidir el stack de inferencia en GPU AMD.
- Inferencia en estacion de trabajo con GPU de 32 GB: la R9700 permite mantener el modelo y contexto largo en VRAM sin offload a CPU, con 257,6 tok/s de decodificacion a 32k de contexto.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor (no hay benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible).

Strix Halo (gfx1151, 216 GB/s, 59 TFLOP/s):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 138,1 | +11 % | 81 % |
| Decode tok/s, contexto 2k | 131,8 | +11 % | 79 % |
| Decode tok/s, contexto 32k | 104,6 | +11 % | 80 % |
| Prefill tok/s, documento 1k | 6.296,4 | +50 % | 30 % |
| Prefill tok/s, documento 2k | 6.439,2 | +45 % | 31 % |
| Prefill tok/s, documento 8k | 6.672,1 | +49 % | 33 % |
| Prefill tok/s, documento 16k | 6.165,1 | +51 % | 33 % |
| Prefill tok/s, documento 32k | 5.432,5 | +56 % | 33 % |
| 4 streams, decode agregado | 489,6 | +62 % | 74 % |
| Decodificacion especulativa (tokens aceptados) | n/a | n/a | n/a |

Radeon AI PRO R9700 (gfx1201, 32 GB):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 327,1 | +39 % | 68 % |
| Decode tok/s, contexto 2k | 311,8 | +36 % | 66 % |
| Decode tok/s, contexto 32k | 257,6 | +31 % | 70 % |

Metodologia: mismo GGUF y mismos prompts en Loom y llama.cpp; medianas de 6 sesiones (4 para los 4 streams); Loom medido el 2026-12-03 (run 47161341529) y llama.cpp el 2026-11-13 (run 43376548212), en runners DevLab distintos. Sin barrido de ajuste en ninguno de los dos motores.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 2B ocupa aproximadamente 1,5-2 GB de pesos; con contexto de 65.536 tokens y overhead del runtime, el consumo total es mayor pero no se detalla en la informacion disponible.
- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPU consumer (Radeon RX, GeForce); el paquete esta orientado a las dos GPU AMD indicadas.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` y `loom-serve`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: ver tabla de benchmarks; decodificacion de 138,1 tok/s (Strix Halo) y 327,1 tok/s (R9700) con prompt corto; prefill de 5.432-6.672 tok/s en Strix Halo.
- Ajuste recomendado: `--pool_backing=fixed` para comprometer el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gufo1606-window-unsloth-Qwen3.5-2B-loom (este paquete) | 2B | hasta 65.536 tokens servidos | 138,1 tok/s decode en Strix Halo; 327,1 tok/s en R9700 | MIT (paquete) | Hugging Face, runtime Loom |
| unsloth/Qwen3.5-2B-GGUF (modelo base) | 2B | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| llama.cpp ROCm / Vulkan sirviendo el mismo GGUF | 2B | 65.536 (ROCm) / 36.864-147.456 (Vulkan) | 11-62 % inferior a Loom segun metrica | no aplica (runtime) | GitHub |

No se dispone de datos de otros modelos de 2B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del Qwen3.5-2B base se hereda sin cambios.
- Solo se incluye la cuantizacion Q4_K_M; no hay variantes Q8, F16 ni otras en el repositorio.
- El soporte de hardware esta limitado a Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no se documenta funcionamiento en otras GPU.
- Las mediciones comparativas no se hicieron en la misma sesion ni con el mismo runner que llama.cpp, y el autor advierte que los runners DevLab difieren entre sesiones; margenes dentro de +-3 % se consideran empate.
- No se uso decodificacion especulativa en ninguna prueba, por lo que no hay datos de aceleracion por drafting.
- La licencia MIT declarada corresponde al paquete; debe verificarse la licencia del checkpoint base `unsloth/Qwen3.5-2B-GGUF` antes de uso comercial.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- Los resultados de busqueda web sobre "Loom" corresponden a la herramienta de grabacion de video y a una marca de ropa, no al runtime Loom de este paquete; no aportan informacion adicional.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-fun/gufo1606-window-unsloth-Qwen3.5-2B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Medicion Loom (DevLab Dispatch run 47161341529): https://github.com/loom-fun/loom-skills/actions/runs/47161341529
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300476
