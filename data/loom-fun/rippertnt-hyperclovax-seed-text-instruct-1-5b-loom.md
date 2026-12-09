# loom-fun/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un fichero `model.json`) para el checkpoint GGUF cuantizado `hyperclovax-seed-text-instruct-1.5b-q4_k_m.gguf`, derivado de HyperCLOVAX-SEED-Text-Instruct-1.5B. El autor del paquete es `loom-fun`, y el checkpoint GGUF intermedio lo publica `rippertnt`; el modelo original es HyperCLOVAX-SEED-Text-Instruct-1.5B, desarrollado por Naver. El paquete se ha generado con el flujo de trabajo `loom-skills` y está pensado para ejecutarse en GPUs AMD: la APU Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del paquete es de infraestructura, no de modelado: ofrece artefactos listos para `loom-serve` con presets de memoria y mediciones de rendimiento frente a llama.cpp (ROCm y Vulkan) sobre el mismo GGUF. El modelo subyacente es un transformer denso de 1.500 millones de parámetros, afinado para instrucciones, con licencia MIT en este empaquetado. La ventana de contexto del checkpoint no se documenta en la información disponible, aunque las pruebas de rendimiento incluyen contextos de hasta 32k tokens.

El paquete tiene un uso muy acotado y un perfil de adopción bajo (77 descargas, 0 likes en el momento de la consulta). Resulta relevante para quien quiera servir un modelo pequeño de instrucciones en hardware AMD con un motor alternativo a llama.cpp, y para comparar el rendimiento de Loom frente a ROCm y Vulkan en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base HyperCLOVAX-SEED-Text-Instruct-1.5B); el paquete es un artefacto de despliegue Loom, no una arquitectura nueva |
| Parametros totales | 1.5B (según el nombre del checkpoint) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; las mediciones incluyen prompts de 32k tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `model.json` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Motor de inferencia | `loom-serve` (paquete `hrx-loom[hf]==0.3.0`); también vía Lemonade |
| Modelo base del paquete | `rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 1.500 millones de parámetros afinado para seguir instrucciones, según indica el nombre del checkpoint HyperCLOVAX-SEED-Text-Instruct-1.5B. La model card del paquete no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; esa información correspondería a la model card del modelo original de Naver, que no forma parte de la información proporcionada.

La innovación del paquete es de ejecución: los artefactos Loom incluyen presets de memoria (`--pool_backing=fixed` reserva el pool por adelantado) y un ajuste de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`). Las mediciones indican que no se usa decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que las tasas de decodificación corresponden a inferencia sin drafting en ambos motores.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, por el ajuste instruct del modelo base.
- Generación de código y tareas de lenguaje general: capacidad esperable por el tamaño y el tipo de checkpoint, aunque no se documenta de forma explícita en la información disponible.
- Servicio de chat mediante API compatible con OpenAI (`/v1/chat/completions`) a través de `loom-serve`.
- Ejecución multistream: el paquete soporta al menos 4 peticiones concurrentes con decodificación agregada (606 tok/s en Strix Halo).
- Procesamiento de prompts largos: se han medido prefills de documentos de hasta 32k tokens.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat local en Strix Halo: desplegar el paquete con `loom-serve` y exponer un endpoint compatible con OpenAI para asistentes conversacionales de baja latencia, aprovechando las 163 tok/s de decodificación en prompt corto medidas en esta APU.
- Procesamiento de documentos largos en hardware de escritorio: con prefills de 3.504 tok/s a 32k tokens, el paquete es adecuado para resumir o extraer información de documentos extensos en una estación de trabajo con GPU integrada.
- Atención a varios usuarios concurrentes en un solo equipo: los 4 streams agregados a 606 tok/s permiten servir varias sesiones de chat simultáneas en Strix Halo sin cambiar de modelo.
- Evaluación de motores de inferencia en AMD: usar el paquete como referencia reproducible para comparar Loom con llama.cpp ROCm y Vulkan sobre el mismo GGUF y el mismo hardware.
- Prototipado de aplicaciones de IA en Radeon AI PRO R9700: el preset `chat-r9700` permite validar pipelines de generación de texto en una GPU de 32 GB antes de escalar a modelos mayores.
- Integración en entornos con Lemonade: `lemonade pull` permite incorporar el modelo a un servidor local gestionado, útil para demos y herramientas internas que necesitan un modelo pequeño con licencia MIT.
- Pruebas de regresión de infraestructura: las métricas publicadas (decodificación, prefill, multistream) sirven como línea base para detectar degradaciones al actualizar drivers o el runtime `hrx-loom`.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), Loom frente al mejor llama.cpp (ROCm o Vulkan):

| Métrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificación tok/s, prompt corto | 163,2 | -5 % | 76 % |
| Decodificación tok/s, contexto 2k | 135,9 | -5 % | 75 % |
| Decodificación tok/s, contexto 32k | 50,1 | +1 % | 96 % |
| Prefill tok/s, documento 1k | 7602,0 | +41 % | 36 % |
| Prefill tok/s, documento 2k | 7271,8 | +35 % | 36 % |
| Prefill tok/s, documento 8k | 6577,1 | +46 % | 39 % |
| Prefill tok/s, documento 16k | 4989,2 | +44 % | 36 % |
| Prefill tok/s, documento 32k | 3504,7 | +52 % | 35 % |
| 4 streams, decodificación agregada tok/s | 606,0 | +28 % | 87 % |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

Metodología declarada: comparación contra llama.cpp ROCm `llamacpp-rocm/b1374` y llama.cpp Vulkan `llamacpp-vulkan/b12211`, mismo GGUF y mismos prompts; mediana de 6 sesiones (4 para multistream); llama.cpp medido el 2026-11-13 y Loom el 2026-12-01 en runners DevLab de tipo `devlab-perf`. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q4_K_M de 1.5B, por lo que el peso de los parámetros ronda 1 GB, más overhead de contexto y pool de memoria del preset.
- GPUs soportadas por el paquete: AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs de consumo en la información disponible; el paquete está orientado a las dos plataformas AMD indicadas.
- Despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalación vía pipx) o Lemonade (`lemonade pull`).
- Throughput medido en Strix Halo: 163,2 tok/s de decodificación en prompt corto, 50,1 tok/s a 32k de contexto, 7.602 tok/s de prefill a 1k y 606 tok/s agregados con 4 streams.
- Latencia: no disponible como métrica independiente; puede derivarse de las tasas de decodificación y prefill anteriores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Este paquete (HyperCLOVAX-SEED-Text-Instruct-1.5B Q4_K_M, Loom) | 1.5B | no disponible (medido hasta 32k) | MIT | GGUF empaquetado, `loom-serve` | Solo AMD Strix Halo y R9700; sin drafting |
| Checkpoint GGUF original (`rippertnt/...-Q4_K_M-GGUF`) | 1.5B | no disponible | no disponible | GGUF, llama.cpp | Mismo peso, sin presets Loom |
| HyperCLOVAX-SEED-Text-Instruct-1.5B (Naver, original) | 1.5B | no disponible | no disponible | safetensors (previsible) | Modelo de referencia sin cuantizar; datos no verificados en esta búsqueda |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio es un paquete de despliegue, no un modelo nuevo: cualquier evaluación de calidad debe hacerse sobre el checkpoint HyperCLOVAX-SEED-Text-Instruct-1.5B original.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo en precisión completa; no se documenta la degradación medida.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe en la model card proporcionada.
- La licencia MIT se aplica a este empaquetado; la licencia del modelo base de Naver debe verificarse por separado antes de un uso comercial.
- El soporte de hardware está limitado a Strix Halo (gfx1151) y Radeon AI PRO R9700 (gfx1201); no se garantiza funcionamiento en otras GPUs.
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en la GPU; puede afectar al consumo y a la temperatura en despliegues continuos.
- Las mediciones comparativas se tomaron en sesiones y runners distintos para Loom y llama.cpp, con una ventana de ruido declarada de ±3 %.
- No se usa decodificación especulativa, lo que limita la decodificación en contextos largos (50,1 tok/s a 32k).
- El proyecto depende de `hrx-loom` 0.3.0 y de un commit de `hrx-system` no registrado; la reproducibilidad exacta de las cifras no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/rippertnt-HyperCLOVAX-SEED-Text-Instruct-1.5B-loom
- Checkpoint GGUF base: https://huggingface.co/rippertnt/HyperCLOVAX-SEED-Text-Instruct-1.5B-Q4_K_M-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución DevLab de Loom (2026-12-01): https://github.com/loom-fun/loom-skills/actions/runs/46554503369
- Ejecución DevLab de llama.cpp (2026-11-13): https://github.com/loom-fun/loom-skills/actions/runs/43390795404/job/131769975665
