# loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom

## Resumen

`loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado de cero. Empaqueta el checkpoint GGUF `j4n4_Flux-35B-A3B-CyberAgent-Q4_K_M.gguf` de Bartowski (un modelo de 35B parametros totales con arquitectura MoE, ~3B activos segun el nombre A3B) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port`.

El objetivo del paquete es servir ese GGUF concreto en GPUs AMD mediante el stack `hrx-system`/`loom-serve` (y Lemonade como cliente), ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada: es un artefacto experimental (etiquetado como "draft runtime") que demuestra la viabilidad de ejecutar modelos MoE grandes en hardware Strix Halo, con mejoras de decodificacion frente a llama.cpp ROCm pero con penalizacion severa en prefill.

El modelo base es un fine-tune comunitario de tipo "CyberAgent" sobre una base Flux de 35B; la model card no detalla el origen de los pesos ni los datos de entrenamiento. El paquete esta publicado bajo licencia MIT y tiene un uso muy limitado (85 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el nombre del checkpoint: 35B totales, A3B activos; detalles no disponibles) |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | ~3B (según el sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (configuracion del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card de este repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base. Por el nombre del checkpoint (`Flux-35B-A3B-CyberAgent`) se infiere una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, afinada por el usuario CyberAgent sobre una base denominada Flux. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo.

Lo que si documenta el repositorio es la capa de despliegue: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (`cffb8e5e85`), sin intervencion de un LLM en el bucle de generacion. El runtime usa espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria fijo (`--pool_backing=fixed`). No se aplica decodificacion especulativa: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens (limite `max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene, segun la model card).
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` y consumirlo desde Lemonade o cualquier cliente HTTP, sin depender de CUDA.
- Evaluacion de rendimiento de runtimes alternativos: util para comparar Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con metricas de decode y prefill ya publicadas.
- Prototipado de asistentes con contexto largo: los 40.960 tokens permiten procesar documentos extensos en una sola peticion, aunque el throughput de prefill (~255-260 tok/s) limita la latencia inicial.
- Despliegue en entornos con restricciones de VRAM: la cuantizacion Q4_K_M de un MoE de 35B con ~3B activos reduce el coste de memoria y computo por token, adecuado para hardware de consumo de gama alta.
- Integracion en pipelines de investigacion sobre MoE: permite medir el comportamiento de un MoE fine-tuneado en tareas de generacion de texto y comparar calidad frente al checkpoint original en llama.cpp.
- Base para pruebas de regresion de kernels: el propio repositorio define gates (`kernel_tests`, `golden`, `compare`, `kl`) que pueden usarse como plantilla para validar la fidelidad numerica de un runtime frente a llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de rendimiento del runtime en AMD Strix Halo (limite de 85 W), comparadas con llama.cpp ROCm `llamacpp-rocm/b1412`:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,8 | +8 % |
| Decode tok/s, contexto 2k | 47,1 | +8 % |
| Decode tok/s, contexto 32k | 46,6 | +14 % |
| Prefill tok/s, documento 1k | 255,5 | -76 % |
| Prefill tok/s, documento 2k | 256,8 | -77 % |
| Prefill tok/s, documento 8k | 255,3 | -78 % |
| Prefill tok/s, documento 16k | 260,3 | -77 % |
| Prefill tok/s, documento 32k | 260,1 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Metodologia: mediana de 3 sesiones, mismo GGUF, mismo runner (AMD DevLab Dispatch Strix Halo, X2-LA03-S03-D04) y mismos prompts; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19. Roofline no calculado. Los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB de pesos, mas overhead de contexto y KV cache (estimacion orientativa, no confirmada por el autor).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los runners de AMD DevLab Dispatch usados en las mediciones.
- Compatibilidad con GPU consumer: el paquete esta orientado a Strix Halo; no hay datos de ejecucion en RTX 4090, A100 o H100 porque el runtime Loom es especifico de AMD ROCm.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilacion desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom`). El GGUF original tambien puede servirse con llama.cpp ROCm.
- Latencia y throughput: decode ~47 tok/s y prefill ~255-260 tok/s en Strix Halo a 85 W, segun la tabla anterior.
- Nota critica: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No hay datos suficientes para comparar calidad con modelos equivalentes. A nivel de runtime, la comparativa disponible es frente a llama.cpp ROCm sobre el mismo GGUF:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Decode (prompt corto) | 47,8 tok/s | ~44 tok/s (inferido del +8 %) |
| Decode (32k contexto) | 46,6 tok/s | ~41 tok/s (inferido del +14 %) |
| Prefill (1k-32k) | 255-260 tok/s | ~1.100 tok/s (inferido del -77 %) |
| Contexto por peticion | 40.960 tokens | 65.536 tokens (`-c 65536`) |
| Concurrencia | 1 peticion | 1 slot (`-np 1`) |
| API | OpenAI-compatible | OpenAI-compatible |
| Estado | Draft runtime | Estable |

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra un commit concreto de `hrx-system` y no funcionan con hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Prefill muy lento: entre un 76 % y un 78 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos (RAG, documentos extensos).
- Concurrencia limitada a 1 peticion simultanea.
- Sin soporte de imagen en Loom, aunque el modelo upstream la tenga.
- Tool calling, modo thinking y parametros de muestreo no determinados; no aptos para produccion sin validacion previa.
- Sesgos y riesgo de alucinacion: no documentados en la model card; el modelo base es un fine-tune comunitario sin ficha tecnica detallada.
- Idiomas soportados: no disponibles.
- Licencia MIT en el paquete, pero el modelo base puede tener condiciones adicionales no reflejadas aqui; conviene revisar la ficha del GGUF original antes de uso comercial.
- Hardware restringido: orientado a AMD Strix Halo; no hay soporte documentado para NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-j4n4_Flux-35B-A3B-CyberAgent-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/j4n4_Flux-35B-A3B-CyberAgent-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50532237458
