# JMNI-Labs/DeepSeek-V4.1-Flash-1017-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-FLARE es un empaquetado listo para ejecutar del modelo oficial `deepseek-ai/DeepSeek-V4.1-Flash-1017` de DeepSeek-AI, exportado por JMNI-Labs con el runtime `hyperflare` de NVIDIA para clústeres de GB10 (DGX Spark y ASUS GX10, arquitectura SM121 con RoCE). No es un modelo nuevo: es una distribución cuantizada y particionada en tensor-parallel (TP) que permite servir el modelo base sobre hardware de escritorio de NVIDIA en configuraciones de 3, 4 o 6 nodos.

El paquete incluye sharding por filas de prefill y de atención, cuantización NVFP4 del draft head, muestreo con vocabulario paralelo y decodificación especulativa con MTP adaptativo (hasta cinco borradores). El pipeline declarado es `image-text-to-text`, lo que indica que el modelo base es multimodal, y la licencia es MIT, heredada del modelo original.

Su relevancia radica en que demuestra que un modelo de escala frontier puede servirse con latencias y throughputs competitivos (hasta 547,3 tok/s en `8K × C32` y prefill de 11.385 tok/s a 128K en TP4) sobre cuatro nodos GB10, sin GPU de centro de datos. La versión recomendada es la rama `gb10-tp4`, con alternativas `gb10-tp3` y `gb10-tp6`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 128K evaluados en benchmarks del paquete; contexto máximo del modelo base no disponible |
| Tipos de cuantizacion | MXFP4 (tag del repo), NVFP4 para draft head, CSF expert-scale compression |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquetes propietarios de hyperflare; no se indica safetensors ni GGUF |
| Tamano del repo | 1935,5 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 |
| Pipeline | image-text-to-text |
| Hardware objetivo | GB10 (DGX Spark / ASUS GX10, SM121, RoCE) |
| Topologias | TP3 (3 nodos, 478 GiB), TP4 (4 nodos, 483 GiB, recomendada), TP6 (6 nodos, 491 GB) |
| Prefill chunk | TP3: 6.144; TP4: 8.192; TP6: 12.288 tokens |
| Concurrencia de imagen | 4 (TP3 y TP4) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 (número de capas, dimensiones, mecanismo de atención o si emplea MoE). Lo que sí detalla es la arquitectura de despliegue: exportación con `hyperflare` para SM121, sharding por filas de prefill y de atención sobre RoCE, cuantización NVFP4 del draft head, muestreo con vocabulario paralelo y decodificación especulativa MTP con capacidad de 192 tokens y presupuesto de grafo de 80 (151 grafos, 74,74–74,76 GiB fijos por rango en TP4). El paquete TP4 se exportó con `--mtp-only --speculative-token-capacity 192 --speculative-graph-budget 80` y se sirve con `--mtp-adaptive-verification-alpha 1.0`.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card menciona un componente denominado Engram en RAM para la variante TP6, sin más detalles. Tampoco se especifica qué innovaciones arquitectónicas introduce el modelo base respecto a versiones anteriores de DeepSeek.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes con concurrencia de 4 en TP3 y TP4.
- Tool calling con integridad DSML en streaming (corrección `#685` del runtime v0.6.2+).
- Salidas estructuradas y gramáticas de herramientas con paradas de cadena (corrección `#814`).
- Decodificación especulativa MTP adaptativa con hasta cinco borradores.
- Determinismo verificado: 24/24 con KL 0.0000 en las pruebas del paquete.
- Soporte de contexto largo: evaluado hasta 128K sin degradación apreciable en TP4 (349,0 tok/s de media en 6 contextos a 128K).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia multimodal en clúster de escritorio: servir un modelo image-text-to-text de gran escala sobre 4 GB10 con RoCE, útil para laboratorios que quieren evaluar modelos frontier sin acceso a H100 o A100.
- Atención al cliente con contexto largo: el paquete TP4 mantiene 349 tok/s de media a 128K con 6 contextos concurrentes, lo que permite conversaciones multi-turno con historial extenso y documentos adjuntos.
- Generación de código en producción: el soporte de tool calling con integridad DSML y salidas estructuradas permite integrarlo en pipelines de CI/CD y agentes de código; el benchmark Coding Peak reporta 118,6 tok/s de mediana y 126,1 de máximo.
- Procesamiento por lotes de documentos e imágenes: con concurrencia de imagen 4 y prefill de 11.385 tok/s a 128K, es adecuado para ingesta masiva de PDFs o capturas con extracción estructurada.
- Agentes multi-paso: la decodificación especulativa MTP adaptativa y el tool calling permiten bucles de razonamiento con múltiples llamadas a herramientas manteniendo latencia baja en C8–C32.
- Evaluación comparativa de cuantizaciones: el paquete incluye métricas de NLL teacher-forced (−1,4525 frente a −1,4557 de referencia) que permiten medir la pérdida de calidad de la cuantización MXFP4/NVFP4 en tareas propias.
- Despliegue en clústeres de 3 nodos: la variante TP3 alcanza 8.999 tok/s de prefill a 128K con el 75% del hardware de TP4, útil cuando el presupuesto de nodos es limitado.

## Benchmarks y rendimiento

Resultados del paquete TP4 (`gb10-tp4-202612010555`, 4 GB10, RoCE, 2350 MHz, LIL Bench 0.8.0, temperatura 1, salidas de 2.048 tokens):

| Metrica | Valor |
|---|---|
| Decode `8K × C32` | 547,3 tok/s |
| Decode `64K × C16` | 356,9 tok/s |
| Decode `128K × C16` | 355,7 tok/s (media 6 ctx: 349,0) |
| Decode `C8` | 252,4 pico / 245,7 media |
| Decode `C4` | 182,5 pico / 177,5 media |
| Decode `C2` | 124,8 pico / 120,8 media |
| Decode `C1` | 78,6 (128K) / 75,4 media |
| `tetris_bench` | 128,17 avg / 134,49 high / 127,17 mediana |
| Coding Peak | 118,6 med / 119,9 mean / 126,1 max (α=1.0) |
| Prefill 128K | 11.385 tok/s |
| Prefill 8K | 9.996 tok/s (0,82 s) |
| Needle 32K en frío | 2,833 s, PASS |
| Determinismo | 24/24, KL 0.0000 |
| NLL teacher-forced | −1,4525 (referencia −1,4557) |

Resultados del paquete TP3 (`gb10-tp3-202611301245`, 3 GB10):

| Metrica | Valor |
|---|---|
| Prefill 128K | 8.999 tok/s (14,28 s) |
| Prefill 64K | 8.983 tok/s (7,17 s) |
| Needle 32K en frío | 3,495 s (8.747 tok/s), PASS |
| Decode C16 | 263,1 avg / 268,0 pico |
| Decode C1 | 55,1 tok/s (42,53 ms/rd) |
| Coding Peak | 86,7 mediana / 91,1 máximo |
| KV cache | 3,87M tokens con `--memory-limit=-8GiB`; hasta ~8,6–9,8M con `-4GiB`/`-3GiB` |

Mejoras del runtime v0.6.2+ sobre el mismo paquete TP4: +2,8% en C32, +2,8% en 5× Coding Peak, +3,0% en C16, y capacidad de snapshot de prefix-cache 2,47× mayor (7.444 frente a 3.013 slots con `--memory-limit=-8GiB`). Un re-export completo sobre v0.6.2+ regresó un 4–6% en decode `b=1..32`, por lo que se recomienda mantener el core del 2026-12-01 con el runtime nuevo.

No hay resultados de MMLU, HumanEval, GSM8K ni benchmarks académicos estándar en la información disponible.

## Requisitos de hardware

- VRAM: TP4 requiere 4 nodos GB10 con 74,74–74,76 GiB fijos por rango; TP3, 3 nodos; TP6, 6 nodos. El repo completo ocupa 1935,5 GB.
- GPU: exclusivamente GB10 (DGX Spark / ASUS GX10, SM121). No hay soporte documentado para A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencional: requiere clúster de 3 a 6 nodos GB10 conectados por RoCE sobre enlace de 200G por host.
- Despliegue: runtime `hyperflare` de NVIDIA (v0.6.2+ recomendado) con `hyperflare-recipes` y FlashInfer `b12x`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. Destacan 0,82 s de prefill a 8K, 2,833 s en needle 32K en frío y 42,53 ms por ronda en C1 con TP3.
- Memoria KV: dimensionable en tiempo de carga con `--memory-limit` (~1,18M tokens KV por GiB en TP3).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FLARE (TP4) | No disponible | 128K evaluados | 547,3 tok/s en 8K×C32; prefill 11.385 tok/s a 128K | MIT | Hugging Face, 4 GB10 |
| DeepSeek-V4.1-Flash-1017 (base) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017-FLARE (TP3) | No disponible | 128K evaluados | 263,1 tok/s en C16; prefill 8.999 tok/s a 128K | MIT | Hugging Face, 3 GB10 |
| DeepSeek-V4.1-Flash-1017-abliterated-FLARE | No disponible | No disponible | No disponible | No disponible (repo con acceso restringido) | Hugging Face, gated |

No se dispone de datos de benchmarks de los modelos comparables ni de alternativas de otros fabricantes en la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- El paquete está acoplado a hardware GB10 (SM121) y al runtime `hyperflare`; no es portable a otras GPU sin re-exportación.
- El modelo base es multimodal image-text-to-text, pero no se documentan los idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados miden throughput, determinismo y NLL, no calidad factual.
- La cuantización MXFP4 y NVFP4 introduce una pérdida medible de calidad (NLL −1,4525 frente a −1,4557 de referencia), aunque pequeña.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones de uso del modelo base DeepSeek-V4.1-Flash-1017.
- El runtime v0.6.2+ mejora el rendimiento, pero un re-export completo sobre esa versión regresó un 4–6% en decode `b=1..32`; hay que mantener la combinación core 2026-12-01 + runtime nuevo.
- La variante abliterated (WARMIND-1017 v1.1) es un repositorio separado y con acceso restringido; no forma parte de este paquete.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta; es un empaquetado reciente con poca validación comunitaria.
- Diferencias del 5–10% entre celdas adyacentes de los benchmarks están dentro del ruido entre ejecuciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante abliterated: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-abliterated-FLARE
- Referencia de empaquetado: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/tree/gb10
- Runtime hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer b12x: https://github.com/local-inference-lab/flashinfer
- Rama TP4: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-FLARE/tree/gb10-tp4
- Rama TP3: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-FLARE/tree/gb10-tp3
- Rama TP6: https://huggingface.co/JMNI-Labs/DeepSeek-V4.1-Flash-1017-FLARE/tree/gb10-tp6
