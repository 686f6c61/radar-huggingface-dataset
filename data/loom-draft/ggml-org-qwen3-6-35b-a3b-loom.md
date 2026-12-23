# loom-draft/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

`loom-draft/ggml-org-Qwen3.6-35B-A3B-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen3.6-35B-A3B-Q4_K_M.gguf` de `ggml-org/Qwen3.6-35B-A3B-GGUF`. No es un modelo nuevo ni un fine-tune: es una conversion del GGUF a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) para ejecutar el modelo en GPU AMD Strix Halo mediante `loom-serve` o Lemonade.

El modelo subyacente, Qwen3.6-35B-A3B, es un transformer MoE de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), cuantizado en Q4_K_M. El paquete es relevante porque publica mediciones reproducibles frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, mostrando mejoras de entre el 5 % y el 22 % en prefill y del 6 % al 8 % en decode.

Se trata de un borrador de runtime (draft runtime): los programas se generaron contra una revision concreta de `hrx-system` con backports de `loom-port`, y ni la version publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde el commit indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3.6-35B-A3B); el paquete es un contenedor `.loom` sobre GGUF |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json`; GGUF de origen (`Qwen3.6-35B-A3B-Q4_K_M.gguf`) |
| Tamano del repo | 0,1 GB |
| Pipeline | image-text-to-text (el modelo base admite imagen; Loom no) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

El paquete no describe la arquitectura ni el entrenamiento del modelo base; solo documenta el proceso de portado. El checkpoint de origen es un MoE de Qwen (35B totales, ~3B activos) en cuantizacion Q4_K_M, y el paquete lo transforma en programas `.loom` mediante `loom-port` en el commit `85a695125d`, compilado contra `ROCm/hrx-system` en el commit `cffb8e5e85` con backports del runtime. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO en la informacion proporcionada.

La innovacion tecnica del paquete es el propio runtime: API compatible con OpenAI (`/v1/chat/completions`), espera activa de finalizacion en GPU mediante `completion_spin_ns=4294967295` y pool de memoria fijo con `--pool_backing=fixed`. La decodificacion especulativa no esta habilitada en este paquete (no usa el drafter `dflash` clasificado).

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de la API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por defecto (preset `max_tokens`).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta pensado para ejecutar un MoE de 35B en APU Strix Halo con `loom-serve` o Lemonade, con un preset ya ajustado (pool fijo, espera activa) y sin barrido de tuning.
- Sustitucion de llama.cpp ROCm en servidores locales: con el mismo GGUF y los mismos prompts, Loom mide entre un 5 % y un 22 % mas de prefill y un 6-8 % mas de decode, por lo que es una alternativa directa cuando el cuello de botella es el procesamiento de documentos largos.
- Procesamiento de documentos de hasta 32k tokens: el paquete publica mediciones de prefill a 1k, 2k, 8k, 16k y 32k tokens (1251,9 tok/s a 32k), lo que lo hace adecuado para resumen y extraccion sobre documentos extensos en una sola peticion.
- Chat local de un solo usuario: con 1 peticion concurrente y 62,7 tok/s de decode en prompt corto, encaja en asistentes personales o herramientas de escritorio que no requieren paralelismo.
- Evaluacion comparativa de runtimes: el paquete incluye metodologia reproducible (mismo runner DevLab, medianas de 3 sesiones, mismos prompts) y enlaces al run de CI, util para validar el rendimiento de Loom frente a llama.cpp.
- Integracion mediante API compatible con OpenAI: cualquier cliente que hable `/v1/chat/completions` puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo, util para prototipos y pruebas de integracion.

## Benchmarks y rendimiento

Mediciones del paquete en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner, mismos prompts y argumentos `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 62,7 | +8 % |
| Decode tok/s, contexto de 2k | 60,8 | +6 % |
| Decode tok/s, contexto de 32k | no medido | no medido |
| Prefill tok/s, documento de 1k | 1520,3 | +5 % |
| Prefill tok/s, documento de 2k | 1767,5 | +22 % |
| Prefill tok/s, documento de 8k | 1791,8 | +19 % |
| Prefill tok/s, documento de 16k | 1536,3 | +13 % |
| Prefill tok/s, documento de 32k | 1251,9 | +5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un MoE de 35B y el paquete pesa 0,1 GB (solo programas `.loom` y tarjeta), por lo que los pesos GGUF se descargan aparte.
- Hardware medido: AMD Strix Halo (APU, runner DevLab Dispatch X2-LA03-S02-D03), limite de potencia de 85 W.
- GPU recomendadas: AMD Strix Halo es el unico hardware con mediciones publicadas; no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos publicados sobre compatibilidad con GPUs consumer NVIDIA; el runtime documentado es `amdgpu://` sobre ROCm.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3.6-35B-A3B-loom`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 62,7 tok/s de decode en prompt corto y hasta 1791,8 tok/s de prefill en documento de 8k, con espera activa (`completion_spin_ns=4294967295`) y pool fijo.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-Qwen3.6-35B-A3B-loom` | 35B totales, 3B activos | 40.960 tokens | 62,7 tok/s decode; 1791,8 tok/s prefill (Strix Halo) | MIT | Hugging Face, runtime borrador |
| `ggml-org/Qwen3.6-35B-A3B-GGUF` (modelo base) | 35B totales, 3B activos | no disponible | referencia frente a la que se compara | MIT | Hugging Face |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales, 3B activos | 65.536 configurado | 5-22 % por debajo de Loom en prefill; 6-8 % en decode | MIT | disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` con backports; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia sin compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la model card.
- Concurrencia limitada a 1 peticion; no hay mediciones de 4 streams.
- Sin decodificacion especulativa habilitada en este paquete.
- Sin soporte de entrada de imagen en Loom, aunque el modelo base si la admite.
- Tool calling, modo thinking y muestreo figuran como "not determined".
- Salida maxima de 4.096 tokens por defecto, lo que puede requerir ajustar el preset para tareas de generacion larga.
- Hardware validado unicamente en AMD Strix Halo a 85 W; no hay datos para GPUs NVIDIA ni para servidores de datacenter.
- El paquete no incluye los pesos GGUF (0,1 GB de repo), por lo que hay que descargar el checkpoint de origen por separado.
- Licencia MIT del paquete; no se detallan restricciones adicionales del modelo base en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50561241221
- Fichero info.json del paquete: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-35B-A3B-loom/blob/main/info.json
