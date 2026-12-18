# loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante cuantizada Q4_K_M (`RVN-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, que traduce el grafo del modelo a programas Loom ejecutables sobre ROCm/hrx-system.

El valor del paquete es de infraestructura: permite servir el modelo de 27B en hardware AMD (en concreto Strix Halo, gfx1151) mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI (`/v1/chat/completions`). El checkpoint base es un Qwen3.8-27B con modificaciones de "abliteration" (eliminación de rechazos) y ajuste "Heretic", por lo que las capacidades reales del modelo subyacente no están documentadas en esta ficha.

Es relevante ahora porque demuestra un camino alternativo a llama.cpp para inferencia en GPUs AMD integradas, aunque el propio autor advierte de que el runtime es un borrador (`loom-port c78994a957`) y de que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27B (según el nombre del checkpoint; no verificado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF, `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas Loom `.loom` + `weights.loom`) |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del checkpoint base más allá de su nombre (`Qwen3.8-27B`), que sugiere una familia Qwen de 27.000 millones de parámetros. El paquete Loom no modifica los pesos: `loom-port` genera programas (`.loom`) que reproducen el grafo de inferencia del GGUF original, con `tokenizer.json` y `llm_config.json` como artefactos auxiliares. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

Las innovaciones técnicas relevantes son de runtime, no de modelo: generación de kernels Loom a partir del GGUF, backends ROCm/hrx-system, opción `--pool_backing=fixed` para reservar memoria de forma determinista, y `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU. El autor indica que la decodificación especulativa no aplica y que el soporte de visión del modelo original no está implementado en Loom.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado "no determinado" en la ficha.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento: estado "no determinado".
- Entrada de imagen: no soportada por Loom (el modelo original sí la tiene).
- Entrada/salida de audio: no aplica.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado".
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio local de chat en un equipo con AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, adecuado para asistentes personales o prototipos sin depender de la nube.
- Evaluación de runtime alternativo a llama.cpp: útil para equipos que quieren comparar Loom frente a llama.cpp en la misma GPU AMD, con las puertas de corrección (`golden`, `compare`, `kl`) como criterio de aceptación.
- Integración en pipelines de desarrollo con Lemonade: `lemonade pull` descarga el paquete y lo sirve, lo que permite conectar clientes que ya hablan el protocolo de OpenAI sin cambios de código.
- Procesamiento de documentos largos de hasta 40.960 tokens: resúmenes, extracción de entidades o preguntas sobre contratos e informes que caben en la ventana del preset.
- Generación de texto creativo o de código en entornos con requisitos de contenido relajados: el checkpoint base incorpora abliteration, orientado a reducir rechazos, aunque su calidad no está verificada en esta ficha.
- Pruebas de concepto de agentes de un solo hilo: con concurrencia 1 y tool calling no determinado, sirve para validar flujos secuenciales antes de escalar a un runtime de producción.
- Benchmarking de kernels en gfx1151: el paquete incluye `REPORT.md` con el método de medición, útil para reproducir pruebas de rendimiento en Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Para un modelo de 27B en Q4_K_M, la estimación habitual ronda los 16-18 GB de pesos, más overhead de contexto y KV cache; no confirmado por el autor.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no documentada; el paquete está orientado a ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde `loom-port c78994a957`), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; el autor indica que las mediciones en Strix Halo están pendientes.
- Nota de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B (según nombre) | 40.960 tokens | Loom (borrador) | MIT | Publicado, sin mediciones |
| slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF | 27B (según nombre) | no disponible | llama.cpp / GGUF | MIT (heredada) | Checkpoint base |
| Qwen3-32B (referencia de familia) | 32B | hasta 128K en versiones estándar | llama.cpp, vLLM, TGI | Apache 2.0 en versiones estándar | No verificado en esta búsqueda |

La comparación con alternativas de la misma categoría no está respaldada por datos de la información proporcionada; los datos de Qwen3-32B son orientativos y no proceden de la búsqueda.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra `loom-port c78994a957` y ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no los sirven.
- Sin evidencia de corrección: todas las puertas de la ficha aparecen como "not yet re-measured"; no hay garantía de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se puede estimar latencia ni throughput.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling, razonamiento y muestreo sin determinar.
- Visión no soportada por Loom, aunque el modelo original la tenga.
- El checkpoint base ha sido sometido a abliteration ("uncensored"), lo que puede aumentar la probabilidad de contenido dañino o inexacto y reduce las salvaguardas; no se han publicado evaluaciones de calidad ni de seguridad.
- Licencia MIT declarada en la ficha, pero conviene verificar la licencia del checkpoint base y de la familia Qwen subyacente antes de uso comercial.
- Idiomas soportados no documentados.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/slevinw-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/slevinw/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
