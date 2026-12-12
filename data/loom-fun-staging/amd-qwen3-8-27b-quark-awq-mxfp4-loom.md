# loom-fun-staging/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue para el motor Loom (del ecosistema ROCm/hrx-system) que empaqueta el checkpoint sin modificar `amd/Qwen3.8-27B-Quark-AWQ-MXFP4`. El paquete incluye los programas `.loom` y una tarjeta `model.json` que permiten servir el modelo en dos aceleradores AMD concretos: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB). Se ha generado con el flujo de trabajo loom-skills y está publicado por la cuenta `loom-fun-staging`.

El modelo subyacente es un Qwen de 27.000 millones de parámetros en versión multimodal (pipeline `image-text-to-text`), cuantizado en AWQ y MXFP4 por AMD (prefijo Quark, el toolkit de cuantización de AMD). El paquete añade decodificación especulativa basada en MTP (multi-token prediction) con profundidad 3, y expone una API compatible con OpenAI (`/v1/chat/completions`) con un parámetro `enable_thinking` para activar o desactivar el modo de razonamiento.

Su relevancia es fundamentalmente de infraestructura: demuestra que un modelo de 27B cuantizado a 4 bits puede servirse en hardware AMD de consumo y de estación de trabajo con tasas de decodificación de 30 tok/s en Strix Halo y 75,7 tok/s en R9700, con un 80 % de la cota roofline en el segundo caso. No se trata de un modelo nuevo ni de un fine-tune, sino de un artefacto de empaquetado y optimización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); multimodal image-text-to-text |
| Parametros totales | 27 000 millones (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | al menos 32k tokens (se miden decodificacion y prefill a 32k); maximo no disponible |
| Tipos de cuantizacion | AWQ y MXFP4 (checkpoint ya cuantizado por AMD Quark) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint base) + paquete Loom (`.loom` y `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del checkpoint base más allá de que es un transformer multimodal de 27B. El paquete Loom no reentrena ni modifica los pesos: sirve el `model.safetensors` original de `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` tal cual. La cuantización AWQ/MXFP4 la realiza AMD con Quark, su toolkit de cuantización, de modo que el artefacto llega ya comprimido a 4 bits.

La innovación técnica del paquete es de inferencia: decodificación especulativa mediante MTP con profundidad 3, que en las mediciones acepta el 70 % de los tokens propuestos por el drafter. Además, el servidor Loom se configura con `completion_spin_ns=4294967295` (espera activa de las finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y con `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. No hay datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking opcional, controlable mediante `chat_template_kwargs: {"enable_thinking": false}` en la petición.
- Procesamiento de imagen y texto (`image-text-to-text`): el pipeline declarado admite entradas multimodales.
- Decodificación especulativa con MTP integrada en el servidor, sin necesidad de un modelo drafter separado.
- Servicio concurrente: se han medido 4 streams en paralelo con decodificación agregada de 51,1 tok/s (Strix Halo) y 132,2 tok/s (R9700).
- API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integración con clientes existentes.
- Soporte de contextos largos en la práctica: se mide decodificación tras 32k tokens de contexto y prefill de documentos de hasta 32k.
- Tool calling, function calling, uso como agente y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con el pipeline image-text-to-text y la API OpenAI, se puede desplegar un asistente que reciba imágenes y texto en una Radeon AI PRO R9700 de 32 GB, con 75,7 tok/s de decodificación en prompts cortos, suficiente para interacción conversacional fluida.
- Procesamiento de documentos largos por lotes: el prefill de 3.137 tok/s a 2k y 2.852 tok/s a 32k en la R9700 permite indexar o resumir documentos extensos; el modo thinking desactivable ayuda a reducir latencia cuando no se requiere razonamiento.
- Servicio de inferencia en APU de consumo: en un Ryzen AI Max+ 395 "Strix Halo" se obtienen 30 tok/s de decodificación y 293 tok/s de prefill, viables para un asistente personal o un prototipo de producto sin GPU dedicada.
- Evaluación y benchmarking de motores de inferencia AMD: el paquete incluye presets y metodología reproducibles (DevLab Dispatch) para comparar Loom frente a llama.cpp ROCm y vLLM ROCm con el mismo checkpoint y los mismos prompts.
- Atención a múltiples usuarios con concurrencia moderada: los 4 streams agregados a 132,2 tok/s en la R9700 permiten servir a un pequeño equipo interno con una sola GPU.
- Desarrollo y pruebas de aplicaciones con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar cualquier SDK compatible con OpenAI al servidor local para desarrollo sin coste de API.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integración en productos comerciales internos, sujeta a la licencia del checkpoint base.

## Benchmarks y rendimiento

Rendimiento medido del servidor Loom (2026-12-01, hrx-loom 0.3.0) frente a llama.cpp ROCm y vLLM ROCm. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

Strix Halo (gfx1151), Loom frente a llama.cpp ROCm:

| Metrica | Loom | llama.cpp |
|---|---|---|
| Decodificacion, prompt corto (tok/s) | 30,0 | no medido |
| Decodificacion, contexto 2k (tok/s) | 28,2 | no medido |
| Decodificacion, contexto 32k (tok/s) | 26,3 | no medido |
| Prefill, documento 1k (tok/s) | 293,6 | no medido |
| Prefill, documento 8k (tok/s) | 293,3 | no medido |
| Prefill, documento 32k (tok/s) | 269,9 | no medido |
| 4 streams, decodificacion agregada (tok/s) | 51,1 | no medido |
| Tokens draft aceptados | 70 % | n/a |

Radeon AI PRO R9700 (gfx1201, 32 GB), Loom frente a vLLM 0.18.0:

| Metrica | vLLM | Loom | Margen | % roofline |
|---|---|---|---|---|
| Decodificacion, prompt corto (tok/s) | 10,9 | 75,7 | +594 % | 80 % |
| Decodificacion, contexto 2k (tok/s) | 10,7 | 72,0 | +573 % | 77 % |
| Decodificacion, contexto 32k (tok/s) | no medido | 60,9 | no medido | 68 % |
| Prefill, documento 1k (tok/s) | 1045,4 | 2472,7 | +137 % | 57 % |
| Prefill, documento 2k (tok/s) | 1132,4 | 3137,4 | +177 % | 72 % |
| Prefill, documento 8k (tok/s) | no medido | 3307,7 | no medido | 78 % |
| Prefill, documento 16k (tok/s) | no medido | 3141,5 | no medido | 76 % |
| Prefill, documento 32k (tok/s) | no medido | 2852,6 | no medido | 73 % |
| 4 streams, decodificacion agregada (tok/s) | 19,0 | 132,2 | +596 % | 84 % |
| Tokens draft aceptados | no medido | 70 % | n/a | n/a |

Advertencias de metodología declaradas por el autor: en las filas de un solo stream Loom usa MTP con profundidad 3 mientras llama.cpp ROCm no usa drafting (no es la misma configuración en ambos motores); los runners de DevLab difieren entre sesiones; los argumentos del servidor llama.cpp no se registraron; el margen tiene una tolerancia de ±3 % por ruido del mismo runner.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint está cuantizado a 4 bits (AWQ/MXFP4) y se sirve en una GPU de 32 GB, lo que deja margen para el pool de memoria fijo y la caché KV.
- GPU objetivo declaradas: AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que está orientado a ROCm/AMD.
- Cabe en GPU de consumo: sí, en el sentido de que Strix Halo es una APU integrada; en GPU dedicada de consumo no hay datos.
- Despliegue: exclusivamente mediante `hrx-loom[hf]==0.3.0` (`pipx install`), con `loom-fetch` para descargar el preset (`chat` para Strix Halo, `chat-r9700` para la R9700) y `loom-serve` para arrancar el servidor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete; vLLM y llama.cpp aparecen solo como referencias de comparación.
- Latencia y throughput: 30,0 tok/s de decodificación y 293,6 tok/s de prefill en Strix Halo; 75,7 tok/s de decodificación y 2.472,7 tok/s de prefill en R9700 (documento de 1k), con 132,2 tok/s agregados en 4 streams.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de calidad ni especificaciones de modelos comparables de la misma categoría. La única comparación disponible es de motores de inferencia (Loom frente a llama.cpp ROCm y vLLM ROCm) sobre el mismo checkpoint, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El repositorio es un artefacto de empaquetado, no un modelo nuevo: cualquier limitación del checkpoint `amd/Qwen3.8-27B-Quark-AWQ-MXFP4` (sesgos, alucinaciones, cobertura idiomática) se hereda sin cambios.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de seguridad del modelo base.
- Idiomas soportados: no disponible; no se puede garantizar calidad fuera de los idiomas del checkpoint original.
- La licencia MIT se declara a nivel de paquete; debe verificarse la licencia del checkpoint base antes de uso comercial.
- Dependencia fuerte del ecosistema Loom y de la versión `hrx-loom==0.3.0`; el paquete solo cubre dos dispositivos AMD concretos y no hay soporte documentado para NVIDIA ni para otros motores.
- Las cifras de rendimiento proceden de runners de DevLab que difieren entre sesiones, con configuraciones de drafting distintas entre motores; los márgenes frente a llama.cpp en Strix Halo no se midieron (todas las celdas de la comparación están vacías).
- El repositorio tiene 0 descargas y 0 likes y la cuenta es de staging, lo que sugiere que no es un artefacto estable de producción.
- La fecha de creación (2026-12-01) y la versión del modelo base (Qwen3.8) no se han podido contrastar con fuentes externas en la búsqueda realizada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/amd-Qwen3.8-27B-Quark-AWQ-MXFP4-loom
- Checkpoint base: https://huggingface.co/amd/Qwen3.8-27B-Quark-AWQ-MXFP4
- Motor Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de benchmarks citada (DevLab Dispatch run 46554898946): https://github.com/loom-fun/loom-skills/actions/runs/46554898946
