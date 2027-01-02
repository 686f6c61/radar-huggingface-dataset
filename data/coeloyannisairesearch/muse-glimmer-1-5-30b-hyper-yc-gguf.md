# Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Hyper-YC-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Hyper-YC-GGUF es una familia de cuantizaciones GGUF del modelo denso de 30B de parámetros `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Coeloyannisairesearch para su ejecución local con `llama.cpp`. El problema que aborda es doble: comprimir un modelo de clase 30B hasta perfiles de 8,86 GiB (cuantización mixta de ~2,7 bits) y 12,5 GiB (~3,4 bits) para que quepa en GPU de consumo de 16 y 24 GB, y extender la ventana efectiva hasta 1.004.000 tokens persistentes incluso en hardware unificado de 24 GB.

La contribución diferencial del repositorio no es el modelo base, sino el trabajo de cuantización y la verificación empírica del contexto de 1M: el autor documenta con vídeos sin cortes, recibos SHA-256 y un DOI de Zenodo la restauración en caché de una KV de 1.004.000 tokens en 1,376 s en un MacBook M5 de 24 GB, con 4,30–4,41 tok/s de decodificación sobre esa ventana. Está creado el 27 de diciembre de 2026 y actualizado el 2 de enero de 2027, con 935 descargas y 0 me gustas.

Los pesos completos del modelo base equivalen a 27.854.794.240 parámetros según los metadatos del Hub, aunque el autor lo comercializa como "clase 30B". La licencia es Apache 2.0 en todos los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (según el modelo base Muse-Glimmer-1.5-30B); detalles de atención no disponibles en la model card |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens configurados (`n_ctx`); verificado a 1.004.000 tokens persistentes en el build de 9G |
| Tipos de cuantizacion | GGUF mixto: ~2,7 bits (9G, `general.file_type = 15`, K/V `Q8_0`, cabeza de salida `Q6_K`), ~3,4 bits (16G, `file_type = 23`, 104/104 K/V `Q8_0`) y ~4,8 bits (24G, sin sub-4-bit, 104/104 K/V `Q8_0`) |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 archivos: 9,5151 GB / 8,8617 GiB; 13,4383 GB / 12,5154 GiB; 18,7537 GB / 17,4657 GiB) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente cuantizaciones derivadas de los pesos BF16 oficiales de `meta-models/Muse-Glimmer-1.5-30B`. El autor declara explícitamente que no hay destilación externa, reentrenamiento ni runtime propio: las cuantizaciones se generan directamente desde la versión BF16 Apache 2.0 del modelo base y se ejecutan con `llama.cpp` estándar, sin borrador especulativo.

La innovación técnica está en la asignación selectiva de precisión. En el build de 9G se conservan la atención K/V en `Q8_0` y la cabeza de salida en `Q6_K` mientras el resto de los tensores baja a una precisión efectiva media de ~2,7 bits, de modo que pesos (8,86 GiB) y una caché KV asimétrica de 1M tokens (5,30–5,44 GiB, con `-ctk q8_0 -ctv q4_0`, 5,297 KiB/token) conviven en 24 GB de memoria unificada. La KV persistente de 1.004.000 tokens ocupa 5,691.139.864 bytes (−58,6 % frente a 13,15 GiB en FP16). Los builds de 16G y 24G usan `tokenizer.ggml.pre = "inkling2"` con paridad 0/20 frente a `AutoTokenizer` de Hugging Face, mientras que el de 9G declara `tokenizer.ggml.pre = "llama4"`, advertencia documentada por el autor.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens vistos ni el uso de RLHF o DPO, porque la model card no describe el proceso de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en modo multi-turno (etiquetado como `conversational` en el Hub).
- Razonamiento y generación de código en C++17 y Python, con verificación ejecutable: el autor demuestra compilación con `clang++ -fsanitize=undefined` y módulos verificadores en Python.
- Soporte de tool calling y function calling (etiquetas `tool-use` y `endpoints_compatible`).
- Flujos agénticos y razonamiento multi-paso sobre contextos muy largos: se verifican tareas de síntesis de 3 saltos entre posiciones ~0, ~500K y ~950K de la ventana.
- Recuperación de información en repositorios largos (etiqueta `long-context`, verificado a 1.004.000 tokens).
- Contexto sostenido de hasta 1M tokens con caché KV persistente restaurable entre reinicios del servidor.
- Capacidades multimodales, de visión o de audio: no disponibles según la documentación.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre repositorios completos: con 1M tokens de contexto verificado se puede cargar un monorepo entero en la ventana y hacer preguntas cruzadas entre archivos; la prueba H1 del autor demuestra auditorías C++ multi-archivo.
- Agente de terminal y automatización de sistemas: el soporte de tool calling y la ejecución en `llama.cpp` estándar permiten integrarlo en scripts de shell y pipelines de CI/CD sin runtime propietario, generando parches que se validan con UBSan.
- Atención al cliente con contexto persistente: la caché KV restaurable en 1,376 s permite reanudar conversaciones de cientos de miles de tokens tras reinicios del servidor sin recalcular el prefill, con 4,30–4,41 tok/s de decodificación en un M5 de 24 GB.
- Análisis de documentación técnica extensa: contratos, normativas o manuales que superen los cientos de miles de tokens caben en la ventana, y el build de 16G encaja en GPU de 16 GB a 262K tokens con KV en f16.
- Evaluación de calidad con OpenEvals: los builds 16G y 24G se publican con el método `OpenEvals/local-llm-leaderboard`, lo que permite reproducir tablas de perplejidad y comparar cuantizaciones en el mismo entorno.
- Despliegue en estación de trabajo de desarrollador sin GPU dedicada: el build de 9G (~2,7 bits) funciona en equipos de 12–16 GB en contexto corto y en 24 GB unificados con contexto de 1M, habilitando inferencia de clase 30B en portátiles Apple Silicon.
- Generación de código verificable: la ejecución de los programas generados con `clang++ -fsanitize=undefined` y validadores Python permite usar el modelo en bucles de corrección automática dentro de un harness de pruebas.

## Benchmarks y rendimiento

El autor publica mediciones de proceso y de ejecución, pero no tablas de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos empíricos documentados para `Hyper-YC-9G-1M-Context.gguf` en un MacBook M5 de 24 GB son:

| Medición | Resultado | Contexto |
|---|---|---|
| Arranque en frío de `llama-server` | 2,08 s | `n_ctx = 1.048.576` |
| Restauración de KV en caché caliente | 1,376 s | 1.004.000 tokens, 5,300 GiB, 0 recomputación silenciosa |
| Restauración en segundo ciclo | 1,348 s | Recibo 02 |
| Prefill de 110 tokens nuevos | 7,81 s | Sobre 1.004.000 tokens ya en caché |
| Velocidad de decodificación | 4,30–4,41 tok/s | Sobre la ventana de 1.004.000 tokens |
| Suite de 3 tareas ejecutables | 3/3 PASS | Síntesis de 3 saltos, ULEB128 C++17 con UBSan, verificador Python |
| Suite de código Arm B independiente | 2/2 PASS | Restauración en 1,499 s |
| Suite dura H1–H4 | 3/4 PASS | H2 falla de forma declarada por el autor |

"No se han publicado resultados de benchmarks en la información disponible" para métricas estándar de razonamiento o código.

## Requisitos de hardware

- VRAM para el build de 9G (~2,7 bits, 8,8617 GiB de pesos): recomendado 24 GB unificados para contexto de 1M (pesos 8,86 GiB + KV de 5,30–5,44 GiB); para contexto corto es viable en 12–16 GB.
- VRAM para el build de 16G (~3,4 bits, 12,5154 GiB de pesos): mínimo estimado 15,8486 GB a 262.144 tokens con KV en f16; encaja en GPU de 16 GB.
- VRAM para el build de 24G (~4,8 bits, 17,4657 GiB de pesos): 23,0972 GB de VRAM o 23,8537 GB de memoria unificada a 262.144 tokens.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB (verificado en MacBook M5); GPU con 16 GB y 24 GB de VRAM (por ejemplo RTX 4090 para el perfil de 24 GB); A100/H100 no recomendadas por sobredimensionadas para este perfil, aunque compatibles.
- Cabe en GPU de consumo: sí, mediante el build de 9G (16 GB o menos en contexto corto) y mediante el de 16G (16 GB a 262K), ambos orientados explícitamente a hardware de 16 y 24 GB.
- Opciones de despliegue: `llama.cpp` estándar y `llama-server`; compatible con endpoints (etiqueta `endpoints_compatible`); no se mencionan vLLM, TGI ni Ollama.
- Latencia y rendimiento: 4,30–4,41 tok/s de decodificación sobre 1.004.000 tokens en M5 de 24 GB; 1,376 s de restauración de caché KV; 2,08 s de arranque en frío. No hay datos de throughput para GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hyper-YC (este repo) | 27.854.794.240 | 1M (verificado a 1.004.000 tokens, build 9G) | 3/3 y 2/2 en suites ejecutables del autor; sin benchmarks académicos | Apache 2.0 | GGUF en Hugging Face, 935 descargas |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 27.854.794.240 | No disponible en la información proporcionada | No disponible; Source documentation for the quantized builds | Apache 2.0 | Pesos BF16 originales |
| Otras cuantizaciones GGUF públicas del mismo modelo base | No disponible | No disponible | No disponible | Apache 2.0 si derivan del base | No disponibles en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de otra familia de la misma categoría; la ficha se limita a las alternativas documentadas en la página del repositorio.

## Limitaciones y advertencias

- Sesgos y riesgos de alucinación: no se documentan análisis específicos; al derivar de un modelo base sin ficha de entrenamiento accesible, los sesgos del base se heredan sin evaluación publicada.
- La etiqueta `general.file_type = 15` del build de 9G puede hacer que las interfaces muestren "Q4_K_M" cuando la cuantización real es de ~2,7 bits mixta; no fiarse de la insignia automática de la interfaz.
- El build de 9G declara `tokenizer.ggml.pre = "llama4"` en lugar de `inkling2`: si se requiere paridad estricta con `AutoTokenizer` de Hugging Face, usar los builds de 16G o 24G, que logran 0/20 discrepancias.
- La restauración de 1,376 s corresponde a caché de sistema de archivos caliente de macOS; el acceso a almacenamiento en frío no se midió por separado.
- El rendimiento de 4,30–4,41 tok/s es bajo para aplicaciones interactivas de código; el contexto de 1M es útil para recuperación por lotes, no para chat de baja latencia.
- El autor declara un fallo real en el test H2 de la suite H1–H4 (3/4 PASS); no ocultarlo al evaluar capacidades de código.
- Idiomas soportados no declarados: no asumir cobertura multilingüe sin pruebas.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; aun así, incluye el texto de licencia en las distribuciones derivadas.
- Fecha de creación muy reciente (27 de diciembre de 2026) y 0 me gustas: el repositorio no tiene validación comunitaria, así que conviene reproducir los checksums SHA-256 del `SHA256SUMS.txt` antes de desplegar.
- El modelo base es de terceros (`meta-models`): cualquier problema de calidad del base afecta igualmente a esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Hyper-YC-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checksums SHA-256: https://huggingface.co/Coeloyannisairesearch/Muse-Glimmer-1.5-30B-Hyper-YC-GGUF/blob/main/SHA256SUMS.txt
- Vídeo de prueba 1M (3m24s, M5 24 GB): https://youtu.be/ItcPP_PCYW8
- Vídeo de suite H1–H4 (5m55s): https://youtu.be/YC1YyEv9Rd0
- Vídeo de código Arm B (2m46s): https://youtu.be/HJ9o2pczD2s
- Informe técnico Zenodo v2.0 (datos de 1.004.000 tokens): https://doi.org/10.5281/zenodo.25883387
- Informe técnico Zenodo v1 (datos de 1.003.937 tokens): https://doi.org/10.5281/zenodo.25860024
- DOI conceptual Zenodo: https://doi.org/10.5281/zenodo.25860023
- Metodología OpenEvals: https://huggingface.co/spaces/OpenEvals/local-llm-leaderboard
