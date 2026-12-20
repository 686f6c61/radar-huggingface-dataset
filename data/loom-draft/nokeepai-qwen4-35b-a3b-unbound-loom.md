# loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom

## Resumen

`loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` en cuantización Q4_K_M. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero: es un artefacto de portabilidad generado automáticamente con la herramienta `loom-port` (commit `85a695125d`), sin intervención de un LLM en el proceso, a partir del GGUF original sin modificar.

Su relevancia es de infraestructura más que de modelado: permite servir el modelo sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom` y el servidor `loom-serve`, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete declara 160 descargas y 0 likes, licencia MIT, y un contexto de 40.960 tokens por petición con 1 petición concurrente y un máximo de 4.096 tokens de salida según el preset.

Conviene señalar que el propio autor lo etiqueta como runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo subyacente; el nombre sugiere un transformer MoE con 35B totales y 3B activos) |
| Parametros totales | 35B (según el nombre del checkpoint; no confirmado en la información disponible) |
| Parametros activos | 3B (según el nombre del checkpoint; no confirmado en la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen, dividido en 2 shards: `Q4_K_M-00001-of-00002.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) y paquete Loom (`.loom` + `model.json`) |
| Concurrencia | 1 petición concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo original sí la soporta) |
| Decodificación especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo. Por el identificador `Qwen4-35B-A3B-Unbound` se infiere una familia Qwen de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, pero esta información no está confirmada en la documentación proporcionada. Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La innovación técnica destacable no está en el modelo sino en el runtime: `loom-port` genera programas `.loom` que ejecutan el GGUF sin modificar sobre `hrx-loom` (ROCm/hrx-system), con dos opciones de despliegue relevantes: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. Las mediciones de rendimiento publicadas usan ambas opciones.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con pruebas de prefill documentadas hasta 32k.
- Tool calling: estado "no determinado" en la tabla de características del autor.
- Razonamiento / modo thinking: estado "no determinado" en la tabla de características del autor.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo: estado "no determinado".
- Entrada de imagen: no soportada en Loom, aunque el modelo original sí la admite.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat sobre hardware AMD Strix Halo: el paquete está pensado para ejecutarse en runners con GPU Strix Halo a 85 W, con un rendimiento de decodificación de 46,5-47,5 tokens/s, lo que permite atender un asistente conversacional local con latencia interactiva.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de ~254-259 tokens/s para documentos de 1k a 32k, es adecuado para resumir o extraer información de documentos extensos en entornos sin conexión a la nube.
- Integración en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores existentes que esperan el esquema de OpenAI, sin adaptadores adicionales.
- Evaluación de runtimes alternativos frente a llama.cpp: el paquete incluye una comparativa reproducible (mismo GGUF, mismo runner, mismos prompts) que lo convierte en una referencia útil para medir el rendimiento de Loom frente a llama.cpp ROCm en Strix Halo.
- Prototipado de despliegues en un solo stream: con concurrencia limitada a 1 petición, encaja en escenarios de un único usuario o de trabajos por lotes secuenciales donde no se requiere escalado horizontal.
- Pruebas de portabilidad de checkpoints GGUF a Loom: sirve como ejemplo de cómo `loom-port` transforma un GGUF Q4_K_M en un paquete `.loom` servible, útil para quienes quieran portar otros modelos de la misma familia.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, el mismo runner y los mismos prompts. Los valores son la mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,5 | +8 % |
| Decode tok/s, contexto 2k | 46,7 | +9 % |
| Decode tok/s, contexto 32k | 46,5 | +15 % |
| Prefill tok/s, documento 1k | 254,2 | -75 % |
| Prefill tok/s, documento 2k | 255,7 | -76 % |
| Prefill tok/s, documento 8k | 253,3 | -78 % |
| Prefill tok/s, documento 16k | 258,9 | -76 % |
| Prefill tok/s, documento 32k | 258,8 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología relevante: llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom se sirvió con espera activa; no hubo barrido de ajuste en ninguno de los dos motores; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; un margen dentro de ±3 % se considera empate. Medición realizada el 2026-12-20 en un runner X2-LA05-S01-D04 con `hrx-loom` `loom-serve` del commit `85a695125d` de `loom-port` (hrx-system `cffb8e5`). Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint Q4_K_M de un modelo de 35B ocupa aproximadamente 20-22 GB en disco (repartido en 2 shards), por lo que se requiere una GPU con al menos esa capacidad de memoria unificada o dedicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), según los runners DevLab Dispatch usados en las mediciones.
- Cabe en GPU de consumo: sí, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA o AMD discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom`). La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado: 47,5 tokens/s de decodificación en prompt corto, 46,5 tokens/s con 32k de contexto y ~254-259 tokens/s de prefill, medidos en Strix Halo a 85 W.
- Latencia: no disponible de forma desagregada; el prefill de un documento de 32k a ~259 tokens/s implica del orden de 120 segundos antes del primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom` | 35B totales / 3B activos (según nombre) | 40.960 tokens (preset Loom) | 47,5 tok/s decode, ~255 tok/s prefill en Strix Halo | MIT | Paquete Loom; requiere `loom-serve` del commit `85a695125d` |
| `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` | 35B totales / 3B activos (según nombre) | no disponible | no disponible | MIT (heredada) | GGUF Q4_K_M en Hugging Face; ejecutable con llama.cpp |
| llama.cpp ROCm `b1412` sobre el mismo GGUF | 35B totales / 3B activos | 65.536 configurado en la comparativa (`-c 65536`) | Inferior en decode (+8 % a +15 % para Loom) y superior en prefill (+75 % a +78 % para llama.cpp) | MIT (herramienta) | Ampliamente disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Rendimiento de prefill muy inferior a llama.cpp: entre un 75 % y un 78 % por debajo en documentos de 1k a 32k, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 petición simultánea en el preset, lo que impide servir a varios usuarios a la vez sin instancias adicionales.
- Entrada de imagen no soportada por Loom, pese a que el modelo original sí la admite.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado": no hay evidencia de que funcionen correctamente en este paquete.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la información disponible, por lo que no está demostrado que las salidas coincidan con la referencia de llama.cpp.
- Decodificación especulativa no aplicable: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo de 35B cuantizado a Q4_K_M, cabe esperar degradación de precisión respecto a la versión en punto flotante, aunque no hay mediciones que lo cuantifiquen.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base, que también declara MIT.
- Las mediciones se realizaron en runners Strix Halo a 85 W y los runners varían entre sesiones, por lo que los valores no son directamente extrapolables a otro hardware.
- El margen de ±3 % se considera empate dentro del ruido del mismo runner.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom
- Checkpoint base GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Repositorio de hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50617401819
