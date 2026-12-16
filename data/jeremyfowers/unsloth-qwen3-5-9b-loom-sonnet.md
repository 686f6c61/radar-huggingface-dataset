# jeremyfowers/unsloth-Qwen3.5-9B-loom-sonnet

## Resumen

`jeremyfowers/unsloth-Qwen3.5-9B-loom-sonnet` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-9B-Q4_K_M.gguf` de `unsloth/Qwen3.5-9B-GGUF`. Lo publica el usuario jeremyfowers y esta orientado a GPUs AMD: Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB), generado con el flujo de trabajo `loom-skills` del ecosistema Loom (ROCm/hrx-system).

El problema que resuelve no es de calidad del modelo, sino de rendimiento de inferencia en hardware AMD: el paquete incluye ajustes preconfigurados (espera activa de finalizaciones en GPU con `completion_spin_ns=4294967295` y pool de memoria fijo con `--pool_backing=fixed`) y decodificacion especulativa con un modelo borrador DFlash, lo que segun la model card permite superar a llama.cpp ROCm y Vulkan entre un 33 % y un 70 % en distintas metricas.

Es relevante ahora porque demuestra una via practica de servir un modelo multimodal de 9B en cuantizacion Q4_K_M sobre GPUs AMD de consumo y estacion de trabajo, con prefill de hasta 32k tokens y cuatro flujos concurrentes. La licencia del paquete es MIT y la del modelo base es la de Qwen3.5-9B, que no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5-9B; no se detalla en la informacion disponible |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32k tokens medidos en los benchmarks; el servidor llama.cpp de comparacion se configuro con `-c 65536` en un flujo y `-c 147456` en cuatro flujos; contexto maximo oficial no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo borrador DFlash se usa en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no disponible |
| Formato de pesos | GGUF (`Qwen3.5-9B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no modifica ni reentrena el checkpoint: sirve el GGUF `Qwen3.5-9B-Q4_K_M.gguf` de `unsloth/Qwen3.5-9B-GGUF` tal cual. La arquitectura subyacente es la de Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text, pero la informacion proporcionada no incluye detalles sobre numero de capas, atencion, datos de entrenamiento, numero de tokens vistos ni si hubo RLHF o DPO.

La innovacion tecnica destacable esta en el runtime, no en los pesos: el paquete configura decodificacion especulativa con DFlash (`AtomicChat/Qwen3.5-9B-DFlash-GGUF`, borrador `Qwen3.5-9B-DFlash.Q8_0.gguf`) con profundidad de borrador 3 en Loom, frente a `--spec-draft-n-max 7` en llama.cpp. La model card reporta una tasa de aceptacion del 73 % de tokens borrador en Strix Halo. Ademas, Loom usa espera activa de finalizaciones en GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo, y un pool de memoria fijo comprometido por adelantado (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional controlado con `chat_template_kwargs: {"enable_thinking": false}`; la model card menciona etiquetas think.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), segun los tags del paquete.
- Decodificacion especulativa con modelo borrador DFlash para acelerar la generacion.
- Servicio concurrente: se han medido cuatro flujos en paralelo con decodificacion agregada de 147,9 tok/s en Strix Halo.
- Contexto largo: prefill medido con documentos de hasta 32k tokens y decodificacion tras 32k tokens de contexto.
- Soporte de tool calling / function calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con 62,0 tok/s de decodificacion en prompt corto y 45,7 tok/s tras 32k tokens de contexto en Strix Halo, el modelo puede sostener conversaciones multi-turno fluidas sin depender de la nube.
- Procesamiento de documentos largos: el prefill de 1499,6 tok/s con 32k tokens permite ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos en una sola pasada.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados acompanados de una pregunta.
- Atencion al cliente automatizada en cuatro flujos concurrentes: los 147,9 tok/s agregados con cuatro peticiones simultaneas permiten atender varias sesiones a la vez en una sola GPU R9700 o Strix Halo.
- Generacion asistida de codigo y texto tecnico en local: el modelo de 9B en Q4_K_M cabe en 32 GB de VRAM y puede integrarse en editores o scripts mediante la API compatible con OpenAI que expone `loom-serve`.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse integramente en hardware AMD local con licencia MIT en el paquete, es adecuado para prototipos y despliegues internos donde no se permite enviar datos a servicios externos.
- Evaluacion comparativa de motores de inferencia AMD: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y las mismas prompts.

## Benchmarks y rendimiento

Resultados en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), limite de potencia de 85 W, medidos el 2026-11-30 con hrx-loom 0.3.0. La comparacion es frente al mejor de llama.cpp ROCm (b1374) y llama.cpp Vulkan (b12211), con el mismo GGUF, el mismo tipo de runner y las mismas prompts; valores medianos de 3 sesiones (4 flujos: mediana de 2).

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 62,0 | +61 % | 60 % |
| Decode tok/s, contexto 2k | 56,3 | +52 % | 54 % |
| Decode tok/s, contexto 32k | 45,7 | +45 % | 55 % |
| Prefill tok/s, documento 1k | 1638,8 | +61 % | 52 % |
| Prefill tok/s, documento 2k | 1665,5 | +60 % | 53 % |
| Prefill tok/s, documento 8k | 1704,8 | +63 % | 56 % |
| Prefill tok/s, documento 16k | 1634,2 | +65 % | 56 % |
| Prefill tok/s, documento 32k | 1499,6 | +70 % | 55 % |
| 4 flujos, decode agregado tok/s | 147,9 | +33 % | 83 % |
| Decodificacion especulativa, tokens borrador aceptados | 73 % | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento de inferencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint en Q4_K_M de un modelo de 9B ocupa aproximadamente 5-6 GB de pesos; con el borrador DFlash Q8_0 y las estructuras de contexto y pool de Loom, el consumo real no se detalla en la informacion disponible.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- Compatibilidad con GPUs NVIDIA o consumer AMD no incluidas en el paquete: no disponible.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el paquete, o mediante Lemonade con `lemonade pull jeremyfowers/unsloth-Qwen3.5-9B-loom-sonnet`.
- Opciones de despliegue alternativas (vLLM, Ollama, TGI): no disponibles para este paquete; la model card solo compara con llama.cpp ROCm y Vulkan.
- Latencia y throughput: decodificacion de 62,0 tok/s en prompt corto y prefill de 1638,8 tok/s con documento de 1k en Strix Halo a 85 W; no se reportan datos para la R9700.
- Ajustes recomendados: `completion_spin_ns=4294967295` y `--pool_backing=fixed`, que son los usados en las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (este paquete Loom, Q4_K_M) | 9B | Hasta 32k medidos | 62,0 tok/s decode y 1638,8 tok/s prefill en Strix Halo | MIT (paquete); base no disponible | Hugging Face, via Loom/Lemonade |
| Qwen3.5-9B con llama.cpp ROCm b1374 | 9B | Configurado hasta 65536 | Inferior en todas las filas medidas (margen Loom de +33 % a +70 %) | Licencia de llama.cpp (MIT) | Ampliamente disponible |
| Qwen3.5-9B con llama.cpp Vulkan b12211 | 9B | Configurado hasta 147456 en 4 flujos | Inferior en todas las filas medidas | Licencia de llama.cpp (MIT) | Ampliamente disponible |
| Qwen3.5-9B-DFlash-GGUF (modelo borrador) | No disponible | No disponible | Usado como borrador especulativo; 73 % de aceptacion | No disponible | Hugging Face |

No se dispone de datos para comparar con otros modelos de 9B de la misma categoria en calidad (benchmarks de tarea) ni en rendimiento sobre el mismo hardware.

## Limitaciones y advertencias

- Las mediciones de rendimiento son solo para Strix Halo; no hay datos publicados para la Radeon AI PRO R9700 ni para otras GPUs.
- La comparacion con llama.cpp se hizo sin barrido de ajustes en ninguno de los dos motores y con trabajos de runner distintos (llama.cpp el 2026-11-13, Loom el 2026-11-30), por lo que los margenes pueden variar entre sesiones; la propia model card considera empate un margen dentro de +-3 %.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede ser contraproducente.
- El paquete esta atado a versiones concretas (`hrx-loom[hf]==0.3.0`) y al ecosistema Loom/ROCm; no es un GGUF generico para cualquier runtime.
- Licencia del modelo base Qwen3.5-9B no detallada en la informacion disponible; antes de uso comercial hay que verificar los terminos del modelo base, no solo la licencia MIT del paquete.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- No hay benchmarks de calidad (razonamiento, codigo, matematicas, vision) publicados en la informacion disponible, por lo que el riesgo de alucinacion y los sesgos no se pueden evaluar con datos.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion de la comunidad.
- El contexto maximo oficial del modelo no se indica; los 32k son el maximo medido, no necesariamente el limite de la ventana.

## Enlaces

- Hugging Face: https://huggingface.co/jeremyfowers/unsloth-Qwen3.5-9B-loom-sonnet
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Modelo borrador DFlash: https://huggingface.co/AtomicChat/Qwen3.5-9B-DFlash-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark Loom (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/46508704887
- Ejecucion de benchmark llama.cpp (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300389
