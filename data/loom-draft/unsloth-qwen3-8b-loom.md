# loom-draft/unsloth-Qwen3-8B-loom

## Resumen

`loom-draft/unsloth-Qwen3-8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-next` a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-8B-GGUF` en cuantizacion `Q4_K_M`. No se trata de un modelo nuevo ni de un fine-tune: los pesos son los de Qwen3-8B originales, empaquetados para el runtime Loom sobre GPUs AMD. El objetivo es ofrecer una ruta de inferencia optimizada para hardware AMD consumer y de estacion de trabajo (Ryzen AI Max+ 395 "Strix Halo", Radeon AI PRO R9700 y GPUs gfx1201 de 16 GB como RX 9070 XT y RX 9070).

La relevancia del paquete esta en su comparativa publicada frente a llama.cpp ROCm sobre el mismo GGUF y las mismas peticiones: mejoras de hasta +47 % en prefill a 32k y +26 % en decodificacion con prompt corto en Strix Halo, con una penalizacion de -20 % en decodificacion a 32k de contexto. Incluye ademas decodificacion especulativa con un draft model DFlash servido por el propio runtime.

Al estar construido sobre Qwen3-8B, hereda las capacidades del modelo base (razonamiento con etiquetas think, generacion de codigo, multilingue, tool calling), aunque esta ficha solo puede documentar con rigor lo que aparece en la model card del paquete: el resto de especificaciones del modelo subyacente se marcan como no disponibles cuando no se han publicado en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B); empaquetado para el runtime Loom con decodificacion especulativa DFlash |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens nativos; hasta 36.864 tokens por peticion con `--memory_bytes=15000000000` en GPUs de 16 GB |
| Tipos de cuantizacion | Q4_K_M (GGUF); draft model DFlash en Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena nada: envuelve el checkpoint `Qwen3-8B-Q4_K_M.gguf` de unsloth en el formato Loom, generado por `loom-next` sin intervencion de un LLM en el bucle. La arquitectura del modelo subyacente es la de Qwen3-8B (transformer denso), y la capa diferencial que anade este paquete es el runtime: planificacion de memoria con pool fijo (`--pool_backing=fixed`), slabs de asignacion para estado y pesos (`--state_slab_bytes`, `--weight_slab_bytes`), espera activa de completaciones GPU (`completion_spin_ns=4294967295`) y precarga de parametros en host (`--parameter_mode=preload`).

La innovacion tecnica destacable es la decodificacion especulativa integrada: el paquete usa DFlash (`AtomicChat/Qwen3-8B-DFlash-GGUF`, `Qwen3-8B-DFlash.Q8_0.gguf`) como draft model con profundidad 3 en Loom, frente a `--spec-draft-n-max 15` en llama.cpp. En la comparativa de 4 streams ambos motores se cargan sin drafting. No se dispone de informacion sobre el dataset de entrenamiento, tokens vistos ni si hubo RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: heredadas de Qwen3-8B; la model card muestra el uso de `chat_template_kwargs` con `enable_thinking` para activar o desactivar el modo de razonamiento (etiquetas think).
- Modo thinking opcional: la peticion de ejemplo desactiva explicitamente el razonamiento (`"enable_thinking": false`), lo que confirma que el template soporta ambos modos.
- Decodificacion especulativa: el runtime acepta un draft model DFlash y aplica profundidad de borrador configurable.
- Servicio multi-stream: la comparativa incluye 4 streams en paralelo con throughput agregado medido.
- API compatible con OpenAI: endpoint `/v1/chat/completions` con campo `model` y `messages`.
- Contexto largo: hasta 36.864 tokens por peticion en GPUs de 16 GB y 40.960 nativos.
- Tool calling, function calling, agentes, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con 40.960 tokens de contexto nativo y hasta 36.864 por peticion en GPUs de 16 GB, permite conversaciones multi-turno con historial largo sin salir del equipo; el runtime Loom expone una API compatible con OpenAI.
- Procesamiento de documentos largos en Strix Halo: el prefill medido a 32k alcanza 967,4 tok/s frente a 656,9 tok/s de llama.cpp (+47 %), lo que hace viable resumir o extraer informacion de documentos de decenas de miles de tokens en un APU.
- Servicio multiusuario ligero: con 4 streams el throughput agregado de decodificacion es de 166,6 tok/s en Strix Halo (+26 % frente a llama.cpp), adecuado para un pequeno equipo interno con un unico nodo.
- Despliegue en GPU de 16 GB (RX 9070 XT / RX 9070): el preset `chat-16gb` con `--memory_bytes=15000000000` acota el pool de memoria y permite servir el modelo en GPUs consumer de gama alta AMD.
- Ruta de migracion desde llama.cpp en ROCm: al usar el mismo GGUF y las mismas peticiones, permite comparar el rendimiento en el propio hardware antes de adoptar Loom en produccion.
- Evaluacion de decodificacion especulativa: con DFlash como draft model y profundidad 3 configurable, sirve para medir la tasa de aceptacion de tokens borrador en cargas reales.
- Inferencia de codigo y tareas de razonamiento con modo thinking desactivable: util en pipelines donde la latencia importa y el razonamiento extendido no aporta, gracias a `enable_thinking: false` en la plantilla de chat.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) frente a llama.cpp ROCm `llamacpp-rocm/b1374`, mismo GGUF, mismas peticiones, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 53,4 | 67,1 | +26 % |
| Decode tok/s, contexto 2k | 52,1 | 57,3 | +10 % |
| Decode tok/s, contexto 32k | 28,1 | 22,6 | -20 % |
| Prefill tok/s, documento 1k | 1187,4 | 1639,4 | +38 % |
| Prefill tok/s, documento 2k | 1200,7 | 1702,2 | +42 % |
| Prefill tok/s, documento 8k | 1047,6 | 1500,7 | +43 % |
| Prefill tok/s, documento 16k | 878,0 | 1248,5 | +42 % |
| Prefill tok/s, documento 32k | 656,9 | 967,4 | +47 % |
| 4 streams, decode agregado tok/s | 132,6 | 166,6 | +26 % |
| Decodificacion especulativa, tokens aceptados | — | — | n/a |

Metodologia: Loom se mide desde el cliente y llama.cpp desde su servidor; ambos con ajustes por defecto (Loom con el preset del paquete, llama.cpp con sus defaults de build mas los argumentos de servidor indicados). En las filas de 1 stream se usa DFlash en ambos motores (profundidad 3 en Loom, `--spec-draft-n-max 15` en llama.cpp); en 4 streams, drafting desactivado en ambos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el preset de 16 GB fija `--memory_bytes=15000000000` (15 GB) como presupuesto de servicio; en Strix Halo y R9700 no se especifica limite en la model card.
- GPUs soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU consumer: si, en RX 9070 XT y RX 9070 mediante el preset `chat-16gb`.
- Despliegue: runtime Loom via `pipx install "hrx-loom[hf]==0.2.0"`, con `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este paquete concreto; llama.cpp solo aparece como referencia de comparacion.
- Throughput: 67,1 tok/s de decodificacion con prompt corto y 1639,4 tok/s de prefill a 1k en Strix Halo; 166,6 tok/s agregados con 4 streams.
- Latencia: no se publican cifras de latencia por peticion (TTFT) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| unsloth-Qwen3-8B-loom (este paquete) | 8B | 40.960 nativos; 36.864 por peticion en 16 GB | MIT | GGUF empaquetado en Loom | Runtime Loom sobre AMD; drafting DFlash integrado |
| Qwen3-8B (unsloth GGUF, Q4_K_M) | 8B | no disponible | MIT (heredada) | GGUF | Mismo checkpoint sin empaquetar; ejecutable en llama.cpp |
| llama.cpp ROCm b1374 + Qwen3-8B Q4_K_M | 8B | no disponible | MIT | GGUF | Referencia de rendimiento en la propia model card: 53,4 tok/s decode corto en Strix Halo |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion de Qwen3-8B (sesgos, alucinacion, conocimiento desactualizado) aplica sin cambios.
- Penalizacion en contexto largo: la decodificacion a 32k es un 20 % mas lenta que llama.cpp en Strix Halo (22,6 frente a 28,1 tok/s), por lo que cargas de generacion larga sobre contextos extensos pueden verse perjudicadas.
- Ambito de hardware restringido: el paquete esta generado y medido para GPUs AMD gfx1151 y gfx1201; no se documenta funcionamiento en NVIDIA, Apple Silicon ni CPU.
- Runtime joven y de nicho: depende de `hrx-loom==0.2.0` y del ecosistema Loom; la version esta fijada y el proyecto tiene pocos usuarios (0 descargas y 0 likes en el momento de la consulta).
- Contexto reducido en 16 GB: el limite practico de 36.864 tokens por peticion es inferior al nativo de 40.960.
- Idiomas soportados no documentados en la model card del paquete; la cobertura multilingue real depende del modelo base y no se puede verificar aqui.
- Licencia MIT favorable a uso comercial, pero conviene verificar las condiciones del checkpoint base y del draft model DFlash por separado.
- Los resultados de rendimiento provienen del propio autor del paquete; no hay evaluacion independiente publicada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-8B-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3-8B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Draft model DFlash: `AtomicChat/Qwen3-8B-DFlash-GGUF` (referenciado en la model card; no se proporciona URL directa)
