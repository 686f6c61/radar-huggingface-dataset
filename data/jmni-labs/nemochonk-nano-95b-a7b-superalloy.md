# JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy

## Resumen
NemoChonk-Nano-95B-A7B-Superalloy es un modelo multimodal de tipo imagen-texto a texto publicado por JMNI-Labs sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un Mixture-of-Experts híbrido con 95B parámetros totales y 7B activos, ampliado con un encoder de visión Pixtral Vision nativo que admite entre 1 y 64 imágenes por petición en formatos como JPEG, PNG, WebP, HEIC o AVIF, y con una ventana de contexto de 1.048.576 tokens.

La relevancia de esta variante está en su orientación a hardware Apple Silicon con Metal 4 y al runtime Superalloy: los pesos se distribuyen en formato nativo de expertos sin pérdida y el repositorio incluye un sidecar de steering en tiempo de decodificación (JMNI-Labs Cobalt DUO v6, 1,55 MiB) que se activa por petición mediante el parámetro steering_scale (0.0 por defecto, 1.0 activado). El autor reporta un footprint de 52,39 GiB, 7,87 s de arranque y 0,00 MB de swap en un Mac Studio con M5 Ultra de 96 GB, con hasta 1.079,1 tok/s agregados a concurrencia 32.

Es un modelo de nicho: muy pocas descargas (18) y sin likes en el momento de la consulta, con licencia Mistral 5 Ecosystem Open Weight de tipo "other", por lo que su uso comercial exige revisar los términos del fichero LICENSE.md antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (NemoChonk-Nano-95B-A7B) con encoder de visión Pixtral Vision nativo y sidecar de steering en decodificación (Cobalt DUO v6) |
| Parametros totales | 95B (dato del nombre del modelo; el recuento de parámetros del hub no está verificado) |
| Parametros activos | 7B |
| Longitud de contexto | 1.048.576 tokens (1M); el autor reporta 2.369.664 tokens de KV en memoria con `--memory-limit 72G` |
| Tipos de cuantizacion | 8-bit (etiqueta del repositorio); pesos nativos de expertos sin pérdida; no se detallan otros esquemas |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open Weight License (`license_name: mistral-5-ecosystem-open-weight-license`, fichero LICENSE.md) |
| Formato de pesos | Safetensors (también `steering/cobalt-nemochonk-decode-v6.safetensors`, 1,55 MiB) |

## Arquitectura y entrenamiento
La ficha describe un MoE híbrido de 95B parámetros totales y 7B activos heredado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, al que JMNI-Labs añade una torre de visión Pixtral Vision nativa y un sidecar de steering en tiempo de decodificación. Los pesos se almacenan como expertos MoE nativos sin pérdida junto al encoder de visión, con un footprint total de 52,39 GiB. La decodificación especulativa está soportada y el autor la mide explícitamente en la sección de rendimiento.

El sidecar Cobalt DUO v6 (`steering/cobalt-nemochonk-decode-v6.safetensors`) actúa como modulación de activaciones en decodificación: con `steering_scale = 0.0` (valor por defecto u omitido) el comportamiento es idéntico bit a bit al stock, y con `1.0` se activa la ruta "corregida". El autor afirma que la conmutación mantiene caché de prefijo aislada (sin contaminación entre modos) y un 0% de sobrecoste de throughput.

No hay información proporcionada sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineamiento (RLHF, DPO) ni detalles del ciclo de entrenamiento de la variante Superalloy. Tampoco se documenta la innovación concreta del preprint base del modelo.

## Capacidades
- Generación de texto con entrada de texto y de imagen, salida únicamente en texto (pipeline `image-text-to-text`).
- Visión multimodal nativa hasta 64 imágenes por petición, en formatos JPEG, PNG, WebP, GIF, BMP, TIFF, ICO, QOI, PNM, HEIC, HEIF y AVIF.
- OCR de alta resolución (el autor verifica 1920×1080 con 1,06 s de extremo a extremo).
- Comprensión espacial y recall de color en lotes de hasta 64 imágenes (1,76 s en su prueba con 64 WebP de 224×224).
- Contexto largo de 1.048.576 tokens con recuperación tipo needle (el autor reporta 18/18 aciertos en barrido de 512 a 131.072 tokens).
- Decodificación especulativa habilitada en el runtime Superalloy.
- Steering en tiempo de decodificación por petición (`core_parameters.steering_scale`) o a nivel de servidor (`--core-parameter steering_scale=1.0`).
- API compatible con OpenAI (`/v1/chat/completions` con `image_url` en data URI; `/v1/models` anuncia `input_modalities: ["text", "image"]`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados en el repositorio).

## Casos de uso
- Procesamiento de lotes documentales en un único Mac Studio: el modelo acepta hasta 64 imágenes por petición y mantiene coherencia con un prefill de ~9.000–10.300 tok/s en su hardware de referencia, lo que permite clasificar, transcribir o resumir lotes completos de facturas o albaranes sin trocear la petición.
- OCR en documentos de alta resolución: en su prueba con 1920×1080 el pipeline completa en ~1,06 s, siendo adecuado para digitalización de escaneos y alimentación posterior a un ERP.
- Atención al cliente multimodal: la ventana de 1M tokens permite incrustar manuales y transcripciones históricas completas junto con imágenes del ticket del usuario, con la cautela de que solo el texto es salida.
- Asistentes sobre catálogos visuales: lotes de hasta 64 imágenes por consulta con recall de color y posiciones, útil para comparar productos o inventario desde el propio dispositivo Apple Silicon.
- Análisis de series de capturas de pantalla: 64 imágenes 224×224 en 1,76 s permiten resumir flujos de interfaz o detectar regresiones visuales en QA.
- Validación de OCR previa a ingesta: el pipeline image-text-to-text puede devolver transcripciones con la imagen original en data URI, integrándose en un servidor OpenAI-compatible local para pipelines offline sin salida a la nube.
- Experimentación con steering en decodificación: el sidecar Cobalt DUO v6 y la conmutación bit-exacta entre `0.0` y `1.0` permiten estudiar el efecto de la modulación de activaciones sin reentrenar, con caché de prefijo aislada.

## Benchmarks y rendimiento
El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, solo métricas de rendimiento y verificación de recuperación en contexto largo medidas en su propio entorno (Mac Studio M5 Ultra, 96 GB, `--memory-limit 72G`).

| Metrica | Valor |
|---|---|
| Prefill en frío (4K) | 9.027 tok/s; TTFT 455,5 ms (prefijo caliente: 57,4 ms, 13,75×) |
| Prefill en frío (32K) | 10.215 tok/s; TTFT 3,21 s |
| Prefill en frío (128K) | 9.201 tok/s; TTFT 14,25 s |
| Decodificación en contexto profundo (32K, C=1) | 186,2 tok/s |
| Decodificación en contexto profundo (128K, C=1) | 159,5 tok/s (98,1% de retención) |
| Decodificación C=1 sin especulación | 120,9–121,7 tok/s |
| Decodificación C=1 con especulación | 133,6–175,5 tok/s (ITL p50 13,8–13,9 ms) |
| Throughput agregado C=32 | 1.079,1 tok/s (33,9 tok/s por petición) |
| Needle del autor (512–131.072 tokens) | 18/18 aciertos |
| Smoke de protocolo y multimodal | 20/20 PASS |

## Requisitos de hardware
- VRAM/unified memory: footprint de pesos reportado de 52,39 GiB con expertos nativos sin pérdida y sidecar de 1,55 MiB. El autor configura `--memory-limit 72G` en 96 GB de memoria unificada con `iogpu.wired_limit_mb=90112`.
- GPU objetivo: Mac Studio con M5 Ultra de 96 GB o superior (macOS 27.x) es el único entorno documentado por el autor.
- Compatibilidad con GPU convencionales: no disponible; el repo no documenta despliegue fuera de Apple Silicon/Metal 4.
- Opciones de despliegue: runtime Superalloy (`superalloy run ...`) con `--kv-cache-limit memory`, `--max-concurrency 32` y `--core-parameter steering_scale=1.0`. No se documentan adaptadores para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en tu M5 Ultra de referencia, 7,87 s de arranque, 0,00 MB de swap y 2,37M tokens de KV vivos en memoria con `--memory-limit 72G`.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables documentados (solo se referencia el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview en la información del hub).

| Modelo | Params totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy | 95B (dato del nombre) | 1.048.576 | Mistral 5 Ecosystem Open Weight License | Hugging Face (repositorio JMNI-Labs) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (dato del nombre) | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Licencia "other" (Mistral 5 Ecosystem Open Weight License): el uso comercial no se puede asumir sin revisar LICENSE.md del repositorio.
- Cifras de rendimiento y verificación publicadas por el propio autor: no hay benchmarks de terceros ni resultados estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.
- El recuento de parámetros del hub no está verificado; el 95B/7B procede del nombre del modelo.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe.
- Entorno de despliegue altamente especializado: Apple Silicon + Metal 4 + runtime Superalloy + macOS 27.x; no hay rutas de despliegue alternativas documentadas (vLLM, llama.cpp, TGI, Ollama).
- La salida es solo texto: no hay generación de imagen, audio ni otra modalidad de salida.
- No hay información sobre sesgos, tasas de alucinación ni verificación independiente de la calidad del steering Cobalt DUO v6; el autor solo acredita que `0.0 == omit` de forma bit-exacta y que `1.0` está activo.
- Repositorio recién creado (26-12-2026) con 18 descargas y 0 likes: comunidad pequeña y sin avales de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/JMNI-Labs/NemoChonk-Nano-95B-A7B-Superalloy
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Superalloy (runtime): https://superalloy.dev
