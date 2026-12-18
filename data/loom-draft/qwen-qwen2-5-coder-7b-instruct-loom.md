# loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom` es un paquete de ejecucion para el runtime Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` y la tarjeta `model.json` generados por la herramienta `loom-port` (commit `c78994a957`) a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-Coder-7B-Instruct-GGUF`, en concreto la cuantizacion `qwen2.5-coder-7b-instruct-q4_k_m.gguf`. El autor del paquete es `loom-draft` y el modelo base es el Qwen2.5-Coder-7B-Instruct de Alibaba Qwen, bajo licencia MIT.

El objetivo es servir ese GGUF en GPUs AMD mediante el stack ROCm/hrx-system y el servidor `loom-serve`, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete es un draft runtime: requiere compilar `loom-serve` desde el mismo commit de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

Su relevancia es acotada pero concreta: ofrece una alternativa a llama.cpp ROCm en hardware AMD Strix Halo, con ventajas medidas en decodificacion a contexto largo (hasta +30 % a 32k tokens) y desventajas claras en prefill de documentos largos (hasta -80 % a 32k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct, segun modelo base; no se detalla en la informacion disponible) |
| Parametros totales | 7B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base soporta hasta 32.768 tokens segun la documentacion de Qwen2.5 |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la ficha; el modelo base Qwen2.5-Coder esta orientado a codigo y varios idiomas naturales |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el GGUF `qwen2.5-coder-7b-instruct-q4_k_m.gguf` en un formato de ejecucion propio de Loom. Los programas `.loom` se generan con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports del runtime. No se proporcionan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La innovacion tecnica relevante esta en el runtime, no en el modelo: `loom-serve` expone una API OpenAI-compatible, usa un pool de memoria fijo (`--pool_backing=fixed`) y permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajuste con el que se midieron los benchmarks. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y codigo en el modelo base Qwen2.5-Coder-7B-Instruct (capacidades heredadas del checkpoint original).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en el preset Loom.
- Concurrencia: 1 peticion simultanea.
- Maximo de tokens de salida: 4.096 (preset `max_tokens`).
- Tool calling: no determinado en la ficha del paquete.
- Muestreo: no determinado en la ficha del paquete.
- Razonamiento/thinking: no aplicable segun la ficha.
- Entrada de imagen y audio: no aplicable.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Asistencia de codigo en local sobre GPU AMD: servir el GGUF Q4_K_M con `loom-serve` y consumir el endpoint `/v1/chat/completions` desde un IDE o CLI, aprovechando el contexto de 40.960 tokens para incluir varios ficheros en la peticion.
- Procesamiento de repositorios medianos: con 32k tokens de contexto, el modelo puede recibir un documento o conjunto de ficheros y responder preguntas sobre el codigo, aunque el prefill a 16k-32k es lento (343,7 y 185,6 tok/s respectivamente).
- Chat multi-turno con historial largo: la decodificacion a 32k mantiene 28,2 tok/s (+30 % frente a llama.cpp ROCm), adecuada para sesiones de codigo con contexto acumulado.
- Evaluacion de runtimes en hardware Strix Halo: el paquete incluye metodologia y resultados frente a llama.cpp ROCm `b1411`, util para comparar motores de inferencia en AMD.
- Despliegue experimental con Lemonade: `lemonade pull loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom` como via de instalacion, sujeta a la limitacion de version del runtime.
- Integracion en pipelines internos de generacion de codigo: con 1 peticion concurrente y 4.096 tokens de salida, encaja en tareas secuenciales (generacion de tests, documentacion, refactorizacion) mas que en servicios de alta concurrencia.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D06), limite de 85 W, frente a llama.cpp ROCm `b1411`, mismo GGUF y mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,8 | +3 % |
| Decode tok/s, contexto 2k | 45,7 | +4 % |
| Decode tok/s, contexto 32k | 28,2 | +30 % |
| Prefill tok/s, documento 1k | 1410,7 | +0 % |
| Prefill tok/s, documento 2k | 1184,1 | -16 % |
| Prefill tok/s, documento 8k | 592,6 | -54 % |
| Prefill tok/s, documento 16k | 343,7 | -70 % |
| Prefill tok/s, documento 32k | 185,6 | -80 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la ficha.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 7B ocupa aproximadamente 4-5 GB de pesos, mas overhead de contexto y pool de memoria fijo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo sobre el que se midieron los benchmarks; el runtime usa `--device=amdgpu://`.
- GPU NVIDIA: no soportada por este paquete (orientado a ROCm/amdgpu).
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port`) o Lemonade; llama.cpp no puede cargar los programas `.loom`.
- Throughput medido: 47,8 tok/s en decode corto, 28,2 tok/s a 32k; prefill de 1410,7 tok/s a 1k y 185,6 tok/s a 32k.
- Latencia: no disponible de forma directa; se deduce del throughput y del tamano de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct (GGUF original) | 7B | 32.768 (segun Qwen) | GGUF | MIT | Checkpoint base; se sirve con llama.cpp, Ollama, vLLM |
| Qwen-Qwen2.5-Coder-7B-Instruct-loom (este) | 7B | 40.960 por peticion (preset) | `.loom` + `model.json` | MIT | Solo AMD/ROCm via Loom; draft runtime |
| llama.cpp ROCm `b1411` sobre el mismo GGUF | 7B | configurable (`-c 65536` en el benchmark) | GGUF | MIT | Referencia de comparacion; mejor prefill, peor decode a 32k |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Solo AMD: el paquete esta orientado a `amdgpu` (Strix Halo); no hay soporte documentado para NVIDIA ni CPU.
- Prefill degradado en documentos largos: hasta -80 % frente a llama.cpp a 32k tokens, lo que penaliza tareas de lectura de contexto extenso.
- Concurrencia limitada a 1 peticion simultanea; no apto para servicios de alto trafico sin replicas.
- Tool calling y muestreo figuran como "no determinado": no hay garantia documentada de su funcionamiento.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` no tienen resultados publicados; no se ha verificado la equivalencia numerica con llama.cpp.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; son los propios del modelo base Qwen2.5-Coder-7B-Instruct.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime deben cumplir sus respectivas condiciones.
- Los benchmarks se midieron en runners de DevLab que varian entre sesiones; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-Coder-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50230198022
