# eliehabib/cohere-transcribe-2.0-localscribe-pro-trellis

## Resumen

Cohere Transcribe 2.0 Local Scribe Pro es un paquete de pesos pre-cuantizados para Apple Silicon Metal, derivado del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0` (2.15B parámetros, licencia Apache 2.0). Lo publica el usuario `eliehabib` como bundle listo para usar con Local Scribe, una aplicación de transcripción local para macOS.

El paquete aplica cuantización trellis de 3 bits al encoder (48 capas Conformer) y cuantización Q4 al decoder de 8 capas, reduciendo el peso total a 863,5 MB frente a los 4.254 MB en FP16 (5,0× menos). Incluye además un sidecar de alineación temporal de palabras en Q2.

Su relevancia radica en que permite ejecutar un modelo ASR de 2.15B parámetros íntegramente en hardware Apple Silicon con una degradación mínima de precisión: en el conjunto de evaluación FLEURS-14 la tasa de error pasa de 3,50 % (FP16) a 3,58 %, y en dialectos árabes de 25,76 % a 25,85 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer (48 capas) + decoder (8 capas) |
| Parametros totales | 2.15B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 3-bit H32-rotated sliding-window GPTQ (encoder, `tr3_l12_g128`, escalas `i8` por grupo de 128, codebooks deduplicados de 8 KB); Q4 (decoder); Q2 (sidecar de alineación) |
| Idiomas soportados | no disponible (evaluado en FLEURS-14 y dialectos árabes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle Metal para Local Scribe (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0` es un sistema ASR de 2.15B parámetros con un encoder Conformer de 48 capas y un decoder de 8 capas. Esta variante no reentrena el modelo: aplica cuantización post-entrenamiento con una técnica trellis GPTQ de 3 bits sobre el encoder, con rotación H32, ventana deslizante, escalas `i8` por grupo de 128 y codebooks deduplicados de 8 KB. El decoder se cuantiza a Q4 y se añade un sidecar Q2 para alineación temporal de palabras.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicó RLHF o DPO. La cuantización se valida sobre 1.904 clips de evaluación, con una pérdida de precisión muy contenida respecto a FP16.

## Capacidades

- Reconocimiento automático del habla (ASR) en local sobre Apple Silicon mediante Metal.
- Transcripción con marcas de tiempo a nivel de palabra gracias al sidecar de alineación (`align/`).
- Ejecución offline en macOS sin dependencia de servicios en la nube.
- Evaluado en 14 idiomas (FLEURS-14) y en dialectos árabes, aunque la lista completa de idiomas no está publicada.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en local: el bundle Metal permite procesar audio en un Mac sin enviar datos a la nube, con marcas de tiempo por palabra para generar actas indexables.
- Subtitulado de vídeo: el sidecar de alineación temporal facilita la generación de subtítulos SRT/VTT sincronizados sin post-procesado adicional.
- Dictado y notas de voz en aplicaciones macOS: al ocupar 863,5 MB y ejecutarse en Metal, puede integrarse en apps de escritorio con huella de memoria reducida.
- Archivado y búsqueda de audio histórico: transcripción por lotes de grabaciones largas en equipos Apple Silicon, aprovechando la ventana de contexto del modelo base (no publicada).
- Investigación en dialectos árabes: el modelo reporta métricas específicas en Arabic Dialects y ArzEn-104, útil para estudios de ASR multilingüe.
- Prototipado de pipelines ASR sin GPU: desarrolladores sin acceso a CUDA pueden evaluar un modelo de 2.15B en un MacBook con chip M-series.
- Evaluación comparativa de cuantización: el paquete incluye métricas frente a FP16 y Pro Q3, sirviendo como referencia reproducible para estudios de compresión.

## Benchmarks y rendimiento

| Conjunto | FP16 | Pro Q3 | Local Scribe Pro (este) | Delta vs FP16 |
|---|---|---|---|---|
| FLEURS-14 (held-out) | 3,50 % | no disponible | 3,58 % | +0,08 pp |
| Arabic Dialects (held-out) | 25,76 % | no disponible | 25,85 % | +0,09 pp |
| ArzEn-104 | no disponible | 25,16 % | 23,11 % | -2,05 pp vs Pro Q3 |

Métricas de error (WER) sobre 1.904 clips. Tamaño: 853,2 MB de pesos + 10,3 MB de sidecar = 863,5 MB, frente a 4.254 MB en FP16 y 909,6 MB en Pro Q3.

## Requisitos de hardware

- VRAM/unified memory estimada: ~0,9 GB para pesos en formato cuantizado; el overhead de ejecución en Metal no está documentado.
- Hardware objetivo: Apple Silicon (chips M-series) con soporte Metal.
- No está diseñado para GPU NVIDIA ni CUDA; no se documenta compatibilidad con A100, H100 ni RTX.
- Cabe holgadamente en cualquier Mac con Apple Silicon (8 GB de memoria unificada o superior).
- Despliegue: bundle específico para Local Scribe (https://github.com/koala73/localscribe). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 FP16 | 2.15B | no disponible | FLEURS-14 3,50 % | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2.0 Pro Q3 | 2.15B | no disponible | ArzEn-104 25,16 % | Apache 2.0 | Bundle Local Scribe |
| Local Scribe Pro Trellis (este) | 2.15B | no disponible | FLEURS-14 3,58 % | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un bundle específico para Apple Silicon Metal y Local Scribe; no es portable a otras plataformas sin reconversión.
- La cuantización trellis de 3 bits introduce una degradación pequeña pero medible (+0,08 pp en FLEURS-14, +0,09 pp en dialectos árabes).
- La lista completa de idiomas soportados no está publicada; solo se documentan evaluaciones en FLEURS-14 y dialectos árabes.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es un artefacto reciente sin validación comunitaria.
- No se documentan sesgos, tasas de alucinación ni comportamiento en audio ruidoso o de baja calidad.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` antes de uso comercial.
- No se especifica el formato de pesos estándar (safetensors/GGUF), lo que dificulta su carga en frameworks genéricos.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-trellis
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Local Scribe (repositorio): https://github.com/koala73/localscribe
