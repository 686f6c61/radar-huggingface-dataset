# loom-fun-staging/ggml-org-Muse-Glimmer-30B-loom

## Resumen

Muse-Glimmer-30B en formato Loom es un paquete de despliegue (`.loom` y `model.json`) generado por `loom-fun-staging` a partir del checkpoint GGUF sin modificar `ggml-org/Muse-Glimmer-30B-GGUF`, en su variante `Muse-Glimmer-30B-Q4_K_M.gguf`. El paquete esta pensado para ejecutarse con el runtime Loom sobre dos aceleradores AMD concretos: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es multimodal de tipo image-text-to-text, con una ventana de contexto nativa de 131.072 tokens, y se distribuye con licencia MIT. La aportacion principal de este repositorio no es el modelo en si, sino la integracion con Loom: presets de memoria, decodificacion especulativa con un drafter DFlash (`Muse-Glimmer-30B-DFlash2-Q4_K_M.gguf`) y un servidor compatible con la API de chat completions de OpenAI en el puerto 8080.

Es relevante ahora porque demuestra que un modelo de 30.000 millones de parametros cuantizado a Q4_K_M puede servirse de forma competitiva frente a llama.cpp en hardware AMD de consumo y de estacion de trabajo, con mejoras medidas de entre +11 % y +42 % segun la metrica, y con un 72 % de tokens aceptados en decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30.000 millones (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens nativos; 32.768 tokens por peticion en el preset de R9700 |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` con `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO. La model card del repositorio se limita a describir el empaquetado para Loom y no incluye detalles del modelo subyacente.

Lo que si se documenta es la capa de inferencia: el paquete usa decodificacion especulativa con un modelo drafter DFlash (`z-lab/Muse-Glimmer-30B-DFlash2-GGUF`, variante Q4_K_M), con profundidad de borrador 3 en Loom. En las pruebas comparativas se reporta una tasa de aceptacion del 72 % de tokens redactados por el drafter. El runtime Loom emplea espera activa de completaciones en GPU (`completion_spin_ns=4294967295`) y un pool de memoria de tamano fijo (`--pool_backing=fixed`) para evitar crecimiento elastico durante la inferencia.

## Capacidades

- Generacion de texto multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto en la conversacion.
- Razonamiento y generacion de texto en conversaciones multi-turno mediante la API `/v1/chat/completions`.
- Procesamiento de prompts largos: hasta 131.072 tokens nativos, con prefill medido de hasta 32.000 tokens de documento.
- Decodificacion especulativa integrada para reducir la latencia de generacion.
- Servicio concurrente: el paquete se ha medido con 4 streams en paralelo (49,3 tok/s agregados).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo admite prompts de hasta 131.072 tokens nativos, con un prefill de 495,6 tok/s para documentos de 32.000 tokens en Strix Halo. Es adecuado para resumir informes, contratos o expedientes que no caben en modelos de contexto corto.
- Descripcion y analisis de imagenes: el pipeline image-text-to-text permite enviar capturas, diagramas o fotografias junto a una pregunta y obtener una respuesta textual en la misma conversacion.
- Asistente local en estacion de trabajo AMD: con la Radeon AI PRO R9700 (32 GB) y el preset `chat-r9700`, se puede desplegar un asistente privado con contexto de 32.768 tokens por peticion sin depender de la nube.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` en `http://127.0.0.1:8080` permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptar el codigo de la aplicacion.
- Procesamiento por lotes de baja concurrencia: con 4 streams simultaneos y 49,3 tok/s agregados en Strix Halo, es viable clasificar o resumir lotes pequenos de textos e imagenes en local.
- Evaluacion de motores de inferencia: el paquete incluye metodologia reproducible frente a llama.cpp ROCm y Vulkan, por lo que sirve como banco de pruebas para comparar runtimes sobre el mismo GGUF.
- Prototipado en portatiles o mini-PC con APU Strix Halo: el preset `chat` esta dimensionado para gfx1151, lo que permite desarrollar aplicaciones multimodales sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (gfx1151) a 85 W de limite de potencia, comparado con llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,2 | +34 % | 84 % |
| Decode tok/s, contexto 2k | 24,1 | +24 % | 76 % |
| Decode tok/s, contexto 32k | 23,3 | +11 % | 72 % |
| Prefill tok/s, documento 1k | 497,5 | +38 % | 58 % |
| Prefill tok/s, documento 2k | 526,6 | +42 % | 62 % |
| Prefill tok/s, documento 8k | 524,2 | +38 % | 63 % |
| Prefill tok/s, documento 16k | 518,3 | +39 % | 63 % |
| Prefill tok/s, documento 32k | 495,6 | +38 % | 62 % |
| 4 streams, decode agregado tok/s | 49,3 | +11 % | 96 % |
| Decodificacion especulativa, tokens aceptados | 72 % | n/a | n/a |

Metodologia: valores medianos de 3 sesiones (2 sesiones para 4 streams); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de tuning en ninguno de los dos motores. Las filas de 1 stream usan drafting DFlash en ambos motores (profundidad 3 en Loom, `--spec-draft-n-max 15` en llama.cpp). Las filas de 4 streams se midieron con drafting desactivado. Los margenes dentro de +-3 % se consideran empate. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso Q4_K_M de un modelo de 30.000 millones de parametros ocupa aproximadamente 17-19 GB, y el preset de la R9700 (32 GB) limita el servicio a 32.768 tokens por peticion frente a los 131.072 nativos.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- No hay informacion sobre compatibilidad con GPUs NVIDIA, Apple Silicon u otras AMD distintas de las citadas.
- Despliegue: runtime Loom (`pipx install "hrx-loom[hf]==0.3.0"`), con `loom-fetch` para descargar el paquete y `loom-serve` para servir el modelo; tambien se puede instalar mediante Lemonade con `lemonade pull loom-fun-staging/ggml-org-Muse-Glimmer-30B-loom`.
- Opciones de despliegue alternativas: el GGUF base puede ejecutarse con llama.cpp ROCm o Vulkan, que son los motores usados como referencia en la comparativa.
- Latencia y throughput: en Strix Halo a 85 W, 28,2 tok/s de decode en prompt corto, 23,3 tok/s con contexto de 32k y prefill de 495-526 tok/s; 49,3 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B (paquete Loom) | 30.000 millones | 131.072 nativos; 32.768 en preset R9700 | 28,2 tok/s decode en Strix Halo; +11 % a +42 % vs llama.cpp | MIT | Hugging Face (loom-fun-staging) |
| Muse-Glimmer-30B (GGUF base) | 30.000 millones | 131.072 | Referencia en llama.cpp ROCm y Vulkan | MIT | Hugging Face (ggml-org) |
| Muse-Glimmer-30B-DFlash2 (drafter) | no disponible | no disponible | 72 % de tokens aceptados en drafting | no disponible | Hugging Face (z-lab) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0,0 GB de tamano y 27 descargas, con 0 likes y fecha de creacion 2026-12-21: es un paquete de staging, no una release estable.
- La model card no documenta sesgos, composicion del dataset ni idiomas soportados; no hay garantia de calidad multilingue.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks academicos ni evaluaciones de fidelidad.
- La licencia MIT del paquete no cubre necesariamente el modelo base ni el drafter DFlash, cuya licencia no se indica en la informacion disponible; conviene verificar antes de uso comercial.
- El preset de la R9700 limita el servicio a 32.768 tokens por peticion, muy por debajo del contexto nativo de 131.072.
- El rendimiento solo esta medido en Strix Halo; no hay datos para la R9700 ni para otras GPUs.
- Las mediciones comparativas se hicieron en fechas distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con runners distintos, aunque del mismo tipo; llama.cpp no se volvio a medir para este paquete.
- El uso de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en la GPU en curso.
- El paquete depende de una version concreta del runtime (`hrx-loom[hf]==0.3.0`) y de hardware AMD especifico; no es portable a otros backends sin usar el GGUF base directamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/ggml-org-Muse-Glimmer-30B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Muse-Glimmer-30B-GGUF
- Drafter DFlash: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de referencia llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300479
- Run de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/46569365518
