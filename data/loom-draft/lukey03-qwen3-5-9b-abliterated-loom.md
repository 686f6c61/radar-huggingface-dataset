# loom-draft/lukey03-Qwen3.5-9B-abliterated-loom

## Resumen

`loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` es un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.5-9B-abliterated-Q4_K_M.gguf` del autor lukey03, un fine-tune "abliterated" (con los mecanismos de rechazo reducidos) de la familia Qwen3.5 de 9.000 millones de parametros. No se trata de un modelo nuevo, sino de una conversión a formato `.loom` (programas y una tarjeta `model.json`) generada con la herramienta `loom-port`, pensada para ejecutarse sobre GPUs AMD Strix Halo (APU con memoria unificada).

Su relevancia es de infraestructura: permite servir el GGUF sin modificaciones mediante una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD, con cifras de prefill entre un 24 % y un 48 % superiores a llama.cpp ROCm en documentos de 1k a 16k tokens, y decodificación prácticamente idéntica (33-40 tokens/s). El paquete declara una ventana de contexto de 40.960 tokens por petición y un límite de 4.096 tokens de salida.

Es importante señalar que se publica como *draft runtime*: los programas generados dependen de una revisión concreta de `loom-port` y no funcionan todavía con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Qwen3.5 con aproximadamente 9.000 millones de parametros, distribuido en GGUF cuantizado a Q4_K_M. El checkpoint base es un fine-tune "abliterated" de lukey03, una técnica de modificación de pesos que reduce la tendencia del modelo a rechazar peticiones; no se dispone de información sobre el dataset de abliteración, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El paquete de Loom no modifica los pesos: `loom-port` genera kernels y programas a partir del GGUF original. El runtime expone la API OpenAI, admite un único stream concurrente y no implementa decodificación especulativa (el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto). Tampoco hay datos de entrenamiento propios del paquete.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos.
- Límite de 4.096 tokens de salida por respuesta (valor del preset `max_tokens`).
- Tool calling / function calling: no determinado en la model card.
- Razonamiento y modo thinking: no determinado; el paquete no expone control de esfuerzo de razonamiento.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada y salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Multilingüismo: no disponible (no se declaran idiomas).
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP en el GGUF).

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: el paquete está optimizado para este hardware y ofrece un endpoint OpenAI sin necesidad de GPU NVIDIA, con 33-40 tokens/s de decodificación en contextos de hasta 32k.
- Procesamiento de documentos largos en local: el prefill de 1.026-1.571 tokens/s en documentos de 1k a 32k permite resumir o extraer información de contratos, informes o expedientes de decenas de miles de tokens en una sola petición.
- Asistente de escritorio o edge con memoria unificada: al caber en una APU con 64-128 GB de memoria compartida, es viable ejecutar el modelo junto al sistema operativo sin GPU dedicada.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar cualquier SDK compatible con OpenAI al servidor local cambiando la URL base, útil para desarrollo sin coste de API.
- Evaluación de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, tal como documenta la model card.
- Generación de texto sin filtros de rechazo en investigación: el fine-tune abliterated reduce las negativas del modelo, lo que puede interesar en estudios de seguridad o en tareas creativas, siempre con las cautelas de la sección de limitaciones.
- Inferencia por lotes de baja concurrencia: con un solo stream, encaja en flujos secuenciales (por ejemplo, generación de fichas o resúmenes uno a uno) más que en servicios de alta concurrencia.

## Benchmarks y rendimiento

La model card publica mediciones de throughput del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre AMD Strix Halo a 85 W, con el mismo GGUF y las mismas peticiones (mediana de 3 sesiones, medida el 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,9 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +0 % |
| Decode tok/s, contexto 32k | 33,1 | +1 % |
| Prefill tok/s, documento 1k | 1.557,2 | +48 % |
| Prefill tok/s, documento 2k | 1.571,3 | +43 % |
| Prefill tok/s, documento 8k | 1.468,1 | +32 % |
| Prefill tok/s, documento 16k | 1.318,7 | +24 % |
| Prefill tok/s, documento 32k | 1.026,8 | +5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_M de un modelo de 9B ocupa aproximadamente 5-6 GB de pesos; con contexto de 40.960 tokens y la caché KV, el consumo total se estima en torno a 8-12 GB, aunque la model card no publica cifras exactas.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), el único dispositivo validado en las mediciones.
- GPU NVIDIA: no se documenta soporte; el runtime es específico de ROCm/AMD.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM si se dispusiera de un runtime compatible; en el caso de Strix Halo, la memoria unificada es el recurso compartido.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: 39,9 tokens/s de decodificación en prompt corto y 1.557 tokens/s de prefill en documento de 1k, según las mediciones en Strix Halo a 85 W.
- Ajustes recomendados: `completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/lukey03-Qwen3.5-9B-abliterated-loom | 9B | 40.960 tokens | MIT | Paquete `.loom` para AMD Strix Halo | Runtime draft, requiere compilar `loom-serve` |
| lukey03/Qwen3.5-9B-abliterated-GGUF | 9B | no disponible | MIT | GGUF para llama.cpp y otros | Checkpoint base sin empaquetar |
| Qwen3.5-9B (modelo original) | 9B | no disponible | no disponible | Pesos originales | Sin abliteración; soporta entrada de imagen |

No se dispone de datos de rendimiento de calidad para comparar los tres modelos; la única comparación publicada es de throughput del runtime Loom frente a llama.cpp ROCm con el mismo GGUF.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` no funcionan con hrx-loom 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: las pruebas de kernels, comparación con llama.cpp y fidelidad de probabilidades (`kl`) aparecen como no verificadas.
- Modelo abliterated: la reducción de rechazos puede aumentar la probabilidad de contenido dañino o inapropiado; requiere filtros y supervisión en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad.
- Contexto efectivo: el límite de 40.960 tokens es del preset Loom; el contexto nativo del modelo base no está documentado.
- Concurrencia limitada a una petición simultánea, lo que descarta servicios de alto tráfico.
- Sin soporte de imagen en Loom aunque el modelo original la admite.
- Idiomas no declarados; no hay garantía de rendimiento multilingüe.
- Licencia MIT: permite uso comercial, pero el modelo base y el fine-tune abliterated pueden tener condiciones adicionales no detalladas.
- Dependencia de hardware AMD Strix Halo; no hay validación en otras GPUs.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lukey03-Qwen3.5-9B-abliterated-loom
- Modelo base: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50585572761
