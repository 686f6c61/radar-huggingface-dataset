# loom-fun/ggml-org-Flint-loom

## Resumen

Flint es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) distribuido originalmente por ggml-org en formato GGUF. Este repositorio concreto, `loom-fun/ggml-org-Flint-loom`, no contiene un modelo nuevo ni un fine-tuning de pesos: es un paquete de despliegue para el runtime AMD Loom, compuesto por programas `.loom` y un fichero `model.json` que envuelven el checkpoint sin modificar `Flint-Q4_K_M.gguf`. El autor es loom-fun, el equipo detrás del ecosistema Loom, un stack de inferencia optimizado para GPUs AMD.

El paquete está específicamente ajustado para dos aceleradores: la APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB). Incluye presets de memoria, decodificación especulativa con un modelo draft DFlash y comandos listos para `loom-serve`. Su relevancia radica en que ofrece una vía de despliegue de alto rendimiento en hardware AMD consumer y profesional, con mejoras medidas frente a llama.cpp ROCm y Vulkan en decodificación y prefill.

La información pública disponible sobre el modelo base Flint es limitada: no se detallan parámetros totales, composición del dataset ni resultados de benchmarks de calidad. Los datos de rendimiento que sí se publican son de throughput del runtime, no de capacidades cognitivas del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo del modelo base); el preset para R9700 sirve hasta 36.864 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (checkpoint incluido); modelo draft DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base Flint es un transformer con arquitectura MoE, según la etiqueta `moe` del repositorio. No se dispone de información pública sobre el número de parámetros, la proporción de expertos activos, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica de este repositorio no está en el modelo sino en el runtime: Loom implementa decodificación especulativa con un modelo draft DFlash (Flint-DFlash2-Q4_K_M.gguf, de incoai), con una profundidad de draft de 3 tokens y una tasa de aceptación medida del 67 % en Strix Halo. Además, el paquete usa un pool de memoria de tamaño fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), parámetros que según el autor son los que producen las cifras de rendimiento publicadas.

## Capacidades

- Generación de texto conversacional vía API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Flint, sin datos específicos publicados.
- Decodificación especulativa integrada mediante modelo draft DFlash para acelerar la generación.
- Servicio multi-stream: el preset soporta hasta 4 peticiones paralelas con decodificación agregada.
- Contexto largo: hasta 262.144 tokens nativos, limitado a 36.864 tokens por petición en el preset de R9700.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en Strix Halo: un desarrollador con un Ryzen AI Max+ 395 puede servir el modelo con `loom-serve` y obtener 111,5 tok/s en decodificación de contexto corto, suficiente para asistentes interactivos en estación de trabajo.
- Procesamiento de documentos largos en R9700: con hasta 36.864 tokens por petición y un prefill de 2.694 tok/s en documentos de 8k, es adecuado para resumir o extraer información de contratos, informes o bases de código extensas.
- Servicio multi-usuario ligero: el preset de 4 streams con 185,2 tok/s agregados permite atender a un pequeño equipo de desarrollo con un único acelerador.
- Integración en pipelines de CI/CD: la API compatible con OpenAI permite conectar el modelo a herramientas existentes sin adaptadores, útil para revisión automática de código o generación de documentación.
- Chat de atención al cliente interno: la ventana de contexto amplia permite mantener conversaciones multi-turno con historial extenso sin truncar.
- Evaluación de hardware AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm y Vulkan en las mismas GPUs, con metodología documentada en las DevLab Dispatch runs.
- Prototipado con Lemonade: `lemonade pull loom-fun/ggml-org-Flint-loom` permite arrancar el modelo en pocos comandos para pruebas de concepto.

## Benchmarks y rendimiento

Rendimiento del runtime en Strix Halo (gfx1151), Loom frente al mejor llama.cpp:

| Métrica | Loom (tok/s) | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decode, prompt corto | 111,5 | +35 % | 70 % |
| Decode, contexto 2k | 78,1 | +14 % | 58 % |
| Decode, contexto 32k | 60,8 | -9 % | 52 % |
| Prefill, documento 1k | 2.238,0 | +66 % | 25 % |
| Prefill, documento 2k | 2.597,8 | +83 % | 29 % |
| Prefill, documento 8k | 2.694,2 | +95 % | 35 % |
| Prefill, documento 16k | 2.423,2 | +91 % | 36 % |
| Prefill, documento 32k | 1.999,2 | +86 % | 38 % |
| 4 streams, decode agregado | 185,2 | +27 % | 48 % |
| Decodificación especulativa, tokens aceptados | 67 % | n/a | n/a |

Metodología: comparación contra llama.cpp ROCm b1374 y Vulkan b12211, mismo GGUF y mismos prompts, mediana de 6 sesiones (4 en el caso de 4 streams). Loom medido el 2026-12-01 (run 46729627242) y llama.cpp el 2026-11-13 (run 43376548212), en runners Strix Halo de AMD DevLab Dispatch. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explícita; el preset de R9700 dimensiona el pool de memoria para servir hasta 36.864 tokens por petición en una GPU de 32 GB.
- GPU consumer: Strix Halo es una APU con memoria unificada, no una GPU dedicada; el modelo está pensado para ejecutarse en ese tipo de hardware integrado.
- Despliegue: `loom-serve` (runtime propietario del ecosistema Loom, instalable con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade como capa de gestión (`lemonade pull`).
- Aceleración: decodificación especulativa DFlash con profundidad 3 y 67 % de aceptación en Strix Halo.
- Throughput: ver tabla de benchmarks; 111,5 tok/s en decode corto y 2.694 tok/s en prefill de 8k en Strix Halo.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete, aunque el GGUF subyacente es compatible con llama.cpp según la metodología de comparación.

## Comparativa con modelos similares

| Aspecto | Flint (paquete Loom) | llama.cpp ROCm b1374 | llama.cpp Vulkan b12211 |
|---|---|---|---|
| Formato | GGUF empaquetado en `.loom` | GGUF | GGUF |
| Decode corto (Strix Halo) | 111,5 tok/s | Base de comparación | Base de comparación |
| Prefill 8k (Strix Halo) | 2.694,2 tok/s | Base de comparación | Base de comparación |
| Decodificación especulativa | DFlash, profundidad 3 | DFlash, profundidad por defecto | DFlash, profundidad por defecto |
| Licencia | MIT | MIT | MIT |
| Hardware objetivo | Strix Halo, R9700 | AMD ROCm | AMD Vulkan |

No se dispone de información sobre modelos comparables de la misma categoría (mismo tamaño o misma tarea) más allá de los runtimes de inferencia usados como referencia.

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de despliegue del GGUF `ggml-org/Flint-GGUF` sin modificaciones en los pesos; las capacidades reales dependen del modelo base, del que no se publican detalles.
- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares, por lo que no se puede evaluar su precisión frente a alternativas.
- Idiomas no documentados: se desconoce si el modelo soporta castellano con calidad suficiente para producción.
- Riesgo de alucinación: inherente a los modelos generativos; sin datos de alineación ni evaluaciones de fidelidad, el riesgo no está cuantificado.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base Flint y del checkpoint GGUF original, que puede diferir.
- Restricción de contexto en R9700: aunque el modelo nativo soporta 262.144 tokens, el preset solo sirve 36.864 tokens por petición en esa GPU.
- Dependencia de hardware AMD específico: el paquete está ajustado a gfx1151 y gfx1201; en otras GPUs habría que usar el GGUF con otro runtime.
- Runtime joven: hrx-loom 0.3.0 y el ecosistema Loom tienen adopción limitada (100 descargas, 0 likes) y la comparativa con llama.cpp se midió en fechas y jobs distintos, no en la misma sesión.
- El rendimiento en contexto de 32k decodificando es un 9 % inferior a llama.cpp, por lo que cargas de trabajo con contextos muy largos pueden no beneficiarse del cambio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/ggml-org-Flint-loom
- Modelo base en Hugging Face: https://huggingface.co/ggml-org/Flint-GGUF
- Modelo draft DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46729627242
- Run de benchmarks llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300467
