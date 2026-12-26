# Kryzern/ember-engine

## Resumen
Ember Engine es un motor de inferencia CUDA independiente para Windows, desarrollado por Kryzern, disenado para ejecutar modelos locales grandes con rapidez en GPUs de consumo de 16 GB de VRAM. El repositorio de Hugging Face distribuye principalmente binarios (`qwen4_worker.exe`, scripts `ember_qwen4_serve.py` y `ember_qwen4.bat`, y `SHA256SUMS.txt`) y documentacion de soporte para dos modelos: `Ember-4-35B-A3B` (cuantizacion EXL3 basada en `Qwen4-35B-A3B`) y `Ember-2-Mini-GGUF` (basado en `Inkling-2-Mini`).

La version v2.1.0 incorpora kernels EXL3 de precision mixta para arquitecturas MoE, prefill ancho INT8 de 1024 tokens, cache KV Q4 de hasta 128K con indexacion dispersa QSA, un drafter opcional DFlash2 de bloques de 8 tokens y vision perezosa con cache LRU de 128 imagenes. La propuesta de valor es relevante porque demuestra que un modelo MoE de ~35B parametros (con parametros activos muy reducidos) puede servirse a velocidades de cientos de tokens por segundo en una RTX 5070 Ti de 16 GB, un escenario historicamente limitado en VRAM.

No se dispone en la informacion proporcionada de datos detallados sobre la arquitectura completa del modelo base (capas, atencion, datos de entrenamiento) ni sobre las condiciones exactas de licencia (marcada como "other"), lo que limita la evaluacion completa de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) para `Ember-4-35B-A3B`, con kernels EXL3 de precision mixta; GGUF para `Ember-2-Mini-GGUF` |
| Parametros totales | 494.983.424 (metadatos Hub); el modelo homonimo de 35B de la model card no coincide con el conteo de parametros del repositorio |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (128K), con cache KV Q4; anillo de dispositivo de 64K en caso de no caber con margen de seguridad |
| Tipos de cuantizacion | EXL3 de precision mixta (6.05 bpw de referencia, destino ~13 GiB); Q4 KV cache; INT8 para drafter DFlash2; llama_cpp en `Ember-2-Mini-GGUF` (por ejemplo `IQ4_NL`) |
| Idiomas soportados | no disponible |
| Licencia | other (pendiente de consultar el archivo de licencia del repositorio) |
| Formato de pesos | GGUF (etiqueta del repo); el flujo de `Ember-4-35B-A3B` usa formato propio EXL3 gestionado por el ejecutable de Ember Engine |

## Arquitectura y entrenamiento
El repositorio no documenta el entrenamiento del modelo base `Qwen4-35B-A3B` ni del `Inkling-2-Mini`. Lo que la model card describe en detalle es la arquitectura de inferencia del motor Ember Engine: kernels EXL3 de precision mixta para capas MoE, un grafo de prefill ancho INT8 de 1024 tokens que usa tensor cores `m16n8k32` con decodificacion directa de trellis EXL3, lotes de expertos de 64 tokens, actualizaciones GDN bloqueadas por tensor cores y un espejo de bloque frio de una capa mas alla del anillo de 64K para minimizar lecturas por PCIe.

En el apartado de decodificacion especulativa, la v2.1.0 anade soporte para el drafter DFlash2 de bloques de 8 tokens (probado con `RadixArk/Qwen4-35B-A3B-Dflash2`), cuantizado a INT8 al cargar (~300 MiB de VRAM), con codebooks de selector de candidatos en RAM mapeada y anchos de verificacion dinamicos (2, 3, 4, 6 y 8) elegidos por ronda segun la tasa de aceptacion. Se mantiene el drafter MTP integrado como alternativa (`M_VER=3` y override `mtp6` para Qwen `1207`). En modo DFlash2 se difieren las actualizaciones de estado GDN de tokens aceptados al inicio de la siguiente ronda, ahorrando ~130 MiB de VRAM. El repositorio incluye el calendario de versiones v1.x/v2.0.0/v2.0.1/v2.1.0 con sus cambios de comportamiento (seleccion historica de bloques por token en verificacion, enrutado en grupos de 16, fallback CPU para `top_k <= 0` o `top_k > 32`).

## Capacidades
- Generacion de texto con decodificacion especulativa (MTP y DFlash2) y velocidades medidas en RTX 5070 Ti.
- Prefill ancho de 1024 tokens con cuantizacion INT8 y tensor cores para reducir la latencia de primer token en prompts largos.
- Contexto de hasta 128K con cache KV Q4 y una ruta de "needle recall" validada a 10%, 50% y 90% de profundidad en 3K, 80K y 120K.
- Vision perezosa (lazy vision) con cache LRU de hasta 128 imagenes, segun la descripcion de la model card.
- Soporte opcional de drafter externo DFlash2 para decodificacion especulativa de bloques de 8 tokens.
- Compatibilidad declarada con modelos de la familia Qwen4 (por ejemplo override `mtp6` para Qwen `1207`).
- Ejecucion en Windows sobre CUDA; el flujo de `Ember-2-Mini-GGUF` usa el formato estandar GGUF consumible por llama.cpp.
- no disponible: soporte explicito de tool calling, function calling, modo thinking, audio o agentes multi-paso no aparece documentado en la informacion proporcionada.

## Casos de uso
- Inferencia local en GPU de consumo de 16 GB: ejecutar un modelo MoE de ~35B en una RTX 5070 Ti con el ejecutable y los scripts del repositorio, usando el prefill ancho INT8 y DFlash2 para reducir la latencia perceptiva en uso interactivo.
- Asistentes de chat con contexto largo: gracias a los 128K de contexto con cache KV Q4 y a la validacion de recall en profundidades 3K/80K/120K, el motor sirve para conversaciones extensas o analisis de documentos largos en una unica GPU consumer.
- Generacion de codigo asistida: la model card reporta 492,9 tok/s en decodificacion para la categoria code (12 prompts, 256 tokens de salida, greedy) en la configuracion v2.1.0, lo que hace viable el autocompletado y la generacion de parches en local.
- Procesamiento de imagenes en local: la ruta de vision perezosa con cache LRU de 128 imagenes permite clasificar, describir o consultar imagenes sin mover el modelo principal fuera de la GPU.
- Evaluacion y prototipado de cuantizaciones: los benchmarks de KL y acuerdo top-1 frente a un teacher de 6.05 bpw (0,0248 KL y 96,04% top-1 en v2.1.0) permiten comparar cuantizaciones EXL3 propias frente a referencias como `ProCreations 3.05bpw` o `turboderp 3.17bpw`.
- Investigacion sobre decodificacion especulativa: el repo expone drafteres (MTP y DFlash2), anchos de verificacion dinamicos y tasas de aceptacion (2,60 a 2,67 tokens aceptados por ronda en la v2.0.0) utiles para estudiar el impacto de los drafteres en throughput.
- Despliegue en entornos Windows sin soporte de vLLM/TGI: al estar empaquetado como ejecutable nativo + scripts Python de servicio, encaja en estaciones de trabajo Windows con CUDA y sin contenedores.
- Benchmarking de hardware: la model card publica tablas de latencia de primer token y decode a 64, 1K, 4K, 8K, 16K, 48K, 96K y 130K tokens, utiles para replicar mediciones en otras GPUs.

## Benchmarks y rendimiento
Los datos siguientes provienen de la model card del repositorio (medidos sobre la configuracion "King" en RTX 5070 Ti, contexto maximo 131.072, KV mapeado, prompts frios, 256 tokens de salida greedy, 12 prompts por categoria, mediana de tres ejecuciones hasta 16K y una sola por encima de 16K):

| Benchmark (v2.0.1 -> v2.1.0) | v2.0.1 (MTP) | v2.1.0 (DFlash2 + prefill ancho) |
|---|---:|---:|
| Decode, code (12 prompts) | 347,0 tok/s | 492,9 tok/s |
| Decode, chat (12 prompts) | 299,1 tok/s | 337,7 tok/s |
| Decode, prose (12 prompts) | 260,2 tok/s | 270,3 tok/s |
| Prefill, 16K | ~2.245 tok/s | 6.645 tok/s |
| Prefill, 80K | 2.140 tok/s | 6.307 tok/s |
| Prefill, 120K | no disponible | 6.326 tok/s |

| Tokens de prompt | Primer token v2.0.0 -> v2.0.1 | Decode tok/s v2.0.0 -> v2.0.1 |
|---:|---:|---:|
| 64 | 226 -> 70 ms | 298,3 -> 319,9 |
| 1.024 | 739 -> 492 ms | 253,5 -> 309,3 |
| 4.096 | 2.376 -> 1.904 ms | 266,2 -> 301,2 |
| 8.192 | 4.576 -> 3.879 ms | 247,9 -> 272,7 |
| 16.384 | 9.043 -> 7.629 ms | 249,2 -> 300,7 |
| 49.152 | 27.049 -> 23.515 ms | 237,4 -> 251,2 |
| 98.304 | 54.729 -> 49.626 ms | 230,8 -> 176,1 |
| 130.560 | 73.410 -> 67.019 ms | 191,2 -> 173,8 |

| Contexto (v2.0.0 historico) | Prefill | Decode (MTP) | Decode simple | Aceptados (M_VER=3) |
|---|---:|---:|---:|---:|
| Corto (~1K) | no disponible | 321,7 tok/s | 117,7 tok/s | 2,60 |
| 16K | 1.867 tok/s | 281,4 tok/s | 117,7 tok/s | 2,67 |
| 48K (0 PCIe) | 1.898 tok/s | 269,1 tok/s | 117,7 tok/s | 2,59 |
| 96K | 1.884 tok/s | 209,6 tok/s | 117,7 tok/s | 2,27 |

Calidad medida frente al teacher de 6.05 bpw (24.675 tokens retenidos, 6 dominios):

| Cuantizacion | Tamano | KL | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Ember-4-35B-A3B | 13,00 GiB | 0,02332 | 96,24% | 1,9894 |
| ProCreations 3.05bpw | 13,91 GiB | 0,02345 | no disponible | no disponible |
| turboderp 3.17bpw | 13,28 GiB | 0,03133 | no disponible | no disponible |
| Mia-AiLab 16GB | 11,79 GiB | 0,05578 | no disponible | no disponible |

Fidelidad de muestreo frente al teacher: la variacion total media cayo de 0,05660 a 0,03872 en 24.675 posiciones retenidas; la ejecucion serial `SCORE` midio KL 0,0234417, 96,14% de acuerdo top-1 y 1,9883 de PPL. En prefill ancho INT8: 0,0248 KL y 96,04% top-1 (frente a 0,0234 KL y 96,13% top-1 de la ruta de 64 tokens), con NLL 0,6872 frente a 0,6874.

## Requisitos de hardware
- VRAM: ~13 GiB para pesos `Ember-4-35B-A3B` en EXL3; ~130 MiB adicionales si se usa el drafter DFlash2 (alrededor de 300 MiB cuantizado a INT8); estado GDN diferido ahorra ~130 MiB en modo DFlash2; cache KV Q4 dimensionada para hasta 128K con anillo de dispositivo de 64K y archivo en RAM mapeada mas alla.
- GPU objetivo: RTX 5070 Ti de 16 GB en Windows, con CUDA. No se documentan pruebas en otras GPUs.
- Compatibilidad con GPU consumer: si, dentro de la clase de 16 GB (RTX 5070 Ti y equivalentes). Por encima de 64K de contexto, las rutas de verificacion independiente pueden ralentizar el decode por el uso de la ruta mapeada.
- Opciones de despliegue: ejecutable propio `qwen4_worker.exe` + `ember_qwen4_serve.py` + `ember_qwen4.bat` en Windows; `Ember-2-Mini-GGUF` se distribuye en GGUF y es consumible por motores compatibles con GGUF (no se detalla en la informacion proporcionada una lista explicita de motores).
- Latencia y throughput: en RTX 5070 Ti, primer token de 70 ms (prompt de 64 tokens) a 67.019 ms (130.560 tokens) en v2.0.1; decode de 492,9 tok/s en codigo y 173,8 tok/s en contexto de 130.560 tokens. Valores medidos sin incluir HTTP ni carga del modelo.
- Nota de rendimiento: `top_k <= 0` y `top_k > 32` usan un fallback CPU mas lento; la salida distinta entre ejecuciones afecta a la tasa de aceptacion y, por tanto, a la velocidad.

## Comparativa con modelos similares
No se dispone de informacion suficiente para comparar Ember Engine con motores o modelos equivalentes de forma detallada. Los unicos puntos de comparacion documentados en la model card son otras cuantizaciones del mismo modelo base:

| Alternativa | Parametros | Contexto | Calidad (KL) | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ember-4-35B-A3B (EXL3) | ~35B MoE (no detallado) | 128K | 0,02332 | 13,00 GiB | other | Hugging Face, ejecutable propio |
| ProCreations 3.05bpw | ~35B MoE | no disponible | 0,02345 | 13,91 GiB | no disponible | no disponible |
| turboderp 3.17bpw | ~35B MoE | no disponible | 0,03133 | 13,28 GiB | no disponible | no disponible |
| Mia-AiLab 16GB | no disponible | no disponible | 0,05578 | 11,79 GiB | no disponible | no disponible |

Para comparar frente a motores genericos (llama.cpp, vLLM, etc.) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias
- La licencia aparece como "other": es imprescindible revisar el archivo de licencia del repositorio antes de cualquier uso comercial, ya que no se detallan condiciones en la informacion disponible.
- No se documentan los idiomas soportados ni los datos de entrenamiento del modelo base; no es posible garantizar calidad multilingue.
- Los resultados de calidad (KL, top-1, PPL) se midieron en secuencias cortas y no prueban la atencion dispersa ni el rendimiento en tareas especificas; la propia model card lo advierte.
- Las cifras de rendimiento proceden de una unica GPU (RTX 5070 Ti, Windows) y pueden variar en otras configuraciones; ademas, distintas secuencias de salida alteran la tasa de aceptacion del drafter.
- Por encima de 64K de contexto, la verificacion independiente puede reducir la velocidad de decode al usar la ruta mapeada de KV.
- Las APIs de muestreo (`top_k <= 0` o `top_k > 32`) usan un fallback CPU mas lento.
- El motor esta especificamente construido para Windows + CUDA; no se documenta soporte para Linux ni para GPUs no NVIDIA.
- El flujo requiere descargar binarios ejecutables (`qwen4_worker.exe`) y verificar su hash con `SHA256SUMS.txt`; no se documenta auditoria de seguridad ni firma de codigo.
- Existe una discrepancia entre los metadatos del Hub (494.983.424 parametros totales y 0,5 GB de repo) y las referencias a un modelo MoE de ~35B en la model card; hay que confirmar que artefacto se esta sirviendo realmente.
- Riesgo de alucinacion no cuantificado: la model card solo reporta metricas de fidelidad al teacher y de recall de aguja, no evaluaciones de exactitud de tareas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Kryzern/ember-engine
- Archivos del repositorio: https://huggingface.co/Kryzern/ember-engine/tree/main
- Modelo relacionado: https://huggingface.co/Kryzern/Ember-4-35B-A3B
- Modelo relacionado (GGUF): https://huggingface.co/Kryzern/Ember-2-Mini-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio GitHub de Ember Engine: https://github.com/Kryzern/ember-engine
- Release v2.0.0: https://github.com/Kryzern/ember-engine/releases/tag/v2.0.0
- Instrucciones de validacion: https://github.com/Kryzern/ember-engine/blob/main/src/qwen4/VALIDATION.md
