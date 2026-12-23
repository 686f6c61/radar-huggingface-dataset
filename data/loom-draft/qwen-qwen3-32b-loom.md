# loom-draft/Qwen-Qwen3-32B-loom

## Resumen

Qwen-Qwen3-32B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar Qwen/Qwen3-32B-GGUF, en su variante Q4_K_M. No es un modelo entrenado desde cero ni un fine-tuning: es una conversión de formato orientada al runtime Loom sobre GPUs AMD (ROCm/hrx-system), pensada para acelerar la inferencia del modelo base en hardware Strix Halo.

El modelo subyacente es Qwen3-32B de Qwen/Alibaba, un transformer denso de 32.000 millones de parametros. La aportación principal de este repositorio es el rendimiento del runtime Loom frente a llama.cpp ROCm sobre el mismo GGUF: mejora el prefill entre un 4 % y un 33 % según el tamano del documento, mientras que el decode se mantiene en un margen de entre -1 % y -19 % respecto al mejor backend de llama.cpp.

Es relevante ahora porque demuestra una vía alternativa de ejecución de modelos grandes en GPUs integradas AMD con memoria unificada, con soporte de API compatible con OpenAI y contexto de 40.960 tokens por petición. El estado del runtime es de borrador (draft): requiere compilar `loom-serve` desde un commit concreto de loom-port, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-32B) |
| Parametros totales | 32.000 millones (32B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición en el preset Loom; el GGUF base soporta hasta 65.536 en llama.cpp (`-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom es específico de esa cuantización |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Modelo base | Qwen/Qwen3-32B-GGUF |
| Concurrencia | 1 petición concurrente |
| Max output tokens | 4.096 (preset `max_tokens`) |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-32B, un transformer denso de 32.000 millones de parametros. Este repositorio no aporta entrenamiento nuevo: el checkpoint GGUF Qwen3-32B-Q4_K_M.gguf se usa sin modificar. Lo que se genera con loom-port (commit `85a695125d`) son programas `.loom` y una tarjeta `model.json` que el runtime Loom ejecuta sobre ROCm/hrx-system (commit `cffb8e5e85`).

La generación se hizo con el generador de loom-port únicamente, sin LLM en el bucle. El runtime no incluye cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible. Las mediciones del autor usan espera activa de completions de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno vía API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición en el preset Loom, con hasta 4.096 tokens de salida.
- Ejecución en GPUs AMD mediante el runtime Loom (ROCm/hrx-system), con pool de memoria fijo opcional.
- Tool calling: estado "not determined" en la feature table del autor; no confirmado.
- Razonamiento / thinking mode: estado "not determined"; no confirmado.
- Sampling: estado "not determined"; no confirmado.
- Decodificación especulativa: no aplicable (sin cabecera MTP en el GGUF ni drafter publicado).
- Entrada de imagen y audio: no aplicable.
- Concurrencia: 1 petición concurrente.
- Capacidades multilingües: no disponible en la información proporcionada.
- Correctness gates del paquete (`kernel_tests`, `golden`, `compare`, `kl`): sin evidencia registrada ("no evidence") en la model card.

## Casos de uso

- Servidor local de chat en GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone un endpoint OpenAI-compatible en `127.0.0.1:8080`, adecuado para prototipos y uso personal sobre memoria unificada sin GPUs dedicadas de gran VRAM.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición y un prefill medido de 210,5 tok/s a 32k tokens (un 4 % por encima del mejor llama.cpp), es viable resumir o analizar documentos extensos en una sola pasada.
- Integración en Lemonade como backend experimental: el flujo `lemonade pull loom-draft/Qwen-Qwen3-32B-loom` permite desplegar el modelo desde el gestor de Lemonade, si bien el runtime requiere la compilación específica de `loom-serve` descrita en la model card.
- Evaluación de runtimes alternativos a llama.cpp en ROCm: el paquete sirve como banco de pruebas reproducible para comparar prefill y decode frente a `llamacpp-rocm/b1412` sobre el mismo GGUF y las mismas entradas.
- Pipelines de generación de texto por lotes con prompts cortos: el decode de 11,1 tok/s en prompt corto (-1 % frente a llama.cpp) permite generar completions en procesos offline donde la latencia por token no es crítica.
- Chat de un solo usuario en entornos de desarrollo: la concurrencia de 1 petición y el límite de 4.096 tokens de salida encajan con asistentes interactivos individuales, no con servicios multi-cliente.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD DevLab Dispatch Strix Halo (runner X2-LA05-S01-D05), 85 W de límite de potencia, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 11,1 | -1 % |
| Decode tok/s, contexto 2k | 10,6 | -3 % |
| Decode tok/s, contexto 32k | 6,4 | -19 % |
| Prefill tok/s, documento 1k | 388,0 | +23 % |
| Prefill tok/s, documento 2k | 418,7 | +33 % |
| Prefill tok/s, documento 8k | 364,4 | +28 % |
| Prefill tok/s, documento 16k | 297,0 | +18 % |
| Prefill tok/s, documento 32k | 210,5 | +4 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplica | no aplica |

Metodología: mediana de 3 sesiones (cada sesión es la mediana de sus muestras; 4 muestras para `decode_2k`, 1 muestra para el resto). Sin barrido de ajuste en ninguno de los dos motores. Loom con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20. Roofline no calculado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint es Q4_K_M de 32B, pero el autor no publica cifras de memoria.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch con límite de 85 W.
- Runtime: ROCm/hrx-system; se necesita `loom-serve` compilado desde el commit `85a695125d` de loom-port (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade aún no sirven estos programas.
- Despliegue: `loom-serve --model=Qwen3-32B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed` tras `loom-fetch huggingface:loom-draft/Qwen-Qwen3-32B-loom:chat --output=Qwen3-32B`; o vía Lemonade con `lemonade pull`.
- Throughput medido: decode 6,4–11,1 tok/s según contexto; prefill 210,5–418,7 tok/s según tamano de documento (ver tabla de benchmarks).
- Compatibilidad con GPU consumer NVIDIA/AMD dedicadas: no disponible; el paquete está orientado a AMD Loom y no se documentan otros backends.

## Comparativa con modelos similares

| Aspecto | Qwen-Qwen3-32B-loom | Qwen/Qwen3-32B-GGUF (llama.cpp) | Qwen3-32B en formato nativo (safetensors) |
|---|---|---|---|
| Parametros | 32B densos | 32B densos | 32B densos |
| Contexto | 40.960 tokens en preset Loom | hasta 65.536 con `-c 65536` | según configuración del runtime |
| Rendimiento | prefill +4 % a +33 % vs llama.cpp ROCm; decode -1 % a -19 % | referencia de comparación | no disponible |
| Licencia | MIT | MIT (según modelo base) | MIT (según modelo base) |
| Disponibilidad | paquete `.loom` de borrador; requiere `loom-serve` compilado | ampliamente soportado (llama.cpp, Ollama, etc.) | soportado por vLLM, TGI y similares |

No se dispone de datos de benchmarks estándar para comparar el rendimiento de calidad frente a otros modelos de 32B (por ejemplo, alternativas de la misma familia o de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por defecto; no apto para servicios multi-cliente sin cambios en el preset.
- Contexto reducido a 40.960 tokens en el preset Loom frente a los 65.536 que admite el GGUF en llama.cpp.
- Sin evidencia de correctness: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; el autor no ha validado la equivalencia numérica frente a llama.cpp.
- Decodificación especulativa no disponible (sin cabecera MTP ni drafter publicado para este modelo).
- Tool calling, razonamiento/thinking y sampling sin determinar en la feature table.
- Idiomas soportados no documentados en la información proporcionada.
- Rendimiento de decode degradado en contexto largo: -19 % frente a llama.cpp a 32k tokens.
- Licencia MIT declarada en el paquete; el uso comercial debe verificarse también contra la licencia del modelo base Qwen3-32B.
- Mediciones realizadas en runners concretos de AMD DevLab Dispatch; los runners varían entre sesiones y el margen de ruido es de ±3 %.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-32B-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-32B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50633682365
