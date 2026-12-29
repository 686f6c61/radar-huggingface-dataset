# Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen
Dory2.0 4B es un modelo de razonamiento de NVIDIA Labs disenado para matematicas, codigo y uso de herramientas. Esta ficha cubre la cuantizacion GGUF realizada por el usuario Me-Daniel a partir del checkpoint oficial `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, pensada para ejecutarse en llama.cpp en equipos con poca memoria. El modelo tiene 4.116.202.816 parametros y una caracteristica arquitectonica distintiva: es un modelo "looped", es decir, el usuario decide cuantas veces se ejecutan las capas intermedias en cada paso de inferencia (de 1 a 4 vueltas), lo que permite intercambiar velocidad por capacidad de computo.

El problema que resuelve es el despliegue de un modelo de razonamiento y agentes de 4B en GPU consumer de 4 GB o Macs con 8 GB. La cuantizacion `Q4_K_M` de 2,7 GB se presenta como un 71 % mas cercana al modelo original que un `Q4_K_M` estandar del mismo tamano (deriva de 0,0036 frente a 0,0124), con un rendimiento casi identico al checkpoint BF16 en llamadas a herramientas y problemas matematicos. Es relevante ahora porque permite ejecutar agentes de codigo y razonamiento en hardware de gama baja con llama.cpp, aunque requiere una rama no oficial de llama.cpp hasta que se integre el soporte de Dory.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas intermedias repetibles (looped), nativa de llama.cpp |
| Parametros totales | 4.116.202.816 (4,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens por defecto; 32.768 tokens soportados (con ~0,9 GB extra a 2 loops) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (2,7 GB) y `Q5_K_M` (3,0 GB), con imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Dory2.0 4B emplea una arquitectura transformer modificada en la que las capas centrales se ejecutan en bucle un numero configurable de veces por paso. Mediante el parametro `dory2.num_loops` se selecciona 1, 2, 3 o 4 vueltas; el valor por defecto sin configuracion son 4. Esto actua como un mecanismo de computo adaptativo en inferencia: 1 loop para maxima velocidad, 2 como ajuste recomendado, y 4 para tareas dificiles o agentes. El modelo incorpora un modo de razonamiento ("thinking") que puede desactivarse mediante `enable_thinking: false` en los kwargs de la plantilla de chat.

Las cuantizaciones GGUF han sido generadas por Me-Daniel con imatrix a partir del checkpoint BF16 oficial de NVIDIA Labs. La model card no detalla el corpus de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO; toda esa informacion figura como no disponible. La cuantizacion incluye una comparativa frente a un `Q4_K_M` generado con la herramienta estandar de llama.cpp, mostrando una reduccion de deriva del 71 % (0,0036 frente a 0,0124).

## Capacidades
- Generacion de texto y razonamiento en cadena con modo "thinking" activable o desactivable.
- Resolucion de problemas matematicos complejos (pruebas de AIME25 con hasta 94,6 puntos a 4 loops en el modelo original).
- Generacion de codigo y tareas de agente de programacion (SWE-bench Verified, Terminal-Bench).
- Soporte de tool calling / function calling y agentes multi-paso, con la salvedad de que ante solicitudes que requieren varias llamadas a herramientas a la vez tiende a emitir solo una.
- Razonamiento en ingles; no se declaran capacidades multilingues.
- Inferencia por capas repetibles (1-4 loops) como mecanismo de escalado de computo en tiempo de ejecucion.

## Casos de uso
- Asistente de matematicas en local para estudiantes: con `Q5_K_M` y 2 loops el modelo resuelve problemas de nivel olimpiada en un Mac de 16 GB, y con 4 loops gana varios puntos en AIME25.
- Agente de programacion en portatil con GPU de 4 GB: el archivo `Q4_K_M` de 2,7 GB permite ejecutar un agente que edita codigo y ejecuta herramientas en SWE-bench-like workflows con contexto corto (`-c 8192`).
- Automatizacion en terminal: con 2-3 loops y tool calling se puede construir un agente de shell (Terminal-Bench 2.1 sube de 14,5 a 30,8 con 3 loops).
- Generacion de codigo en pipelines de CI/CD: integrable como endpoint compatible (`endpoints_compatible`) servido por `llama-server` para revisiones automatizadas con thinking desactivado cuando se necesita latencia baja.
- Chat conversacional offline en Mac de 8 GB: `Q4_K_M` con 2 loops y `-c 8192` ocupa ~3,1 GB de GPU y produce ~55 tok/s en M5 Pro.
- Razonamiento de campo dificil con presupuesto mayor: con 4 loops y `-c 16384` (~3,4 GB de GPU a 2 loops calculados) se gana capacidad de razonamiento a costa de velocidad (34 tok/s en M5 Pro).
- Evaluacion de capacidad de razonamiento en investigacion: el parametro `num_loops` permite estudiar el efecto del computo de inferencia sobre benchmarks reproducibles.

## Benchmarks y rendimiento
Resultados publicados en la model card para el modelo original (BF16) segun numero de loops:

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---:|---:|---:|---:|
| AIME25 (matematicas) | 74,8 | 91,4 | 93,2 | 94,6 |
| SWE-bench Verified (agente de codigo) | 47,1 | 61,5 | 64,1 | 65,5 |
| Terminal-Bench 2.1 (agente en terminal) | 14,5 | 25,8 | 30,8 | 30,1 |

Comparativa de la cuantizacion `Q4_K_M` (2,7 GB) frente al modelo original, con 2 loops y sin muestreo aleatorio:

| Tarea | Original | Q4_K_M |
|---|---:|---:|
| Llamadas a herramientas resueltas (de 400) | 298 | 299 |
| Instrucciones exactas (de 200) | 134 | 134 |
| Matematicas hasta 8K tokens (de 200) | 189 | 189 |
| Matematicas hasta 4K tokens (de 200) | 177 | 171 |

Valores porcentuales equivalentes citados en la tarjeta: tool calls 74,8 % (Q4_K_M) frente a 74,5 % (original); instrucciones exactas 67,0 % en ambos; matematicas hasta 8K 94,5 % en ambos; matematicas hasta 4K 85,5 % frente a 88,5 %. Deriva frente al original: 0,0036 (Q4_K_M con imatrix) frente a 0,0124 (Q4_K_M estandar de llama.cpp).

## Requisitos de hardware
- `Q4_K_M` (2,7 GB): pensado para GPU de 4 GB y Macs de 8 GB. Con 2 loops y contexto de 8K ocupa ~3,1 GB de memoria GPU; con 32K ~4,0 GB (medido en M5 Pro de 48 GB).
- `Q5_K_M` (3,0 GB): recomendado para GPU de 6 GB o mas y Macs de 16 GB o mas. Con 2 loops y 8K ocupa ~3,4 GB; con 32K ~4,3 GB.
- A 4 loops: `Q4_K_M` necesita ~3,3 GB (8K) y ~4,9 GB (32K); `Q5_K_M` ~3,6 GB (8K) y ~5,1 GB (32K).
- En Mac de 8 GB el GPU dispondria de ~5,7 GB (si macOS concede los dos tercios habituales); en GPU de 4 GB el driver y el escritorio consumen parte, y CUDA puede requerir algo mas que en Mac.
- Velocidad medida en Apple M5 Pro con 48 GB y prompt de 1176 tokens: `Q4_K_M` con 1/2/3/4 loops escribe 80/55/42/34 tok/s y lee 1294/874/659/529 tok/s.
- No hay mediciones publicadas en GPU NVIDIA en esta informacion; se piden en la pestana Community.
- Despliegue: llama.cpp mediante `llama-server`. Es obligatorio compilar la rama `nemotron-academia` del fork `shan18/llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`) porque el soporte de Dory aun no esta en un release oficial (PR #32766); para NVIDIA anadir `-DGGML_CUDA=ON`. Ejemplo de arranque: `--jinja --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --override-kv "dory2.num_loops=int:2"`.
- Otras opciones de despliegue (vLLM, TGI, Ollama): no disponibles para este formato segun la informacion.

## Comparativa con modelos similares
No se proporcionan comparativas con modelos de la misma categoria en la informacion disponible. El unico punto de referencia interno es el checkpoint original BF16 (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, ~8,2 GB) y un `Q4_K_M` estandar de llama.cpp del mismo tamano sin imatrix:

| Modelo | Parametros | Contexto | Rendimiento (tool calls) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Dory2.0 4B GGUF Q4_K_M (esta) | 4,1B | 8K / 32K | 74,8 % | OpenMDW 1.1 | Hugging Face (GGUF) |
| Dory2.0 4B BF16 original | 4,1B | 8K / 32K | 74,5 % | OpenMDW 1.1 | Hugging Face |
| Q4_K_M estandar de llama.cpp | 4,1B | 8K / 32K | no disponible | OpenMDW 1.1 | generado por el usuario |

## Limitaciones y advertencias
- Soporte no oficial en llama.cpp: requiere compilar un fork y un commit concretos; cuando Dory se integre en un release oficial, el formato de los archivos GGUF podria cambiar y estas cuantizaciones necesitarian actualizacion.
- Solo ingles declarado; no apto para produccion en castellano ni otros idiomas.
- Ante peticiones que exigen varias llamadas a herramientas simultaneas, el modelo suele emitir solo una (comportamiento heredado del original).
- Presupuesto de contexto inferior en matematicas a 4K tokens: ligera caida frente al original (171 frente a 177 de 200 problemas).
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo thinking puede consumir muchos tokens en problemas dificiles, por lo que se recomienda `-c 16384` en tareas complejas.
- En GPU de 4 GB hay que limitar el contexto a 8K (`-c 8192`); la memoria CUDA puede ser ligeramente superior a la medida en Mac.
- Licencia OpenMDW 1.1: revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial; el Hub la marca como `other`.
- Un loop produce rendimiento notablemente inferior en agentes (47,1 en SWE-bench frente a 61,5 con 2 loops), por lo que no conviene reducir vueltas en cargas agénticas.
- Las mediciones de velocidad son solo en Apple M5 Pro; no hay datos de throughput en GPU NVIDIA.

## Enlaces
- Hugging Face: https://huggingface.co/Me-Daniel/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- PR de soporte de Dory en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Fork de llama.cpp con soporte Dory: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
