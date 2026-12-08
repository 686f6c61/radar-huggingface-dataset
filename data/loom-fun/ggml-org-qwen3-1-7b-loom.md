# loom-fun/ggml-org-Qwen3-1.7B-loom

## Resumen

Este paquete no es un modelo entrenado desde cero, sino una distribucion empaquetada del checkpoint GGUF `Qwen3-1.7B-Q4_K_M.gguf` de `ggml-org` para el runtime AMD Loom. El autor, `loom-fun`, publica los programas `.loom` y la tarjeta `model.json` necesarios para servir el modelo sin modificaciones sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). El modelo subyacente es Qwen3-1.7B, un transformer denso de Alibaba Qwen con modo de razonamiento opcional.

La relevancia de esta ficha es operativa: permite ejecutar un modelo de 1.700 millones de parametros cuantizado en Q4_K_M sobre hardware AMD consumer y de estacion de trabajo, con un rendimiento comparable o superior a llama.cpp en prefill segun las mediciones del autor. En Strix Halo se alcanzan 155,4 tok/s de decodificacion en prompt corto y 7.316,9 tok/s de prefill con documento de 2k tokens, con una ventana de contexto configurada de hasta 65.536 tokens.

No se trata de un finetune ni de un modelo nuevo: la licencia MIT se hereda del checkpoint original y las capacidades son las de Qwen3-1.7B. Cualquier evaluacion de calidad debe referirse al modelo base, no a este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos GGUF para runtime Loom |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens configurados en el preset de llama.cpp; 32k medidos en decodificacion; contexto nativo del modelo base no disponible en la informacion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3-1.7B-Q4_K_M.gguf) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de la familia Qwen3 con atencion causal estandar y modo de pensamiento opcional controlado mediante la etiqueta `enable_thinking` en el template de chat. El checkpoint empaquetado es la cuantizacion Q4_K_M generada por `ggml-org`, sin modificaciones: el autor no ha realizado finetune ni ha alterado los pesos.

El trabajo tecnico de este repositorio esta en el empaquetado para Loom: presets especificos por GPU (`chat` para Strix Halo gfx1151, `chat-r9700` para R9700 gfx1201), configuracion de `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO en la informacion proporcionada; esos datos corresponden a la model card de Qwen3-1.7B, no incluida aqui.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento opcional (etiquetas think), desactivable por peticion con `chat_template_kwargs.enable_thinking=false`.
- Generacion de codigo y matematicas, heredadas de Qwen3-1.7B; sin benchmarks verificados en este paquete.
- Servicio compatible con la API OpenAI de chat completions en `http://127.0.0.1:8080/v1/chat/completions`.
- Multiples peticiones concurrentes: el preset soporta 4 streams en paralelo con decodificacion agregada de 526,0 tok/s en Strix Halo.
- Contexto largo: decodificacion medida tras 32k tokens de contexto (43,7 tok/s en Strix Halo).
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo base es solo texto.

## Casos de uso

- Asistente local en estacion de trabajo AMD: servir Qwen3-1.7B Q4_K_M con `loom-serve` en una Radeon AI PRO R9700 permite 315,8 tok/s de decodificacion en prompt corto, suficiente para un asistente interactivo de baja latencia sin depender de la nube.
- Procesamiento de documentos largos en Strix Halo: el prefill de 7.316,9 tok/s con documentos de 2k y 3.148,7 tok/s con 32k permite resumir o extraer informacion de contratos e informes en pocos segundos dentro de una APU.
- Clasificacion y extraccion por lotes: con 4 streams agregados a 526,0 tok/s, un pipeline puede procesar tickets, correos o registros en paralelo sobre una sola APU, sin GPU dedicada.
- Prototipado de agentes con razonamiento: activando el modo pensamiento se obtienen cadenas de razonamiento para tareas de varios pasos; desactivandolo se reduce latencia en tareas simples, todo ello con una unica API compatible con OpenAI.
- Desarrollo y pruebas de aplicaciones LLM: al ser un modelo de 1,7B en Q4_K_M, cabe holgadamente en los 32 GB de la R9700 y en la memoria unificada del Strix Halo, lo que permite iterar en local sin coste por token.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm y Vulkan, por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en hardware AMD.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp, medido por el autor. No son benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks de calidad en la informacion disponible.

Strix Halo (gfx1151):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 155,4 | +0 % | 79 % |
| Decode tok/s, contexto 2k | 127,2 | -1 % | 78 % |
| Decode tok/s, contexto 32k | 43,7 | +1 % | 96 % |
| Prefill tok/s, documento 1k | 7.083,3 | +41 % | 35 % |
| Prefill tok/s, documento 2k | 7.316,9 | +50 % | 38 % |
| Prefill tok/s, documento 8k | 6.060,8 | +48 % | 38 % |
| Prefill tok/s, documento 16k | 4.603,0 | +50 % | 36 % |
| Prefill tok/s, documento 32k | 3.148,7 | +55 % | 35 % |
| 4 streams, decode agregado | 526,0 | +30 % | 84 % |
| Decodificacion especulativa | n/a | n/a | n/a |

Radeon AI PRO R9700 (gfx1201, 32 GB):

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 315,8 | +6 % (dato truncado en la informacion) | no disponible |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF, mismo tipo de runner DevLab, mismos prompts; mediana de 6 sesiones (4 streams: mediana de 4). Roofline calculada para Strix Halo a 216 GB/s y 59 TFLOP/s. Mediciones de Loom el 2026-12-01 (run 46554509330) y de llama.cpp el 2026-11-13 (run 43392598780); runners distintos entre sesiones.

## Requisitos de hardware

- VRAM estimada: un modelo de 1,7B en Q4_K_M ocupa aproximadamente 1,1-1,3 GB de pesos; el pool fijo de Loom y el contexto de 65.536 tokens anaden memoria KV, por lo que conviene reservar varios GB adicionales. Cifra exacta del preset no disponible.
- GPU validadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No hay validacion publicada para NVIDIA ni para otras Radeon en la informacion disponible.
- GPU consumer: el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM por tamano de pesos, pero el paquete Loom solo esta configurado para las dos GPU AMD citadas.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalacion via pipx), o Lemonade con `lemonade pull loom-fun/ggml-org-Qwen3-1.7B-loom`. Tambien es posible usar el GGUF original con llama.cpp, vLLM u Ollama, aunque fuera del empaquetado Loom.
- Latencia y throughput: 155,4 tok/s de decode en Strix Halo y 315,8 tok/s en R9700 en prompt corto; 43,7 tok/s de decode a 32k de contexto en Strix Halo; 526,0 tok/s agregados con 4 streams en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B (este paquete, Q4_K_M) | 1,7B | 65.536 configurado | MIT | GGUF + runtime Loom para AMD | Mediciones de runtime publicadas |
| Qwen3-1.7B GGUF original (ggml-org) | 1,7B | segun configuracion del runtime | MIT (heredada) | GGUF generico | Mismo checkpoint sin empaquetado Loom |
| llama.cpp ROCm / Vulkan sobre el mismo GGUF | 1,7B | 65.536 / 147.456 segun backend | MIT | Multiples plataformas | Referencia de rendimiento en las tablas del autor |

No se dispone de datos de benchmarks de calidad para comparar con otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un empaquetado, no un modelo nuevo: cualquier limitacion de Qwen3-1.7B (alucinacion, sesgos, cobertura idiomatica) aplica sin cambios.
- Modelo pequeno: 1,7B parametros en Q4_K_M tiene capacidad limitada para razonamiento complejo y conocimiento factual frente a modelos de mayor tamano.
- Rendimiento validado solo en dos GPU AMD concretas; en otro hardware el paquete puede no funcionar o no estar optimizado.
- Las cifras de rendimiento son del autor, con runners distintos entre sesiones y sin repeticion de llama.cpp para este paquete; el margen de ruido declarado es de +-3 %.
- La fila de decode en R9700 aparece truncada en la informacion (+6 % sin cifra completa); no debe citarse como dato cerrado.
- Sin decodificacion especulativa disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Uso comercial permitido por licencia MIT, pero conviene verificar los terminos del checkpoint base Qwen3-1.7B en su model card original.
- El modo pensamiento incrementa latencia y consumo de tokens; para produccion de baja latencia conviene desactivarlo explicitamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3-1.7B-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen3-1.7B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Medicion Loom (DevLab Dispatch run 46554509330): https://github.com/loom-fun/loom-skills/actions/runs/46554509330
- Medicion llama.cpp (DevLab Dispatch run 43392598780): https://github.com/loom-fun/loom-skills/actions/runs/43392598780/job/131775918584
