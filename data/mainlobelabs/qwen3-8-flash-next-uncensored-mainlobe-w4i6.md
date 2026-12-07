# mainlobelabs/Qwen3.8-Flash-Next-Uncensored-mainlobe-W4I6

## Resumen
Qwen3.8-Flash-Next-Uncensored-mainlobe-W4I6 es un contenedor de inferencia cuantizado de un solo archivo (`.rad`, 121,4 GB) del modelo `orcarouter/Qwen3.8-Flash-Next-Uncensored`, que a su vez es la version abliterada de `Qwen/Qwen3.8-Flash-Next`. Lo publica el usuario mainlobelabs y esta pensado exclusivamente para el motor Radiance (fork `mainlobe-rdna`) sobre GPUs AMD RDNA4 (gfx1201), no para transformers, vLLM, SGLang ni llama.cpp.

El modelo subyacente es un transformer MoE de 125B parametros totales y aproximadamente 6B activos, con atencion QSA, capas Gated DeltaNet, hiperconexiones y una capa MTP usada como drafter de decodificacion especulativa. La cuantizacion es mixta: expertos enrutados en GPTQ 4 bits, proyecciones de atencion y Gated DeltaNet en GPTQ INT6 servidas como W6A8, y el resto del tronco en int8 o FP8 segun el tensor.

Su relevancia es doble: por un lado demuestra un pipeline de cuantizacion agresiva con calibracion sobre trafico real (4,4M tokens prellenados) para servir un MoE de 125B en dos GPUs de 32 GB; por otro, al derivar de una version abliterada, elimina por completo el comportamiento de rechazo, lo que lo hace inadecuado para despliegues sin filtros externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, Gated DeltaNet, hiperconexiones y capa MTP |
| Parametros totales | 125B |
| Parametros activos | Aproximadamente 6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits (expertos), GPTQ INT6 W6A8 (atencion y Gated DeltaNet), int8 grupo 128, FP8 E4M3, 2 bits (cabeza draft MTP), bf16 (26 expertos protegidos y vision tower) |
| Idiomas soportados | en |
| Licencia | qwen-community-1.0 (declarada como "other" en la model card) |
| Formato de pesos | Contenedor Radiance `.rad` de un solo archivo (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
La arquitectura base es un MoE de 125B con unos 6B parametros activos por token, 48 capas y 512 expertos enrutados por capa, complementado con expertos compartidos. Incorpora atencion QSA (q/gate y salida cuantizados en INT6), capas Gated DeltaNet, matrices de mezcla de hiperconexion y una capa MTP (multi-token prediction) que se reutiliza como drafter para decodificacion especulativa. El vision tower se conserva en bf16.

El proceso de cuantizacion es el elemento diferencial: los expertos enrutados usan GPTQ de 4 bits con codebook no lineal de 16 niveles, escala E4M3 por cada 64 entradas y transformada de Walsh-Hadamard de 128 puntos. La calibracion se realizo con matrices de Gram capturadas sobre 4,4M tokens prellenados en 5.136 peticiones (27 % agentico, 23 % chat, 23 % codigo, 12 % documentos largos, 12 % multilingue, 4 % prompts de region de rechazo), usando datasets publicos como SWE-rebench OpenHands, hermes-function-calling-v1, ToolACE, commitpackft, ultrachat_200k, oasst2, NuminaMath-CoT, PG-19, aya_dataset, Wikipedia, hh-rlhf y BeaverTails. No se detalla el entrenamiento original del modelo base Qwen, solo su procedencia.

## Capacidades
- Generacion de texto y razonamiento multi-paso, con soporte de modo thinking segun la model card del base.
- Generacion de codigo y trayectorias agenticas (el dataset de calibracion incluye SWE-rebench y tool calling).
- Function calling y tool use, segun los datasets de calibracion (hermes-function-calling-v1, ToolACE).
- Procesamiento de imagen y video mediante el vision tower bf16 incluido (pipeline image-text-to-text), aunque el autor indica que no lo evaluo.
- Decodificacion especulativa mediante la cabeza MTP integrada en el contenedor.
- Modelo abliterado: no rechaza peticiones daninas (0 rechazos en 400 prompts de prueba segun el autor).
- Capacidades multilingues limitadas: la model card solo declara ingles, aunque la calibracion incluyo datos multilingues.

## Casos de uso
- Servicio de inferencia en hardware AMD RDNA4: es el escenario para el que fue construido y medido, con dos Radeon AI PRO R9700 y tensor parallelism 2, lo que permite desplegar un MoE de 125B en 64 GB de VRAM mas memoria host.
- Investigacion sobre cuantizacion extrema: el contenedor y su recipe permiten reproducir y estudiar el impacto de GPTQ 4 bits en expertos con codebook no lineal y transformada de Walsh-Hadamard sobre la calidad del modelo.
- Generacion de codigo en pipelines internos: la calibracion con trayectorias OpenHands y commitpackft sugiere utilidad en tareas de reparacion y completado de codigo, siempre con revision humana.
- Agentes con tool calling: el modelo base y la calibracion con hermes-function-calling y ToolACE lo orientan a flujos de llamadas a funciones, adecuado para prototipos de agentes en entornos controlados.
- Procesamiento de documentos largos: la calibracion incluye un 12 % de documentos largos y el modelo conserva el vision tower, lo que permite experimentar con entrada multimodal, aunque el autor no lo evaluo.
- Estudios de seguridad y red teaming: al ser un modelo sin rechazo, sirve como objeto de analisis para medir comportamientos daninos en entornos aislados y disenar filtros externos.
- Benchmarking de motores: es la linea base del estudio Qwen4 de mainlobe-model-benchmark, util para comparar motores de inferencia sobre RDNA4.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que el modelo rechazo 0 de 400 prompts daninos en pruebas del autor y que sirvio trafico propio entre el 25 de octubre y el 5 de diciembre de 2026, sin cifras de latencia o throughput.

## Requisitos de hardware
- VRAM: el contenedor ocupa 121,4 GB en disco; parte de los pesos reside en memoria host. Se necesita un pool de expertos de 22 GiB en RAM, la tabla n-gram de 47,7 GiB, el vision tower y hasta 24 GiB de cache de prefijos, por lo que el autor recomienda unos 100 GiB de RAM libre.
- GPU: probado con 2x AMD Radeon AI PRO R9700 (RDNA4, gfx1201, 32 GB cada una) y tensor parallelism 2.
- No cabe en GPUs de consumo convencionales; requiere hardware AMD RDNA4 con soporte de ROCm 10.1 en el driver amdgpu.
- Despliegue: exclusivamente mediante el motor Radiance (fork mainlobe-rdna, tag `qwen3.8-fn-2026-11`), construido con Docker BuildKit y clang de ROCm. No carga en transformers, vLLM, SGLang ni llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-mainlobe-W4I6 | 125B (6B activos) | no disponible | Radiance `.rad` | qwen-community-1.0 | Solo motor Radiance, RDNA4 |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 125B (6B activos) | no disponible | bf16 | qwen-community-1.0 | transformers, vLLM, SGLang, llama.cpp |
| Qwen/Qwen3.8-Flash-Next | 125B (6B activos) | no disponible | bf16 | qwen-community-1.0 | Ecosistema estandar |
| mainlobelabs/Qwen4-35B-A3B-Uncensored-mainlobe-W5 | 35B (3B activos) | no disponible | Radiance | no disponible | Motor Radiance |

## Limitaciones y advertencias
- Modelo abliterado: el autor confirma 0 rechazos en 400 prompts daninos; no debe desplegarse sin filtros externos y su uso comercial puede incumplir politicas de la licencia qwen-community-1.0.
- Solo funciona con el motor Radiance y el tag concreto del fork; no es portable a stacks estandar, lo que limita su mantenimiento y reproduce solo el entorno del autor.
- La model card declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- El vision tower se incluye pero no fue evaluado, por lo que las capacidades multimodales no estan garantizadas.
- Riesgo de alucinacion y degradacion por la cuantizacion agresiva (4 bits en expertos, 2 bits en la cabeza draft), sin benchmarks publicados que lo cuantifiquen.
- Requiere hardware AMD RDNA4 y ROCm 10.1; no hay soporte para NVIDIA ni para GPUs de consumo.
- La licencia aparece como "other" con nombre qwen-community-1.0; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo base tiene un unico tag de fecha y su contexto maximo no se documenta en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/mainlobelabs/Qwen3.8-Flash-Next-Uncensored-mainlobe-W4I6
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Fork del motor: https://github.com/mainlobelabs/mainlobe-rdna
- Suite de benchmarks: https://github.com/mainlobelabs/mainlobe-model-benchmark
- Modelo sucesor citado: https://huggingface.co/mainlobelabs/Qwen4-35B-A3B-Uncensored-mainlobe-W5
