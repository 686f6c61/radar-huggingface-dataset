# GreenPT/metis-hybrid-4b-Q4_K_M-GGUF

## Resumen

Metis Hybrid 4B es un modelo de decisión derivado de Qwen/Qwen3.5-4B, desarrollado por GreenPT. No es un modelo generativo al uso: combina una ruta de texto conversacional estándar con una ruta de decisión que emplea una cabeza de puntero (pointer head) y un calibrador por entrada para seleccionar entre opciones en formato de elección múltiple. Esta ficha cubre la variante cuantizada Q4_K_M en formato GGUF, publicada junto con los artefactos de la cabeza y el calibrador en PyTorch.

El modelo base tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se distribuye como un GGUF de 2,71 GB que se ejecuta en llama.cpp. La ruta de decisión requiere una única pasada de prefill marcando posiciones concretas (el token `<decide>` y el último token de cada línea de opción) y leyendo los estados ocultos post-normalización; la cabeza y el calibrador procesan esas filas sin necesidad de GPU.

Su relevancia radica en el enfoque: separa la decisión de la generación, con calibración explícita de probabilidades (ECE servido de 0,038 en todas las filas) y una evaluación sobre un conjunto público de 231 ítems (JevBench), además de conjuntos held-out y de dominio. Es un modelo pensado para tareas de clasificación y elección, no para generación abierta de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con cabeza de puntero (pointer head) y calibrador por entrada para la ruta de decisión |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); el autor publica también BF16 y Q8_0 GGUF |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (modelo principal) + `decision_head.pt`, `calibrator.pt` y `decision_config.json` en PyTorch |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se publica como un modelo fusionado (merged) más un adaptador de origen (`GreenPT/metis-hybrid-4b`, ronda 2). La conversión a GGUF se realizó con llama.cpp v0.6.0, descartando la capa MTP (multi-token prediction) y conservando únicamente el modelo de texto. La innovación principal es la ruta de decisión: una cabeza de puntero lee los estados ocultos finales post-normalización en posiciones específicas (token `<decide>` y último token de cada opción) y un calibrador por entrada transforma las puntuaciones en probabilidades servidas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que la cabeza y el calibrador son los publicados originalmente y que solo cambian los pesos del backbone y el runtime entre variantes. La decodificación de la ruta de texto es chat convencional con thinking desactivado y parada en `<|im_end|>`.

## Capacidades

- Ruta de decisión: selección entre opciones en formato de elección múltiple mediante cabeza de puntero, con probabilidades calibradas.
- Ruta de texto: chat conversacional ordinario con el GGUF, con thinking desactivado.
- Calibración de probabilidades por entrada (ECE servido de 0,038 en todas las filas).
- Compatibilidad con llama.cpp mediante `hidden.cpp` para extraer los estados ocultos necesarios.
- La cabeza y el calibrador se ejecutan en PyTorch sin GPU.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Clasificación binaria o de elección múltiple en producción: la ruta de decisión permite resolver ítems tipo PIQA, ANLI o WinoGrande con una sola pasada de prefill y probabilidades calibradas, lo que facilita umbrales de confianza fiables.
- Enrutamiento de consultas: usar la cabeza de decisión para elegir entre opciones predefinidas (categorías, intenciones, departamentos) con la calibración como señal de abstención cuando la probabilidad servida se acerca a 0,5.
- Moderación y filtrado por categorías: la ECE baja (0,032-0,038) permite fijar umbrales operativos sin recalibrar manualmente cada lote.
- Evaluación de modelos de decisión: el paquete incluye JevBench y conjuntos held-out, útil para reproducir la comparativa entre variantes BF16, Q8_0 y Q4_K_M.
- Despliegue en CPU o GPU de gama baja para la ruta de decisión: la cabeza y el calibrador no necesitan GPU, y el GGUF de 2,71 GB cabe en memoria de sistema modesta.
- Chat ligero con thinking desactivado: la ruta de texto permite conversaciones sencillas con parada en `<|im_end|>`, adecuada para asistentes de bajo coste.
- Integración en pipelines de CI: el script `hidden.cpp` y el formato de prompt (`format.encode_prompt`) permiten automatizar la extracción de estados y la evaluación de decisiones en cada revisión.

## Benchmarks y rendimiento

| Metrica | Adaptador bf16 (servido) | BF16 GGUF | Q8_0 GGUF | Q4_K_M GGUF (este repo) |
|---|---|---|---|---|
| Pesos | 9,32 GB base + 85 MB adaptador | 8,42 GB | 4,48 GB | 2,71 GB |
| JevBench publico (n=231) | 84,0% | 84,4% | 84,8% | 83,5% |
| JevBench hard (n=111) | 69,4% | 70,3% | 71,2% | 68,5% |
| JevBench original (n=72) | 95,8% | 95,8% | 95,8% | 95,8% |
| JevBench easy (n=48) | 100,0% | 100,0% | 100,0% | 100,0% |
| Held-out PIQA/ANLI/WinoGrande (n=1.200) | 72,2% | 72,2% | 71,7% | 72,2% |
| In-domain (n=1.198) | 89,2% | 89,2% | 89,2% | 88,8% |
| Generated dev (n=900) | 81,7% | 81,3% | 81,7% | 80,7% |
| ECE servido, todas las filas | 0,032 | 0,032 | 0,034 | 0,038 |
| ECE servido, JevBench hard | 0,108 | 0,097 | 0,117 | 0,151 |
| Misma respuesta que el adaptador, todas las filas | 100% | 99,7% | 99,3% | 95,3% |
| Acierto→error / error→acierto vs adaptador | – | 6 / 3 | 14 / 9 | 84 / 69 |
| Cambio medio de probabilidad servida vs adaptador | – | 0,002 | 0,005 | 0,034 |
| Prefill p50 / p95, L4 (todas las filas) | 74 / 184 ms | 75 / 265 ms | 67 / 237 ms | 63 / 240 ms |
| llama-bench L4: prompt / generación tok/s | – | 3.233 / 29 | 3.536 / 48 | 3.467 / 71 |

Medición de la ruta de decisión en una A100 (80 GB) con llama.cpp v0.6.0 y todas las capas en GPU: 231 ítems públicos de JevBench, mediana de 115 tokens, tiempo por decisión mediano de 61 ms y percentil 95 de 703 ms. El consumo de memoria GPU no se registró en esa ejecución. No se probó el uso solo en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,71 GB en disco; la ruta de decisión con todas las capas en GPU se midió en una A100 de 80 GB, aunque el consumo real no se registró. La cabeza y el calibrador se ejecutan en PyTorch sin GPU.
- GPU recomendadas: A100 (80 GB) para la medición publicada; L4 para los datos de prefill y llama-bench. No se documentan requisitos para otras GPU.
- Cabe en GPU de consumo: el tamaño del archivo (2,71 GB) sugiere que sí, pero no se aportan mediciones en GPU de consumo.
- Opciones de despliegue: llama.cpp v0.6.0 con `hidden.cpp` para la ruta de decisión y chat convencional para la ruta de texto. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: prefill p50/p95 de 63/240 ms en L4 para Q4_K_M; llama-bench en L4 con 3.467 tok/s de prompt y 71 tok/s de generación. Tiempo por decisión en A100: 61 ms mediana, 703 ms p95.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench publico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metis Hybrid 4B Q4_K_M (este) | 4.205.751.296 | no disponible | 83,5% | other | GGUF en Hugging Face |
| Metis Hybrid 4B BF16 GGUF | 4.205.751.296 | no disponible | 84,4% | other | GGUF en Hugging Face |
| Metis Hybrid 4B Q8_0 GGUF | 4.205.751.296 | no disponible | 84,8% | other | GGUF en Hugging Face |
| Adaptador bf16 servido | 4.205.751.296 | no disponible | 84,0% | other | Adaptador en Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La licencia es "other": es necesario revisar los términos exactos antes de uso comercial.
- No se documentan los idiomas soportados; la evaluación se realiza sobre conjuntos en inglés (JevBench, PIQA, ANLI, WinoGrande).
- La cuantización Q4_K_M degrada ligeramente el rendimiento: JevBench hard baja de 69,4% (adaptador) a 68,5%, y la ECE en JevBench hard sube de 0,108 a 0,151.
- Solo el 95,3% de las respuestas coinciden con el adaptador en Q4_K_M, con 84 casos de acierto→error y 69 de error→acierto; el cambio medio de probabilidad servida es de 0,034.
- La ruta de decisión exige crear el contexto de llama.cpp con `embeddings = true`, `pooling_type = LLAMA_POOLING_TYPE_NONE` y marcar posiciones concretas; un uso incorrecto invalida las lecturas de la cabeza.
- No se probó el uso solo en CPU ni se registró el consumo de memoria GPU en la medición con A100.
- No hay información sobre sesgos, alucinación en la ruta de texto ni límites de contexto.
- El modelo base Qwen/Qwen3.5-4B y la capa MTP descartada pueden implicar diferencias respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenPT/metis-hybrid-4b-Q4_K_M-GGUF
- Adaptador de origen: https://huggingface.co/GreenPT/metis-hybrid-4b
- Modelo fusionado: https://huggingface.co/GreenPT/metis-hybrid-4b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
