# karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM

## Resumen

DeepSeek-OCR-2-LiteRT-LM es una conversión cuantizada del modelo DeepSeek-OCR-2 de DeepSeek, empaquetada en formato `.litertlm` para su ejecución con los runtimes oficiales de LiteRT-LM de Google. El modelo original es un sistema de visión-lenguaje especializado en OCR y análisis de documentos, y esta versión lo adapta para inferencia en dispositivos locales, incluyendo GPU de escritorio (Metal en macOS), WebGPU en navegador y móviles físicos (iPhone 15, OnePlus Pad Lite).

La arquitectura combina un codificador visual DeepEncoderV2 (SAM ViT-B a 1024×1024 más un flujo causal visual de 24 capas basado en Qwen2-0.5B) con un decodificador MoE disperso de 12 capas, 64 expertos y top-6, derivado de DeepSeek-V2. El modelo produce 257 tokens de visión por imagen y soporta contextos de hasta 8.192 tokens en escritorio/navegador y 4.096 en móvil.

Su relevancia radica en ofrecer capacidades de OCR y parseo de documentos con paridad numérica verificada frente a PyTorch FP32 (coseno 1.00000000 en el codificador y logits del decodificador), ejecutándose en hardware de consumo sin servidores dedicados. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepEncoderV2 (SAM ViT-B 1024×1024 + Qwen2-0.5B visual causal, 24 capas) + decodificador MoE disperso DeepSeek-V2 (12 capas, 64 expertos, top-6) |
| Parametros totales | no disponible |
| Parametros activos | top-6 de 64 expertos por token (MoE disperso) |
| Longitud de contexto | 8.192 tokens (presets desktop y browser); 4.096 tokens (preset mobile) |
| Tipos de cuantizacion | int4_b32, int8_ch (canal a canal); cuantización separada para MoE y vocabulario |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

El modelo es una conversión directa desde checkpoint de `deepseek-ai/DeepSeek-OCR-2`, no un entrenamiento nuevo. El codificador visual DeepEncoderV2 procesa imágenes de 1024×1024 mediante SAM ViT-B seguido de un flujo causal visual de 24 capas basado en Qwen2-0.5B con RMSNorm adaptativa normalizada por máximo en FP16, un proyector 896→1280 y un `view_seperator`, generando 257 tokens de visión. El decodificador es un MoE disperso de 12 capas con 64 expertos y selección top-6, usando `odml.sdpa_transposed` y `odml.cache_update` con RoPE NeoX en FP32 inline y `prefer_activation_type: fp32`.

La conversión incluye innovaciones técnicas destacables: la RMSNorm adaptativa normalizada por máximo elimina el desbordamiento FP16 observado en las capas 2–23 de Qwen2 (max_abs 649.25, coseno sin escalar 0.0930) y el subdesbordamiento de `eps` subnormal, logrando cosenos de 0.9916–0.9989 en 9 imágenes diversas. La paridad numérica verificada frente a PyTorch FP32 es de coseno 1.00000000 (error máximo ≤ 7.53e-05) en todas las etapas del codificador y en los logits del decodificador con pesos reales. En GPU Metal de Apple se alcanza aceleración del 100% con coseno 0.99999987 (w_fp16/a_fp32) y 0.998338 en `fig1.png` a 367,3 ms en caliente. Los datos de entrenamiento del modelo base no se detallan en la información disponible.

## Capacidades

- OCR y parseo de documentos: conversión de imágenes de documentos a Markdown, con modo grounding (`<|grounding|>`).
- Generación de texto condicionada a imagen (pipeline image-text-to-text).
- Procesamiento de documentos no cuadrados mediante padding a lienzo 1024×1024 con color (127, 127, 127) y preservación de aspecto.
- Inferencia en GPU (Metal en macOS, WebGPU en Chrome) y CPU (incluido GPU Mali-G57 OpenCL en OnePlus Pad Lite).
- Ejecución en dispositivos físicos móviles (iPhone 15 verificado).
- Soporte de streaming en la CLI helper.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo convierte imágenes de facturas (como `samples/ocr_invoice.png`) a Markdown estructurado, adecuado para pipelines contables que necesitan extraer campos sin infraestructura de servidor.
- Parseo de documentos en navegador: con el preset browser (2.815 GB, contexto 8K, tensor activo estático máximo de 78,91 MiB) se puede ejecutar OCR directamente en Chrome WebGPU sin enviar datos a la nube, útil para aplicaciones web de gestión documental con requisitos de privacidad.
- Escaneo móvil en campo: el preset mobile (2.813 GB, contexto 4K) verificado en iPhone 15 y OnePlus Pad Lite permite capturar y digitalizar documentos en dispositivos físicos sin conexión.
- Extracción de contenido con grounding: el modo `<|grounding|>` facilita localizar regiones del documento, útil para sistemas de verificación documental que necesitan coordenadas además del texto.
- Procesamiento por lotes en estación de trabajo macOS: el preset desktop int4_b32 (2.963 GB) con GPU Metal permite digitalizar archivos documentales localmente en equipos Apple Silicon (verificado en M4 Pro).
- Integración en pipelines de CI/CD documental: la CLI `litert-lm run --from-huggingface-repo` y la API Python `litert_lm` permiten automatizar la conversión de documentos a Markdown en flujos reproducibles con checksums SHA-256 verificables.
- Alternativa de mayor precisión: el preset int8_ch (3.880 GB) ofrece cuantización canal a canal para escenarios donde la fidelidad numérica prima sobre el tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son métricas de paridad numérica y latencia de la conversión:

| Metrica | Valor |
|---|---|
| Paridad PyTorch FP32 (codificador, coseno) | 1.00000000 (max_err ≤ 7.53e-05) |
| Paridad PyTorch FP32 (logits decodificador) | coseno 1.00000000, top1_match = True |
| GPU Metal Apple (w_fp16/a_fp32) | coseno 0.99999987, 520,5 ms |
| GPU Metal Apple (w_fp16/a_fp16, RMSNorm adaptativa) | coseno 0.9916–0.9989 en 9 imágenes; 0.998338 en fig1.png a 367,3 ms en caliente |

## Requisitos de hardware

- Tamaño de artefactos: 2.813 GB (mobile 4K), 2.815 GB (browser 8K), 2.963 GB (desktop 8K int4_b32), 3.880 GB (desktop 8K int8_ch).
- VRAM estimada: no disponible de forma explícita; el tensor activo estático máximo estimado es de 157,81 MiB en presets desktop y 78,91 MiB en browser y mobile.
- GPU recomendadas: Apple Metal (verificado en M4 Pro), WebGPU en Chrome, GPU Mali-G57 OpenCL (OnePlus Pad Lite), CPU como alternativa.
- Cabe en hardware de consumo: sí; verificado en iPhone 15, OnePlus Pad Lite y macOS M4 Pro.
- Opciones de despliegue: `litert-lm==0.21.0` (CLI y API Python), `CLiteRTLM.xcframework v0.21.0`, `litertlm-android:0.21.0`, `@litert-lm/core@0.22.0-nightly.20261220` (WebGPU).
- Latencia y throughput: 367,3 ms en caliente en `fig1.png` y 520,5 ms con w_fp16/a_fp32 en GPU Metal de Apple; resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-OCR-2-LiteRT-LM (este) | no disponible (MoE 64 expertos top-6) | 8.192 / 4.096 | .litertlm | Apache 2.0 | Hugging Face, demo WebGPU |
| deepseek-ai/DeepSeek-OCR-2 (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas OCR locales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- El modelo está especializado en OCR y parseo documental; no se documentan capacidades generales de razonamiento, código o matemáticas.
- Para documentos no cuadrados es necesario usar `run_ocr2.py` o aplicar padding manual a 1024×1024 con color (127, 127, 127) para preservar el aspecto; la CLI oficial `litert-lm` no lo hace automáticamente.
- La cuantización int4_b32 introduce desviaciones numéricas frente a FP32 (coseno 0.9916–0.9989 en GPU Metal con FP16), relevantes si se requiere máxima fidelidad; para ello existe el preset int8_ch.
- El preset mobile limita el contexto a 4.096 tokens frente a 8.192 en desktop y browser.
- Riesgo de alucinación en OCR: no se han publicado evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `deepseek-ai/DeepSeek-OCR-2`.
- El modelo fue creado el 22 de diciembre de 2026 y no tiene descargas ni likes registrados; su madurez en producción no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Repositorio de conversión: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Script de construcción: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/blob/main/scripts/build_deepseek_ocr2.py
- Demo WebGPU: https://huggingface.co/spaces/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-WebGPU
