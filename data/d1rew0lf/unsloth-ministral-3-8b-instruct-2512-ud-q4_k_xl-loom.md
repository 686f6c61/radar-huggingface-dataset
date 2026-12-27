# D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un paquete de despliegue en formato Loom (`.loom` más una tarjeta `model.json`) generado por D1reW0lf a partir del checkpoint GGUF cuantizado `Ministral-3-8B-Instruct-2512-UD-Q4_K_XL.gguf`, publicado por unsloth y derivado del Ministral 3 8B Instruct (edición 2512) de Mistral AI. El paquete se ha construido y medido en un AMD Ryzen AI Max+ 395 «Strix Halo» (iGPU Radeon 8060S, gfx1151) con el flujo de trabajo loom-skills, y su función es ejecutar ese GGUF sin modificar sobre el runtime `loom-serve` de la pila HRX/ROCm.

La relevancia práctica está en que ofrece una alternativa de inferencia local en GPUs AMD integradas, con API compatible con OpenAI (`/v1/chat/completions`), tool calling, 36.864 tokens de contexto por petición y 4 peticiones concurrentes, junto a mediciones comparativas frente a llama.cpp ROCm en el mismo equipo. El paquete no incluye pesos nuevos ni datos de entrenamiento propios: la arquitectura, el tamaño (8B) y la longitud de contexto efectiva heredan del modelo base de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Ministral 3 8B Instruct 2512 (detalle de capas, cabezas y atención no disponible en la información proporcionada) |
| Parametros totales | 8 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 36.864 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_XL (etiqueta Unsloth Dynamic «UD»), un solo archivo `Ministral-3-8B-Instruct-2512-UD-Q4_K_XL.gguf` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (envuelto como paquete Loom `.loom` con `model.json`) |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 4 peticiones simultáneas |
| Runtime | `loom-serve` (hrx-loom 0.3.0), dispositivo `amdgpu://` |
| API | Compatible con OpenAI `/v1/chat/completions`, parámetros `tools` y `tool_calls` |

## Arquitectura y entrenamiento

El paquete envuelve, sin modificaciones, el GGUF cuantizado en Q4_K_XL producido por unsloth a partir de Ministral 3 8B Instruct 2512. No hay reentrenamiento ni fine-tuning: el autor solo genera kernels y un preset de ejecución para la GPU AMD gfx1151 mediante loom-skills. La cuantización Q4_K_XL es de tipo dinámico (Unsloth Dynamic), con distintos niveles de precisión por capa; los kernels generados incluyen operciones concretas como `gm_q4_k_st_128` y `gm_q4_k_st_512`, dos de los cuales fallan en las pruebas unitarias según la propia tarjeta.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO, etc.) no se detallan en la información proporcionada. Tampoco hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda marcada como no aplicable en las mediciones del autor.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling / function calling con formato OpenAI (`tools` y `tool_calls`).
- Contexto largo: 36.864 tokens por petición, lo que permite procesar documentos de decenas de miles de tokens.
- Concurrencia de 4 peticiones simultáneas con un pool de memoria fijo (`--pool_backing=fixed`).
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `min_p`, `presence_penalty`, `frequency_penalty` y `repeat_penalty`.
- Límite de salida de 4.096 tokens por respuesta en el preset.
- Entrada de imágenes: no soportada por Loom, aunque el modelo original la admite según la tarjeta del autor.
- Modo de razonamiento y «reasoning effort»: no aplicable en este paquete.
- Decodificación especulativa: no aplicable (sin MTP ni drafter).
- Audio de entrada/salida: no aplicable.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un mini-PC con Ryzen AI Max+ 395: se sirve el paquete con `lemonade pull` o `loom-serve` y se expone un endpoint `/v1/chat/completions` compatible con clientes OpenAI, sin depender de la nube.
- Procesado de documentos largos: con 36.864 tokens de contexto por petición, un documento de hasta ~32k tokens (donde el autor mide 970,4 tok/s de prefill y 22,3 tok/s de decode) se puede resumir o extraer información en una sola pasada.
- Automatización con herramientas (tool calling): integrar el endpoint en un agente que llame a funciones externas mediante `tools`/`tool_calls` en flujos multi-paso.
- Atención al cliente con 4 sesiones concurrentes: el preset admite 4 peticiones en paralelo con un agregado de 147,2 tok/s según las mediciones del autor en Strix Halo a 85 W.
- Prototipado CI/CD de aplicaciones LLM en local: usar el servidor como mock o backend de pruebas para pipelines que consuman la API OpenAI, con muestreo reproducible (`seed`).
- Evaluación comparativa de motores de inferencia en AMD: el propio paquete sirve como benchmark reproducible (Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones) para medir márgenes por contexto.
- Despliegue en dispositivos de borde con memoria unificada: con cuantización Q4_K_XL y el pool fijo preasignado, se evita el crecimiento elástico de memoria en equipos con RAM limitada.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm en un AMD Ryzen AI Max+ 395 (Radeon 8060S, 85 W), con el mismo GGUF y las mismas peticiones:

| Métrica | Loom | Margen frente al mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 41,4 | -5 % | 90 % |
| Decode tok/s, contexto de 2k | 38,2 | -26 % | 88 % |
| Decode tok/s, contexto de 32k | 22,3 | +2 % | 92 % |
| Prefill tok/s, documento de 1k | No medido | No medido | No medido |
| Prefill tok/s, documento de 2k | 1.672,3 | +49 % | 59 % |
| Prefill tok/s, documento de 8k | 1.465,1 | +38 % | 57 % |
| Prefill tok/s, documento de 16k | 1.218,8 | +66 % | 54 % |
| Prefill tok/s, documento de 32k | 970,4 | +79 % | 53 % |
| 4 streams, decode agregado tok/s | 147,2 | No aplica | 82 % |
| Decodificación especulativa, tokens aceptados | No aplica | No aplica | No aplica |

Metodología declarada por el autor: medianas de 1–2 sesiones por fila, sin barrido de ajustes en ninguno de los dos motores, con `completion_spin_ns=4294967295` y `--pool_backing=fixed` en Loom; los argumentos del servidor llama.cpp ROCm no se registraron; las mediciones se realizaron el 24 de diciembre de 2026 en runners AMD DevLab Dispatch con Ubuntu 26.04. El roofline se calculó para 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. Los márgenes dentro de ±3 % se consideran empate.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tarjeta sí incluye comprobaciones de corrección frente a llama.cpp: `golden` y `compare` pasan; `kernel_tests` falla 93/95 con los casos `gm_q4_k_st_128` y `gm_q4_k_st_512`; la prueba `kl` queda descrita parcialmente en la información disponible.

## Requisitos de hardware

- GPU: medida y validada en AMD Ryzen AI Max+ 395 «Strix Halo» con iGPU Radeon 8060S (gfx1151); es la única plataforma documentada.
- VRAM: no se indica cifra exacta; el paquete usa un pool de memoria fijo preasignado (`--pool_backing=fixed`) sobre memoria unificada, coherente con un GGUF de 8B en Q4_K_XL.
- GPU recomendadas: no disponible más allá de la gfx1151; no hay datos para NVIDIA (A100, H100, RTX 4090) porque Loom sirve el modelo como `amdgpu://`.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalable con pipx) y Lemonade (`lemonade pull D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom`). No se mencionan vLLM, TGI ni Ollama en la información proporcionada.
- Rendimiento medido: decode 41,4 tok/s con prompt corto, 38,2 tok/s tras 2k tokens y 22,3 tok/s tras 32k; prefill de 1.672,3 tok/s (2k), 1.465,1 tok/s (8k), 1.218,8 tok/s (16k) y 970,4 tok/s (32k); agregado de 147,2 tok/s con 4 streams.
- Consumo: las mediciones se hicieron a un límite de potencia de 85 W.
- Cabida en GPU de consumo: sí en GPU integrada AMD Strix Halo; no hay datos para GPUs de consumo NVIDIA o AMD discretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Rendimiento (decode, Strix Halo) |
|---|---|---|---|---|---|
| Este paquete (Ministral 3 8B Instruct 2512, UD-Q4_K_XL sobre Loom) | 8B | 36.864 tok (preset) | MIT | `loom-serve`, Lemonade | 41,4 tok/s (corto), 22,3 tok/s (32k) |
| Mismo GGUF en llama.cpp ROCm | 8B | No disponible | MIT (del base) | llama.cpp | Referencia de la comparativa (Loom -5 % en corto, +2 % en 32k) |
| Ministral 3 8B Instruct 2512 en formato original (no GGUF) | 8B | No disponible | MIT (del paquete) | No disponible | No disponible |
| Otros GGUF de 8B en Q4_K_XL de unsloth | 8B | No disponible | No disponible | llama.cpp, Ollama, vLLM, TGI | No disponible en esta información |

No se han proporcionado datos para construir una comparativa de calidad (benchmarks) frente a modelos de 8B alternativos; la información disponible solo permite comparar motores de inferencia sobre el mismo checkpoint.

## Limitaciones y advertencias

- Alcance del artefacto: es un paquete de despliegue para Loom, no un modelo nuevo; cualquier limitación del Ministral 3 8B Instruct 2512 base (sesgos, alucinaciones, idiomas, capacitación) se hereda.
- Plataforma: las mediciones y el soporte se limitan a AMD Strix Halo (gfx1151); no hay garantía de funcionamiento en otras GPUs.
- Correctitud de kernels: `kernel_tests` falla en 2 de 95 pruebas (`gm_q4_k_st_128` y `gm_q4_k_st_512`), aunque las pruebas `golden` y `compare` frente a llama.cpp pasan.
- Entrada de imágenes no soportada por Loom, pese a que el modelo upstream la admite.
- Sin modo de razonamiento ni decodificación especulativa; el límite de salida del preset es de 4.096 tokens.
- Contexto limitado a 36.864 tokens por petición en el preset; prompts más largos requerirían ajustar la configuración del runtime.
- Concurrencia máxima de 4 peticiones en el preset documentado.
- Metodología del benchmark: sesiones con 1–2 muestras por fila, argumentos de llama.cpp no registrados y runners distintos entre sesiones; los márgenes dentro de ±3 % se informan como empate.
- Licencia MIT declarada en el paquete, sin metadatos de idiomas; conviene verificar la licencia del modelo base en la ficha de unsloth/Mistral antes de uso comercial.
- Uso de CPU: `completion_spin_ns=4294967295` mantiene espera activa durante los completados de GPU y consume CPU mientras haya trabajo en vuelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/D1reW0lf/unsloth-Ministral-3-8B-Instruct-2512-UD-Q4_K_XL-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Ministral-3-8B-Instruct-2512-GGUF
- Loom / HRX (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- `info.json` con mediciones y roofline: referenciado en la tarjeta del repositorio (archivo `info.json` de la misma ficha de Hugging Face)
