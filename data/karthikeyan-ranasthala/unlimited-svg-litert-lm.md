# karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM

## Resumen

Unlimited-SVG-LiteRT-LM es una conversión a formato LiteRT-LM del modelo baidu/Unlimited-SVG, un VLM multimodal especializado en vectorización de imágenes a SVG. El trabajo lo firma karthikeyan-ranasthala y se publica bajo licencia MIT. El modelo resuelve la conversión de mapas de bits (diagramas, iconos, ilustraciones) en código SVG válido mediante una arquitectura DeepSeek-OCR con mezcla de expertos dispersa (MoE top-6 sobre 64 expertos enrutados más 2 expertos compartidos fusionados).

Con 3.340 millones de parámetros totales y solo 574 millones activos, está diseñado para ejecución en dispositivo (edge) y navegador mediante LiteRT-LM, con grafos de cómputo delegados al 100 % a GPU (Metal en Apple, OpenCL en Mali, WebGPU en Chrome) y un codificador de visión FP16 de 2048 × 2048 comprimido hasta 841,25 MB. La relevancia actual reside en que permite generar SVG de alta fidelidad con ventanas de contexto de 4K, 8K, 16K y 32K dentro de presets con un tamaño máximo estimado de tensor activo estático de 96 MiB en móvil y 192 MiB en escritorio.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language DeepSeek-OCR con MoE disperso top-6 (64 expertos enrutados + 2 compartidos fusionados), router FP32, SwiGLU con SiLU, codificador de visión DeepEncoder 2048 × 2048 |
| Parámetros totales | 3,34 B |
| Parámetros activos | 574 M |
| Longitud de contexto | 4.096 / 8.192 / 16.384 / 32.768 tokens según artefacto |
| Tipos de cuantización | int4_b32 e int8_ch en los pesos del decodificador; codificador de visión en FP16; activaciones del decodificador forzadas a FP32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM, librería `litert-lm`) |

## Arquitectura y entrenamiento

El modelo es una conversión directa desde el checkpoint BF16 en safetensors de baidu/Unlimited-SVG (revisión `63a509cb`), sin dependencias de artefactos `.litertlm` intermedios de terceros. Emplea una arquitectura de tipo DeepSeek-OCR con enrutado MoE disperso top-6: por cada token se despachan únicamente 6 de los 64 expertos enrutados, con softmax top-6 sin normalizar (`norm_topk_prob=False`) y reducción ponderada en FP32. El codificador de visión conserva las 1.057 embeddings visuales y la resolución original de 2048 × 2048, pero se ha recomprimido a FP16 (de 1.678,59 MB a 841,25 MB). No se indica información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable es la fusión de operaciones en GPU: SDPA transpuesto (`odml.sdpa_transposed`) y actualización de caché KV in situ (`odml.cache_update`), lo que permite decodificación sostenida de 198–224 tok/s sobre Apple M4 Pro entre 4K y 32K de contexto, con prefill de 3.062–4.191 tok/s y decaimiento a 104–151 tok/s en generaciones largas de 7K–19K tokens. Además, propone una escalada adaptativa de contexto 8K → 16K → 32K cuando las salidas se truncan.

## Capacidades

- Conversión de imagen a SVG: vectorización de diagramas, iconos e ilustraciones.
- Entrada multimodal imagen-texto con salida de XML/SVG estructurado.
- Razonamiento en ventanas largas de hasta 32K tokens para escenas complejas.
- Generación por escalada adaptativa de contexto (reintento a mayor contexto si la salida se trunca).
- Inferencia en dispositivo mediante LiteRT-LM en macOS (Metal), Android (OpenCL/CPU) e iOS (Metal).
- Ejecución en navegador mediante WebGPU (`@litert-lm/core`) y demo pública en Hugging Face Spaces.
- MoE disperso top-6 ejecutado con operación personalizada `CUSTOM "moe"`.
- Llamada a herramientas y agentes: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de diagramas de arquitectura: subir un PNG o JPG de un esquema y obtener un SVG editable con hasta 32K tokens de contexto, suficiente para reproducir etiquetas y cajas completas sin truncado.
- Vectorización de iconos y logotipos en aplicaciones de escritorio: los presets de 8K con int4_b32 (2,88 GB) permiten procesar iconos y diagramas pequeños de forma local en un MacBook con Metal.
- Asistente embebido en móvil: el artefacto `unlimited-svg-m7-mobile-4k-int4_b32` (2,734 GB, 96 MiB de tensor activo) cabe en un iPhone 15, iQOO Z10R o OnePlus Pad Lite y permite generar SVG sin conexión en apps de dibujo o notas.
- Editor web sin servidor: vía WebGPU con `@litert-lm/core` es posible integrar la vectorización en un editor de SVG del navegador, evitando subir imágenes a un backend.
- Automatización de catálogos técnicos: procesar capturas de planos, esquemas de circuitos o gráficas y convertirlas en SVG vectoriales aptos para impresión o edición posterior.
- Generación de activos para documentación y presentaciones: los artefactos int8_ch (mayor fidelidad, PSNR alineado 14,72/25) permiten obtener diagramas limpios a partir de capturas de baja resolución.

## Benchmarks y rendimiento

Evaluación sobre un subconjunto estratificado de 50 imágenes (10 %) del banco `ernie-research/Unlimited-SVG-Bench`, con escalada adaptativa 8K → 16K → 32K:

| Métrica | int4_b32 | int8_ch |
|---|---|---|
| XML válido | 47/50 (94,0 %) | 49/50 (98,0 %, 0 truncados) |
| PSNR alineado | 13,67/25 | 14,72/25 |

Rendimiento medido en Apple M4 Pro (WebGPU sobre Metal):

| Métrica | Rango |
|---|---|
| Decodificación corta (4K–32K) | 198–224 tok/s |
| Prefill | 3.062–4.191 tok/s |
| Decodificación sostenida (7K–19K tokens) | 104–151 tok/s |
| Latencia de visión en caliente | 3,20 s (mejora de 1,58× frente a 5,07 s) |

No se han publicado comparativas de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: entre 2,734 GB (preset móvil 4K int4_b32) y 3,813 GB (escritorio 32K int8_ch).
- Tensor activo estático máximo estimado: 96,0 MiB en presets móviles y navegador; 192,0 MiB en presets de escritorio (asumiendo SDPA fusionado y activaciones de visión en FP16).
- GPU verificadas en hardware físico: Apple M4 Pro (Metal/WebGPU), iPhone 15 (Metal), iQOO Z10R (CPU y Mali-G615 OpenCL), OnePlus Pad Lite (CPU y Mali-G57 OpenCL).
- Compatible con GPU de consumo: sí, en Apple Silicon y dispositivos móviles; no se mencionan requerimientos para RTX 4090, A100 ni H100.
- Runtimes verificados: `litert-lm==0.21.0`, `CLiteRTLM.xcframework v0.21.0`, `litertlm-android:0.21.0` y `@litert-lm/core@0.22.0-nightly.20261220`.
- Delegación GPU: grafos `prefill_1060` (711/711 nodos), `decode` (684/684) y `vision_encoder` (6.555/6.555) completamente delegados; el adaptador de visión de 4 nodos y el embedder se ejecutan en CPU con XNNPACK por diseño.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Unlimited-SVG-LiteRT-LM | 3,34 B totales / 574 M activos | 4K–32K | MIT | LiteRT-LM, WebGPU, móvil | 94–98 % XML válido, 13,67–14,72 PSNR |
| baidu/Unlimited-SVG | No disponible | No disponible | MIT | Hugging Face, safetensors BF16 | Base de referencia del anterior |
| Otros modelos de vectorización SVG | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas soportados no especificados; el comportamiento multilingüe no está documentado.
- El rendimiento de vectorización se degrada con int4_b32 (94 % XML válido, PSNR 13,67/25) frente a int8_ch (98 %, 14,72/25), lo que implica un compromiso calidad/tamaño.
- La decodificación sostenida en generaciones largas cae a 104–151 tok/s, sensiblemente por debajo del rendimiento corto (198–224 tok/s).
- La precisión numérica del decodificador exige FP32 en las activaciones; un despliegue que fuerce FP16 podría degradar la salida.
- La escalada adaptativa 8K → 16K → 32K multiplica el coste de inferencia en imágenes complejas.
- Los presets móviles están verificados en hardware concreto (iPhone 15, iQOO Z10R, OnePlus Pad Lite) y en una única prueba de humo.
- Licencia MIT permitida para uso comercial, con atribución a Baidu (Copyright (c) 2026 Baidu) y al autor de la conversión según los términos de MIT.
- Riesgo de alucinación no evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karthikeyan-ranasthala/Unlimited-SVG-LiteRT-LM
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Demo WebGPU en Hugging Face Spaces: https://huggingface.co/spaces/karthikeyan-ranasthala/Unlimited-SVG-LiteRT-WebGPU
- Repositorio de código: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert
- Release v0.1.1: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/releases/tag/v0.1.1
- Release v0.1.0: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/releases/tag/v0.1.0
- Tests de presets y buffers: https://github.com/KarthikeyanRanasthala/deepseek-ocr-litert/blob/main/tests/test_presets_and_buffers.py
- Benchmark de referencia: `ernie-research/Unlimited-SVG-Bench`
- Artículo arXiv: `arXiv:2612.24780`
