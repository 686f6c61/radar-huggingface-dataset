# loom-draft/unsloth-Qwen3.6-27B-loom

## Resumen

`loom-draft/unsloth-Qwen3.6-27B-loom` es un paquete de ejecucion para AMD Loom, no un modelo entrenado desde cero: empaqueta el checkpoint GGUF `Qwen3.6-27B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.6-27B-GGUF` en formato `.loom` (programas compilados mas una tarjeta `model.json`). Lo publica el usuario `loom-draft` y se genera con `loom-port`, la herramienta de portado del ecosistema Loom, sin ningun LLM en el bucle de generacion.

El objetivo es servir el modelo Qwen3.6 de 27B sobre GPUs AMD Strix Halo con el runtime Loom (`hrx-loom`) y una API compatible con OpenAI (`/v1/chat/completions`), como alternativa a llama.cpp ROCm en ese hardware. Es relevante porque publica mediciones reproducibles de decode y prefill frente a llama.cpp ROCm en runners AMD DevLab, y porque muestra el estado incipiente del ecosistema Loom: el paquete se genero contra una revision concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

El paquete es un borrador ("draft runtime") con 119 descargas, 0 likes, repo de 0,0 GB y sin datos de benchmarks de calidad del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.6-27B; el paquete solo contiene kernels y preset de Loom) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); el preset de llama.cpp de referencia usa `-c 65536` |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF Q4_K_XL de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (programas compilados + `model.json`), generado a partir de GGUF |
| Modelo base | unsloth/Qwen3.6-27B-GGUF |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Hardware objetivo | AMD Strix Halo (ROCm) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base en la documentacion proporcionada. Lo que si se detalla es la arquitectura del paquete de ejecucion: `loom-port` (commit `85a695125d`) genera programas `.loom` y una tarjeta `model.json` a partir del GGUF sin modificar `Qwen3.6-27B-UD-Q4_K_XL.gguf`. Los programas se construyen contra `ROCm/hrx-system` (commit `cffb8e5e85`) con backports de runtime de `loom-port`, y se sirven con `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed` (pool de memoria reservado por adelantado en lugar de backing elastico) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU).

No se indica que el paquete incluya decodificacion especulativa: la model card marca "no aplicable" y explica que el GGUF no tiene cabeza MTP ni existe drafter publicado para este modelo exacto. Tampoco se documenta RLHF, DPO ni composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion en el preset de Loom.
- Concurrencia de 1 peticion simultanea.
- Limite de 4.096 tokens de salida por defecto.
- Tool calling: no determinado en la model card ("not determined").
- Razonamiento / modo thinking: no determinado ("not determined"); el campo de esfuerzo de razonamiento es "no aplicable".
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servir Qwen3.6-27B en local sobre un equipo AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` o `lemonade pull`, sin recompilar el modelo, usando el preset ya calibrado para `amdgpu://`.
- Asistentes de chat con contexto largo: con 40.960 tokens por peticion se pueden mantener conversaciones multi-turno y adjuntar documentos de decenas de miles de tokens en un unico prompt.
- Procesamiento de documentos de hasta ~32k tokens: los datos de prefill muestran 411,7 tok/s con 8k y 366,4 tok/s con 16k, lo que hace viable resumir o extraer informacion de contratos e informes largos en un solo paso.
- Evaluacion comparativa de runtimes en AMD: el paquete incluye metodologia y resultados frente a llama.cpp ROCm (`llamacpp-rocm/b1413`), util para decidir motor de inferencia en hardware Strix Halo.
- Prototipado de aplicaciones con SDK OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente OpenAI-compatible a `127.0.0.1:8080` cambiando solo la URL base.
- Integracion en pipelines de generacion de codigo o analisis tecnico: el modelo base es un Qwen3.6 de 27B, adecuado para tareas de codigo; conviene verificar antes el soporte de tool calling, que la card deja como "no determinado".
- Benchmarking de kernels generados: util para quien desarrolle sobre `loom-port`, ya que el paquete sirve como caso de prueba realista con un GGUF Q4_K_XL de 27B.

## Benchmarks y rendimiento

Rendimiento del runtime Loom frente a llama.cpp ROCm en AMD DevLab Dispatch Strix Halo (limite de 85 W), medido el 2026-12-20, mediana de 3 sesiones:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 12,6 | +1 % |
| Decode tok/s, contexto 2k | 12,4 | +1 % |
| Decode tok/s, contexto 32k | 10,4 | -5 % |
| Prefill tok/s, documento 1k | 435,5 | +31 % |
| Prefill tok/s, documento 2k | 434,3 | +26 % |
| Prefill tok/s, documento 8k | 411,7 | +18 % |
| Prefill tok/s, documento 16k | 366,4 | +9 % |
| Prefill tok/s, documento 32k | 268,6 | -13 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mismo GGUF, mismo runner y mismas prompts; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build; Loom con el preset del paquete y espera activa; sin ajuste fino en ninguno de los dos motores. Un margen dentro de +-3 % se considera empate. Roofline no calculada.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo con ROCm (mediciones en AMD DevLab Dispatch, runner X2-LA05-S01-D04, Linux).
- VRAM estimada: no disponible en la documentacion; el checkpoint es Q4_K_XL de 27B, por lo que el peso ronda las decenas de GB y encaja en el espacio de memoria unificada de Strix Halo, pero no hay cifra publicada.
- GPU recomendadas: Strix Halo (unica plataforma medida y soportada por el paquete); no se documentan NVIDIA ni otras AMD.
- Cabida en GPU de consumo: no disponible; el paquete esta orientado a memoria unificada de Strix Halo, no a GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (pipx `hrx-loom[hf]==0.3.0`, o build desde el commit `85a695125d` de `loom-port` con Bazel), `loom-fetch` para descargar el modelo, y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.6-27B-loom`, aun no funcional con la version publicada).
- Latencia y throughput: decode 12,6 tok/s con prompt corto y 10,4 tok/s a 32k de contexto; prefill entre 268,6 y 435,5 tok/s segun longitud del documento; concurrencia limitada a 1 peticion.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.6-27B-loom | 27B (Q4_K_XL) | 40.960 tokens (preset Loom) | Decode 12,6 tok/s, prefill 435,5 tok/s en Strix Halo | MIT | Hugging Face, runtime en borrador |
| unsloth/Qwen3.6-27B-GGUF (modelo base) | 27B | no disponible en esta informacion | No disponible | no disponible | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1413` sirviendo el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | Decode ~12,5 tok/s, prefill hasta ~435 tok/s (referencia de la comparativa) | no disponible | Publico |

No hay datos suficientes para comparar con otros modelos de 27B de la misma categoria.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `ROCm/hrx-system` commit `cffb8e5e85`; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Vision no soportada: Loom no admite entrada de imagen aunque el modelo base si la tenga.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, lo que limita el throughput de decode (~12 tok/s).
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Limite de 4.096 tokens de salida por defecto en el preset.
- Tool calling y modo thinking sin determinar; no asumir su funcionamiento en produccion sin probarlo.
- Idiomas soportados no disponibles.
- Licencia MIT declarada por el publicador del paquete; conviene verificar la licencia del modelo base `unsloth/Qwen3.6-27B-GGUF` antes de uso comercial.
- Hardware restringido a AMD Strix Halo con ROCm; no hay soporte documentado para otras GPUs.
- Paquete con 119 descargas y 0 likes: ecosistema muy incipiente, sin comunidad que haya validado el port.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.6-27B-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-27B-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50677148420
