# loom-fun/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y un `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF`, en su cuantizacion Q4_K_M. El autor es `loom-fun`, y el objetivo es servir ese checkpoint de forma optimizada en las GPU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB), mediante el runtime `loom-serve` del ecosistema Loom (proyecto HRX, ligado a ROCm).

El modelo subyacente es Qwen3-Coder-30B-A3B-Instruct, un transformer de tipo mezcla de expertos (MoE) de la familia Qwen3, orientado a generacion de codigo y uso agente. La contribucion de este paquete es de rendimiento e infraestructura: incluye decodificacion especulativa con el modelo borrador DFlash y presets de memoria fija para las dos GPU objetivo, con mejoras medidas frente a llama.cpp en ROCm y Vulkan.

Es relevante ahora porque demuestra que un MoE de 30B en Q4_K_M puede servirse en hardware AMD de consumo y de estacion de trabajo con velocidades de decodificacion de entre 34 y 67 tok/s y prefilling de hasta 2397 tok/s, lo que hace viable el uso local de un modelo de codigo de gran contexto sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct); el paquete es un formato de despliegue Loom sobre GGUF |
| Parametros totales | 30B (modelo base) |
| Parametros activos | 3B (modelo base, segun nomenclatura A3B) |
| Longitud de contexto | 65536 tokens en la configuracion de referencia de llama.cpp para 1 stream; 147456 en la de 4 streams (Vulkan); el preset Loom no detalla el valor, no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF Q4_K_M empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 30B parametros totales y 3B activos por token, especializado en codigo y flujos agente. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo Qwen3-Coder original; esos datos corresponden a la model card de Qwen y no se incluyen aqui.

La innovacion de este paquete es de inferencia: emplea decodificacion especulativa con el modelo borrador DFlash (`Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF`, Q4_K_M) con profundidad de borrador 1 en Loom, frente a `--spec-draft-n-max 15` en llama.cpp. Ademas, el preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria comprometido por adelantado en lugar de crecimiento elastico). La tasa de aceptacion de tokens borrador medidos es del 76 %.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas del modelo base Qwen3-Coder).
- Razonamiento multi-paso y uso agente, orientado a tareas de ingenieria de software.
- Soporte de tool calling y function calling (capacidad del modelo base; no verificada en esta ficha).
- Ventana de contexto larga, con rendimiento medido a 32k tokens de contexto y documentos de 32k en prefill.
- Servicio concurrente: configuracion medida con 4 streams en paralelo (187 tok/s agregados en Strix Halo).
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo AMD: servir el paquete con `loom-serve` en una Radeon AI PRO R9700 de 32 GB permite un asistente de autocompletado y refactorizacion con contexto de hasta 64k tokens, sin salir del equipo.
- Revision de repositorios completos: el prefill medido de 965 tok/s a 32k tokens hace viable analizar documentos o ficheros largos en una sola pasada para tareas de revision y resumen de codigo.
- Agentes de CI/CD: la API compatible con OpenAI y el soporte de tool calling del modelo base permiten integrarlo en pipelines que invocan herramientas (tests, linters, despliegues) mediante function calling.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo gracias a la ventana de 64k y a la decodificacion sostenida de 34,6 tok/s incluso a 32k de contexto.
- Servicio multiusuario en un solo equipo: la configuracion de 4 streams con 187 tok/s agregados en Strix Halo permite atender a varios desarrolladores de un equipo pequeno desde una unica maquina.
- Prototipado de aplicaciones LLM en hardware AMD: al empaquetar el checkpoint con presets de memoria y comandos listos, reduce el trabajo de configuracion para equipos que evaluan modelos de codigo sobre ROCm.
- Generacion de documentacion y tests: el modelo base esta orientado a codigo, por lo que puede generar tests unitarios y documentacion tecnica a partir de fragmentos de repositorio dentro del contexto disponible.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Loom frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 67,1 | +132 % | 77 % |
| Decode tok/s, contexto 2k | 59,5 | +78 % | 63 % |
| Decode tok/s, contexto 32k | 34,6 | +83 % | 84 % |
| Prefill tok/s, documento 1k | 2397,3 | +60 % | 32 % |
| Prefill tok/s, documento 2k | 2304,2 | +52 % | 33 % |
| Prefill tok/s, documento 8k | 2076,5 | +65 % | 41 % |
| Prefill tok/s, documento 16k | 1529,7 | +59 % | 41 % |
| Prefill tok/s, documento 32k | 965,5 | +49 % | 40 % |
| 4 streams, decode agregado tok/s | 187,0 | +37 % | 50 % |
| Decodificacion especulativa, tokens aceptados | 76 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son exclusivamente de throughput. La medicion de Loom es del 2026-12-01 y la de llama.cpp del 2026-11-13, en runners del mismo tipo pero jobs distintos.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un MoE de 30B ocupa aproximadamente 18-19 GB; el preset usa pool de memoria fija, por lo que la reserva es predecible.
- GPU soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: cabe en la R9700 de 32 GB; en Strix Halo depende de la memoria unificada asignada a la iGPU. No hay datos para GPUs NVIDIA ni para modelos con menos de 24 GB.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom`). El checkpoint GGUF subyacente puede servirse tambien con llama.cpp ROCm o Vulkan, que son la referencia comparativa.
- Throughput: 67,1 tok/s en decode corto, 34,6 tok/s a 32k de contexto, 2397 tok/s de prefill a 1k y 187 tok/s agregados con 4 streams (Strix Halo). No hay latencias medidas para la R9700 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B-Instruct Q4_K_M + Loom) | 30B totales, 3B activos | hasta 64k en la config de referencia | MIT | Optimizado para Strix Halo y R9700; +37 % a +132 % frente a llama.cpp |
| Mismo GGUF servido con llama.cpp ROCm b1374 | 30B / 3B | 65536 (1 stream) | MIT | Referencia base; menor throughput en todas las filas medidas |
| Mismo GGUF servido con llama.cpp Vulkan b12211 | 30B / 3B | 36864 (1 stream) | MIT | Alternativa de backend; tambien superada por Loom |
| Otros modelos de codigo de tamano similar | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa es de motor de inferencia, no de modelo: el checkpoint es identico en las tres primeras filas, por lo que la diferencia es exclusivamente de rendimiento.

## Limitaciones y advertencias

- El paquete solo incluye la cuantizacion Q4_K_M; no hay variantes Q5, Q8 ni FP16 en este repositorio.
- El soporte de hardware esta limitado a Strix Halo y R9700; no se documentan otras GPU AMD ni NVIDIA.
- Las mediciones proceden de runners de DevLab con jobs distintos para Loom y llama.cpp y con el dispositivo no registrado; el margen de ruido declarado es de +-3 %.
- La ventana de contexto practica depende de los argumentos del servidor (65536 en 1 stream, 147456 en 4 streams en la configuracion Vulkan) y del pool de memoria fija; no es un valor unico del paquete.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base en la informacion proporcionada; deben consultarse en la model card de Qwen3-Coder.
- La licencia MIT del paquete no exime de verificar la licencia y las condiciones de uso del modelo base Qwen3-Coder-30B-A3B-Instruct para uso comercial.
- La decodificacion especulativa depende de un modelo borrador externo (DFlash) que debe descargarse por separado si se usa llama.cpp; el preset Loom lo integra.
- El repositorio tiene 154 descargas y 0 likes, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3-Coder-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3-Coder-30B-A3B-DFlash-GGUF
- Repositorio Loom (HRX): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion de Loom: https://github.com/loom-fun/loom-skills/actions/runs/46586054050
- Run de medicion de llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975653
