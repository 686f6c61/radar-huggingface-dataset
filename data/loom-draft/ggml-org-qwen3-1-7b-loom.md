# loom-draft/ggml-org-Qwen3-1.7B-loom

## Resumen

`loom-draft/ggml-org-Qwen3-1.7B-loom` es un paquete de despliegue para el runtime AMD Loom (proyecto `hrx-system`) que empaqueta el checkpoint GGUF `Qwen3-1.7B-Q4_K_M.gguf`, publicado por `ggml-org`, sin modificaciones en los pesos. El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros de la familia Qwen3, cuantizado en Q4_K_M y orientado a inferencia en GPU de gama consumer.

El paquete esta generado automaticamente con `loom-port` (sin LLM en el bucle) y contiene programas `.loom` mas una tarjeta `model.json`, pensados para dos destinos de hardware concretos: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon gfx1201 de 16 GB (RX 9070 XT y RX 9070). Su relevancia es acotada pero especifica: demuestra la ejecucion de un GGUF de Qwen3 sobre el stack ROCm/hrx-loom con cifras de rendimiento medidas frente a llama.cpp ROCm.

Se trata de un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas. El repo tiene 0.0 GB de tamano reportado, 2 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3); no disponible el detalle fino de capas y atencion en la informacion proporcionada |
| Parametros totales | 1.700 millones (Qwen3-1.7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens segun los argumentos de referencia de llama.cpp (`-c 65536`); el contexto nativo del modelo base no se detalla en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete); el repo base `ggml-org/Qwen3-1.7B-GGUF` ofrece otras cuantizaciones GGUF no listadas aqui |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `model.json` para el runtime AMD Loom |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la tercera generacion de la familia Qwen. La informacion disponible no detalla el numero de capas, cabezas de atencion, dimension de embedding ni la composicion del dataset de entrenamiento, ni si hubo fases de RLHF o DPO. Tampoco se documenta el numero de tokens de entrenamiento.

La innovacion relevante de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` que ejecutan el GGUF original sobre el stack AMD Loom (ROCm/hrx-system) con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de completions en GPU (`completion_spin_ns=4294967295`). El paquete incluye presets diferenciados por GPU (`chat` para gfx1151 y `chat-16gb` para gfx1201) con presupuestos de memoria explicitos (`--memory_bytes=15000000000`, slabs de estado de 4 MiB y de pesos de 64 MiB). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions` en el puerto 8080).
- Razonamiento y matematicas de nivel basico a intermedio, acotado por el tamano de 1.7B parametros.
- Generacion de codigo: capacidad esperable en la familia Qwen3, aunque no se documentan benchmarks en la informacion proporcionada.
- Capacidades multilingues: no documentadas para este paquete; los idiomas figuran como no disponibles.
- Tool calling y function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base Qwen3 emplea etiquetas think para modo de razonamiento, pero este paquete no lo detalla.
- Capacidades de vision o audio: no disponibles.
- Servido con contexto de hasta 65.536 tokens segun la configuracion de referencia.

## Casos de uso

- Asistente de chat local en un PC con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, de modo que cualquier cliente que hable el protocolo de chat completions puede conectarse a `127.0.0.1:8080` sin cambios de codigo.
- Prototipado de aplicaciones sobre GPU AMD consumer: con 145 tok/s de decodificacion en contexto corto y 123,2 tok/s a 2k de contexto en Strix Halo, el modelo permite iterar en local sobre prompts y flujos conversacionales sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: el prefill medido de 5.128,5 tok/s para un documento de 1k y 5.402,2 tok/s para 2k, junto con la ventana configurada de 65.536 tokens, lo hace util para resumir o extraer informacion de textos extensos en una sola pasada.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible frente a llama.cpp ROCm `llamacpp-rocm/b1408` sobre el mismo GGUF y las mismas prompts, por lo que sirve como banco de pruebas para medir el rendimiento del stack Loom en hardware AMD.
- Despliegue de bajo presupuesto en RX 9070 / RX 9070 XT de 16 GB: el preset `chat-16gb` fija un presupuesto de memoria de 15.000.000.000 bytes, lo que permite reservar el resto para el sistema y ejecutar el modelo integramente en la GPU.
- Generacion de codigo y tareas de autocompletado en entornos de desarrollo locales: un modelo de 1.7B cuantizado en Q4_K_M ocupa poco espacio y puede mantenerse residente junto al IDE en una GPU de 16 GB.
- Filtrado y clasificacion de texto en pipelines internos: la latencia baja en contexto corto (145 tok/s) permite clasificar lotes de mensajes o titulares en tiempo casi interactivo sin salir del equipo.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151), runners AMD DevLab Dispatch a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF y las mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 145,0 | +0 % |
| Decode tok/s, contexto 2k | 123,2 | -1 % |
| Decode tok/s, contexto 32k | No medido | No medido |
| Prefill tok/s, documento 1k | 5.128,5 | -1 % |
| Prefill tok/s, documento 2k | 5.402,2 | +4 % |
| Prefill tok/s, documento 8k | No medido | No medido |
| Prefill tok/s, documento 16k | No medido | No medido |
| Prefill tok/s, documento 32k | No medido | No medido |
| 4 streams, decode agregado tok/s | No medido | No medido |
| Decodificacion especulativa, tokens aceptados | No aplica | No aplica |

Notas de metodologia: valores medianos de 6 sesiones (mediana de muestras por sesion; 4 muestras para decode_2k y una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %, con +-3 % considerado empate; medido el 2026-12-15 en el runner X2-LA03-S03-D03, Linux, con `loom-serve` de loom-port `40c6eb6cf9` (hrx-system `4804a02`); roofline no calculado.

En Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070) el paquete se sirve, pero el rendimiento no se ha medido todavia.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset para gfx1201 fija un presupuesto de servido de 15.000.000.000 bytes (unos 14 GiB) y slabs de 4 MiB (estado) y 64 MiB (pesos). Un GGUF Q4_K_M de 1.7B ocupa del orden de 1 a 1,2 GB de pesos, por lo que el presupuesto de 15 GB deja margen amplio para el contexto de 65.536 tokens.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No se documenta soporte para otras GPU.
- GPU consumer: si, en las Radeon gfx1201 de 16 GB y en el APU Strix Halo; no se documenta compatibilidad con NVIDIA ni con Radeon de menos VRAM.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3-1.7B-loom`), con la salvedad de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`. No se documenta uso con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: en Strix Halo a 85 W, 145,0 tok/s de decode en contexto corto, 123,2 tok/s a 2k de contexto, 5.128,5 tok/s de prefill con 1k y 5.402,2 tok/s con 2k. En gfx1201 no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B via Loom (este paquete) | 1,7B denso | 65.536 tokens configurados | 145 tok/s decode corto, 123,2 tok/s a 2k en Strix Halo | MIT | Paquete `.loom` para gfx1151 y gfx1201; runtime en borrador |
| Qwen3-1.7B via llama.cpp ROCm | 1,7B denso | 65.536 tokens en la comparativa | Practicamente identico: margen de Loom de +0 % a -1 % en decode y -1 % a +4 % en prefill | MIT | GGUF publico en `ggml-org/Qwen3-1.7B-GGUF`; ampliamente soportado |
| Qwen3-1.7B via llama.cpp Vulkan | 1,7B denso | No disponible | Usado como referencia en el calculo de margen; cifras concretas no disponibles | MIT | GGUF publico |
| Otros modelos de ~1,7B (p. ej. familias Llama o Gemma de tamano similar) | ~1-2B | No disponible | No disponible | No disponible | No disponible |

La comparativa relevante es entre motores de inferencia sobre el mismo checkpoint, no entre modelos: el paquete Loom iguala a llama.cpp ROCm en decodificacion y mejora ligeramente el prefill a 2k, con la contrapartida de requerir un runtime en estado draft y hardware AMD especifico.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas provienen de loom-port `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Hardware muy restringido: solo se documenta funcionamiento en Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB; no hay soporte documentado para NVIDIA, otras Radeon ni CPU.
- Rendimiento en gfx1201 sin medir: el paquete se sirve en RX 9070 XT y RX 9070, pero no hay cifras de throughput ni latencia para esas GPU.
- Tamano de modelo: con 1,7B parametros y cuantizacion Q4_K_M, la calidad en razonamiento complejo, matematicas avanzadas y codigo de produccion es limitada; no hay benchmarks de calidad publicados en la informacion disponible.
- Riesgo de alucinacion: inherente a un modelo de este tamano; no se documentan evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas: no documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Tool calling y comportamiento de agente: no documentados en este paquete.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto.
- Licencia MIT: permisiva para uso comercial, pero el aviso de licencia y copyright debe conservarse; el modelo base y el runtime tienen sus propias condiciones que conviene revisar.
- Repositorio con 2 descargas y 0 likes: sin validacion de la comunidad; el tamano reportado de 0.0 GB sugiere que los artefactos pueden no estar completamente cargados o que la medicion no es fiable.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-1.7B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49488645416
