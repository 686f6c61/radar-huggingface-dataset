# loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF`, en su variante `Q4_K_M`. Lo publica la cuenta `loom-draft` dentro del ecosistema Loom, un runtime de inferencia para GPUs AMD (ROCm/hrx-system) orientado a aceleradores como el Strix Halo. El paquete se genera con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el bucle.

El modelo subyacente es un Qwen3.5 de 4.000 millones de parámetros, ajustado por `mradermacher` con el método SOMPOA ("heresy v2") y cuantizado a Q4_K_M. La relevancia de esta publicación no está en el modelo en sí, sino en la comparativa de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware: Loom logra un prefill entre un 16 % y un 60 % superior en documentos de 1k a 16k tokens, con una decodificación prácticamente idéntica (+1 %).

Se trata de un paquete en estado de borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de `loom-port`. El repositorio ocupa 0,0 GB y registra 108 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del GGUF base Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (contexto servido por el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa `.loom` + `model.json` |
| Modelo base | `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Generador | `loom-port` commit `85a695125d` |
| Runtime | ROCm/hrx-system commit `cffb8e5e85` (backports de loom-port) |
| Hardware objetivo | AMD Strix Halo (amdgpu) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura nueva: es un port del checkpoint GGUF `Qwen3.5-4B-SOMPOA-heresy-v2.Q4_K_M.gguf` a un formato de ejecución propio de Loom. La arquitectura subyacente corresponde a la familia Qwen3.5 de 4B parámetros, sobre la que `mradermacher` aplicó un ajuste fine-tuning denominado SOMPOA ("heresy v2"). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable está en el runtime, no en el modelo: `loom-port` genera kernels y programas `.loom` específicos para el GGUF sin modificarlo, y el preset Loom incluye ajustes de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa queda marcada como no aplicable.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con un máximo de 4.096 tokens de salida configurado en el preset.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como no aplicable.
- Decodificación especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 petición concurrente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en equipos con ese acelerador, aprovechando el prefill superior frente a llama.cpp ROCm en documentos de 1k a 16k tokens.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 2.011,7 tok/s en documentos de 16k y 1.369,2 tok/s en 32k, resulta adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o expedientes sin salir del equipo.
- Chat de un solo usuario con baja latencia: la decodificación de 69,1 tok/s en prompt corto y 66,7 tok/s tras 2k de contexto permite conversaciones interactivas fluidas en un entorno de escritorio.
- Evaluación de runtimes de inferencia: sirve como banco de pruebas reproducible para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, tal como documenta la model card.
- Integración en Lemonade o pipelines propios mediante la API OpenAI-style: aunque Lemonade aún no puede servirlo con la versión publicada de `hrx-loom` 0.3.0, la API `/v1/chat/completions` permite conectar clientes existentes una vez compilado `loom-serve` desde el commit indicado.
- Prototipado de asistentes de código o texto con un modelo de 4B cuantizado a Q4_K_M: el tamaño reducido y la licencia MIT facilitan pruebas internas y despliegues experimentales, siempre que se validen las capacidades de tool calling y razonamiento, hoy no determinadas.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,1 | +1 % |
| Decode tok/s, contexto 2k | 66,7 | +1 % |
| Decode tok/s, contexto 32k | 50,4 | +1 % |
| Prefill tok/s, documento 1k | 2.799,2 | +60 % |
| Prefill tok/s, documento 2k | 2.819,1 | +52 % |
| Prefill tok/s, documento 8k | 2.564,7 | +37 % |
| Prefill tok/s, documento 16k | 2.011,7 | +16 % |
| Prefill tok/s, documento 32k | 1.369,2 | -9 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a |

Notas de metodología: llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. Un margen dentro de ±3 % se considera empate. La roofline no se calculó. Medición del 2026-12-20 en el runner `X2-LA03-S01-D01`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos, más el pool de memoria del preset Loom (no cuantificado en la información proporcionada).
- GPU objetivo: AMD Strix Halo con ROCm; el paquete está etiquetado con `strix-halo` y `amdgpu`.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio distintas de Strix Halo.
- Despliegue: `loom-serve` (compilado desde `loom-port` commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull` una vez que una versión de `hrx-loom` incluya esa revisión.
- Throughput estimado: 69,1 tok/s de decode en prompt corto, 50,4 tok/s a 32k de contexto, y entre 1.369 y 2.819 tok/s de prefill según la longitud del documento, a 85 W.
- Concurrencia: 1 petición simultánea según el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom` | 4B (Q4_K_M) | 40.960 tokens | 69,1 tok/s decode; 2.799 tok/s prefill 1k en Strix Halo | MIT | Paquete `.loom` en HF; runtime en borrador |
| `mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF` (modelo base) | 4B (Q4_K_M) | no disponible | Depende del motor; referencia llama.cpp ROCm usada en la comparativa | MIT (según el paquete derivado) | GGUF en HF |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 4B (Q4_K_M) | 65.536 tokens configurados (`-c 65536`) | Decode +1 % inferior; prefill entre -60 % y +9 % según longitud | MIT (llama.cpp) | Disponible |

No se dispone de comparativas con otros modelos de 4B (por ejemplo, variantes de Qwen3.5 sin ajuste SOMPOA) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantía publicada de equivalencia numérica frente a la referencia de llama.cpp.
- Capacidades clave sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la soporta; sin audio.
- Concurrencia limitada a 1 petición concurrente y salida máxima de 4.096 tokens en el preset.
- El prefill a 32k de contexto es un 9 % inferior a llama.cpp, por lo que documentos muy largos pueden no beneficiarse del cambio de runtime.
- Licencia MIT: permite uso comercial, pero el modelo base y el ajuste SOMPOA provienen de terceros (`mradermacher`), por lo que conviene verificar las condiciones del checkpoint original.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica de este ajuste.
- El paquete no modifica el GGUF; cualquier limitación del modelo Qwen3.5-4B ajustado se hereda íntegramente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-4B-SOMPOA-heresy-v2-loom
- GGUF base: https://huggingface.co/mradermacher/Qwen3.5-4B-SOMPOA-heresy-v2-GGUF
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50605944083
- `info.json` con throughput y fuentes de medición: incluido en el repositorio del paquete
