# loom-draft/BenKDover-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/BenKDover-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (fichero `RVN-Q4_K_M.gguf`) para ejecutarse sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, apuntando especificamente a APUs Strix Halo. El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (revision `85a695125d`) sin intervencion de un LLM en el proceso.

El modelo subyacente es un Qwen de la familia 3.8 con 27B de parametros, en una variante comunitaria ("Heretic-Abliterated-Uncensored") que, por el nombre, ha sido modificada para eliminar mecanismos de rechazo; sin embargo, la model card no documenta el proceso de entrenamiento ni los datos utilizados. El interes practico de esta publicacion no esta en el modelo en si, sino en que demuestra la viabilidad de servir un GGUF de 27B cuantizado en Q4_K_M sobre hardware AMD de gama integrada con un motor alternativo a llama.cpp, con mejoras de prefill del 25-45 % en documentos de 1k a 16k tokens.

La relevancia es acotada: se trata de un runtime en estado de borrador (no compatible con `hrx-loom` 0.3.0 publicado ni con Lemonade sin compilar desde el commit indicado), con 94 descargas y sin validacion de correctitud registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen; detalles de arquitectura no documentados en la card) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom; llama.cpp usado con `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (fichero `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Lo unico deducible del identificador es que se trata de un modelo de la familia Qwen 3.8 con 27.000 millones de parametros, afinado por el usuario `BenKDover` bajo la denominacion "Heretic-Abliterated-Uncensored", lo que sugiere un ajuste orientado a reducir los rechazos del modelo original. No hay informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo.

En cuanto al paquete Loom, la capa tecnica relevante es el motor de ejecucion: los programas `.loom` se generan con `loom-port` a partir del GGUF sin modificarlo, y se sirven con `loom-serve` sobre `amdgpu://`. El preset usa `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion en el preset servido.
- Limite de salida de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: no determinado en la card.
- Razonamiento / modo thinking: no determinado en la card (no se confirma el soporte de etiquetas think).
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la tiene.
- Entrada/salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin drafter ni cabecera MTP).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre APU Strix Halo: el paquete permite levantar un endpoint `/v1/chat/completions` en una maquina con GPU AMD integrada y 64 GB de memoria unificada, sin depender de CUDA ni de una GPU dedicada, usando `loom-serve` y el preset incluido.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 425-506 tok/s en documentos de 1k a 16k tokens, es adecuado para resumir o extraer informacion de contratos, informes o expedientes que caben en una sola peticion.
- Asistente de codigo en estacion de trabajo Linux: un modelo de 27B en Q4_K_M cabe en memoria unificada de Strix Halo y puede atender consultas de programacion de un unico usuario con latencia de decodificacion de 11-13,5 tok/s.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con los mismos prompts y runner, util para decidir entre `loom-serve` y llama.cpp en despliegues AMD.
- Prototipado de aplicaciones con requisitos de contenido permisivo: la variante "uncensored" reduce los rechazos en tareas de redaccion creativa o generacion de escenarios, aunque sin garantias de calidad documentadas.
- Integracion en Lemonade: la card documenta `lemonade pull loom-draft/...` como via de despliegue, si bien el runtime publicado no puede servir estos programas todavia y exige compilar `loom-serve` desde el commit indicado.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 13,5 | +2 % |
| Decode, contexto 2k | 13,2 | +1 % |
| Decode, contexto 32k | 11,0 | -4 % |
| Prefill, documento 1k | 485,6 | +43 % |
| Prefill, documento 2k | 506,0 | +45 % |
| Prefill, documento 8k | 504,0 | +43 % |
| Prefill, documento 16k | 425,0 | +25 % |
| Prefill, documento 32k | 299,2 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa (tokens aceptados) | no aplica | no aplica |

Notas de metodologia: margenes dentro de +-3 % se consideran empate; llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa y el preset del paquete; sin barrido de ajuste en ninguno de los dos motores. Roofline no calculado. Medicion del 2026-12-19 en runner X2-LA05-S01-D03.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; un GGUF Q4_K_M de 27B ocupa del orden de 15-17 GB de pesos, mas cache KV para 40.960 tokens, lo que encaja en la memoria unificada de un Strix Halo (hasta 64-128 GB segun configuracion).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), probado en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el runtime es ROCm/AMD (`amdgpu://`) y no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` y `loom-fetch`), Lemonade (`lemonade pull`), o compilacion manual de `loom-serve` desde `loom-port` commit `85a695125d` con Bazel.
- Latencia y throughput: 13,5 tok/s de decodificacion en prompt corto; 11,0 tok/s a 32k de contexto; 485-506 tok/s de prefill en documentos de 1k-8k; 299,2 tok/s a 32k.
- Concurrencia: 1 peticion simultanea en el preset; el rendimiento con 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Motor | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-27B Q4_K_M en Loom) | 27B | 40.960 | Loom (`loom-serve`) | MIT | Runtime en borrador, sin validacion de correctitud |
| Mismo GGUF en llama.cpp ROCm b1412 | 27B | 65.536 (`-c`) | llama.cpp | MIT (del checkpoint) | Referencia de rendimiento; prefill 25-45 % inferior en 1k-16k |
| Mismo GGUF en llama.cpp Vulkan | 27B | no disponible | llama.cpp | MIT (del checkpoint) | Usado como segundo backend en el calculo de margen |
| Lemonade con `hrx-loom` 0.3.0 | 27B | no disponible | hrx-loom | MIT | No puede servir estos programas todavia |

No se dispone de comparativas de calidad con otros modelos de 27B en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra `hrx-system` `cffb8e5e85` con backports de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde el commit `85a695125d`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay verificacion token a token frente a llama.cpp ni comparacion de distribuciones de probabilidad.
- Modelo modificado sin documentacion: la variante "Heretic-Abliterated-Uncensored" no detalla el metodo de ablacion ni los datos usados; se desconoce el impacto en calidad, sesgos y seguridad.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fidelidad ni de tasas de error.
- Sin soporte de imagen en Loom aunque el modelo original la tenga.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens en el preset.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base y las obligaciones asociadas no se detallan en la card.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) y con runners que varian entre sesiones; los margenes de +-3 % se consideran ruido.
- Repositorio con tamano de 0.0 GB reportado y 94 descargas: no hay senales de mantenimiento ni de comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/BenKDover-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint GGUF base: https://huggingface.co/BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de generacion: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50541323419
