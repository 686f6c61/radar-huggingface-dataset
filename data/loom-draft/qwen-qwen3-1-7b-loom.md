# loom-draft/Qwen-Qwen3-1.7B-loom

## Resumen

`loom-draft/Qwen-Qwen3-1.7B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Qwen/Qwen3-1.7B-GGUF` en su variante `Qwen3-1.7B-Q8_0.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, un generador de paquetes para el runtime Loom de ROCm (`hrx-system`), sin intervención de un LLM en el proceso.

No es un modelo nuevo ni un fine-tune: es una conversión de formato orientada a ejecutar Qwen3-1.7B sobre GPUs AMD, en concreto Strix Halo, con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de infraestructura: permite servir un modelo de 1.700 millones de parámetros cuantizado en Q8_0 en hardware AMD integrado, con cifras de rendimiento comparadas directamente frente a llama.cpp ROCm.

El paquete se publica como borrador de runtime: requiere una compilación concreta de `loom-serve` desde el commit `85a695125d` de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen3-1.7B; la model card no la detalla) |
| Parametros totales | 1.700 millones (1.7B, segun el identificador del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Tamano del repo | 0,0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo base; el paquete es una conversión de formato del GGUF `Qwen3-1.7B-Q8_0.gguf` publicado por Qwen. No se indica número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica relevante está en la capa de ejecución, no en el modelo: Loom compila el grafo de inferencia a programas `.loom` generados por `loom-port` contra `hrx-system` (ROCm), con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El paquete incluye además un `model.json` con los parámetros del preset. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por petición, con prefill medido hasta documentos de 8k tokens.
- Salida limitada a 4.096 tokens por respuesta en el preset incluido.
- Soporte de tool calling: no determinado en la model card.
- Modo de razonamiento / thinking: no determinado en la model card.
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP).
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Servicio local de chat en equipos con GPU AMD Strix Halo: el paquete se sirve con `loom-serve` y expone un endpoint `/v1/chat/completions`, por lo que cualquier cliente compatible con OpenAI puede conectarse sin cambios de código.
- Prototipado de asistentes conversacionales en escritorio: con 40.960 tokens de contexto y Q8_0, el modelo cabe en memoria unificada de un equipo Strix Halo y permite mantener conversaciones largas sin cuantización agresiva.
- Procesamiento de documentos de hasta 8k tokens: el prefill medido (4.698,8 tok/s en documentos de 1k y 5.060,8 tok/s en documentos de 2k) lo hace adecuado para resumir o extraer información de documentos medianos en local.
- Evaluación comparativa de runtimes de inferencia: el paquete incluye metodología y cifras frente a llama.cpp ROCm b1412 sobre el mismo GGUF y el mismo runner, lo que sirve como referencia reproducible para medir el rendimiento de Loom en hardware AMD.
- Integración en Lemonade: el flujo documentado (`lemonade pull loom-draft/Qwen-Qwen3-1.7B-loom`) permite incorporar el modelo a un gestor de modelos local, aunque con la limitación de que la versión publicada de Lemonade aún no sirve estos programas.
- Banchmarking de kernels generados: las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) permiten validar los kernels `.loom` generados frente a implementaciones de referencia de llama.cpp sobre el mismo GGUF.
- Inferencia de un solo flujo con baja latencia: la decodificación medida (101,6 tok/s en prompt corto y 92,9 tok/s con contexto de 2k) es adecuada para uso interactivo individual, no para cargas con múltiples usuarios.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, comparadas con llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo (85 W) y los mismos prompts. Valores: mediana de 6 sesiones (mediana de 4 muestras para `decode_2k`; una muestra para el resto).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 101,6 | -1 % |
| Decode tok/s, contexto de 2k | 92,9 | +3 % |
| Decode tok/s, contexto de 32k | no medido | no medido |
| Prefill tok/s, documento de 1k | 4.698,8 | -15 % |
| Prefill tok/s, documento de 2k | 5.060,8 | -7 % |
| Prefill tok/s, documento de 8k | no medido | no medido |
| Prefill tok/s, documento de 16k | no medido | no medido |
| Prefill tok/s, documento de 32k | no medido | no medido |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodología: Loom se sirve con espera activa y respaldo de pool fijo; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó. Medición del 2026-12-20 en un runner AMD DevLab Dispatch Strix Halo (X2-LA03-S03-D04) con Linux y `loom-serve` de `loom-port 85a695125d`.

Puertas de corrección: las cuatro (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: no se indica cifra explícita en la model card. Con 1.700 millones de parámetros en Q8_0, el peso del modelo ocupa del orden de 1,8 GB, más el pool de memoria del preset y el estado KV para 40.960 tokens.
- GPU objetivo: AMD Strix Halo (GPU integrada con memoria unificada); las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime documentado usa `--device=amdgpu://`.
- Opciones de despliegue: `loom-serve` (compilación desde el commit `85a695125d` de `loom-port` con Bazel, más `hrx-loom[hf]==0.3.0` para `loom-fetch`), y Lemonade como gestor (con la limitación de que la versión publicada aún no sirve estos programas). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 101,6 tok/s de decode en prompt corto, 92,9 tok/s con contexto de 2k, 4.698,8 tok/s de prefill en documentos de 1k y 5.060,8 tok/s en documentos de 2k, en el hardware y configuración citados.
- Ajustes de rendimiento documentados: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva el pool por adelantado en lugar de crecimiento elástico).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen3-1.7B-loom` | 1,7B | 40.960 tokens (preset) | Paquete Loom (GGUF Q8_0) sobre `loom-serve` | MIT | Borrador de runtime; solo AMD vía `amdgpu://` |
| `Qwen/Qwen3-1.7B-GGUF` | 1,7B | no disponible en la informacion | GGUF, ejecutable con llama.cpp | no disponible en la informacion | Checkpoint base sin modificar; referencia de corrección del paquete |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 1,7B | 65.536 tokens configurados en el benchmark (`-c 65536`) | GGUF, llama.cpp ROCm | no disponible en la informacion | Base de comparación de rendimiento; margen de Loom entre -15 % y +3 % segun la métrica |

No se han publicado en la información disponible comparativas con otros modelos de 1,7B (por ejemplo, alternativas de la misma familia Qwen3 o de otros fabricantes).

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port 85a695125d` contra `hrx-system cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde ese commit concreta.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay validación publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Cobertura de benchmarks incompleta: no hay mediciones para contexto de 32k en decode, documentos de 8k, 16k y 32k en prefill, ni para 4 flujos concurrentes. El techo roofline no se calculó.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas multiusuario sin escalado horizontal.
- Compatibilidad de hardware restringida: el runtime documentado apunta a `amdgpu://`; no se documenta soporte para GPUs NVIDIA ni CPU.
- Tool calling, modo thinking y muestreo figuran como "no determinado", por lo que no deben asumirse en producción.
- Riesgo de alucinación y sesgos: no hay información específica en la model card; son los propios del modelo base Qwen3-1.7B, no evaluados en este paquete.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT declarada en la model card y en los metadatos de Hugging Face; conviene verificar las condiciones del modelo base Qwen3-1.7B antes de uso comercial, ya que la información disponible no detalla la licencia del checkpoint original.
- Repositorio con 80 descargas y 0 likes, creado el 2026-12-15 y actualizado el 2026-12-20: proyecto muy reciente y con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen3-1.7B-loom
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch run 50632588618): https://github.com/loom-fun/loom-port/actions/runs/50632588618
