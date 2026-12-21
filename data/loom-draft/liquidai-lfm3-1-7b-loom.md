# loom-draft/LiquidAI-LFM3-1.7B-loom

## Resumen

LiquidAI-LFM3-1.7B-loom es un paquete de despliegue para AMD Loom (extensión `.loom` y fichero `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM3-1.7B-GGUF` (concretamente la cuantización `LFM3-1.7B-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` dentro del ecosistema Loom, una pila de inferencia orientada a GPUs AMD (ROCm/hrx-system) que expone una API compatible con OpenAI en `/v1/chat/completions`. No es un modelo nuevo ni un fine-tuning: los pesos son los del modelo base de LiquidAI, empaquetados para el runtime Loom.

El interés de esta publicación es de infraestructura, no de modelado: sirve como banco de pruebas de un runtime en estado de borrador (*draft runtime*) que promete mejoras de decodificación frente a llama.cpp ROCm en hardware AMD Strix Halo (APUs con memoria unificada). Según la model card, el paquete se generó con `loom-port` (commit `85a695125d`) sin ningún LLM en el bucle, y requiere compilar `loom-serve` desde ese mismo commit porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo subyacente es un LFM3 de 1.7B parámetros, pensado para ejecución local en hardware modesto. Esta ficha documenta tanto el modelo base como el empaquetado Loom, marcando explícitamente qué datos no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; detalles no incluidos en la información proporcionada) |
| Parametros totales | 1.7B (según el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (según la tabla de features del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones del modelo base no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face; el paquete referencia el GGUF externo) |
| Descargas / likes | 145 descargas, 0 likes (en el momento de la consulta) |
| Modelo base | LiquidAI/LFM3-1.7B-GGUF |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base LFM3-1.7B en la documentación proporcionada: ni tipo de bloque (transformer, SSM, híbrido), ni número de capas, ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). La model card de este repositorio no describe el modelo en sí, sino el empaquetado para el runtime Loom.

Lo que sí se documenta es la capa de ejecución: los programas `.loom` se generan con la herramienta `loom-port` (commit `85a695125d`) compilada contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime propios. El runtime expone una API estilo OpenAI, soporta un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y permite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), ajuste con el que se midieron los benchmarks. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens en el preset.
- Tool calling / function calling: no determinado según la tabla de features de la model card.
- Razonamiento / modo thinking: no determinado.
- Razonamiento con esfuerzo configurable (*reasoning effort*): no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponible.
- Concurrencia: 1 petición simultánea en el preset publicado.

## Casos de uso

- Evaluación de runtimes de inferencia en AMD: el paquete sirve para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo hardware y los mismos prompts, tal como se hizo en los benchmarks publicados. Es su caso de uso principal dado el estado de borrador del runtime.
- Prototipado de asistentes locales en APUs Strix Halo: con 1.7B parámetros en Q4_K_M y 40.960 tokens de contexto, el modelo cabe cómodamente en la memoria unificada de estas APUs y permite mantener conversaciones largas sin offload a disco.
- Procesamiento de documentos de hasta 32k tokens en local: el motor alcanza 1.061,8 tok/s de prefill a 32k según las mediciones, lo que hace viable resumir o extraer información de documentos extensos en un equipo de escritorio AMD.
- Integración en aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de código, útil para prototipos que luego migrarán a otro backend.
- Pruebas de regresión de kernels y precisión: la model card define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) pensados para validar los kernels generados contra llama.cpp y contra una ejecución f32 de referencia; el paquete sirve como sujeto de esas pruebas.
- Desarrollo de la propia pila Loom: la publicación documenta el flujo `loom-fetch` + `loom-serve` + Lemonade y permite a desarrolladores reproducir el entorno de borrador con el commit exacto de `loom-port`.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom (hrx-loom `loom-serve` de loom-port `85a695125d`) frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 151,6 | +7 % |
| Decode tok/s, contexto 2k | 149,0 | +8 % |
| Decode tok/s, contexto 32k | 118,1 | +8 % |
| Prefill tok/s, documento 1k | 6.054,3 | +11 % |
| Prefill tok/s, documento 2k | 5.523,9 | -2 % |
| Prefill tok/s, documento 8k | 3.175,4 | -40 % |
| Prefill tok/s, documento 16k | 1.940,3 | -58 % |
| Prefill tok/s, documento 32k | 1.061,8 | -74 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología declarada: mediana de 6 sesiones (cada sesión, mediana de sus muestras: 3 muestras para `decode_32k` y `prefill_8k`, 4 para `decode_2k`, 1 para el resto); sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; medición del 2026-12-20 en el runner X2-LA03-S04-D01. El techo roofline no se calculó.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explícita; un GGUF Q4_K_M de 1.7B ocupa del orden de 1-1,5 GB de pesos, pero la model card no publica cifras de consumo.
- Hardware objetivo declarado: AMD Strix Halo (APU con memoria unificada), etiquetado con el tag `strix-halo`.
- GPU recomendadas: no disponible; el runtime es específico de ROCm/AMD (`--device=amdgpu://`).
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas de escritorio; las mediciones son exclusivamente en Strix Halo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde loom-port `85a695125d`), Lemonade (`lemonade pull loom-draft/LiquidAI-LFM3-1.7B-loom`) y `loom-fetch` para descargar el paquete.
- Latencia y throughput: 151,6 tok/s de decode en prompt corto y 118,1 tok/s con 32k de contexto en Strix Halo a 85 W; prefill de 6.054,3 tok/s a 1k y 1.061,8 tok/s a 32k.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM3-1.7B-loom (este) | 1.7B | 40.960 tokens | MIT | Paquete Loom + GGUF base en HF | Runtime en borrador, solo AMD Strix Halo |
| LiquidAI/LFM3-1.7B-GGUF | 1.7B | no disponible | MIT (heredada) | GGUF en HF | Mismo modelo sin empaquetar; ejecutable con llama.cpp |
| llama.cpp ROCm (`llamacpp-rocm/b1412`) | no aplica (runtime) | 65.536 en la configuración del benchmark | MIT | Público | Motor de referencia usado en la comparativa; gana en prefill a partir de 8k |

No se dispone de datos de otros modelos de 1.7B comparables en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con un commit concreto de loom-port y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: los cuatro gates (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card; no hay validación publicada de que los kernels generados produzcan la misma salida que llama.cpp o que la matemática exacta del modelo.
- Prefill degradado en contextos largos: Loom pierde entre un 40 % y un 74 % frente a llama.cpp en prefill de 8k a 32k, lo que penaliza cargas con documentos extensos.
- Concurrencia limitada a 1 petición simultánea en el preset publicado.
- Tool calling y razonamiento: no determinados; no deben asumirse en producción.
- Sin soporte de imagen ni audio; sin decodificación especulativa.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información disponible; aplican los habituales de un modelo de 1.7B.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que conviene revisar.
- Fecha de creación futura en los metadatos (2026-12-15) y 0 likes: publicación muy reciente y con poca validación comunitaria.
- El repositorio pesa 0.0 GB según los metadatos: el paquete referencia el GGUF externo, no lo incluye.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM3-1.7B-loom
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50577733621
