# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

`1bit-MONSTER/gemma-3-4b-it-loom` es un paquete de despliegue para Loom, el runtime de inferencia de la familia HRX orientado a GPUs AMD (ROCm y, en este caso, el iGPU Radeon 8060S de los APU Strix Halo). No se trata de un modelo nuevo: empaqueta el checkpoint GGUF sin modificar `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-4b-it-GGUF`, es decir, el modelo Gemma 3 4B instruction-tuned de Google en cuantizacion Q4_K_M, junto con programas `.loom` y una tarjeta `model.json` que describen como servirlo.

El interes del paquete es de infraestructura, no de modelado: demuestra como ejecutar un Gemma 3 4B cuantizado sobre un APU AMD Ryzen AI Max+ 395 mediante `loom-serve`, exponiendo una API compatible con OpenAI en `/v1/chat/completions`. El autor publica mediciones comparativas frente a llama.cpp ROCm en la misma maquina, con ganancias de decodificacion de hasta el +33 % en contexto de 2k tokens y del +38 % en agregado de 4 streams.

Ahora bien, la propia model card incluye un aviso destacado: el paquete **no supera sus propias puertas de correccion** en la version publicada (hrx-loom 0.3.0). Las pruebas `compare` y `sampling` fallan, la salida greedy diverge de la referencia de llama.cpp tras unos pocos tokens y varias sondas de logits se desvian entre 3 y 7 nats. El autor lo marca explicitamente como no apto para produccion hasta que se cierre el issue engine#3755.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), empaquetado como programa Loom sobre GGUF |
| Parametros totales | 4B (heredados de Gemma 3 4B; no se detalla en la card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32k tokens medidos en las pruebas de rendimiento (limite nativo de Gemma 3 4B: no disponible en la card) |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT (la del paquete; el modelo base Gemma 3 se rige por los terminos de Google) |
| Formato de pesos | GGUF (`gemma-3-4b-it-Q4_K_M.gguf`) envuelto en paquete `.loom` con `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 4B instruction-tuned de Google, un transformer decoder-only con atencion por ventanas deslizantes y capas globales. El paquete no modifica pesos ni entrena nada: toma el GGUF oficial de `ggml-org` y genera artefactos Loom (programas `.loom` y metadatos) para su ejecucion en el runtime HRX sobre AMD.

El detalle tecnico relevante esta en el runtime, no en el modelo. La card documenta dos defectos conocidos en la implementacion de Loom: primero, el escalado RoPE lineal de Gemma 3 en las capas globales (factor 8.0) se ignoraba, corregido en loom-skills#3; segundo, tras esa correccion persiste un error residual en la pasada forward que se esta aislando por biseccion capa a capa. Como consecuencia, la salida greedy no reproduce la referencia de llama.cpp y las cifras de prefill por encima de 1k tokens estan degradadas por el mismo defecto (-3 % a 8k, -39 % a 32k). No hay informacion sobre datos de entrenamiento, RLHF o DPO en la card, ya que el paquete no entrena.

## Capacidades

Las capacidades son las del Gemma 3 4B instruction-tuned subyacente, sujetas al aviso de correccion del runtime:

- Generacion de texto conversacional multi-turno con plantilla de chat instruction-tuned.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas a nivel de un modelo de 4B (sin datos especificos en la card).
- Capacidades multilingues de Gemma 3 (idiomas exactos no disponibles en la card).
- Servidor HTTP con API compatible OpenAI (`/v1/chat/completions`).
- Soporte de multiples streams concurrentes (probado con 4 peticiones en paralelo).
- Capacidad de vision y tool calling de Gemma 3 4B it: no confirmadas en este paquete; la card no las documenta.
- Decodificacion especulativa: no disponible para este modelo (sin cabeza MTP en el GGUF ni drafter compatible).

## Casos de uso

- Evaluacion de runtimes AMD: comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina para medir el estado de madurez del runtime en gfx1151. Es el uso principal que documenta el autor.
- Despliegue local en APU Strix Halo: servir un Gemma 3 4B Q4_K_M en un Ryzen AI Max+ 395 sin GPU dedicada, usando `loom-serve` con `--pool_backing=fixed` para reservar memoria por adelantado.
- Prototipado de APIs compatibles OpenAI: validar clientes y pipelines que esperan `/v1/chat/completions` contra un backend local antes de migrar a produccion.
- Pruebas de concurrencia: el paquete mide 4 streams agregados (271,3 tok/s frente a 196,0 de llama.cpp), util para dimensionar servicios multi-usuario en hardware integrado.
- Benchmarking de prefill con documentos largos: util para estudiar el comportamiento del runtime con prompts de 1k a 32k tokens, aunque hoy las cifras por encima de 1k estan afectadas por el defecto conocido.
- Referencia de empaquetado Loom: sirve como ejemplo de como convertir un GGUF en un paquete `.loom` reproducible con `loom-fetch` y `loom-skills`.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, mismas prompts y misma sesion, medianas de 1 sesion:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | % de roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 71,7 | 74,7 | +4 % | 91,8 | 81 % |
| Decode tok/s, contexto 2k | 52,8 | 70,0 | +33 % | 86,2 | 81 % |
| Decode tok/s, contexto 32k | 47,2 | 60,0 | +27 % | 69,9 | 86 % |
| Prefill tok/s, documento 1k | 1910,1 | 2124,1 | +11 % | 6680,3 | 32 % |
| Prefill tok/s, documento 2k | 1786,0 | 2096,5 | +17 % | 6541,4 | 32 % |
| Prefill tok/s, documento 8k | 1784,1 | 1723,7 | -3 % | 6418,2 | 27 % |
| Prefill tok/s, documento 16k | 1693,7 | 1418,9 | -16 % | 6267,7 | 23 % |
| Prefill tok/s, documento 32k | 1632,4 | 1001,2 | -39 % | 5986,9 | 17 % |
| 4 streams, decode agregado | 196,0 | 271,3 | +38 % | 349,2 | 78 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

Advertencia del autor: las filas de prefill por encima de 1k pierden frente a llama.cpp por el defecto de RoPE, por lo que la tabla no mide lo que el paquete puede llegar a hacer. La roofline se calcula a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un Gemma 3 4B en Q4_K_M ronda los 2,5-3 GB de pesos, pero la card no publica la cifra de memoria total del preset.
- GPU objetivo: AMD Radeon 8060S (gfx1151) integrada en el APU Ryzen AI Max+ 395 "Strix Halo"; es el unico hardware validado en la card.
- GPU dedicadas (A100, H100, RTX 4090): no probadas en esta card; el paquete esta orientado a ROCm sobre AMD.
- Cabe en GPU de consumo: si, en el iGPU Strix Halo; tambien deberia caber en GPUs de consumo con 4-6 GB de VRAM, aunque no hay mediciones.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve --model=... --device=amdgpu://` para servir. Alternativa recomendada por el propio autor mientras no se cierre #3755: usar el GGUF con llama.cpp.
- Latencia y throughput: ver tabla de benchmarks (74,7 tok/s decode corto, 271,3 tok/s agregados en 4 streams). Mediciones de una sola sesion, sin barrido de tuning.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| gemma-3-4b-it-loom (este) | 4B | hasta 32k medidos | Paquete `.loom` sobre GGUF Q4_K_M | MIT (paquete) | Runtime Loom sobre AMD Strix Halo |
| ggml-org/gemma-3-4b-it-GGUF | 4B | hasta 32k medidos | GGUF | Terminos Gemma 3 | Referencia llama.cpp, mismo checkpoint |
| Gemma 3 4B it (original) | 4B | no disponible en la card | safetensors | Terminos Gemma 3 | Pesos oficiales de Google |

La comparativa relevante es de runtime, no de modelo: el checkpoint es identico al de `ggml-org` y las diferencias medidas son de implementacion (Loom frente a llama.cpp ROCm). No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Limitaciones y advertencias

- **No apto para produccion**: la card lo declara explicitamente; `compare` y `sampling` fallan sus puertas de correccion en la version 0.3.0.
- Divergencia de la pasada forward: la salida greedy se separa de la referencia de llama.cpp tras unos pocos tokens; 8 de 13 sondas de logits se desvian entre 3 y 7 nats.
- Defecto de RoPE: el escalado lineal (factor 8.0) en capas globales se ignoraba; corregido en loom-skills#3 pero con error residual en biseccion.
- Prefill degradado en contextos largos: -39 % frente a llama.cpp a 32k tokens por el mismo defecto.
- Cobertura de pruebas incompleta: `logits` y `kernel_tests` no tienen evidencia en esta build.
- Mediciones fragiles: medianas de una sola sesion, sin barrido de tuning, argumentos de llama.cpp no registrados y build ROCm sin anotar; los margenes de +-3 % se consideran empate.
- Licencia: el paquete es MIT, pero el modelo base Gemma 3 se rige por los terminos de uso de Google; verificar restricciones comerciales antes de desplegar.
- Sesgos y alucinaciones: propios de Gemma 3 4B; no documentados en la card.
- Idiomas soportados: no disponibles en la card.
- Recomendacion del autor: usar el GGUF con llama.cpp hasta que se cierre engine#3755.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Issue de seguimiento: https://github.com/1bit-MONSTER/engine/issues/3755
- Repositorio del sistema HRX: https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
