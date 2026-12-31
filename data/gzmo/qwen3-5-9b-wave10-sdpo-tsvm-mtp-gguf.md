# gzmo/Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF

## Resumen

Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF es una cuantización GGUF del modelo Qwen3.5-9B publicada por el usuario gzmo. El artefacto combina un merge de LoRAs especialistas (etiquetado como SDPO y TSV-M en el repositorio) con una cuantización mixta generada mediante imatrix: tensores sensibles en Q8_0 y las capas de feed-forward en Q5_K_M. El archivo principal ocupa 7,53 GiB y conserva intacta la cabeza de predicción multi-token (blk.32.* / mtp.layers.0.*), pensada para decodificación especulativa con llama.cpp. Se distribuye bajo licencia Apache 2.0 con pesos en formato GGUF y está orientado a inferencia conversacional en inglés.

El repositorio, de 24,3 GB en total, incluye varias variantes de cuantización del mismo tamaño. La relevancia actual reside en que el autor reporta que el despliegue con MTP permite reducir el consumo energético frente a Q8_0 completo, con un rendimiento en benchmarks declarado en la model card. Todos los datos de rendimiento son declarados por el autor y no están verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B) |
| Parámetros totales | 9B (según el nombre del modelo; no verificado) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (la model card evalúa RULER/NoLiMa a 16K) |
| Tipos de cuantización | GGUF: Q8_0 en tensores sensibles y Q5_K_M en FFN; variantes adicionales en el mismo repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B, un transformer de aproximadamente 9B parámetros. Sobre él, el autor aplica un merge de cuatro LoRAs especialistas (r=16) entrenadas sobre la misma base: w4_sftrpo (SFT+RPO multidominio), w4_coding (RLVR para código), w5_sftrpo (SFT+RPO dirigido) y w10_sdpo (SDPO con trazas de bwrap). El merge se realiza mediante QR de bajo rango exacto con blanqueo de Procrustes (TSV-M), con un error máximo absoluto reportado de 8,11e-05, copiando de forma literal los 527 tensores no-LoRA, incluida la cabeza MTP (blk.32.* / mtp.layers.0.*).

La cuantización posterior usa imatrix con un esquema mixto de cuatro ejes. El autor afirma que la cabeza MTP se mantiene intacta para habilitar decodificación especulativa con llama.cpp. También declara que no hubo solapamiento de 13-gramas con los conjuntos de evaluación reservados. El entrenamiento de los LoRAs y el proceso de calibración imatrix se detallan parcialmente en la model card; no se proporcionan cifras de tokens de entrenamiento ni composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y resolución de problemas (GSM8K, MATH-500, AIME declarados en los benchmarks).
- Generación y reparación de código (HumanEval, MBPP, LiveCodeBench, BigCodeBench en la evaluación declarada).
- Tool calling / function calling (BFCL evaluado con 93,5% según el autor).
- Soporte de decodificación especulativa mediante cabeza MTP para acelerar la inferencia en llama.cpp.
- Compatible con endpoints y despliegue local vía GGUF.
- Capacidad multilingüe: solo inglés declarado; no se confirma soporte de otros idiomas.
- No se mencionan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistente de código local en estaciones de trabajo: el modelo se puede ejecutar con llama.cpp usando los GGUF y la cabeza MTP para reducir latencia; los benchmarks declarados de HumanEval y LiveCodeBench sugieren utilidad para autocompletado y reparación básica de código.
- Tool calling en agentes de automatización: la puntuación declarada de 93,5% en BFCL indica que puede encadenar llamadas a funciones en flujos multi-paso dentro de pipelines locales.
- Inferencia en GPU de consumo: con 7,53 GiB de peso, cabe en GPU de 16 GB (RTX 5070 Ti según la model card), lo que permite usarlo en prototipado y pruebas sin infraestructura de datacenter.
- Evaluación de despliegues energéticamente eficientes: el autor documenta mediciones NVML de J/attempt y corr/kJ, útil para comparar costes energéticos en entornos edge.
- Integración en servicios conversacionales con contexto medio: la evaluación RULER/NoLiMa a 16K sugiere manejo de ventanas de 16K, aunque la longitud máxima no está confirmada.
- Reproducción de experimentos de merging de LoRAs: el repositorio documenta el recipe TSV-M, útil para investigadores que quieran replicar el merge de especialistas.
- Despliegue con endpoints compatibles: el tag endpoints_compatible indica compatibilidad con infraestructura de serving tipo API.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Resultado |
|---|---|
| ext-bench (HumanEval + MBPP + BFCL + GSM8K, n=2140): 4-Axis Combined Accuracy | 89,53% |
| BFCL Tool-Calling Accuracy (n=400) | 93,5% |
| HumanEval Solo + 1-Turn bwrap Repair (n=164) | 83,54% |
| MATH-500 L4–L5 (n=262), variante Wave-10 | 56,49% |
| AIME 24/25 (n=60), variante Wave-10 | 6,67% |
| LiveCodeBench v5/v6 (n=342), variante Wave-10 | 25,44% |
| BigCodeBench-Hard (n=148), variante Wave-10 | 4,73% |
| RULER / NoLiMa 16K (n=100), variante Wave-10 | 98,00% |
| Hard Un-Saturated Gate combinado (n=912), variante Wave-10 | 37,72% |
| Energía interactiva (-np 1, K=4) en RTX 5070 Ti 16 GiB | 99,9–102,6 J/attempt, 201,4 tok/s, 0,51 s/task |
| Energía batched (-np 8, K=2) | 35,40 J/attempt, 27.545 correct/kJ |
| Dual-GPU data-parallel (2× RTX 5070 Ti, 16 slots) | 999,0 tok/s agregado, 0,1019 s/task |

El autor también reporta que la variante Wave-10 iguala estadísticamente al Q8_0 completo (89,67%, p=0,461) y supera al Qwen3.5-9B-Q8_0 sin ajustar (85,46%) en +4,07 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,53 GiB de pesos GGUF, más overhead de contexto y KV cache; en GPU de 16 GB queda margen para contexto.
- GPU recomendadas: RTX 5070 Ti 16 GiB (medida por el autor), y por tamaño, cualquier GPU con 12–16 GB o más (RTX 4080/4090, A100, H100).
- Cabe en GPU de consumo: sí, en modelos con 12 GB o superior; con 8 GB el ajuste dependerá de la longitud de contexto.
- Opciones de despliegue: llama.cpp (recomendado, con soporte MTP), y por formato GGUF, también Ollama o similares compatibles.
- Latencia y throughput reportados: 201,4 tok/s interactivo y 999,0 tok/s agregado en dual-GPU según el autor.
- Consumo energético declarado: 35,40–102,6 J/attempt según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF | ~9B | No disponible (eval. 16K) | 89,53% ext-bench (autor) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-Q8_0 (raw) | ~9B | No disponible | 85,46% ext-bench (autor) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Dory2.0-4B | ~4B | No disponible | No disponible | No disponible | No disponible |

La comparativa con Dory2.0-4B solo aparece en la model card como referencia energética (389,3–394,9 J frente a 1.301,0 J), sin datos de precisión comparables.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y no están verificados; deben tratarse como orientativos.
- El modelo está orientado solo a inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El proceso de merge de LoRAs y la cuantización mixta pueden introducir degradaciones no detectadas en dominios fuera de las suites evaluadas.
- La decodificación especulativa depende de que el runtime GGUF soporte la cabeza MTP; otros motores pueden ignorarla.
- El repositorio es de autor individual; no hay garantías de mantenimiento ni soporte.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Riesgo de alucinación inherente a modelos de 9B en tareas matemáticas complejas (AIME 6,67–15% en variantes evaluadas).
- La longitud de contexto máxima no está documentada; las pruebas a 16K no confirman el límite real.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/Qwen3.5-9B-Wave10-SDPO-TSVM-MTP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Página del autor: https://www.gzmo.at
- Espacio Pareto interactivo: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Dataset citado: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
