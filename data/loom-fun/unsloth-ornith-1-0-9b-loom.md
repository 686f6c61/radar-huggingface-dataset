# loom-fun/unsloth-Ornith-1.0-9B-loom

## Resumen

Ornith-1.0-9B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Ornith-1.0-9B-Q4_K_M.gguf` del modelo base `unsloth/Ornith-1.0-9B-GGUF`, un modelo multimodal de tipo image-text-to-text de 9 mil millones de parametros. Lo publica el usuario `loom-fun` como parte del ecosistema Loom, una iniciativa de ROCm orientada a ejecutar modelos en GPUs AMD, y esta pensado especificamente para el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo no introduce pesos nuevos ni fine-tuning: es un empaquetado del GGUF original de Unsloth, con la particularidad de que Loom lo sirve mediante `loom-serve` y ofrece un rendimiento medido superior al de llama.cpp en el mismo hardware. La ficha es relevante para desarrolladores que quieran desplegar un modelo de 9B con vision en GPUs AMD consumer o de estacion de trabajo, con una licencia MIT permisiva y una integracion sencilla via Lemonade o el propio `loom-serve`.

La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks de calidad) es escasa: la model card se centra en el empaquetado y en el rendimiento de inferencia, no en las capacidades del modelo. Por tanto, muchos apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el empaquetado usa GGUF Q4_K_M) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 64k tokens en la configuracion de llama.cpp ROCm (`-c 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M); el paquete Loom incluye programas `.loom` y `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Pipeline | image-text-to-text (vision) |
| Tamano del repo | 0.0 GB (el paquete referencia el GGUF, no lo duplica) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Ornith-1.0-9B (si es un transformer denso, MoE o hibrido), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. La model card del empaquetado Loom no incluye estos datos; solo indica que se trata de un checkpoint GGUF "sin modificar" de `unsloth/Ornith-1.0-9B-GGUF`.

Lo que si documenta la model card es la capa de despliegue: Loom genera programas `.loom` y una tarjeta `model.json` a partir del GGUF, usando el flujo `loom-skills`. El paquete se sirve con `loom-serve` (version `hrx-loom[hf]==0.3.0`) y admite opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se menciona decodificacion especulativa: la model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que las mediciones se hacen sin drafting.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los tags del repositorio.
- Modo "thinking" opcional: la peticion de ejemplo usa `chat_template_kwargs` con `enable_thinking: false`, lo que implica que el modelo soporta etiquetas think y que se pueden desactivar.
- Servicio concurrente: la model card mide 4 streams en paralelo con decodificacion agregada.
- Soporte de contexto largo en la configuracion medida: hasta 64k tokens en llama.cpp ROCm y hasta 147k tokens en llama.cpp Vulkan para 4 streams.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: desplegar el paquete con `loom-serve` en una Radeon AI PRO R9700 de 32 GB permite servir un modelo de 9B con vision a baja latencia (40,8 tok/s de decodificacion en Strix Halo) sin depender de la nube.
- Analisis de documentos e imagenes en local: el pipeline image-text-to-text y el contexto de hasta 64k tokens permiten procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Prototipado de aplicaciones con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, LangChain, etc.) sin cambios, util para validar productos antes de migrar a infraestructura mayor.
- Evaluacion de hardware AMD para IA: el paquete incluye mediciones reproducibles frente a llama.cpp ROCm y Vulkan, por lo que sirve como banco de pruebas para comparar Strix Halo y R9700 en cargas de decodificacion y prefill.
- Servicio multiusuario ligero: con 4 streams agregados a 146,4 tok/s en Strix Halo, puede atender a varios usuarios concurrentes en un equipo de sobremesa con GPU integrada.
- Generacion asistida en flujos de trabajo con privacidad de datos: al ejecutarse integramente en local sobre hardware AMD, es adecuado para entornos donde no se permite enviar datos a APIs externas.
- Integracion via Lemonade: `lemonade pull loom-fun/unsloth-Ornith-1.0-9B-loom` simplifica el despliegue en entornos de desarrollo ya familiarizados con Lemonade.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento de inferencia (no de calidad) comparando Loom con llama.cpp en Strix Halo. Los datos de la R9700 aparecen truncados en la informacion proporcionada.

| Metrica (Strix Halo, gfx1151) | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 40,8 | +10 % | 97 % |
| Decode tok/s, contexto 2k | 39,4 | +8 % | 95 % |
| Decode tok/s, contexto 32k | 33,4 | +8 % | 95 % |
| Prefill tok/s, documento 1k | 1680,4 | +61 % | 40 % |
| Prefill tok/s, documento 2k | 1712,0 | +58 % | 41 % |
| Prefill tok/s, documento 8k | 1744,7 | +60 % | 42 % |
| Prefill tok/s, documento 16k | 1667,1 | +62 % | 42 % |
| Prefill tok/s, documento 32k | 1525,9 | +67 % | 41 % |
| 4 streams, decode agregado | 146,4 | +32 % | 88 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos; el pool de memoria se reserva de forma fija con `--pool_backing=fixed`. El contexto de 64k anade memoria para KV cache, por lo que se recomienda al menos 16 GB de VRAM para uso comodo con contexto largo.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para GPUs NVIDIA en este paquete.
- GPU consumer: cabe en GPUs AMD con 16 GB o mas; el paquete esta optimizado para las dos plataformas AMD mencionadas.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull`), y llama.cpp ROCm/Vulkan como referencia comparativa.
- Latencia y throughput: en Strix Halo, 40,8 tok/s de decodificacion con prompt corto y 1680-1745 tok/s de prefill; en 4 streams, 146,4 tok/s agregados. Mediciones realizadas el 2026-12-02 con `hrx-loom` 0.3.0 y espera activa de GPU.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (9B multimodal) en la informacion proporcionada. La unica comparacion documentada es de rendimiento de inferencia frente a llama.cpp (ROCm `llamacpp-rocm/b1374` y Vulkan `llamacpp-vulkan/b12211`) sobre el mismo GGUF, no frente a otros modelos.

| Aspecto | Ornith-1.0-9B-loom | llama.cpp ROCm b1374 | llama.cpp Vulkan b12211 |
|---|---|---|---|
| Modelo | Ornith-1.0-9B Q4_K_M | mismo GGUF | mismo GGUF |
| Decode (Strix Halo) | 40,8 tok/s | referencia (menor) | referencia (menor) |
| Prefill 8k (Strix Halo) | 1744,7 tok/s | referencia (menor) | referencia (menor) |
| Licencia | MIT | MIT | MIT |

## Limitaciones y advertencias

- La informacion sobre el modelo base (arquitectura, entrenamiento, sesgos, capacidades reales) no esta disponible en la model card; evaluar su calidad requiere consultar la ficha de `unsloth/Ornith-1.0-9B-GGUF`.
- Riesgo de alucinacion: no documentado; como cualquier LLM, puede generar contenido incorrecto, especialmente en tareas de vision o contexto largo.
- Limitaciones de idioma: no se especifican los idiomas soportados.
- El paquete esta orientado exclusivamente a GPUs AMD (gfx1151 y gfx1201); no se documenta soporte para NVIDIA ni CPU.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos en BF16/FP16; no se han publicado evaluaciones de la degradacion.
- La licencia MIT del empaquetado no garantiza que los pesos del modelo base tengan la misma licencia; conviene verificar la licencia del checkpoint original de Unsloth antes de uso comercial.
- Las mediciones de rendimiento se realizaron en runners de AMD DevLab con sesiones distintas para Loom y llama.cpp; los numeros pueden variar segun la sesion y el hardware concreto.
- El repositorio tiene 0.0 GB y 125 descargas, lo que sugiere que el paquete es un manifiesto que referencia el GGUF externo, no una copia completa de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/unsloth-Ornith-1.0-9B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Ornith-1.0-9B-GGUF
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Repositorio ROCm hrx-system: https://github.com/ROCm/hrx-system
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab Dispatch run 46772400873): https://github.com/loom-fun/loom-skills/actions/runs/46772400873
- Medicion llama.cpp (DevLab Dispatch run 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300499
