# loom-draft/lmstudio-community-gemma-3-4b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-4b-it-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `gemma-3-4b-it-Q4_K_M.gguf` de `lmstudio-community/gemma-3-4b-it-GGUF`. No es un modelo nuevo ni un fine-tune: es una conversión de formato que genera programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`, pensada para ejecutar Gemma 3 4B Instruct en GPUs AMD Strix Halo (APUs con memoria unificada) con el servidor `loom-serve` y una API compatible con OpenAI.

El modelo subyacente es Gemma 3 4B Instruct de Google, un transformer decoder-only de aproximadamente 4.000 millones de parametros con ventana de contexto de 40.960 tokens en esta configuracion. La relevancia de este paquete es de infraestructura: ofrece una alternativa a llama.cpp ROCm en hardware AMD, con mediciones publicadas de decode y prefill en Strix Halo a 85 W. Es un borrador (draft runtime) con soporte limitado: no sirve tool calling, no soporta entrada de imagen en Loom y no incluye decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, modelo base de Google) |
| Parametros totales | ~4.000 millones (modelo base Gemma 3 4B; no se detalla en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); el modelo base Gemma 3 tiene su propia licencia Gemma |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: toma el GGUF `gemma-3-4b-it-Q4_K_M.gguf` de `lmstudio-community/gemma-3-4b-it-GGUF` y lo compila a programas `.loom` con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del runtime. El modelo subyacente es un transformer decoder-only de la familia Gemma 3 de Google, cuantizado a Q4_K_M (4 bits con mezcla de precision en capas selectivas). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base Gemma 3 4B IT, no a este paquete.

La innovacion tecnica relevante esta en el runtime, no en el modelo: Loom ejecuta kernels generados especificamente para AMD (ROCm) con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El paquete es un draft: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde el mismo commit de `loom-port`.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas del modelo base Gemma 3 (no se detalla la lista en la ficha).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion, con hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Tool calling: no disponible en este paquete (marcado como "not applicable").
- Modo de razonamiento / thinking: no disponible en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 original si la soporta.
- Entrada/salida de audio: no determinada.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Casos de uso

- Chat local en APU AMD Strix Halo: el paquete esta optimizado para ejecutarse en GPUs integradas con memoria unificada a 85 W, con 70,9 tok/s de decode en prompt corto, lo que permite un asistente conversacional interactivo sin GPU dedicada.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con OpenAI a `loom-serve` en `127.0.0.1:8080` sin cambiar codigo de aplicacion.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir o extraer informacion de documentos de hasta ~32k tokens, con prefill medido de 1.541,4 tok/s en documentos de 32k.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye metodologia y datos brutos (`info.json`) para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, util para decidir el motor de inferencia en produccion.
- Inferencia en entornos con restricciones de memoria: la cuantizacion Q4_K_M reduce el peso del modelo a ~2-3 GB, lo que permite cargarlo en equipos con poca VRAM o memoria unificada compartida con el sistema.
- Base para desarrollos sobre el ecosistema Loom: el paquete sirve como referencia para portar otros GGUF a `.loom` con `loom-port` y validar el flujo `loom-fetch` / `loom-serve`.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S02-D04, Linux, limite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,9 | -1 % |
| Decode tok/s, contexto 2k | 67,2 | +1 % |
| Decode tok/s, contexto 32k | 56,5 | +2 % |
| Prefill tok/s, documento 1k | 1.662,5 | -15 % |
| Prefill tok/s, documento 2k | 1.745,2 | -15 % |
| Prefill tok/s, documento 8k | 1.709,6 | -21 % |
| Prefill tok/s, documento 16k | 1.660,6 | -23 % |
| Prefill tok/s, documento 32k | 1.541,4 | -24 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 6 sesiones; sin drafting en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Los margenes dentro de ±3 % se consideran empate. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2,5-3 GB para el GGUF Q4_K_M (4B parametros a 4 bits); en Strix Halo se usa memoria unificada de la APU.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada); el paquete esta construido contra ROCm/hrx-system.
- GPU consumer: no se documenta soporte en GPUs NVIDIA ni en Radeon discretas; el paquete es especifico para Loom sobre AMD.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` mientras no haya release con esa revision) o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-3-4b-it-loom`), aunque la ficha advierte que Lemonade 0.3.0 no puede servirlo todavia.
- Throughput estimado: 70,9 tok/s decode en prompt corto, 56,5 tok/s a 32k de contexto, 1.541-1.745 tok/s de prefill segun longitud del documento, a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 3 4B IT Q4_K_M en Loom) | ~4B | 40.960 | `.loom` + GGUF | MIT (paquete) | Solo AMD/ROCm, draft runtime, sin vision ni tool calling en Loom |
| `lmstudio-community/gemma-3-4b-it-GGUF` | ~4B | 40.960 (segun modelo base) | GGUF | Licencia Gemma | Mismo checkpoint sin empaquetar; ejecutable en llama.cpp, Ollama, LM Studio |
| Gemma 3 4B IT original (Google) | ~4B | no disponible en esta ficha | safetensors | Licencia Gemma | Modelo base con soporte de vision; requiere framework estandar |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | ~4B | 65.536 configurado en el benchmark | GGUF | MIT (llama.cpp) | Referencia de rendimiento: +15-24 % en prefill, empate en decode |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit indicado.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la ficha, por lo que no hay validacion publicada de que la salida coincida con la de llama.cpp.
- Sin tool calling ni modo de razonamiento en Loom, aunque el modelo base pueda soportarlos en otros runtimes.
- Sin soporte de entrada de imagen en Loom, pese a que Gemma 3 original si la ofrece.
- Concurrencia limitada a 1 peticion simultanea.
- Licencia: el paquete es MIT, pero el modelo base Gemma 3 se rige por la licencia Gemma de Google; hay que revisar sus terminos para uso comercial.
- Idiomas soportados no documentados en la ficha; el comportamiento multilingue depende del modelo base.
- Riesgo de alucinacion propio de un modelo de 4B cuantizado a 4 bits; no hay evaluaciones de calidad publicadas para este empaquetado.
- Rendimiento inferior a llama.cpp en prefill (hasta -24 % en documentos de 32k), aunque ligeramente superior en decode con contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-3-4b-it-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50146722448
