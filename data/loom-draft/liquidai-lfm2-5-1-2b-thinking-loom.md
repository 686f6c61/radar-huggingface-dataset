# loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom

## Resumen
`loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom` es un paquete de despliegue para el runtime AMD Loom (antes hrx-loom) del checkpoint GGUF `LiquidAI/LFM2.5-1.2B-Thinking-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es un artefacto generado con la herramienta `loom-port` (commit `85a695125d`) que traduce el GGUF original a programas `.loom` y una tarjeta `model.json` para su ejecucion en GPU AMD via ROCm.

El modelo subyacente, LFM2.5-1.2B-Thinking, es un modelo de 1.2B parametros de LiquidAI con modo de razonamiento ("thinking"), disenado para tareas de razonamiento ligero en entornos con recursos limitados. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve` y esta orientado a hardware AMD Strix Halo (APUs Ryzen AI Max), donde los benchmarks del autor muestran un prefill hasta un 40 % superior a llama.cpp ROCm en documentos de 8k tokens.

Es relevante porque demuestra una via alternativa de despliegue de GGUF en GPUs AMD fuera del ecosistema llama.cpp, con un runtime propio y mediciones publicas reproducibles. No obstante, el propio autor lo etiqueta como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port y no funciona aun con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5, detalle no incluido en la informacion) |
| Parametros totales | 1.2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el GGUF base se ejecuta con `-c 65536` en llama.cpp |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom (`loom-serve` desde loom-port `85a695125d`, hrx-system `cffb8e5`) |
| Backend GPU | AMD ROCm (amdgpu), orientado a Strix Halo |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base LFM2.5-1.2B-Thinking ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es el pipeline de empaquetado: `loom-port` (commit `85a695125d`) genera, sin LLM en el bucle, programas `.loom` y una tarjeta `model.json` a partir del GGUF `LFM2.5-1.2B-Thinking-Q4_K_M.gguf` sin modificar. Segun el autor, el GGUF no incluye cabeza MTP y no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

El paquete se sirve con `loom-serve` usando `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). Las mediciones del autor usan esa configuracion.

## Capacidades
- Generacion de texto y modo de razonamiento ("thinking") heredados del modelo base LFM2.5-1.2B-Thinking; el paquete no detalla capacidades adicionales.
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Tool calling / function calling: no determinado ("not determined" en la tabla de features del autor).
- Razonamiento / thinking: no determinado en el paquete (el nombre del modelo base indica modo thinking, pero el autor lo marca como no determinado).
- Razonamiento multi-paso / agentes: no disponible.
- Capacidades multilingues: no disponible.
- Vision y audio: no aplicables segun el autor.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Sampling: no determinado.
- Contexto por peticion: 40.960 tokens; salida maxima 4.096 tokens; 1 peticion concurrente.

## Casos de uso
- Inferencia local en APUs AMD Strix Halo: el paquete esta orientado a Ryzen AI Max con ROCm; el autor reporta 9220-10027 tok/s de prefill en documentos de 1k-8k y 230,7 tok/s de decode en prompt corto, lo que permite ejecutar un modelo de 1.2B en un equipo de escritorio con GPU integrada.
- Procesamiento de documentos largos en local: el preset admite 40.960 tokens por peticion, adecuado para resumir o extraer informacion de contratos, informes tecnicos o articulos largos sin salir del equipo; el prefill de 16k alcanza 7478 tok/s en las mediciones del autor.
- Evaluacion de runtimes alternativos a llama.cpp: util como banco de pruebas para comparar rendimiento y correctitud de Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts.
- Prototipado de asistentes conversacionales: la API OpenAI-compatible permite conectar clientes existentes (curl, SDKs) cambiando solo la URL base, con 1 peticion concurrente y hasta 4.096 tokens de salida.
- Experimentacion con modelos de razonamiento pequenos: el modelo base LFM2.5-1.2B-Thinking esta pensado para tareas de razonamiento con presupuesto reducido; el paquete permite probarlo en hardware AMD sin depender de CUDA.
- Integracion en pipelines de desarrollo sobre Linux con ROCm: `loom-fetch` descarga el paquete desde Hugging Face y `loom-serve` expone el servidor HTTP, integrable en scripts o servicios locales.
- Investigacion de portabilidad de GGUF: el codigo fuente de `loom-port` y los jobs de DevLab son publicos, lo que permite reproducir el pipeline de generacion y las mediciones.

## Benchmarks y rendimiento
El autor publica mediciones de throughput en AMD DevLab Dispatch Strix Halo (limite de 85 W), comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts. Valores medianos de 6 sesiones; margen = (Loom / max(ROCm, Vulkan) - 1) x 100.

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 230,7 | -2 % |
| Decode, contexto 2k | 219,5 | -1 % |
| Decode, contexto 32k | 127,4 | -19 % |
| Prefill, documento 1k | 9220,0 | +18 % |
| Prefill, documento 2k | 9120,0 | +15 % |
| Prefill, documento 8k | 10027,0 | +40 % |
| Prefill, documento 16k | 7478,1 | +26 % |
| Prefill, documento 32k | 3235,3 | -34 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin drafting en ninguna de las dos partes; Loom cronometrado por el cliente, llama.cpp por su servidor; ruido de misma ejecucion +-3 %. Medido el 2026-12-20 en runner X2-LA03-S01-D03, Linux. Roofline no calculado. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- GPU objetivo: AMD Strix Halo (APU Ryzen AI Max) con ROCm; las mediciones se hicieron a 85 W en runners AMD DevLab Dispatch.
- VRAM estimada: no disponible en la informacion; el checkpoint es Q4_K_M de 1.2B, pero el autor no publica cifra de memoria.
- GPU recomendadas: Strix Halo (unica plataforma con mediciones). No hay datos para A100, H100 ni RTX 4090; el runtime usa `amdgpu://`, por lo que en principio apunta a GPUs AMD via ROCm.
- Cabe en GPU consumer: no disponible; no se documenta compatibilidad con GPUs AMD discretas ni con NVIDIA.
- Despliegue: `loom-serve` (compilado con Bazel desde loom-port `85a695125d`: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom`), aunque el autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: ver tabla de benchmarks (decode 230,7 tok/s en prompt corto, prefill 9220-10027 tok/s en 1k-8k).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI/LFM2.5-1.2B-Thinking-GGUF (base) | 1.2B | 65.536 en llama.cpp segun config del benchmark | GGUF | MIT | Checkpoint original; se sirve con llama.cpp, Lemonade u otros runtimes GGUF |
| loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom (este) | 1.2B | 40.960 por peticion (preset Loom) | `.loom` + `model.json` | MIT | Runtime AMD Loom en estado draft; prefill hasta +40 % vs llama.cpp ROCm en 8k, decode hasta -19 % en 32k |
| llama.cpp ROCm `llamacpp-rocm/b1412` | n/a (runtime) | 65.536 (`-c 65536`) | GGUF | MIT (llama.cpp) | Referencia de comparacion del autor; mismo GGUF y hardware |

No se dispone de datos de calidad (benchmarks academicos) para comparar el rendimiento del modelo base frente a alternativas de 1-2B como Qwen o Llama; no disponible.

## Limitaciones y advertencias
- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp en contexto largo: decode 32k un -19 % y prefill 32k un -34 % respecto al mejor llama.cpp.
- Concurrencia limitada a 1 peticion; salida maxima 4.096 tokens por peticion.
- Tool calling, modo thinking y sampling marcados como "not determined" en el paquete.
- Sin decodificacion especulativa (sin cabeza MTP en el GGUF ni drafter publicado).
- Sin soporte de vision ni audio.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; al ser un modelo de 1.2B, cabe esperar mayor tasa de error en tareas complejas, pero no hay datos publicados.
- Licencia MIT: permite uso comercial, pero el software de runtime (hrx-loom, loom-port) tiene sus propias condiciones que deben revisarse.
- Mediciones en un unico tipo de hardware (Strix Halo a 85 W); los runners difieren entre sesiones y el margen de ruido es +-3 %.
- El paquete tiene 92 descargas y 0 likes; es un artefacto experimental con poca validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-1.2B-Thinking-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50574322655
