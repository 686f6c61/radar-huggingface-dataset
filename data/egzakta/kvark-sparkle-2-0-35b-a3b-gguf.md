# Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.0-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura Mixture of Experts (MoE) desarrollado por Egzakta. La versión aquí documentada es la cuantización GGUF del modelo base, publicada para su uso con llama.cpp, Ollama y LM Studio. El modelo combina 35B parámetros totales con aproximadamente 3B parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE eficientes para inferencia.

La propuesta central del modelo es el "razonamiento eficiente": según el autor, genera un 46,8% menos de tokens de razonamiento en mediana que Qwen4-35B-A3B en el conjunto Confirm-313, manteniendo una paridad exacta del 73,1% en Dev-160. Esta reducción de tokens de pensamiento se traduce en menor latencia y coste por consulta en cargas de trabajo de razonamiento.

Técnicamente destaca por incorporar una cabeza de predicción multi-token (MTP) para decodificación especulativa, una tabla de embeddings n-grama por capa (PLE) de 20,5B parámetros que se carga de forma perezosa desde disco, y tensores arquitectónicos específicos de Qwen4 (Hyper-Connections, SSM beta/alpha, conv1d) preservados en BF16 dentro de las cuantizaciones. La licencia es Apache 2.0 sin límite de ingresos para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (qwen4exp / qwen4_moe) con Hyper-Connections, componentes SSM y tabla PLE por capa |
| Parametros totales | 56.376.690.560 (dato de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3B (según denominación A3B del modelo) |
| Longitud de contexto | 65.536 tokens (configuración recomendada en llama.cpp y LM Studio) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (recomendada), IQ4_XS; PLE en IQ4_NL; atención/shared experts en Q8_0; tensores sensibles en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0, uso comercial permitido sin límite de ingresos |
| Formato de pesos | GGUF (con shards para BF16), proyector de visión mmproj en F16, imatrix incluida |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo Qwen4 con 35B parámetros totales y aproximadamente 3B activos por token. Incorpora componentes poco habituales: Hyper-Connections (tensores `hc_`), parámetros SSM (`ssm_beta_alpha`) y convoluciones 1D (`ple_conv1d`), que el autor mantiene en BF16 en todas las cuantizaciones para preservar la fidelidad numérica. La tabla Per-Layer N-gram Embedding (PLE) de 20,5B parámetros se almacena en IQ4_NL y se carga de forma perezosa desde disco mediante mmap con `--lazy-mode auto`, de modo que no ocupa VRAM.

El modelo incluye una cabeza de predicción multi-token (MTP) que actúa como draft head para decodificación especulativa nativa, con hasta 3 tokens especulados (`--spec-draft-n-max 3`). Según el autor, esto permite alcanzar 4.785 tok/s en decodificación con MTP=3. La matriz de importancia (imatrix) se calculó sobre trazas SFT propias del autor bajo Apache 2.0. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con traza de pensamiento expuesta en el campo `reasoning_content` y modo directo sin traza (`--reasoning off`).
- Entrada multimodal imagen-texto mediante el proyector de visión `mmproj-...-F16.gguf`.
- Razonamiento eficiente: reducción declarada del 46,8% en tokens de razonamiento (mediana) frente a Qwen4-35B-A3B en Confirm-313.
- Decodificación especulativa nativa con cabeza MTP integrada.
- Compatibilidad con endpoints OpenAI (`/v1/chat/completions`) en llama-server.
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat.
- Capacidad conversacional multi-turno.
- No se documentan en la información disponible capacidades de tool calling, function calling ni agentes; el benchmark BFCL aparece en la lista de evaluaciones del modelo base, pero sin resultados publicados en esta ficha.

## Casos de uso

- Razonamiento matemático y analítico con coste controlado: el modelo está optimizado para producir menos tokens de pensamiento manteniendo precisión, lo que reduce latencia y coste en pipelines de resolución de problemas (los benchmarks AIME y HMMT se evalúan en el modelo base).
- Asistente conversacional de contexto largo: con 65.536 tokens de ventana, puede gestionar conversaciones multi-turno extensas o documentos largos sin truncar.
- Análisis de documentos con imágenes: gracias al proyector de visión, puede procesar capturas, gráficos o diagramas junto con texto en tareas de extracción y descripción.
- Despliegue en hardware de consumo: la cuantización Q4_K_M está pensada para 24-32 GB de VRAM o memoria unificada, lo que permite ejecutarlo en GPUs de gama alta para consumidores o en equipos Apple Silicon con memoria suficiente.
- Servicio local compatible con OpenAI: al exponer un endpoint compatible, puede sustituir a APIs comerciales en prototipos y entornos con requisitos de privacidad.
- Evaluación e investigación de decodificación especulativa: la cabeza MTP integrada y la imatrix incluida permiten estudiar técnicas de aceleración de inferencia de forma reproducible.
- Generación de código: LiveCodeBench v6 figura entre las evaluaciones del modelo base, por lo que es adecuado para tareas de programación, aunque sin cifras publicadas en esta ficha.

## Benchmarks y rendimiento

El autor remite al model card principal para los resultados completos. Los datos disponibles en esta ficha son:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de razonamiento (mediana) vs Qwen4-35B-A3B en Confirm-313 | 46,8% menos |
| Suites mas rapidas (de 10) | 10 de 10 |
| Mejora media no ponderada de velocidad | -34,2% |
| Paridad exacta en Dev-160 | 73,1% |
| Throughput de decodificacion con MTP=3 | 4.785 tok/s |

Las evaluaciones del modelo base cubren GPQA Diamond, MMLU-Pro, IFEval, BFCL, FinBench, FRAMES, AIME, HMMT, F2 y LiveCodeBench v6, medidas sobre pesos FP8 oficiales. Las cuantizaciones GGUF no se evaluaron por separado. No se han publicado los resultados numéricos de estos benchmarks en la información disponible.

## Requisitos de hardware

- VRAM recomendada para Q4_K_M: 24-32 GB de VRAM o memoria unificada.
- VRAM para IQ4_XS (huella mínima): inferior a Q4_K_M, no cuantificada exactamente en la información disponible.
- VRAM para Q8_0: cercana a BF16/FP8, requiere GPUs de 48 GB o más (el BF16 se reparte en 4 shards de menos de 48 GB cada uno).
- La tabla PLE (20,5B parámetros en IQ4_NL) no ocupa VRAM gracias a la carga perezosa desde disco con mmap, pero requiere espacio en disco y acceso rápido (SSD recomendado).
- GPUs recomendadas: no especificadas por el autor; por tamaño, encaja en RTX 4090 (24 GB, al límite de Q4_K_M), A100 40/80 GB, H100 y equipos Apple Silicon con memoria unificada de 32 GB o más.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (`ollama run hf.co/Egzakta/...`), LM Studio.
- Requiere una build reciente de llama.cpp con soporte para la arquitectura `qwen4exp` (PR upstream #33626 o posterior).
- Throughput declarado: 4.785 tok/s en decodificación con MTP=3 (condiciones de medición no detalladas).
- Cuantización de caché KV recomendada: `q8_0`; el autor indica que `fp8` no está soportado por `qwen4exp` en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.0-35B-A3B | 35B (56,4B en safetensors) | ~3B | 65.536 | Apache 2.0 | MTP, PLE perezosa, visión, razonamiento eficiente |
| Qwen4-35B-A3B | 35B | ~3B | no disponible | no disponible | Referencia directa del autor; el modelo declara 46,8% menos tokens de razonamiento y 34,2% más velocidad media |
| Otros MoE de ~30-40B con ~3B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de resultados numéricos de benchmarks para establecer una comparación cuantitativa con alternativas más allá de las métricas relativas frente a Qwen4-35B-A3B aportadas por el autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Las cuantizaciones GGUF no se evaluaron por separado; los benchmarks del modelo base se midieron sobre pesos FP8, por lo que el rendimiento real de Q4_K_M o IQ4_XS puede diferir.
- Las métricas de eficiencia (46,8% menos tokens, 34,2% más rápido, 4.785 tok/s) son afirmaciones del autor sin verificación independiente en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- Requiere una build de llama.cpp con soporte `qwen4exp`; versiones antiguas no cargarán el modelo.
- La carga perezosa de la tabla PLE desde disco puede degradar el rendimiento si el almacenamiento no es rápido (HDD frente a SSD).
- El tamaño del repositorio (309,3 GB) implica un consumo de disco considerable si se descargan varias cuantizaciones.
- La licencia Apache 2.0 permite uso comercial sin límite de ingresos, pero conviene revisar las obligaciones de atribución.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de comunidad ni validación externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- llama.cpp (soporte `qwen4exp`, PR #33626): https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
