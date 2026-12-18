# loom-draft/Hcompany-Holo-3.1-35B-A3B-loom

## Resumen

Holo-3.1-35B-A3B-loom es un paquete de inferencia para el runtime Loom de AMD (ROCm/hrx-system), no un modelo nuevo. Empaqueta el checkpoint GGUF sin modificar `Hcompany/Holo-3.1-35B-A3B-GGUF` en su cuantizacion `q4_k_m.gguf` como programas `.loom` y una tarjeta `model.json`, generados automaticamente con la herramienta `loom-port` (sin intervencion de un LLM en el proceso). El autor del paquete es el usuario `loom-draft`, y el modelo base pertenece a Hcompany.

El modelo subyacente es un Mixture-of-Experts de 35.000 millones de parametros totales con 3.000 millones activos (denominacion A3B), con capacidad de entrada de imagen segun el pipeline `image-text-to-text` declarado en Hugging Face. Sin embargo, el runtime Loom no soporta entrada de imagen: la propia model card del paquete indica "not supported by Loom (the upstream model has it)". El paquete esta orientado a ejecutar el modelo en GPU AMD Strix Halo con el servidor `loom-serve`, ofreciendo una API compatible con OpenAI `/v1/chat/completions`.

Es relevante porque documenta una alternativa de runtime (Loom) frente a llama.cpp ROCm sobre el mismo GGUF, con mediciones publicadas en hardware Strix Halo a 85 W. El paquete es un draft: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun denominacion A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base `Hcompany/Holo-3.1-35B-A3B-GGUF` es un transformer Mixture-of-Experts con 35B parametros totales y 3B activos por token, distribuido en GGUF cuantizado Q4_K_M. Los detalles de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO) no estan disponibles en la informacion proporcionada.

El paquete de `loom-draft` no modifica los pesos: genera programas `.loom` y una tarjeta `model.json` con `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`), con backports de runtime propios. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (pool de memoria fijado por adelantado). El preset fija `max_tokens` a 4.096 y una concurrencia de 1 peticion.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Entrada de imagen: el modelo base la soporta (pipeline `image-text-to-text`), pero Loom no la implementa en este paquete.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto).
- Concurrencia: 1 peticion concurrente en el preset.
- Salida maxima: 4.096 tokens por peticion.
- Idiomas: no disponible.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` con 40.960 tokens de contexto, adecuado para asistentes conversacionales de sesion larga en hardware de escritorio con GPU integrada AMD.
- Procesamiento de documentos extensos en local: con 40.960 tokens de contexto y un prefill medido de 1.182 tok/s a 32k tokens, es viable resumir o consultar documentos largos sin salir del equipo.
- Sustitucion de llama.cpp ROCm en entornos AMD: el paquete sirve el mismo GGUF que llama.cpp con un rendimiento de prefill entre +3 % y +19 % segun tamano de documento, lo que interesa a quien quiera probar el runtime Loom sin reempaquetar pesos.
- Evaluacion comparativa de runtimes: al existir mediciones pareadas Loom vs llama.cpp sobre el mismo GGUF y runner, sirve como banco de pruebas para estudiar el impacto del runtime en throughput de decodificacion y prefill.
- Prototipado de pipelines de inferencia con Lemonade: la instalacion se hace con `lemonade pull`, integrandolo en el flujo de Lemonade como servidor local compatible con OpenAI.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete y del modelo base permite uso comercial sin restricciones de atribucion no comercial.

## Benchmarks y rendimiento

Mediciones del paquete en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, mismo runner y mismos prompts. Margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 71,6 | +1 % |
| Decode tok/s, contexto 2k | 69,1 | -1 % |
| Decode tok/s, contexto 32k | 51,2 | -11 % |
| Prefill tok/s, documento 1k | 1420,5 | +6 % |
| Prefill tok/s, documento 2k | 1653,9 | +19 % |
| Prefill tok/s, documento 8k | 1695,4 | +18 % |
| Prefill tok/s, documento 16k | 1462,8 | +11 % |
| Prefill tok/s, documento 32k | 1182,1 | +3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (cada sesion, mediana de sus muestras: 4 muestras para decode_2k, una para el resto). Loom con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Sin barrido de ajuste en ninguno de los dos motores. Roofline no calculado. Mediciones del 2026-12-17 en runner X2-LA03-S03-D07.

Correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence"; la puerta `kl` aparece truncada en la model card, sin resultado legible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 35B en Q4_K_M, lo que en la practica exige del orden de 20 GB o mas de memoria de GPU, aunque el dato no figura en la informacion proporcionada.
- GPU objetivo: AMD Strix Halo (GPU integrada de la familia Ryzen AI Max), con ROCm. Mediciones realizadas en runners DevLab Dispatch a 85 W de limite de potencia.
- Compatibilidad con GPU consumer: no disponible; el paquete esta pensado para el backend `amdgpu://` de Loom, no para CUDA.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque este paquete draft requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel), o Lemonade mediante `lemonade pull loom-draft/Hcompany-Holo-3.1-35B-A3B-loom`. Tambien es posible usar llama.cpp ROCm con el GGUF original.
- Latencia y throughput: decode de 51,2 a 71,6 tok/s segun contexto; prefill de 1.182 a 1.695 tok/s segun tamano de documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-3.1-35B-A3B-loom (este paquete) | 35B totales / 3B activos | 40.960 tokens | Loom (AMD ROCm) | MIT | Hugging Face, draft |
| Hcompany/Holo-3.1-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | llama.cpp, Loom | MIT | Hugging Face |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | llama.cpp | MIT (runtime) | GitHub |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete draft: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden` y `compare` figuran como "no evidence", y la puerta `kl` esta truncada en la model card. No hay garantia publicada de que la salida coincida con la de llama.cpp.
- Entrada de imagen no soportada por Loom, aunque el modelo base si la tiene.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Rendimiento de decode inferior a llama.cpp en contexto largo (-11 % a 32k tokens).
- Tool calling y modo thinking sin determinar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia MIT: permite uso comercial sin restricciones no comerciales, pero conviene verificar la licencia del modelo base por separado.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos en f32; no hay medicion publicada de esa degradacion en este paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Hcompany-Holo-3.1-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50106259250

Los resultados de busqueda web sobre "Loom" corresponden a la herramienta de grabacion de pantalla y a la marca de ropa homonimas, no al runtime de AMD; se descartan por no ser relevantes.
