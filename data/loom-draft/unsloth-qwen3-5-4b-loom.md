# loom-draft/unsloth-Qwen3.5-4B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3.5-4B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-4B-GGUF` para ejecutarse sobre el runtime AMD Loom (`hrx-system`). No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato generada automáticamente por `loom-port` a partir del GGUF original sin modificar los pesos.

El objetivo es ofrecer una ruta de inferencia nativa para GPUs AMD (en concreto el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151) con una API compatible con OpenAI (`/v1/chat/completions`), alternativa a llama.cpp en ese hardware. El modelo subyacente es Qwen3.5 de 4B parámetros en cuantización UD-Q4_K_XL, con una ventana de contexto declarada de 40.960 tokens por petición.

Es relevante porque documenta el estado incipiente del ecosistema Loom: el paquete se publica como "draft runtime", requiere compilar `loom-serve` desde un commit concreto de `loom-port`, y las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir en Strix Halo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | 4B (según el nombre del checkpoint base `Qwen3.5-4B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (formato del runtime Loom) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Region | us |
| Descargas / likes | 62 / 0 |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Qwen3.5-4B: no se detallan capas, tipo de atención, ni si incorpora mecanismos híbridos. Lo que sí se documenta es el proceso de empaquetado: `loom-port` (commit `85a695125d`) genera los programas `.loom` y `weights.loom` a partir del GGUF `Qwen3.5-4B-UD-Q4_K_XL.gguf` (revisión `e87f176` de `unsloth/Qwen3.5-4B-GGUF`), sin bucle de LLM en el proceso de generación. El runtime de referencia es `ROCm/hrx-system` en el commit `cffb8e5e85`, con backports de runtime de `loom-port`.

No hay datos sobre tokens de entrenamiento, composición del dataset ni si el modelo base pasó por RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo en sí; las innovaciones del paquete son de infraestructura: generación automática de kernels y programas Loom, soporte de `completion_spin_ns=4294967295` (espera activa de completions de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete declara explícitamente que la decodificación especulativa no aplica (`not applicable`) y que el "reasoning effort" tampoco.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene (el pipeline declarado en Hugging Face es `image-text-to-text`).
- Entrada/salida de audio: no aplica.
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 petición simultánea; la puerta de consistencia bajo concurrencia no está medida.
- Multilingüismo: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Asistente conversacional local en un APU Strix Halo: el modelo se sirve con `loom-serve` en `amdgpu://` y responde por HTTP en `127.0.0.1:8080`, lo que permite integrarlo en aplicaciones de escritorio o notebooks sin depender de la nube.
- Procesamiento de documentos largos de hasta 40k tokens: resúmenes, extracción de información y preguntas y respuestas sobre contratos, informes o código fuente que quepan en esa ventana, aprovechando que el límite de contexto está confirmado en la tarjeta.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `agent`) pensadas para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para validar kernels generados en AMD.
- Prototipado de agentes multi-turno: aunque el soporte de tool calling está sin determinar, la puerta `agent` prevé un bucle de tool calling multi-turno con renderizado exacto del prompt y reutilización de historial; útil para equipos que quieran contribuir a medir esa capacidad.
- Servicio de chat de un solo usuario en estación de trabajo: con concurrencia de 1 petición y 4.096 tokens de salida, encaja en escenarios de asistente personal o copiloto de código local donde no se requiere escalado horizontal.
- Integración vía Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-4B-loom` permite desplegar el paquete desde el gestor de Lemonade, útil para entornos de desarrollo que ya usan esa herramienta y quieren probar el backend Loom.
- Referencia para portar otros GGUF a Loom: el paquete documenta versiones exactas (`loom-card/3`, generador `7742274`), ficheros (`model.json.lock` con sha256 verificados por `loom-fetch`) y comandos de compilación, sirviendo como plantilla reproducible para otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia del checkpoint base, un GGUF de 4B en Q4_K_XL ocupa del orden de 2,5-3 GB de pesos, pero la tarjeta no publica cifras de memoria del runtime Loom.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través del dispositivo `amdgpu://` de `loom-serve`.
- Otras GPU: no disponible. El runtime es de AMD (ROCm/hrx-system); no se documenta soporte para NVIDIA ni para GPUs consumer AMD discretas.
- Cabe en GPU consumer: no confirmado; el único hardware mencionado es un APU con memoria unificada.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte que la versión publicada 0.3.0 y Lemonade todavía no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-4B-loom`).
- Latencia y throughput: no disponible; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar.
- Ajustes de ejecución documentados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-4B-loom` | 4B | 40.960 tokens | Loom (`.loom`, `weights.loom`) sobre AMD | MIT | Draft runtime; gates sin medir |
| `unsloth/Qwen3.5-4B-GGUF` (modelo base) | 4B | no disponible en esta ficha | GGUF (UQ4_K_XL y otras) | MIT (heredada) | Checkpoint de referencia; se ejecuta con llama.cpp y similares |
| llama.cpp como runtime de referencia | n/a (runtime) | según configuración | GGUF | MIT | Referencia usada por las puertas `golden` y `compare` |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. No hay cifras de rendimiento para comparar.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; la versión publicada `hrx-loom 0.3.0` y Lemonade no pueden servirlos todavía sin compilar `loom-serve` desde ese commit.
- Ninguna puerta de corrección tiene evidencia registrada en Strix Halo: no hay medición de fidelidad frente a llama.cpp (`golden`, `compare`, `kl`), ni de sampling, logits, consistencia bajo concurrencia o bucle de agentes.
- Tool calling y razonamiento/thinking figuran como "not determined": no se debe asumir su funcionamiento en producción sin medirlo.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream sí la tiene; el pipeline declarado en Hugging Face (`image-text-to-text`) puede inducir a error.
- Concurrencia limitada a 1 petición: no apto para servir a múltiples usuarios simultáneos.
- Límite de 4.096 tokens de salida por respuesta (preset `max_tokens`), inferior al contexto de entrada.
- Sin datos de idiomas soportados ni de sesgos conocidos; no hay evaluación de alucinación publicada.
- El paquete no modifica los pesos: cualquier limitación del checkpoint Qwen3.5-4B original (sesgos, calidad en idiomas distintos del inglés, etc.) se hereda, aunque no se documenta aquí.
- Licencia MIT declarada en la tarjeta y en los metadatos de Hugging Face; conviene verificar la licencia del checkpoint base `unsloth/Qwen3.5-4B-GGUF` antes de uso comercial.
- El repositorio declara 0.0 GB de tamaño y 0 likes: es un artefacto de bajo uso y sin validación comunitaria.
- Los resultados de búsqueda web obtenidos corresponden a productos homónimos (Loom de grabación de vídeo y la marca textil Loom) y no son relevantes para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-4B-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
