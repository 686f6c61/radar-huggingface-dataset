# loom-fun/unsloth-Qwen3-0.6B-loom

## Resumen

Loom-fun/unsloth-Qwen3-0.6B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `unsloth/Qwen3-0.6B-GGUF`, en su cuantizacion Q4_K_M, para ejecutarse sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). No es un modelo nuevo ni un fine-tuning: es una distribucion lista para servir el modelo base Qwen3-0.6B mediante `loom-serve`, generada con el flujo de trabajo loom-skills.

El modelo subyacente es Qwen3-0.6B, el miembro mas pequeno de la familia Qwen3 de Alibaba, con arquitectura transformer densa y aproximadamente 0,6 mil millones de parametros. La relevancia de este paquete es de infraestructura: ofrece una via de despliegue optimizada para hardware AMD consumer y profesional, con mediciones publicadas frente a llama.cpp en los mismos equipos, incluyendo decodificacion especulativa descartada por ausencia de cabezal MTP en el GGUF.

La ficha describe tanto el modelo base (capacidades, arquitectura, limitaciones) como el empaquetado Loom (rendimiento, requisitos de hardware y metodo de servicio), indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3); empaquetado Loom para servir GGUF |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (las pruebas de rendimiento usan prompts de hasta 32k tokens) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3-0.6B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer denso de la familia Qwen3. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card original de Qwen3-0.6B. El paquete Loom no modifica los pesos: sirve el GGUF original de unsloth tal cual.

La innovacion tecnica de este repositorio es el runtime, no el modelo. `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) ejecuta el GGUF sobre GPUs AMD mediante dos presets diferenciados por dispositivo (`chat` para gfx1151 y `chat-r9700` para gfx1201). El despliegue usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). Las mediciones publicadas indican que no se aplico decodificacion especulativa porque el GGUF no incluye cabezal MTP ni existe un drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Modo de razonamiento opcional del modelo base Qwen3, controlable con `enable_thinking` en `chat_template_kwargs` (las etiquetas think se gestionan en la plantilla de chat).
- Servicio concurrente: el preset admite al menos 4 streams paralelos con decodificacion agregada medida.
- Contexto largo en prefill: se han medido procesamiento de prompts de hasta 32k tokens.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion proporcionada para este empaquetado concreto; dependen del modelo base Qwen3-0.6B.
- Capacidades multilingues: no disponibles.
- Vision o audio: no disponibles (el paquete es solo texto).

## Casos de uso

- Servicio local de chat en estaciones de trabajo AMD: desplegar un asistente conversacional ligero con `lemonade pull` o `loom-serve` sobre Strix Halo o R9700, aprovechando la API compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Procesamiento de documentos largos en local: el rendimiento de prefill medido (hasta 15.694 tok/s en documentos de 2k y 4.051 tok/s en 32k) permite resumir o clasificar documentos extensos en hardware de escritorio AMD.
- Prototipado y evaluacion de pipelines de IA: al ser un modelo de 0,6B en Q4_K_M, sirve como banco de pruebas barato para validar plantillas de chat, flujos de agentes o integraciones antes de escalar a modelos mayores.
- Inferencia multi-stream en servidor de un solo equipo: con 4 streams agregados de 967,1 tok/s en Strix Halo, es adecuado para dar servicio a varios usuarios concurrentes en un entorno de oficina o laboratorio.
- Benchmarking de hardware AMD: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, por lo que sirve para comparar el rendimiento de nuevas GPUs o configuraciones de memoria.
- Educacion e investigacion: un modelo pequeno con contexto de hasta 32k tokens y despliegue local facilita experimentos de prompting y evaluacion sin costes de API en la nube.

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp en Strix Halo (gfx1151), segun la model card:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 305,9 | -2 % | 55 % |
| Decode tok/s, contexto 2k | 211,8 | -8 % | 61 % |
| Decode tok/s, contexto 32k | 49,8 | -1 % | 94 % |
| Prefill tok/s, documento 1k | 15.682,2 | +32 % | 26 % |
| Prefill tok/s, documento 2k | 15.694,5 | +33 % | 30 % |
| Prefill tok/s, documento 8k | 11.075,8 | +34 % | 34 % |
| Prefill tok/s, documento 16k | 7.125,0 | +43 % | 33 % |
| Prefill tok/s, documento 32k | 4.051,7 | +49 % | 31 % |
| 4 streams, decode agregado | 967,1 | +15 % | 75 % |
| Decodificacion especulativa | n/a | n/a | n/a |

En Radeon AI PRO R9700 (gfx1201, 32 GB) solo se publica la primera fila: decode tok/s con prompt corto de 510,8, un +5 % frente al mejor llama.cpp.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de throughput. La metodologia declara medianas de 6 sesiones (4 en el caso de 4 streams), mismos prompts y mismo tipo de runner, con llama.cpp medido el 2026-11-13 y Loom el 2026-11-30. El roofline de Strix Halo se calcula con 216 GB/s y 59 TFLOP/s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 0,6B ocupa del orden de 0,4-0,5 GB de pesos, pero el pool de memoria fijo del preset puede reservar mas.
- GPU soportadas oficialmente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer: el modelo cabe sobradamente en cualquier GPU consumer moderna por tamano, pero el paquete solo esta validado para las dos GPUs AMD indicadas.
- Despliegue: `loom-serve` via `pipx install "hrx-loom[hf]==0.3.0"`, con `loom-fetch` para descargar el preset (`chat` o `chat-r9700`); tambien disponible mediante Lemonade (`lemonade pull loom-fun/unsloth-Qwen3-0.6B-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de este paquete.
- Latencia y throughput: ver tabla de benchmarks (305,9 tok/s de decode en prompt corto y 510,8 tok/s en R9700; prefill de hasta 15.694 tok/s en Strix Halo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsloth-Qwen3-0.6B-loom (este) | 0,6B | no disponible | 305,9 tok/s decode en Strix Halo; +32 a +49 % en prefill vs llama.cpp | MIT | Hugging Face, via Loom/Lemonade |
| Qwen3-0.6B (base, via llama.cpp) | 0,6B | no disponible | Referencia de comparacion del paquete; mejor decode corto (-2 % para Loom) | Apache 2.0 (segun el modelo base; no confirmado en la informacion) | Amplia (llama.cpp, Ollama, etc.) |
| Otros modelos de ~0,5-1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas con otros modelos de la misma categoria mas alla de llama.cpp como motor de inferencia; no se dispone de datos de calidad que permitan comparar con alternativas como Qwen2.5-0.5B o Llama 3.2 1B.

## Limitaciones y advertencias

- El paquete solo esta validado para dos GPUs AMD concretas (gfx1151 y gfx1201); en otro hardware el despliegue no esta soportado oficialmente.
- Solo se incluye la cuantizacion Q4_K_M, lo que implica una perdida de calidad respecto al modelo en precision completa, especialmente relevante en un modelo de 0,6B.
- No se publican datos de calidad (benchmarks academicos, tasas de alucinacion ni sesgos) en la informacion disponible; deben consultarse en la model card de Qwen3-0.6B.
- Al ser un modelo de 0,6B, la capacidad de razonamiento complejo, codigo y conocimiento factual es limitada en comparacion con modelos mayores; el riesgo de alucinacion en dominios especializados es alto.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La licencia MIT del empaquetado no sustituye a la licencia del modelo base; conviene verificar los terminos de Qwen3-0.6B antes de uso comercial.
- Las mediciones de rendimiento se tomaron en runners de AMD DevLab con fechas distintas para Loom y llama.cpp, y el dispositivo no quedo registrado; los margenes de +-3 % se consideran empate.
- No hay decodificacion especulativa disponible para este modelo en este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-0.6B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab run 46462279388): https://github.com/loom-fun/loom-skills/actions/runs/46462279388
- Medicion llama.cpp (DevLab run 43392598780): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918531
