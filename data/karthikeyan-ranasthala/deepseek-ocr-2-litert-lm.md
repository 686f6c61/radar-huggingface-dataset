# karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM

## Resumen

DeepSeek-OCR-2-LiteRT-LM es una conversión independiente del modelo `deepseek-ai/DeepSeek-OCR-2` al formato `.litertlm` de Google LiteRT-LM, publicada por el usuario karthikeyan-ranasthala. El modelo original es un sistema de OCR y parseo de documentos desarrollado por DeepSeek, y esta conversión lo empaqueta en cuatro artefactos cuantizados (INT4 e INT8) listos para ejecutarse en los runtimes oficiales de LiteRT-LM sin modificaciones, tanto en escritorio como en navegador con WebGPU y en móviles físicos.

La relevancia de esta ficha radica en que permite ejecutar un modelo visión-lenguaje con arquitectura Mixture-of-Experts (MoE) dispersa en dispositivos de consumo, incluyendo un iPhone 15 y una tablet OnePlus Pad Lite. El pipeline `image-text-to-text` procesa imágenes de documentos en ventanas de hasta 8.192 tokens (4.096 en la variante móvil), devolviendo texto estructurado en Markdown con capacidades de grounding.

El repositorio ocupa 12,5 GB e incluye cuatro archivos `.litertlm` con checksums SHA-256 verificados, un script auxiliar `run_ocr2.py`, imágenes de muestra y la documentación completa del proceso de conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepEncoderV2 (SAM ViT-B 1024×1024 + Qwen2-0.5B visual causal de 24 capas + proyector 896→1280) + decoder DeepSeek-V2 MoE disperso de 12 capas, 64 expertos, top-6 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (MoE top-6 sobre 64 expertos) |
| Longitud de contexto | 8.192 tokens (versiones desktop y browser); 4.096 tokens (versión móvil) |
| Tipos de cuantización | INT4 bloque b32 e INT8 channelwise (`int4_b32`, `int8_ch`) |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); artefactos de 2,813 a 3,880 GB |
| Píxeles de entrada | 1024×1024 con letterbox bicúbico a (127, 127, 127) |
| Tokens de visión | 257 tokens por imagen procesada por DeepEncoderV2 |
| Repositorio base | deepseek-ai/DeepSeek-OCR-2 |

## Arquitectura y entrenamiento

El componente de visión, DeepEncoderV2, combina un `SAM ViT-B` que opera sobre entradas de 1024×1024 píxeles con un flujo visual causal Qwen2-0.5B de 24 capas, al que se añade una normalización RMSNorm FP16 adaptativa con escalado máximo normalizado. Posteriormente un proyector 896→1280 y un separador de vistas comprimen la representación visual en 257 tokens de visión. El decodificador es un DeepSeek-V2 MoE disperso de 12 capas con 64 expertos y enrutamiento top-6, que emplea `odml.sdpa_transposed`, `odml.cache_update`, RoPE NeoX inline en FP32 y `prefer_activation_type: fp32` en el decodificador.

La conversión fue realizada con el script `scripts/build_deepseek_ocr2.py` del repositorio `KarthikeyanRanasthala/deepseek-ocr-litert`, con `--source-date-epoch 1797897600` para reproducibilidad determinista. Se verifica paridad numérica contra PyTorch FP32 con coseno igual a 1,00000000 y error máximo de 7,53e-05 en todas las etapas del encoder y en logits reales del decoder. En aceleración Metal de Apple se reporta coseno de 0,9916 a 0,9989 en nueve entradas de prueba, y la RMSNorm adaptativa elimina desbordamientos FP16 en las capas 2 a 23 de Qwen2 (que sin escalado provocaban `max_abs = 649,25` y coseno de 0,0930). No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres sobre documentos e imágenes con salida en Markdown.
- Parseo estructurado de documentos, facturas y figuras.
- Grounding espacial de texto sobre la imagen (token `<|grounding|>`).
- Generación de texto condicionada por imagen (`image-text-to-text`).
- Arquitectura MoE dispersa que activa solo los 6 expertos más relevantes de 64.
- Capacidad multilingüe declarada, aunque no se detalla la lista de idiomas.
- Ejecución en GPU Metal de Apple, GPU WebGPU de Chrome y CPU/OpenCL en dispositivos móviles Android.

## Casos de uso

- Digitalización de facturas y documentos financieros: el modelo acepta la imagen y devuelve el contenido estructurado en Markdown; el ejemplo incluido (`samples/ocr_invoice.png`) demuestra este flujo de extremo a extremo.
- Procesamiento de documentos en dispositivos móviles sin conexión: la variante `mobile` de 2,813 GB con contexto de 4.096 tokens se ejecuta en iPhone 15 vía Metal y en OnePlus Pad Lite vía CPU o GPU Mali-G57, permitiendo OCR local sin enviar datos sensibles a servidores.
- Aplicación web en navegador con WebGPU: la variante `browser` de 2,815 GB con cuantización completamente inline y tensor activo de 78,91 MiB permite ejecutar OCR en Chrome sin backend servidor.
- Extracción de contenido de figuras y tablas para pipelines de RAG: el encoder de visión transforma cada figura en 257 tokens, integrándola en un contexto de 8.192 tokens para alimentar bases vectoriales.
- Digitalización masiva en escritorio: la variante desktop INT4 de 2,963 GB con 8.192 tokens de contexto y cuantización `int4_b32` ofrece el punto de equilibrio entre calidad y huella de memoria para procesamiento por lotes.
- Integración en aplicaciones Apple mediante el `CLiteRTLM.xcframework v0.21.0`: el formato `.litertlm` permite embeber el modelo en aplicaciones nativas de macOS/iOS usando el runtime oficial.
- Extracción con grounding para localización de campos: el modo de grounding permite identificar la posición de texto en la imagen, útil en formularios y contratos.
- Parseo de documentos con separación de vistas: el `view_seperator` de DeepEncoderV2 permite procesar documentos multipágina estructurados como vistas independientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Los únicos datos de rendimiento publicados corresponden a verificación numérica y latencias de inferencia en Apple Metal:

| Medición | Resultado |
|---|---|
| Paridad PyTorch FP32 (encoder y decoder) | cos = 1,00000000, max_err ≤ 7,53e-05 |
| Metal, w_fp16 / a_fp32 | cos = 0,99999987, 520,5 ms |
| Metal, w_fp16 / a_fp16 (RMSNorm adaptativa) | cos = 0,9916–0,9989 en 9 entradas |
| Metal, fig1.png warm | cos = 0,998338, 367,3 ms |
| Desbordamiento Qwen2 FP16 sin escalado (capas 2–23) | max_abs = 649,25; cos = 0,0930 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los artefactos ocupan entre 2,813 GB (mobile) y 3,880 GB (INT8 channelwise). El tensor activo estático máximo es de 157,81 MiB en versiones desktop y 78,91 MiB en versiones browser y mobile.
- GPU validadas: Apple M4 Pro (Metal GPU) con `litert-lm==0.21.0`; GPU Mali-G57 OpenCL en OnePlus Pad Lite; WebGPU en Chrome con `@litert-lm/core@0.22.0-nightly.20261220`.
- Cabe en dispositivo de consumo: sí, validado en iPhone 15 físico (Metal GPU) y OnePlus Pad Lite físico (CPU y GPU).
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run --from-huggingface-repo`), API Python `litert_lm==0.21.0`, `CLiteRTLM.xcframework v0.21.0`, `litertlm-android:0.21.0` y paquete `@litert-lm/core` para navegador.
- Latencia: 520,5 ms con `w_fp16/a_fp32` y 367,3 ms en `fig1.png` warm en Metal; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| DeepSeek-OCR-2 (original) | no disponible | no disponible | Apache-2.0 | Pesos PyTorch en HF |
| DeepSeek-OCR-2-LiteRT-LM (esta ficha) | no disponible (MoE top-6/64) | 8.192 / 4.096 | Apache-2.0 | `.litertlm` INT4 e INT8, 4 artefactos |
| Alternativas de OCR de código abierto | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables dentro de la información proporcionada, más allá de la referencia al modelo base DeepSeek-OCR-2.

## Limitaciones y advertencias

- El widget "Use this model" de Hugging Face genera un prompt de solo texto (`Write me a poem`) que no es válido para un modelo de OCR imagen-a-texto; debe usarse un prompt multimodal con `<image_soft_token>`.
- Pasar imágenes no cuadradas directamente a `litert-lm run` omite el letterbox bicúbico a (127, 127, 127) y degrada la precisión de caracteres (ejemplo documentado: `INV0ICE` en lugar de `INVOICE`); se recomienda el script `run_ocr2.py` para documentos arbitrarios.
- La variante móvil limita el contexto a 4.096 tokens frente a los 8.192 de las versiones desktop y browser.
- Los repositorios de conversión tienen 59 descargas y 0 likes, por lo que la validación comunitaria es escasa.
- No hay información disponible sobre sesgos del modelo, riesgo de alucinación ni sobre el proceso de entrenamiento del modelo base.
- La lista concreta de idiomas soportados no está publicada, aunque el tag de idioma es "multilingual".
- La licencia Apache-2.0 permite uso comercial, pero debe mantenerse la atribución y las cláusulas de la licencia.
- Las variantes browser y mobile con cuantización `int4_b32` tanto en MoE como en vocabulario pueden tener mayor degradación que la variante INT8 channelwise.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-LM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Repositorio de herramientas de conversión: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Script de conversión: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/blob/main/scripts/build_deepseek_ocr2.py
- Demo WebGPU: https://huggingface.co/spaces/karthikeyan-ranasthala/DeepSeek-OCR-2-LiteRT-WebGPU
- Paper referenciado: arxiv:2510.18234
- Paper referenciado: arxiv:2601.20552
