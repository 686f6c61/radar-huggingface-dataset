# loom-draft/lmstudio-community-gemma-4-E4B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E4B-it-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF cuantizado `gemma-4-E4B-it-Q4_K_M.gguf` del modelo Gemma 4 E4B instruction-tuned, publicado originalmente por `lmstudio-community`. No es un modelo nuevo ni un fine-tune: el propio autor indica que los programas `.loom` y el `model.json` se generan con la herramienta `loom-port` a partir del GGUF sin modificar, "sin LLM en el bucle". El repositorio ocupa 0,1 GB y está etiquetado para hardware AMD Strix Halo (APUs con GPU integrada RDNA 3.5).

Su relevancia es de infraestructura más que de modelado: demuestra que un checkpoint GGUF de un modelo de ~4B puede servirse sobre ROCm mediante un backend alternativo a llama.cpp con un rendimiento de decodificación ligeramente superior en contextos largos. Los benchmarks publicados en la model card muestran 61,2 tok/s en decodificación con prompt corto (+5 % frente al mejor llama.cpp) y 47,3 tok/s a 32k de contexto (+11 %), aunque el prefill es entre un 2 % y un 27 % más lento según la longitud del documento.

Es un paquete en estado de borrador ("draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (la nomenclatura E4B sugiere ~4B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Tamano del repositorio | 0,1 GB |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (ROCm) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Gemma 4 E4B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que sí se detalla es la capa de despliegue: el paquete contiene kernels generados por `loom-port` (commit `85a695125d`) compilados contra `ROCm/hrx-system` (`cffb8e5e85`) con backports del runtime, y un preset de memoria con `--pool_backing=fixed` que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica.

El rendimiento se mide con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda fuera de juego (marcada como no aplicable). El paquete no incluye evidencia de validación de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence".

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la model card; no confirmado.
- Razonamiento / modo thinking: estado "not determined"; no confirmado.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene).
- Entrada o salida de audio: no soportada por Loom (el modelo upstream sí la tiene).
- Muestreo: estado "not determined".
- Concurrencia limitada a 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint compatible con OpenAI, adecuado para prototipos de chat en local sin GPU discreta.
- Evaluacion de backends alternativos a llama.cpp: util para equipos que quieran medir el rendimiento de Loom frente a `llamacpp-rocm` con el mismo GGUF y las mismas condiciones, ya que la model card documenta la metodologia completa (mediana de 3 sesiones, mismo runner DevLab, mismos prompts).
- Procesamiento de documentos de hasta 32k tokens: el modelo mantiene 47,3 tok/s de decodificacion tras un contexto de ~32k, lo que permite resumir o extraer informacion de documentos largos en una sola peticion.
- Desarrollo de kernels y compiladores para ROCm: el paquete sirve como caso de prueba real de `loom-port` y de los backports del runtime sobre un modelo de ~4B cuantizado en Q4_K_M.
- Integracion via Lemonade: una vez que una release de `hrx-loom` incluya el commit requerido, el flujo `lemonade pull` simplifica el despliegue en entornos de desarrollo.
- Banco de pruebas de cuantizacion Q4_K_M: permite comparar la calidad y la velocidad de un GGUF Q4_K_M servido por Loom frente a otras cuantizaciones del mismo modelo base en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, runner y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 61,2 | +5 % |
| Decode tok/s, contexto 2k | 59,0 | +7 % |
| Decode tok/s, contexto 32k | 47,3 | +11 % |
| Prefill tok/s, documento 1k | 2548,5 | -6 % |
| Prefill tok/s, documento 2k | 2648,9 | -2 % |
| Prefill tok/s, documento 8k | 2622,9 | -7 % |
| Prefill tok/s, documento 16k | 2050,5 | -17 % |
| Prefill tok/s, documento 32k | 1490,1 | -27 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; sin tuning en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medido el 2026-12-20 en el runner `X2-LA03-S01-D03`. Un margen dentro de ±3 % se considera empate. No hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con GPU integrada RDNA 3.5), servida via `--device=amdgpu://`.
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB y el GGUF es Q4_K_M de un modelo de ~4B, por lo que el peso de los pesos es del orden de unos pocos GB, aunque el dato exacto no aparece en la informacion.
- GPU recomendadas: Strix Halo (DevLab Dispatch runners); no se documentan resultados en A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel), o Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-4-E4B-it-loom`) cuando la release de `hrx-loom` incluya el commit.
- Latencia y throughput: 61,2 tok/s de decode con prompt corto y 47,3 tok/s a 32k; prefill entre 1490 y 2649 tok/s según longitud del documento, a 85 W.
- Concurrencia: 1 peticion simultanea; el modo de 4 streams no se midió.
- Ajuste de memoria: `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Aspecto | Gemma 4 E4B it (via Loom, Q4_K_M) | Gemma 4 E4B it (via llama.cpp ROCm) | Gemma 4 E4B it (via llama.cpp Vulkan) |
|---|---|---|---|
| Parametros | ~4B (no confirmado) | ~4B (no confirmado) | ~4B (no confirmado) |
| Contexto | 40.960 tokens | 65.536 tokens configurados (`-c 65536`) | no disponible |
| Decode, prompt corto | 61,2 tok/s | referencia (+5 % peor que Loom) | no disponible |
| Decode, 32k | 47,3 tok/s | referencia (+11 % peor que Loom) | no disponible |
| Prefill, 32k | 1490,1 tok/s | referencia (-27 % mejor que Loom) | no disponible |
| Licencia | MIT | MIT | MIT |
| Disponibilidad | paquete `.loom` en HF, runtime en borrador | binario estable `llamacpp-rocm/b1412` | backend Vulkan de llama.cpp |

No se dispone de comparativas frente a otros modelos de la misma categoria (por ejemplo, otros modelos de ~4B cuantizados en Q4_K_M) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron contra un commit concreto de `loom-port` y las releases publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía; hay que compilar `loom-serve` manualmente.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay garantia documentada de que la salida coincida con la referencia de llama.cpp.
- Multimodalidad deshabilitada: el modelo upstream soporta imagen y audio, pero Loom no; cualquier caso de uso multimodal queda fuera.
- Concurrencia de 1 peticion: no apto para servir cargas concurrentes sin escalado horizontal.
- Contexto efectivo limitado a 40.960 tokens por peticion, por debajo de los 65.536 configurados en la comparativa de llama.cpp.
- Prefill mas lento que llama.cpp en documentos largos (hasta un 27 % peor a 32k), lo que penaliza cargas con prompts muy extensos.
- Tool calling y modo de razonamiento sin determinar; no asumir su disponibilidad en produccion.
- Hardware muy especifico: los datos de rendimiento solo cubren Strix Halo a 85 W; no hay mediciones en GPU discretas.
- Sesgos y alucinaciones del modelo base: no documentados en la informacion proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar los terminos del modelo base Gemma 4 antes de uso comercial, ya que la informacion disponible no los detalla.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-4-E4B-it-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50581709876
