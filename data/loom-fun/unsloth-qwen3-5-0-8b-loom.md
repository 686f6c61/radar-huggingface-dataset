# loom-fun/unsloth-Qwen3.5-0.8B-loom

## Resumen

Qwen3.5-0.8B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-0.8B-Q4_K_M.gguf`, publicado por unsloth. Lo desarrolla el colectivo loom-fun dentro del ecosistema Loom, orientado a servir modelos en GPUs de AMD, y no constituye un ajuste fino ni una nueva versión del modelo: los pesos son los originales de Qwen3.5-0.8B en cuantización Q4_K_M.

El modelo subyacente es Qwen3.5-0.8B, un transformer de 0,8 mil millones de parámetros de la familia Qwen, con capacidades multimodales de imagen a texto segun la etiqueta `image-text-to-text` del repositorio. Su relevancia práctica está en el objetivo del paquete: ofrecer inferencia optimizada en hardware AMD de consumo y profesional, concretamente el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB), con mejoras medidas frente a llama.cpp en decodificación y prefill.

El interés para desarrolladores es doble: por un lado, un modelo pequeño (0,8B) cuantizado a Q4_K_M que cabe holgadamente en memoria unificada o VRAM modesta; por otro, una vía de despliegue alternativa a llama.cpp sobre ROCm con ganancias de throughput documentadas con metodología reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 0,8 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks usan hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion, uso de MoE o de atencion lineal). El paquete Loom no modifica el checkpoint: sirve el GGUF `Qwen3.5-0.8B-Q4_K_M.gguf` de unsloth tal cual, por lo que las decisiones de entrenamiento, composicion del dataset, numero de tokens y posibles fases de RLHF o DPO corresponden al modelo Qwen3.5-0.8B original y no se detallan en la informacion proporcionada.

La innovacion tecnica destacable esta en la capa de servicio, no en el modelo. Loom ejecuta el GGUF sobre ROCm con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), lo que reduce la latencia de sincronizacion. El paquete no incluye cabeza MTP ni drafter, por lo que la decodificacion especulativa no esta disponible en esta configuracion.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen a texto (pipeline `image-text-to-text` declarado en el repositorio).
- Modo de razonamiento opcional, controlable con `chat_template_kwargs: {"enable_thinking": false}`; por defecto el ejemplo de la tarjeta lo desactiva.
- Servicio concurrente: los benchmarks reportan 4 streams en paralelo con decodificacion agregada.
- Contexto largo en la practica: las mediciones incluyen decodificacion tras contextos de aproximadamente 2k y 32k tokens, y prefill de documentos de hasta 32k tokens.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el paquete se sirve con `loom-serve` en Strix Halo o R9700 y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin cambios de codigo.
- Procesamiento de documentos largos: con prefill medido de 8.706 tok/s a 32k tokens en Strix Halo, es adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Atencion al cliente automatizada de bajo coste: un modelo de 0,8B en Q4_K_M ocupa poca memoria y permite mantener varias conversaciones concurrentes (4 streams agregados a 817,8 tok/s en Strix Halo) en un solo equipo.
- Clasificacion y etiquetado de imagenes o pares imagen-texto: el pipeline `image-text-to-text` habilita tareas de descripcion y extraccion de informacion a partir de imagenes en flujos por lotes.
- Prototipado rapido de aplicaciones de IA generativa: la licencia MIT y el tamano reducido permiten iterar en estaciones de trabajo con GPU AMD sin depender de servicios en la nube.
- Despliegue en el borde o en equipos de escritorio: cabe en la memoria unificada de un Ryzen AI Max+ 395 y en los 32 GB de la Radeon AI PRO R9700, con margen para otros procesos.
- Evaluacion comparativa de motores de inferencia: sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor de llama.cpp ROCm b1374 y Vulkan b12211, mismo GGUF y mismos prompts:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 263,0 | +15 % | 64 % |
| Decode, contexto 2k | 245,1 | +15 % | 62 % |
| Decode, contexto 32k | 156,8 | +7 % | 66 % |
| Prefill, documento 1k | 13.045,9 | +48 % | 23 % |
| Prefill, documento 2k | 13.229,6 | +39 % | 23 % |
| Prefill, documento 8k | 13.113,2 | +43 % | 27 % |
| Prefill, documento 16k | 10.905,5 | +46 % | 26 % |
| Prefill, documento 32k | 8.706,4 | +54 % | 26 % |
| 4 streams, decode agregado | 817,8 | +35 % | 52 % |
| Decodificacion especulativa | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de la Radeon AI PRO R9700 (gfx1201) aparecen truncados en la informacion proporcionada y no pueden reproducirse.

## Requisitos de hardware

- VRAM estimada: un GGUF Q4_K_M de 0,8B ocupa del orden de 0,5 GB para los pesos; el pool de memoria fijo de Loom anade overhead segun contexto y numero de slots (no cuantificado en la informacion disponible).
- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: cabe en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque el paquete solo documenta y valida las dos plataformas AMD citadas; el soporte en otras GPU no esta confirmado.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3.5-0.8B-loom`). Otros motores como llama.cpp, vLLM, Ollama o TGI no estan documentados para este paquete, aunque el GGUF subyacente es compatible con llama.cpp.
- Throughput medido en Strix Halo: 263,0 tok/s en decodificacion con prompt corto y hasta 13.229,6 tok/s en prefill de 2k; 817,8 tok/s agregados con 4 streams.
- Latencia: no disponible de forma explicita; puede inferirse del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-loom | 0,8B | no disponible (probado a 32k) | MIT | GGUF Q4_K_M en paquete Loom | Paquete de despliegue optimizado para AMD |
| Qwen3.5-0.8B (unsloth, GGUF) | 0,8B | no disponible | MIT (hereda) | GGUF | Mismo checkpoint sin empaquetar; sirve con llama.cpp |
| llama.cpp (motor) | n/a | configurable | MIT | GGUF | Referencia de rendimiento en la propia tarjeta; Loom mide +7 % a +54 % segun metrica |

No se dispone de datos de benchmarks de calidad para comparar con alternativas de la misma categoria (por ejemplo, otros modelos de menos de 1B parametros); esa comparacion figura como no disponible.

## Limitaciones y advertencias

- Modelo de 0,8B parametros: capacidad de razonamiento y conocimiento factual limitada en comparacion con modelos mayores; riesgo elevado de alucinacion en tareas abiertas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint original en punto flotante.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Soporte multimodal declarado por etiqueta, pero sin documentacion de uso, limites de resolucion ni calidad en la informacion disponible.
- El paquete solo esta validado para Strix Halo y Radeon AI PRO R9700; en otras GPU el comportamiento de `loom-serve` no esta garantizado.
- La decodificacion especulativa no esta disponible (sin cabeza MTP ni drafter publicado para este modelo exacto).
- Las mediciones de rendimiento comparan ejecuciones en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-11-30) y con runners potencialmente diferentes; el margen de ruido declarado es de mas o menos 3 %.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B y de la cuantizacion de unsloth antes de redistribuir.
- El repositorio tiene un uso muy bajo (58 descargas, 0 likes) y no hay evidencia de validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3.5-0.8B-loom
- Modelo base (GGUF de unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab Dispatch run 46483278952): https://github.com/loom-fun/loom-skills/actions/runs/46483278952
- Medicion llama.cpp Vulkan (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300521
