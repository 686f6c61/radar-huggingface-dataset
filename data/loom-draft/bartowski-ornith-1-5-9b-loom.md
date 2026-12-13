# loom-draft/bartowski-Ornith-1.5-9B-loom

## Resumen

`loom-draft/bartowski-Ornith-1.5-9B-loom` es un paquete de despliegue para el motor Loom (runtime de inferencia sobre ROCm para GPUs AMD) que empaqueta el checkpoint GGUF sin modificar `bartowski/Ornith-1.5-9B-GGUF`, en su cuantizacion `Q4_K_M`. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de distribucion (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-next` que permite servir el modelo base Ornith-1.5-9B de 9 mil millones de parametros en hardware AMD concreto: Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon AI PRO R9700 (gfx1201, 32 GB) y GPUs Radeon gfx1201 de 16 GB como la RX 9070 XT y la RX 9070.

El interes del paquete es de infraestructura, no de modelado: la model card publica mediciones comparativas frente a llama.cpp ROCm (build `llamacpp-rocm/b1374`) usando el mismo GGUF, los mismos prompts y el mismo runner, con mejoras de hasta el 70 % en prefill y del 61 % en decodificacion en Strix Halo. Tambien documenta decodificacion especulativa con un draft model DFlash (`abenzerps/Ornith-1.5-9B-DFlash-GGUF`) y soporte de vision (pipeline `image-text-to-text`), lo que situa al modelo base como un modelo multimodal con contexto nativo de 262.144 tokens.

El repo tiene 0 descargas y 0 likes en el momento de la consulta, tamano practicamente nulo (0.0 GB) y licencia MIT. La informacion disponible sobre el modelo base (arquitectura interna, datos de entrenamiento, benchmarks de calidad) es muy limitada: la model card se centra casi exclusivamente en el rendimiento del runtime Loom, no en las capacidades del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.5-9B; el paquete es un artefacto de despliegue Loom, no una arquitectura propia) |
| Parametros totales | 9B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; en gfx1201 16 GB con `--memory_bytes=15000000000` sirve hasta 93.184 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye presets `chat` y `chat-16gb` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Ornith-1.5-9B-Q4_K_M.gguf`); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.5-9B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO). Lo que si se documenta es la capa de despliegue: el paquete Loom incluye presets de memoria (`--pool_backing=fixed`, `--parameter_mode=preload`, slabs de estado y pesos configurables) y soporte de decodificacion especulativa mediante un draft model DFlash (profundidad de draft 3 en Loom, `--spec-draft-n-max 8` en llama.cpp). El pipeline declarado es `image-text-to-text`, lo que confirma capacidad multimodal de entrada imagen + texto, aunque no se detalla el encoder visual ni el esquema de fusion.

El checkpoint empaquetado es el GGUF de bartowski en Q4_K_M, sin modificaciones. El generador `loom-next` produce los programas `.loom` sin intervencion de un LLM en el bucle, segun la model card. Las mediciones de rendimiento se realizaron con espera activa de completaciones (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU.

## Capacidades

- Generacion de texto conversacional multi-turno (endpoint compatible con `/v1/chat/completions`).
- Entrada multimodal imagen-texto (`image-text-to-text`), segun el pipeline declarado.
- Modo thinking opcional, desactivable via `chat_template_kwargs: {"enable_thinking": false}`.
- Decodificacion especulativa con draft model DFlash para acelerar la generacion.
- Servicio multi-stream: la model card reporta pruebas con 4 peticiones paralelas.
- Contexto largo: hasta 262.144 tokens nativos; 93.184 tokens por peticion en GPUs de 16 GB.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, matematicas o codigo.

## Casos de uso

- Despliegue de inferencia en Strix Halo: usar el preset `chat` con `loom-serve` para servir el modelo en un Ryzen AI Max+ 395, aprovechando la mejora de decodificacion (61,3 tok/s frente a 38,0 de llama.cpp en prompt corto).
- Procesamiento de documentos largos en GPU de 16 GB: con `--memory_bytes=15000000000` el paquete admite peticiones de hasta 93.184 tokens, adecuado para resumir o extraer informacion de documentos extensos en una RX 9070 XT.
- Asistente conversacional multimodal: al declarar pipeline `image-text-to-text`, permite escenarios de pregunta-respuesta sobre imagenes combinadas con texto en un endpoint compatible con OpenAI.
- Aceleracion de prefill en pipelines RAG: con 1.617-1.670 tok/s de prefill en documentos de 1k-8k tokens en Strix Halo, reduce la latencia de inyeccion de contexto recuperado.
- Servicio multiusuario ligero: las 4 streams paralelas con 142,1 tok/s agregados permiten atender varias sesiones concurrentes en un solo nodo AMD.
- Evaluacion comparativa de runtimes: el paquete sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- Prototipado con decodificacion especulativa: usar el draft DFlash incluido en la metodologia para experimentar con aceleracion especulativa en hardware AMD.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm `b1374` en Strix Halo (gfx1151), mismo GGUF y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 38,0 | 61,3 | +61 % |
| Decode tok/s, contexto 2k | 38,2 | 54,0 | +41 % |
| Decode tok/s, contexto 32k | 29,7 | 39,2 | +32 % |
| Prefill tok/s, documento 1k | 983,2 | 1.617,5 | +65 % |
| Prefill tok/s, documento 2k | 1.004,8 | 1.643,2 | +64 % |
| Prefill tok/s, documento 8k | 1.014,5 | 1.669,7 | +65 % |
| Prefill tok/s, documento 16k | 965,3 | 1.603,3 | +66 % |
| Prefill tok/s, documento 32k | 864,8 | 1.471,3 | +70 % |
| 4 streams, decode agregado tok/s | 110,0 | 142,1 | +29 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento del runtime, no capacidad del modelo.

## Requisitos de hardware

- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), Radeon AI PRO R9700 (gfx1201, 32 GB), Radeon gfx1201 16 GB (RX 9070 XT, RX 9070).
- VRAM: en gfx1201 16 GB el preset `chat-16gb` fija `--memory_bytes=15000000000` (15 GB); en R9700 de 32 GB y Strix Halo se usa el preset `chat` sin limite indicado.
- Cabe en GPU consumer AMD: si, en RX 9070 XT y RX 9070 (16 GB) con el preset de 16 GB.
- Despliegue: exclusivamente mediante el runtime Loom (`pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch`, `loom-serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI de este paquete concreto (llama.cpp aparece solo como referencia comparativa).
- Throughput medido: 61,3 tok/s decode en prompt corto y 1.669,7 tok/s prefill en 8k en Strix Halo; 142,1 tok/s agregados con 4 streams.
- Decodificacion especulativa: requiere el draft model DFlash (`abenzerps/Ornith-1.5-9B-DFlash-GGUF`) ademas del checkpoint principal.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; la unica comparacion publicada es de runtime (Loom frente a llama.cpp ROCm) sobre el mismo modelo, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitacion de calidad, sesgo o alucinacion del checkpoint Ornith-1.5-9B se hereda sin cambios.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- El contexto efectivo en GPUs de 16 GB se reduce a 93.184 tokens por peticion (frente a 262.144 nativos) por el limite de memoria de 15 GB.
- Dependencia fuerte del runtime Loom y de ROCm; no hay instrucciones para otros motores de inferencia con este paquete.
- El uso de espera activa (`completion_spin_ns=4294967295`) consume CPU de forma continua mientras hay trabajo en GPU; las cifras de rendimiento asumen esta configuracion.
- El rendimiento medido es especifico de Strix Halo; no se publican cifras para R9700 ni para gfx1201 16 GB.
- Licencia MIT declarada, sin restricciones comerciales conocidas, pero conviene verificar la licencia del modelo base Ornith-1.5-9B de forma independiente.
- Repo sin descargas ni likes y creado en 2026: madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Ornith-1.5-9B-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/Ornith-1.5-9B-GGUF
- Draft model DFlash: https://huggingface.co/abenzerps/Ornith-1.5-9B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
