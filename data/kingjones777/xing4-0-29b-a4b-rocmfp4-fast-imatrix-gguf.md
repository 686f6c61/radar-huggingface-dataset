# kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF es una cuantización en formato GGUF del modelo XingChen-AGI/Xing4.0-29B-A4B, publicada por el usuario kingjones777 el 18 de septiembre de 2026. Se trata de la segunda compilación de la variante FAST, la más pequeña y rápida de las tres que el autor distribuye (frente a las variantes COHERENT y a la compilación estándar ROCmFP4). El modelo base es un transformer de tipo MoE (mezcla de expertos) con atención MLA (Multi-head Latent Attention) y bloques de hiperconexiones mHC, identificado con la arquitectura `xing4` en las herramientas de inferencia.

La relevancia de esta ficha radica en su enfoque específico: ROCmFP4 es un formato de cuantización de 4 bits diseñado para GPU AMD, con 4,25 bits por peso y una escala por cada 32 pesos. La compilación ocupa 16,7 GB en el repositorio, define un promedio de 4,27 bits por peso y está calibrada con imatrix para maximizar la fidelidad de la cuantización. El modelo declara una ventana de contexto de 262.144 tokens, aunque en el hardware de referencia (AMD Ryzen AI Max+ 395 «Strix Halo», gfx1151, 123 GiB unificados) el mayor contexto que se ha conseguido operar es de 32.768 tokens con MTP activado.

Pese a su licencia Apache 2.0, la carga del modelo exige un fork específico de llama.cpp (ROCmFPX, rama `xing4-port`), ya que los tipos de tensor ROCmFP4 superan el `GGML_TYPE_COUNT` estándar y la arquitectura `xing4` no existe en la versión oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA (n_embd_head_k=192, n_embd_head_v=128) e hiperconexiones mHC; 41 bloques, con bloque 40 como MTP (nextn_predict_layers=1) |
| Parametros totales | 31.215.031.088 (~31,2 mil millones) |
| Parametros activos | ~4 mil millones (denominación A4B; dato exacto no disponible) |
| Longitud de contexto | 262.144 declarada; 32.768 operativo en hardware de referencia con MTP activado |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso), Q4_K, Q8_0 y FP32 en componentes concretos; media de 4,27 bits/peso |
| Idiomas soportados | No disponible (la traza de razonamiento es frecuentemente en chino, incluso en respuestas en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos de tensor ROCmFP4 ≥ 100, incompatibles con llama.cpp oficial) |

## Arquitectura y entrenamiento

El modelo base XingChen-AGI/Xing4.0-29B-A4B emplea una arquitectura MoE identificada como `xing4`, que combina dos innovaciones estructurales: hiperconexiones mHC y atención MLA con dimensiones de cabeza asimétricas (`n_embd_head_k=192`, `n_embd_head_v=128`). El `block_count` es 41 y el bloque 40 actúa como bloque MTP (Multi-Token Prediction), lo que permite decodificación especulativa integrada en los propios pesos del modelo. La cuantización ROCmFP4 se aplica a expertos, cabeza de draft integrada, atención, embedding de entrada, expertos compartidos y capas feed-forward; los routers se mantienen en FP32 para preservar la selección de expertos, y la cabeza de salida y la de draft se cuantizan en Q4_K y Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Respecto a la cuantización, se calibra con un fichero `xing4.imatrix` de 88 MB generado sobre 552 entradas y 598 fragmentos. La validación del port frente a `transformers` en BF16 con tokens idénticos dio una perplejidad de 8,3608 (port) frente a 8,4252 (transformers); conviene advertir que `llama-perplexity` puntúa solo la segunda mitad de cada ventana y que un script ingenuo arroja 11,91 para el mismo modelo.

## Capacidades

- Generación de texto conversacional con modo de razonamiento activado por defecto (etiquetas think). El campo `reasoning_content` se separa correctamente en `llama-server`.
- Tool calling / function calling verificado en este fichero concreto: `finish_reason: tool_calls` y llamada resuelta `get_weather({"city":"Tokyo","unit":"celsius"})`.
- Razonamiento multi-paso con presupuesto elevado de tokens: una respuesta de dos frases consumió 569 tokens de finalización.
- Decodificación especulativa mediante MTP integrado (`--spec-type draft-mtp --spec-draft-n-max 1`), con longitud media aceptada de 1,65 y ganancia medida del 48,9 % en decodificación (12,67 → 18,87 t/s).
- Arquitectura MoE con 4 mil millones de parámetros activos sobre 31,2 mil millones totales, lo que reduce el coste computacional por token.
- Soporte de arquitectura de 41 bloques con MTP built-in; el modelo expone `nextn_predict_layers=1`.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: es el escenario nativo de esta compilación. Con 15,51 GiB de fichero y 123 GiB de memoria unificada, permite servir el modelo con 32.768 tokens de contexto y MTP activado, siendo la variante FAST la opción de menor latencia de la familia.
- Asistentes conversacionales con tool calling: el modelo emite llamadas a herramientas verificadas en el propio fichero (`finish_reason: tool_calls`), lo que permite integrarlo en agentes que consultan APIs (meteorología, bases de datos, sistemas internos) a través de `llama-server --jinja`.
- Agentes con razonamiento multi-paso: el modo de pensamiento permite encadenar subtareas; el coste observado (569 tokens para una respuesta corta) implica presupuestar al menos 600 tokens de finalización para evitar respuestas vacías.
- Procesamiento de documentos de hasta 32.768 tokens en producción: la ventana operativa permite analizar informes, contratos o bloques de código extensos, siempre que no se requiera más contexto o se disponga de hardware con memoria suficiente para la KV cache.
- Generación de código asistida con contexto de repositorio: la ventana de 32K y el tool calling permiten construir flujos de asistencia en editorial de código donde el modelo invoca herramientas de búsqueda o ejecución, útil en entornos con GPU AMD donde el consumo de VRAM es crítico.
- Experimentación con decodificación especulativa MTP: el modelo incorpora el bloque MTP en los pesos, lo que permite a investigadores reproducir y comparar configuraciones (`--spec-draft-n-max 1` frente a `2` y `off`) sin modelos draft externos; es un caso de uso de evaluación de técnicas de inferencia.
- Despliegue cuantizado de bajo coste por token: con 4,27 bits por peso y 4 mil millones de parámetros activos, es apto para entornos de inferencia donde el presupuesto de memoria es ajustado y no se necesita la máxima fidelidad (la variante COHERENT mide mejor perplejidad).

## Benchmarks y rendimiento

Resultados medidos en AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151), ROCm 7.2.4, 123 GiB unificados, caja en silencio. `llama-perplexity -f wiki.test.raw -c 512 --chunks 32 -ub 64 -ngl 99 -fit off`; `llama-bench -p 512 -n 128 -ngl 99 -r 3`.

| Compilación | PPL | Delta frente a FAST base | tg128 | pp512 |
|---|---:|---:|---:|---:|
| FAST base | 9,2258 ± 0,282 | — | — | — |
| **FAST segunda build (esta)** | **9,1506 ± 0,280** | **−0,8 %** | **29,69 t/s** | **830,8 t/s** |
| COHERENT | 9,0639 ± 0,274 | −1,8 % | — | — |

Validación del port frente a `transformers` en BF16 (mismos tokens):

| Implementación | PPL |
|---|---:|
| Port ROCmFPX, BF16 | 8,3608 |
| HF `transformers` BF16, tokens idénticos | 8,4252 |

Rendimiento de decodificación especulativa MTP (fichero STRIX_LEAN, prompt 589 tokens, 160 tokens generados, contexto 32K, ROCm0, 2026-09-19):

| `--spec-type` | Prefill | Decode | Delta vs off | Longitud media aceptada |
|---|---:|---:|---:|---:|
| off | 454,8 t/s | 12,67 t/s | — | — |
| `draft-mtp --spec-draft-n-max 1` | 388,9 t/s | **18,87 t/s** | **+48,9 %** | 1,65 |
| `draft-mtp --spec-draft-n-max 2` | 411,9 t/s | 14,45 t/s | +14,0 % | 1,83 |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del fichero: 15,51 GiB (compilación FAST imatrix; repositorio de 16,7 GB).
- La compilación requiere un fork de llama.cpp: ROCmFPX, rama `xing4-port`, fijado en el commit `cbc2cd5`. La rama `main` de ese fork no soporta `xing4`, y llama.cpp oficial no carga los tipos ROCmFP4.
- Hardware de referencia probado: AMD Ryzen AI Max+ 395 «Strix Halo» con gfx1151, ROCm 7.2.4 y 123 GiB de memoria unificada.
- Contexto operativo en ese hardware: 32.768 tokens con MTP activado. Con 131.072 falla (`failed to create MTP context`) y los 262.144 declarados no se alcanzan (209.920 MiB de asignación de KV, unos 0,80 MiB por token sin comprimir).
- La cuantización de KV (`-ctk q8_0 -ctv q8_0`) se ignora silenciosamente en esta arquitectura: no se debe planificar el contexto contando con KV cuantizada.
- Out-of-the-box no se ha probado más allá de 32K ni el backend Vulkan.
- Comando de lanzamiento documentado: `llama-server -m <fichero>.gguf -c 32768 -ngl 99 -fit off --jinja`.
- Para ejecutar el modelo base en BF16 con el backend ROCm sobre gfx1151 es obligatorio `-ub 64`; con `-ub 512` se obtuvieron valores erróneos (PPL 318.130). Reproducible con `test-backend-ops -o MUL_MAT_ID` (1311 fallos de 1).
- No se indican GPU de consumo general ni otros backends (vLLM, TGI, Ollama) como soportados en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B ROCmFP4 FAST imatrix (esta) | 31,2B totales / ~4B activos | 262.144 declarada; 32.768 operativos | 9,1506 | Apache 2.0 | GGUF con fork ROCmFPX |
| Xing4.0-29B-A4B ROCmFP4 (estándar) | 31,2B / ~4B | 262.144 | No disponible en la información | Apache 2.0 | GGUF con fork ROCmFPX |
| Xing4.0-29B-A4B COHERENT | 31,2B / ~4B | 262.144 | 9,0639 | Apache 2.0 | GGUF con fork ROCmFPX |
| XingChen-AGI/Xing4.0-29B-A4B (base BF16) | 31,2B / ~4B | 262.144 | 8,3608 (port BF16) | Apache 2.0 | Hugging Face, pesos originales |

## Limitaciones y advertencias

- El modelo es de razonamiento con modo de pensamiento activado por defecto; con `max_tokens: 200` devuelve contenido vacío y se recomienda presupuestar al menos 600 tokens.
- La traza de razonamiento es con frecuencia en chino incluso cuando la respuesta final es en inglés; los idiomas soportados no están declarados en los metadatos.
- El contexto real en el hardware de referencia cae de 262.144 a 32.768 al usar MTP, y la cuantización de KV se ignora en gfx1151.
- La ganancia de la segunda build FAST es modesta (−0,8 % de PPL) y no supera a COHERENT (−1,8 %); si la calidad es prioritaria, esta compilación no es la mejor de la familia.
- La PPL se ha medido con `wiki.test.raw` y `llama-perplexity`, que puntúa solo la segunda mitad de cada ventana; comparaciones con scripts propios deben alinearse en ventana o darán resultados muy distintos (11,91 frente a 9,15 en el mismo caso).
- El modelo no se ha probado más allá de 32K de contexto ni con backend Vulkan.
- La carga exige compilación personalizada del fork ROCmFPX; los tipos de tensor ROCmFP4 (≥ 100) no son reconocidos por llama.cpp oficial ni por la etiqueta de precisión de Hugging Face.
- No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K), por lo que no existe evidencia de rendimiento comparativo en esas dimensiones.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni riesgos de alucinación específicos; en vista del modo de razonamiento por defecto y la longitud de traza, el riesgo de generación verbosa o alucinación en tareas abiertas debe tratarse como no evaluado.
- La licencia Apache 2.0 permite uso comercial, pero no cubre las modificaciones necesarias del fork de llama.cpp; conviene revisar también la licencia del repositorio ROCmFPX antes de desplegar.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-FAST-imatrix-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.0-29B-A4B
- Compilación estándar: https://huggingface.co/kingjones777/Xing4.0-29B-A4B-ROCmFP4-GGUF
- Fork ROCmFPX (rama `xing4-port`, commit `cbc2cd5`): https://github.com/kingjones30/ROCmFPX
