# loom-fun/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen-Qwen4-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por el usuario loom-fun sobre el checkpoint GGUF sin modificar Qwen4-35B-A3B en cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tune de pesos: el autor empaqueta el GGUF original para que pueda servirse con `loom-serve`, el motor de inferencia del ecosistema Loom orientado a GPUs AMD, concretamente la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un Qwen4 de 35B parametros totales con arquitectura MoE y 3B parametros activos por token (de ahi el sufijo A3B), con capacidades multimodales de imagen-texto y un contexto nativo declarado de 1.048.576 tokens. El paquete anade decodificacion especulativa mediante MTP (multi-token prediction) y presets de memoria ajustados a cada GPU, con el objetivo de maximizar el rendimiento en hardware AMD de consumo y estaciones de trabajo frente a llama.cpp.

Su relevancia es practica: demuestra que un modelo MoE de 35B con cuantizacion Q4_K_M puede servirse a velocidades interactivas en una APU con memoria unificada, con margenes medidos de hasta +97 % en decodificacion y +233 % en prefill respecto a llama.cpp ROCm y Vulkan en el mismo hardware. La licencia MIT facilita su adopcion comercial, aunque el paquete hereda las limitaciones del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, multimodal imagen-texto; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; el preset para R9700 sirve hasta 262.144 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json`; compatible con Lemonade y `loom-serve` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Decodificacion especulativa | Si, via MTP; profundidad de borrador 2 en Loom |
| Version del runtime | hrx-loom 0.3.0 |

## Arquitectura y entrenamiento

El checkpoint base Qwen4-35B-A3B es un modelo de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de pesos grande en memoria. Es multimodal (pipeline image-text-to-text) y declara un contexto nativo de 1.048.576 tokens. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del checkpoint original, que no se incluye en la informacion proporcionada.

La innovacion del paquete no esta en los pesos sino en el runtime: Loom sirve el GGUF con un preset de memoria por GPU (`--memory_bytes` de 83 GB en Strix Halo y 33,8 GB en R9700), espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria elastico en la R9700 y decodificacion especulativa con MTP, con una tasa de aceptacion de tokens borrador del 68 % en un stream y del 65 % en cuatro streams. El modelo base no se modifica: el autor lo describe explicitamente como "unmodified GGUF checkpoint".

## Capacidades

- Generacion de texto y razonamiento general, con modo de pensamiento opcional controlable mediante `enable_thinking` en la plantilla de chat (etiquetas think).
- Comprension de imagenes: el pipeline declarado es image-text-to-text, por lo que acepta entradas mixtas de imagen y texto.
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens nativos, con 262.144 tokens por peticion en el preset de la R9700.
- Decodificacion especulativa integrada (MTP) para acelerar la generacion en hardware AMD.
- Servicio compatible con la API de chat completions de OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Despliegue multi-stream: el benchmark reporta 4 peticiones paralelas con decodificacion agregada.
- Capacidades de codigo, matematicas, tool calling y agentes: no disponibles en la informacion proporcionada; deben consultarse en la model card del checkpoint base Qwen4-35B-A3B.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con 96 tok/s de decodificacion en Strix Halo, el modelo sostiene conversaciones multi-turno fluidas sin depender de la nube, usando el contexto largo para arrastrar historial extenso.
- Analisis de documentos largos: el prefill de 2.831 a 3.271 tok/s permite procesar documentos de decenas de miles de tokens en segundos; util para resumen y extraccion de datos en informes tecnicos o expedientes.
- Procesamiento de imagenes con texto asociado: al ser image-text-to-text, sirve para describir capturas, extraer informacion de diagramas o responder preguntas sobre documentos escaneados.
- Servicio multiinquilino ligero: los 201 tok/s agregados con 4 streams permiten atender varias sesiones concurrentes en una sola APU, adecuado para equipos pequenos o entornos de desarrollo internos.
- Evaluacion y prototipado de modelos Qwen4 en hardware AMD: el paquete elimina el trabajo de configuracion de `loom-serve` y permite comparar rendimiento con llama.cpp en el mismo GGUF.
- Integracion en pipelines de CI o herramientas internas mediante la API compatible con OpenAI, apuntando a `http://127.0.0.1:8080/v1/chat/completions`.
- Despliegue en la R9700 para inferencia con contexto de hasta 262.144 tokens por peticion, por ejemplo para analisis de repositorios de codigo o corpus documentales extensos.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151) a 85 W, comparado con llama.cpp ROCm b1397 y Vulkan b12973 sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decode tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decode tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2.882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3.037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3.271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2.980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2.831,7 | +233 % | 39 % | +1 % |
| 4 streams, decode agregado tok/s | 201,2 | +73 % | 44 % | +51 % |
| Tokens borrador aceptados (especulativa) | 68 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de rendimiento del runtime.

## Requisitos de hardware

- Strix Halo (Ryzen AI Max+ 395, gfx1151): preset con presupuesto de memoria de 83 GB; mediciones a 85 W de limite de potencia.
- Radeon AI PRO R9700 (gfx1201, 32 GB): preset con `--memory_bytes=33800000000`, `--pool_backing=elastic`, slabs de estado de 8 MiB y de pesos de 64 MiB; sirve hasta 262.144 tokens por peticion.
- VRAM estimada: no disponible de forma explicita; el GGUF Q4_K_M de un modelo de 35B ronda los 20 GB de pesos, pero la informacion proporcionada no confirma la cifra exacta ni el overhead del runtime.
- GPU consumer: el paquete esta orientado a hardware AMD con memoria unificada o 32 GB de VRAM; no se documenta soporte para GPUs NVIDIA ni para tarjetas con menos de 32 GB.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalacion via pipx) y Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`). No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete, aunque el GGUF base puede usarse con otros motores.
- Latencia y throughput: ver tabla de benchmarks; en Strix Halo, 96 tok/s de decodificacion y hasta 3.271 tok/s de prefill en documentos de 8k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen4-35B-A3B-loom | 35B totales, 3B activos | 1.048.576 (262.144 por peticion en R9700) | 96 tok/s decode, 3.271 tok/s prefill (8k) | MIT | Hugging Face, Lemonade |
| Mismo GGUF en llama.cpp ROCm b1397 | 35B totales, 3B activos | no disponible | Referencia base: Loom le supera en +94 % decode y +225 % prefill | MIT (del checkpoint) | llama.cpp |
| Mismo GGUF en llama.cpp Vulkan b12973 | 35B totales, 3B activos | no disponible | Referencia base: Loom le supera en +97 % decode y +233 % prefill | MIT (del checkpoint) | llama.cpp |
| Gufo (UD-Q4_K_XL) | no disponible | no disponible | Loom le supera en +15 % decode (prompt corto) y +51 % en 4 streams | no disponible | no disponible |

La comparativa de calidad frente a otros modelos de la misma categoria (por ejemplo, otros MoE de 30-40B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no modifica los pesos: los sesgos, el riesgo de alucinacion y las limitaciones linguisticas son los del checkpoint Qwen4-35B-A3B original, cuya model card no se incluye en la informacion disponible.
- La licencia MIT se declara a nivel de paquete; conviene verificar que el checkpoint base permita uso comercial antes de desplegarlo en produccion.
- El soporte de hardware esta limitado a Strix Halo y R9700 segun la documentacion; no se garantiza funcionamiento en otras GPUs AMD ni en NVIDIA.
- En la R9700 el contexto por peticion queda en 262.144 tokens pese a los 1.048.576 nativos, por el presupuesto de memoria de 33,8 GB.
- Las cifras de rendimiento provienen del autor y de ejecuciones de DevLab Dispatch en fechas distintas para Loom y llama.cpp (no se re-midio llama.cpp para este paquete); los margenes dentro de +-3 % se consideran empate.
- El benchmark usa espera activa en GPU, que consume CPU mientras hay trabajo en vuelo; en entornos con CPU limitada el rendimiento puede degradarse.
- El ecosistema Loom es reciente (hrx-loom 0.3.0) y menos maduro que llama.cpp; la API y las opciones de `loom-serve` pueden cambiar.
- La decodificacion especulativa depende de una puerta interna que decide si redacta; no se garantiza en todas las cargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp (2026-12-04): https://github.com/loom-fun/loom-skills/actions/runs/47272617823
- Ejecucion de referencia llama.cpp (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47603481343
- Medicion de Loom (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47667508138/job/146138815522
