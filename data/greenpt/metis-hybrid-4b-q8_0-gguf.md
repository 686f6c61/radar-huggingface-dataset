# GreenPT/metis-hybrid-4b-Q8_0-GGUF

## Resumen

Metis Hybrid 4B es un modelo de decisión construido sobre el backbone de Qwen/Qwen3.5-4B (4.205.751.296 parámetros) y publicado por GreenPT. No es un modelo conversacional al uso: combina una ruta de texto convencional con una ruta de decisión que, mediante una cabeza de puntero (pointer head) y un calibrador por entrada, emite una respuesta seleccionada entre opciones con una probabilidad calibrada. El repositorio que nos ocupa contiene la conversión a GGUF en cuantización Q8_0 del modelo fusionado, junto con los artefactos de la cabeza y el calibrador sin modificar.

La relevancia del modelo está en su enfoque: en lugar de generar la respuesta libremente, lee los estados ocultos finales en posiciones concretas (la etiqueta de decisión y el último token de cada línea de opción) y produce una elección con una probabilidad servida calibrada (ECE de 0,034 en todas las filas). Esto lo hace adecuado para tareas de selección, clasificación entre alternativas y evaluación automática, donde la calibración importa tanto como la precisión.

El modelo se distribuye bajo licencia "other" (no estándar), está etiquetado como compatible con Jev y con endpoints, y su tamaño de repositorio es de 4,5 GB. La conversión se realizó con llama.cpp v0.6.0, descartando la capa MTP del modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B) con cabeza de puntero y calibrador externos |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (este repo); tambien existen BF16 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (fichero `integrated-decisions-v2-4b-Q8_0.gguf`) + `decision_head.pt`, `calibrator.pt`, `decision_config.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y añade una ruta de decisión sobre el backbone. La conversión a GGUF se hizo con llama.cpp v0.6.0, conservando el modelo de texto y descartando la capa MTP. La cabeza de puntero y el calibrador se distribuyen como ficheros PyTorch (`decision_head.pt`, `calibrator.pt`) y se ejecutan fuera de llama.cpp, sin necesidad de GPU; el paquete `integrated_decisions_v2/` incluye el formato de prompt (`format.encode_prompt`), el código de la cabeza y el del calibrador.

La ruta de decisión requiere un prefill único hacia `<decide>` con un contexto de llama.cpp configurado con `embeddings = true`, `pooling_type = LLAMA_POOLING_TYPE_NONE` y salidas marcadas en `<decide>` y en el último token de cada línea de opción; esas filas son los estados ocultos finales post-norm que lee la cabeza. La ruta de texto es un chat ordinario con el GGUF, con el modo de razonamiento desactivado y parada en `<|im_end|>`. El autor indica que la cabeza y el calibrador son los liberados y leen los estados ocultos finales de cada variante, con los mismos ids de token del mismo tokenizador, de modo que solo cambian los pesos del backbone y el runtime. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Ruta de decisión: selecciona una opción entre varias y devuelve una probabilidad calibrada por entrada, con ECE servido de 0,034 en todas las filas.
- Ruta de texto: generación conversacional ordinaria con el GGUF, con el modo de razonamiento desactivado y parada en `<|im_end|>`.
- Calibración por entrada mediante calibrador dedicado (`calibrator.pt`).
- Compatibilidad con Jev (etiqueta `jev-compatible`) y con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponible; la model card menciona el modo de razonamiento desactivado en la ruta de texto.

## Casos de uso

- Selección entre alternativas en pipelines de evaluación: el modelo lee los estados ocultos en las posiciones de cada opción y devuelve una elección con probabilidad calibrada, lo que permite umbralizar decisiones automáticamente.
- Evaluación automática de respuestas (LLM-as-judge acotado): con una ECE de 0,034 en todas las filas, la probabilidad servida es utilizable como señal de confianza en lugar de un simple argmax.
- Clasificación de intenciones en atención al cliente: la ruta de decisión elige entre un conjunto fijo de intenciones con una latencia mediana de 62 ms por decisión en A100.
- Filtrado y enrutado en pipelines de CI/CD: la decisión por opciones permite enrutar artefactos o resultados de tests a una rama concreta con una confianza cuantificada.
- Moderación o triaje de contenido: selección entre categorías predefinidas con probabilidad calibrada, útil para decidir si escalar a revisión humana.
- Despliegue en entornos sin GPU para la cabeza: la cabeza y el calibrador corren en PyTorch sin GPU, y el GGUF de 4,5 GB puede servirse en llama.cpp con `hidden.cpp` como herramienta mínima.
- Ruta conversacional auxiliar: chat ordinario con el GGUF cuando se necesita texto libre además de la decisión, con parada en `<|im_end|>`.

## Benchmarks y rendimiento

| Metrica | adapter bf16 (servido) | BF16 GGUF | Q8_0 GGUF (este repo) | Q4_K_M GGUF |
|---|---|---|---|---|
| Pesos | 9,32 GB base + 85 MB adapter | 8,42 GB | 4,48 GB | 2,71 GB |
| JevBench public (n=231) | 84,0% | 84,4% | 84,8% | 83,5% |
| JevBench hard (n=111) | 69,4% | 70,3% | 71,2% | 68,5% |
| JevBench original (n=72) | 95,8% | 95,8% | 95,8% | 95,8% |
| JevBench easy (n=48) | 100,0% | 100,0% | 100,0% | 100,0% |
| held-out PIQA/ANLI/WinoGrande (n=1.200) | 72,2% | 72,2% | 71,7% | 72,2% |
| in-domain (n=1.198) | 89,2% | 89,2% | 89,2% | 88,8% |
| generated dev (n=900) | 81,7% | 81,3% | 81,7% | 80,7% |
| ECE servido, todas las filas | 0,032 | 0,032 | 0,034 | 0,038 |
| ECE servido, JevBench hard | 0,108 | 0,097 | 0,117 | 0,151 |
| Misma respuesta que el adapter, todas las filas | 100% | 99,7% | 99,3% | 95,3% |
| right→wrong / wrong→right vs adapter | – | 6 / 3 | 14 / 9 | 84 / 69 |
| Cambio medio de probabilidad servida vs adapter | – | 0,002 | 0,005 | 0,034 |
| Prefill p50 / p95, L4 (todas las filas) | 74 / 184 ms | 75 / 265 ms | 67 / 237 ms | 63 / 240 ms |
| llama-bench L4: prompt / generación tok/s | – | 3.233 / 29 | 3.536 / 48 | 3.467 / 71 |

Medición de latencia de decisión: 62 ms de mediana y 689 ms de percentil 95 por decisión, sobre los 231 ítems públicos de JevBench (mediana de 115 tokens), en una A100 de 80 GB con llama.cpp v0.6.0 y todas las capas en GPU (revisión `1a00022e`). La memoria de GPU no se registró en esa ejecución. El autor indica que el tokenizador de llama.cpp reproduce los ids de HF en 24 de 24 prompts comprobados.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa 4,5 GB; la variante Q4_K_M ocupa 2,71 GB y la BF16, 8,42 GB. La cabeza y el calibrador se ejecutan en PyTorch y no necesitan GPU.
- GPU recomendadas: A100 de 80 GB para las mediciones publicadas; L4 para prefill y llama-bench. No se detalla el requisito mínimo de VRAM para la ruta de decisión.
- Cabe en GPU de consumo: no confirmado en la información disponible; por tamaño de pesos, la variante Q4_K_M (2,71 GB) es la más plausible para GPUs de consumo, pero el autor no lo ha verificado.
- Opciones de despliegue: llama.cpp v0.6.0 con `hidden.cpp` para la ruta de decisión (contexto con `embeddings = true`, `pooling_type = LLAMA_POOLING_TYPE_NONE`); chat ordinario con el GGUF para la ruta de texto. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 62 ms de mediana y 689 ms de p95 por decisión en A100; en L4, prefill p50/p95 de 67/237 ms y llama-bench de 3.536 tok/s de prompt y 48 tok/s de generación para Q8_0. El uso solo con CPU no se probó.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis Hybrid 4B Q8_0 (este repo) | 4.205.751.296 | no disponible | JevBench public 84,8%; ECE 0,034 | other | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | 4.205.751.296 | no disponible | no disponible en esta ficha | no disponible | HF |
| Adapter Metis Hybrid 4B bf16 (servido) | 9,32 GB base + 85 MB adapter | no disponible | JevBench public 84,0%; ECE 0,032 | other | HF |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría de decisión en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial; no es una licencia estándar tipo Apache o MIT.
- La ruta de decisión exige una configuración específica de llama.cpp (`embeddings = true`, `pooling_type = LLAMA_POOLING_TYPE_NONE`) y el uso de `hidden.cpp`; no es un simple chat con el GGUF.
- El modo de razonamiento debe estar desactivado en la ruta de texto y la parada debe fijarse en `<|im_end|>`.
- La cuantización Q8_0 produce 14 cambios de acierto a fallo y 9 de fallo a acierto frente al adapter en todas las filas; la Q4_K_M es mucho más agresiva (84/69), por lo que no es intercambiable sin reevaluar.
- El ECE en JevBench hard sube a 0,117 en Q8_0 (frente a 0,097 en BF16), lo que indica peor calibración en los casos difíciles.
- El cambio de probabilidad servida incluye respuestas Noul cerca de 0,5: el suelo de Noul mueve una respuesta inclinada a 0,8 o 0,2, de modo que un pequeño desplazamiento a través de 0,5 aparece como un cambio de 0,6.
- No se han publicado datos de sesgos, riesgo de alucinación, cobertura de idiomas ni longitud de contexto en la información disponible.
- El uso solo con CPU no se probó; la memoria de GPU no se registró en la ejecución de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-4b-Q8_0-GGUF
- Modelo fusionado: https://huggingface.co/GreenPT/metis-hybrid-4b-merged
- Adapter fuente: https://huggingface.co/GreenPT/metis-hybrid-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
