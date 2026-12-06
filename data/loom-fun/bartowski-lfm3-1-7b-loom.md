# loom-fun/bartowski-LFM3-1.7B-loom

## Resumen

LFM3-1.7B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario loom-fun a partir del checkpoint GGUF sin modificar `bartowski/LFM3-1.7B-GGUF`, en concreto la cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tuning: los pesos subyacentes corresponden al modelo LFM3-1.7B de Liquid AI, mientras que este repositorio aporta los artefactos necesarios para ejecutarlo sobre el motor Loom (`loom-serve`) en GPUs AMD concretas, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El problema que resuelve es operativo: ofrecer una ruta de inferencia optimizada para hardware AMD con aceleracion ROCm, con presets de memoria fija y un servidor compatible con la API de chat completions de OpenAI. La tarjeta incluye mediciones comparativas frente a llama.cpp (backend ROCm y backend Vulkan) sobre el mismo GGUF, con mejoras declaradas de entre el 4 % y el 54 % segun la metrica y el dispositivo.

Por su tamano (1.700 millones de parametros) y su cuantizacion Q4_K_M, esta pensado para entornos de borde y estaciones de trabajo donde prima el throughput y la baja latencia mas que el rendimiento en tareas de razonamiento complejo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de Liquid AI; la tarjeta no detalla la arquitectura) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32k tokens medidos en las pruebas; contexto maximo oficial no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio base bartowski ofrece otras, esta ficha cubre Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM3-1.7B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico confirmado es que este repositorio no modifica los pesos: parte del GGUF Q4_K_M publicado por bartowski y anade los artefactos de despliegue de Loom.

La innovacion tecnica relevante esta en la capa de ejecucion, no en el modelo. El paquete incluye presets diferenciados por GPU (`chat` para Strix Halo, `chat-r9700` para la R9700) y recomienda dos ajustes de servidor: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU, y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. La tarjeta menciona que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con `/v1/chat/completions`.
- Modo de razonamiento opcional, controlable con el parametro `enable_thinking` de la plantilla de chat (etiquetas think); en el ejemplo de la tarjeta aparece desactivado.
- Soporte de conversaciones multi-turno con contexto largo, con decodificacion medida hasta 32k tokens.
- Servicio concurrente: la tarjeta reporta pruebas con 4 peticiones paralelas y throughput agregado.
- Capacidades de codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` en una Radeon AI PRO R9700 o en un Strix Halo y responde por la API de chat completions, lo que permite integrarlo en herramientas internas sin depender de la nube.
- Prototipado rapido de aplicaciones LLM: al exponer un endpoint compatible con OpenAI, cualquier cliente existente puede apuntar a `http://127.0.0.1:8080/v1` y cambiar de proveedor sin reescribir codigo.
- Procesamiento de documentos de hasta 32k tokens: la tarjeta mide prefill de documentos de 1k a 32k tokens (entre 5.692 y 7.403 tok/s en Strix Halo), adecuado para resumir o extraer informacion de textos largos en local.
- Atencion al cliente automatizada de bajo coste: con 1,7B parametros y decodificacion de 170,9 tok/s en Strix Halo, puede gestionar conversaciones multi-turno con latencia baja en hardware de sobremesa.
- Evaluacion de hardware AMD para IA: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan con el mismo GGUF y los mismos prompts.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local sobre GPU AMD y con licencia MIT, los datos no salen del equipo, lo que encaja en sectores regulados.
- Servicio multiusuario ligero: las pruebas con 4 streams (611,2 tok/s agregados en Strix Halo) indican viabilidad para pequenos equipos que compartan una unica GPU.

## Benchmarks y rendimiento

La tarjeta no publica benchmarks de calidad (MMLU, HumanEval, GSM8K). Los datos disponibles son de throughput de inferencia, medidos el 30 de noviembre de 2026 con hrx-loom 0.3.0 y comparados con llama.cpp ROCm b1374 y Vulkan b12211.

| Metrica (Strix Halo, gfx1151) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 170,9 | +18 % | 88 % |
| Decode tok/s, contexto 2k | 162,7 | +17 % | 85 % |
| Decode tok/s, contexto 32k | 126,5 | +22 % | 88 % |
| Prefill tok/s, documento 1k | 7.403,4 | +54 % | 37 % |
| Prefill tok/s, documento 2k | 7.034,2 | +38 % | 36 % |
| Prefill tok/s, documento 8k | 7.276,0 | +41 % | 39 % |
| Prefill tok/s, documento 16k | 6.601,5 | +36 % | 37 % |
| Prefill tok/s, documento 32k | 5.692,9 | +38 % | 36 % |
| 4 streams, decode agregado | 611,2 | +73 % | 81 % |
| Decodificacion especulativa | n/a | n/a | n/a |

| Metrica (Radeon AI PRO R9700, gfx1201) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 379,2 | +4 % (dato truncado en la tarjeta) | no disponible |

Metodologia declarada: misma GGUF y mismos prompts en todos los motores; Loom cronometrado por el cliente y llama.cpp por su servidor; mediana de 6 sesiones (4 en el caso de 4 streams); roofline calculado para Strix Halo a 216 GB/s y 59 TFLOP/s. Las cifras de la R9700 aparecen cortadas en la informacion disponible, por lo que solo se recoge la primera fila.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion Q4_K_M, un modelo de 1,7B ocupa del orden de 1 a 1,5 GB de pesos, mas el pool de memoria que reserva el preset.
- GPUs soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs consumer (por ejemplo, Radeon RX o GeForce); la informacion disponible solo cubre las dos plataformas AMD citadas.
- Despliegue: `loom-serve` mediante `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el preset; tambien se puede instalar con Lemonade (`lemonade pull loom-fun/bartowski-LFM3-1.7B-loom`).
- Latencia y throughput: 170,9 tok/s de decode en Strix Halo y 379,2 tok/s en R9700 con prompt corto; prefill de hasta 7.403 tok/s en Strix Halo.
- Otros motores: llama.cpp (ROCm y Vulkan) aparecen como referencia comparativa, no como opcion de despliegue de este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-loom (este) | 1,7B | hasta 32k medidos | MIT | Loom + GGUF Q4_K_M | Optimizado para AMD Strix Halo y R9700 |
| bartowski/LFM3-1.7B-GGUF | 1,7B | no disponible | MIT (heredada) | GGUF | Mismos pesos, sin empaquetado Loom; ejecutable en llama.cpp y derivados |
| LFM3-1.7B (original de Liquid AI) | 1,7B | no disponible | MIT | safetensors | Checkpoint original; requiere conversion a GGUF para inferencia cuantizada |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento cognitivo con alternativas de la misma categoria; las unicas cifras publicadas son de throughput en hardware AMD.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo: cualquier limitacion del LFM3-1.7B original (sesgos, alucinaciones, cobertura idiomatica) se hereda sin cambios.
- La informacion disponible no detalla sesgos conocidos ni tasas de alucinacion; conviene revisar la model card del modelo base antes de usarlo en produccion.
- El soporte de hardware esta restringido a Strix Halo y Radeon AI PRO R9700 segun la tarjeta; no hay garantia de funcionamiento en otras GPUs.
- La decodificacion especulativa no esta disponible (sin cabeza MTP en el GGUF ni drafter publicado), lo que limita la mejora de latencia en generacion larga.
- La fila de rendimiento de la R9700 aparece truncada en la informacion disponible; no deben extrapolarse las cifras de Strix Halo a ese dispositivo.
- Las mediciones comparativas se hicieron en sesiones distintas para Loom y llama.cpp (runners del mismo tipo, jobs diferentes) y sin barrido de tuning en ninguno de los dos motores.
- Licencia MIT: permite uso comercial, pero al tratarse de un empaquetado de terceros conviene verificar la licencia del modelo base y de los pesos GGUF de bartowski.
- El ejemplo de peticion de la tarjeta usa el identificador `LiquidAI/LFM3-1.7B` en el campo `model`, lo que puede confundir en integraciones que validen ese campo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/bartowski-LFM3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/LFM3-1.7B-GGUF
- Motor Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab (Loom): https://github.com/loom-fun/loom-skills/actions/runs/46488635056
- Ejecucion de referencia DevLab (llama.cpp): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300441
