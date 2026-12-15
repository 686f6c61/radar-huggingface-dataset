# loom-fun-staging/Inkling-2-Mini-Loom-780M-890M

## Resumen

Inkling-2-Mini-Loom-780M-890M es un paquete de despliegue para el ecosistema Loom (AMD ROCm) que empaqueta el checkpoint GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf` del repositorio `unsloth/Inkling-2-Mini-GGUF`, junto con un `model.json` y programas `.loom`, orientado a las GPU integradas AMD Radeon 890M (gfx1150) y Radeon 780M (gfx1103). Lo publica la organizacion `loom-fun-staging` y se genera mediante el flujo de trabajo `loom-skills`.

El modelo subyacente es multimodal de tipo image-text-to-text, con una longitud de contexto nativa de 1.048.576 tokens, aunque este paquete concreto limita el servicio a 65.536 tokens por peticion dado su presupuesto de memoria (`--memory_bytes=25000000000`). Incorpora decodificacion especulativa mediante un modelo borrador DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`) y etiquetas think opcionales desactivables con `enable_thinking`.

Su relevancia radica en que demuestra inferencia multimodal con contexto muy largo sobre GPU integradas de consumo (APU AMD Ryzen AI 9 HX 375), con mejoras medidas frente a llama.cpp ROCm de entre +53 % y +564 % segun la metrica, y una tasa de aceptacion de tokens especulativos del 78 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; 65.536 tokens por peticion en este paquete |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint servido); borrador especulativo Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas, datos de entrenamiento, tokens vistos, uso de RLHF o DPO) en la documentacion proporcionada. El pipeline declarado en Hugging Face es `image-text-to-text`, lo que confirma capacidad multimodal de entrada de imagen y texto.

Lo que si se documenta es la capa de inferencia: el paquete Loom sirve el GGUF sin modificar sobre ROCm, con decodificacion especulativa usando DSpark como modelo borrador (profundidad de borrador 7 en Loom, frente a `--spec-draft-n-max 3` en llama.cpp), espera activa de finalizacion de GPU (`completion_spin_ns=4294967295`) y slabs de memoria configurables para estado (`--state_slab_bytes=8mib`) y pesos (`--weight_slab_bytes=64mib`). El modelo expone etiquetas think opcionales controlables por peticion.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Contexto nativo de 1.048.576 tokens, reducido a 65.536 tokens por peticion en este paquete por limite de memoria.
- Modo de razonamiento opcional con etiquetas think, desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa con modelo borrador DSpark (aceptacion medida del 78 % en un flujo).
- Servicio concurrente: soporte de 4 flujos paralelos con decodificacion agregada.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local multimodal en portatil con APU AMD: el paquete esta disenado para Radeon 890M y 780M, de modo que se puede servir un modelo de imagen y texto en un equipo de 32 GB de RAM sin GPU dedicada, usando la memoria GTT como pool.
- Procesamiento de documentos largos: con 65.536 tokens por peticion se pueden analizar informes, contratos o expedientes completos en una sola pasada; el prefill medido de 705 a 813 tokens/s en documentos de 1k a 32k hace viable el analisis de decenas de miles de tokens.
- Analisis de imagenes con contexto extenso: al ser image-text-to-text, se puede combinar una captura o diagrama con un historial largo de conversacion, por ejemplo para soporte tecnico sobre manuales.
- Servicio de chat multi-usuario en local: los 4 flujos paralelos con 41,8 tokens/s agregados permiten atender varias sesiones simultaneas en un mismo equipo.
- Prototipado de agentes con razonamiento opcional: las etiquetas think permiten activar o desactivar el razonamiento segun la tarea, reduciendo latencia en consultas simples y manteniendolo en tareas complejas.
- Evaluacion de rendimiento de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm, util para comparar backends en hardware AMD integrado.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), Ubuntu 26.04.1, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1394` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 27,2 | +172 % | 36 % |
| Decode tok/s, contexto 2k | 22,7 | +53 % | 32 % |
| Decode tok/s, contexto 32k | 19,8 | +89 % | 32 % |
| Prefill tok/s, documento 1k | 807,1 | +349 % | 15 % |
| Prefill tok/s, documento 2k | 813,6 | +332 % | 16 % |
| Prefill tok/s, documento 8k | 811,7 | +341 % | 17 % |
| Prefill tok/s, documento 16k | 788,6 | +394 % | 17 % |
| Prefill tok/s, documento 32k | 705,5 | +564 % | 16 % |
| 4 flujos, decode agregado tok/s | 41,8 | +84 % | 5 % |
| Tokens borrador aceptados (especulativa) | 78 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son de rendimiento de inferencia, no de precision de tareas.

## Requisitos de hardware

- GPU objetivo: AMD Radeon 890M (gfx1150) y AMD Radeon 780M (gfx1103), GPU integradas en APU.
- Presupuesto de memoria del paquete: `--memory_bytes=25000000000` (unos 25 GB), lo que exige una GTT de al menos 24 GiB; en la practica, un equipo con 32 GB de RAM (`sudo amd-ttm --set 24` y reinicio).
- Memoria bloqueada: limite `memlock` ilimitado necesario; con el valor por defecto de Ubuntu (8 MiB) el GPU se reinicia en prompts de mas de unos 1.000 tokens en Radeon 780M.
- Slabs de memoria: `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib`.
- No cabe en GPU dedicada de consumo por VRAM en el sentido habitual: el modelo se sirve desde memoria de sistema compartida via GTT.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete `chat-25gb` y `loom-serve` para servir la API compatible con OpenAI en el puerto 8080.
- Rendimiento esperado: 27,2 tokens/s de decode en prompt corto y 807 tokens/s de prefill en documento de 1k en Radeon 890M; 41,8 tokens/s agregados con 4 flujos.
- No se proporcionan estimaciones de VRAM para otras GPU (A100, H100, RTX 4090) ni soporte de vLLM, llama.cpp u Ollama dentro de este paquete; llama.cpp ROCm se usa solo como referencia comparativa.

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini (paquete Loom) | llama.cpp ROCm con el mismo GGUF | Alternativas de mismo tamano |
|---|---|---|---|
| Parametros | no disponible | no disponible (mismo checkpoint) | no disponible |
| Contexto | 1.048.576 nativos; 65.536 por peticion | 65.536 (`-c 65536`) | no disponible |
| Decode tok/s (prompt corto, 890M) | 27,2 | referencia (-172 % relativo) | no disponible |
| Prefill tok/s (32k, 890M) | 705,5 | referencia (-564 % relativo) | no disponible |
| Decodificacion especulativa | DSpark, profundidad 7, 78 % aceptacion | DSpark, `--spec-draft-n-max 3` | no disponible |
| Licencia | MIT | MIT (mismo checkpoint) | no disponible |
| Disponibilidad | Paquete Loom para gfx1150/gfx1103 | Multiplataforma ROCm/Vulkan | no disponible |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (multimodales GGUF de contexto largo para GPU integradas AMD).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el modelo base es de tipo generativo y no se aportan metricas de fidelidad.
- Contexto: aunque el modelo soporta 1.048.576 tokens nativos, este paquete solo sirve hasta 65.536 tokens por peticion por el limite `--memory_bytes=25000000000`.
- Idioma: no se especifican idiomas soportados; no hay garantia documentada de calidad en castellano.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Inkling-2-Mini-GGUF` y del modelo original del que deriva.
- Dependencia de configuracion del sistema: requiere GTT de al menos 24 GiB y `memlock` ilimitado; con los valores por defecto el GPU puede reiniciarse en prompts de mas de ~1.000 tokens en Radeon 780M.
- Paquete especifico de hardware: orientado a gfx1150 y gfx1103; no hay datos de funcionamiento en otras GPU.
- Repositorio con 0 descargas y 0 likes y tamano de repo de 0,0 GB en el momento de la consulta, lo que sugiere un paquete en staging y no una version estable.
- Las mediciones comparativas son de un unico equipo (HP OmniBook Ultra 14, 32 GB LPDDR5X-7500) y de una sola fecha (2026-12-14); llama.cpp no se volvio a medir para este paquete.
- El modelo borrador DSpark debe descargarse por separado desde `unsloth/Inkling-2-Mini-GGUF` para la decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun-staging/Inkling-2-Mini-Loom-780M-890M
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- `info.json` con cifras brutas y roofline: https://huggingface.co/loom-fun-staging/Inkling-2-Mini-Loom-780M-890M/blob/main/info.json
