# kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4

## Resumen

ERNIE-5.5-Flash-Preview-WHT128-HLUT4 es una cuantización de 4 bits publicada por kapitoshkina-ai sobre el checkpoint base `baidu/ERNIE-5.5-Flash-Preview` (y su versión BF16) de Baidu. Se trata de un modelo MoE de texto con 300B parámetros totales y 14B activos, orientado a generación de texto en inglés y chino, con una ventana de contexto declarada de 1M tokens y decodificación especulativa mediante capas draft DSpark (tres capas MoE adicionales, `model.mtp.{0,1,2}`).

La particularidad de esta ficha es el esquema de cuantización: W4A16 con transformada de Walsh-Hadamard de 128 puntos (WHT128), tablas de búsqueda Lloyd-Max (HLUT4) y descomposición LDLQ, con acumulador en FP32. El autor declara 0,012301 nats de KLD sobre el vocabulario completo y 19,3858 dB de SQNR medio, manteniendo en BF16/FP32 la columna no-experta, el indexador disperso DSA de 8 cabezas y la caché KV completa de 1.048.576 tokens.

El repositorio está marcado por el propio autor como **retirado y congelado** como línea base histórica (Wave 11), sustituido en Wave 12 por un esquema nativo E8 + rANS64. La licencia es Apache-2.0, heredada del modelo base. El repo ocupa 331,3 GB y contiene 90 shards `.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa DSA (FlashIndexer) y capas draft DSpark para decodificación especulativa |
| Parametros totales | 299.567.118.278 (300B, según recuento del autor) |
| Parametros activos | 14B (según el autor) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 con WHT128 + HLUT4 (Lloyd-Max) + LDLQ; columna no-experta, indexador DSA y KV en BF16/FP32 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (90 shards indexados) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Baidu con 42 capas de backbone MoE más 3 capas draft DSpark (`model.mtp.0`, `1`, `2`), sumando 23.040 expertos enrutados. La atención emplea DSA (*DeepSeek Sparse Attention*) con un indexador disperso de 8 cabezas, y la decodificación especulativa se apoya en las capas draft DSpark. El autor declara además una caché KV "lossless BF16" de 1M tokens.

Esta variante no ha sido reentrenada: es una cuantización derivada directamente del checkpoint BF16 de Baidu (`baidu/ERNIE-5.5-Flash-Preview-BF16`, ~600 GB). El pipeline aplica una transformada de Walsh-Hadamard de 128 puntos antes de la cuantización a 4 bits con tablas Lloyd-Max y descomposición LDLQ (Cholesky), con acumulación en FP32. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens vistos ni si hubo RLHF o DPO: **no disponible**. Tampoco se detalla el proceso de calibración de las tablas HLUT4.

El autor incluye un paquete de auditoría (`iso-audit-pack/`) con Design-History File y referencias a 22 normas ISO/IEC/FDA y a normativa californiana; se trata de afirmaciones del autor no verificadas de forma independiente en la información disponible.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y matemáticas: no se documentan capacidades específicas ni resultados que las respalden.
- Generación de código: no documentada explícitamente en la información disponible.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Contexto largo de hasta 1.048.576 tokens con caché KV completa en BF16.
- Decodificación especulativa mediante capas draft DSpark (3 capas MoE).
- Modo "thinking": no disponible en la información proporcionada.
- Visión y audio: no soportados (pipeline `text-generation`).
- Ejecución declarada en C++17 sin Python (`bespoke-ernie55-cpp17`), con inferencia determinista y builds reproducibles según el autor.

## Casos de uso

- Análisis de documentos extensos en inglés o chino: con 1M tokens de contexto y caché KV en BF16, el modelo puede procesar contratos, informes o expedientes completos sin troceado, manteniendo coherencia entre secciones distantes.
- Asistencia a la traducción en/zh: el soporte bilingüe permite traducir y resumir documentación técnica entre inglés y chino en una sola pasada.
- Procesamiento por lotes de corpus largos: la cuantización W4A16 reduce el peso del modelo respecto al BF16 (~600 GB) y facilita el despliegue en nodos con menos memoria, siempre que se acepte la pérdida declarada de 0,0123 nats de KLD.
- Generación especulativa de alto rendimiento: las capas draft DSpark permiten acelerar la decodificación en escenarios de baja concurrencia y latencia sensible.
- Despliegue en entornos aislados: el autor declara ejecución sin Python y sin salida de red en tiempo de enlace, lo que encaja en instalaciones air-gapped, aunque no hay verificación independiente.
- Evaluación comparativa de esquemas de cuantización: este checkpoint sirve como línea base archivada para comparar WHT128-HLUT4 frente a los esquemas E8-RANS posteriores del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo del autor es la fidelidad de la cuantización:

| Metrica | Valor declarado |
|---|---|
| KLD sobre vocabulario completo | 0,012301 nats |
| SQNR medio | 19,3858 dB |
| Parametros cuantizados | 23.040 expertos en 139,22 GiB |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 331,3 GB en disco; el autor menciona un checkpoint E8-RANS3 de 108,40 GiB para otra variante, pero no publica el tamaño en memoria de esta ficha. **No disponible** un valor exacto verificado.
- GPU recomendadas: el autor cita NVIDIA Blackwell (SM120/SM121a), AMD ROCm (gfx906), Tenstorrent Blackhole P150a y Google Cloud TPU v6e como plataformas objetivo.
- GPU de consumo: no hay datos que confirmen que quepa en una RTX 4090 (24 GB); por tamaño del repo, es improbable.
- Opciones de despliegue: librería propia `bespoke-ernie55-cpp17` (C++17). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-WHT128-HLUT4 | 300B totales / 14B activos | 1M | W4A16 WHT128-HLUT4 | Apache-2.0 | Archivado (Wave 11) |
| baidu/ERNIE-5.5-Flash-Preview | 300B totales / 14B activos | 1M | BF16 | Apache-2.0 | Activo |
| baidu/ERNIE-5.5-Flash-Preview-BF16 | 300B totales / 14B activos | 1M | BF16 | Apache-2.0 | Activo |

No se dispone de datos de rendimiento que permitan comparar con modelos de otros autores.

## Limitaciones y advertencias

- Repositorio retirado y congelado por el autor: sustituido en Wave 12 por esquemas E8-RANS64; no recibirá mantenimiento.
- Solo inglés y chino; sin soporte documentado de otros idiomas.
- No hay benchmarks publicados, por lo que el impacto real de la cuantización en tareas concretas es desconocido más allá del KLD declarado.
- Las cifras de KLD y SQNR son afirmaciones del autor sin verificación independiente.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es de Baidu y conviene revisar sus términos.
- Requiere la librería propietaria `bespoke-ernie55-cpp17`; la integración con ecosistemas estándar (vLLM, llama.cpp) no está documentada.
- Las referencias a certificaciones ISO, FDA y normativa californiana son declaraciones del autor no acreditadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Modelo base BF16: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Open Foundry del autor: https://bespokeontology.com
- Executive Order 14363 (Genesis Mission): https://www.whitehouse.gov/presidential-actions/2025/11/launching-the-genesis-mission/
