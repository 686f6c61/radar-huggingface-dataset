# manga-cleaner-dev/axis-models

## Resumen

Axis Models es un paquete de modelos de inferencia precompilados publicado por el usuario `manga-cleaner-dev` bajo el identificador `manga-cleaner-dev/axis-models`, diseñado para el pipeline de "Axis Studio", una herramienta orientada al procesado de manga y manhwa. El repositorio agrupa diez modelos especializados que cubren detección de bocadillos y texto, enmascarado a nivel de píxel de trazos de texto, OCR unificado CJK+inglés con estilizado tipográfico y clasificación de bocadillos en 20 clases, eliminación de marcas de agua en dos pasadas e inpainting consciente del fondo.

El interés de este repositorio no reside en un modelo de lenguaje generativo, sino en un conjunto de modelos de visión por computador empaquetados en formatos de inferencia optimizados: TensorRT-RTX 1.8.2.18 para GPU NVIDIA RTX (Windows x64) y OpenVINO 2026.5 IR para CPU e iGPU de Intel, con soporte cruzado en Windows, Linux y macOS ARM64. Todos los packs están restringidos a un tamaño de lote estricto `B = 1` y optimizados para entornos con poca VRAM o RAM.

El repositorio ocupa 8,9 GB e incluye, por cada carpeta de backend, diez modelos, un vocabulario OCR (`ocr_vocab_16384.json`) y un `manifest.json` con hashes SHA-256 y formas de tensor exactas. La información disponible no especifica arquitecturas individuales, número de parámetros ni datos de entrenamiento de cada submódulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pack de 10 modelos especializados de visión: detección, segmentación, OCR, inpainting y eliminación de marcas de agua; se citan módulos RF-DETR, HISA, LaMa y Moebius en la documentación) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos precompilados en TensorRT-RTX y OpenVINO IR; no se detallan precisiones como FP16/INT8) |
| Idiomas soportados | OCR unificado CJK + inglés (según la model card); no se enumeran idiomas concretos |
| Licencia | No disponible |
| Formato de pesos | TensorRT-RTX (`.plan`/engine, Windows x64) y OpenVINO IR 2026.5 (Windows x64, Linux x64, macOS ARM64); vocabulario OCR en JSON y manifiesto con SHA-256 |

## Arquitectura y entrenamiento

La model card no describe una arquitectura única, sino un conjunto de diez modelos especializados que componen un pipeline de limpieza de manga. Los módulos mencionados en la documentación del repositorio incluyen RF-DETR (detección), HISA (segmentación jerárquica), LaMa (inpainting), PatchWiper (eliminación de marcas de agua en dos pasadas) y Moebius, además de un módulo OCR con vocabulario de 16 384 entradas y clasificación de bocadillos en 20 clases.

No se proporcionan datos sobre número de parámetros, tokens o imágenes de entrenamiento, composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones de inferencia más allá de la compilación específica por arquitectura GPU (SM 7.5 Turing, SM 8.6 Ampere, SM 8.9 Ada, SM 12.0 Blackwell) y la restricción a lote `B = 1` para minimizar el consumo de memoria.

## Capacidades

- Detección de bocadillos de diálogo y regiones de texto en páginas de manga y manhwa.
- Enmascarado a nivel de píxel de trazos de texto, útil para separar texto del dibujo.
- OCR unificado para caracteres CJK e inglés, con estilizado tipográfico asociado.
- Clasificación de bocadillos en 20 clases (tipo de globo, forma, etc., según la descripción del pack).
- Eliminación de marcas de agua en dos pasadas.
- Inpainting consciente del fondo para reconstruir la ilustración tras retirar texto o marcas.
- Ejecución con lote fijo `B = 1` optimizada para bajo consumo de VRAM y RAM.
- Soporte de backend NVIDIA TensorRT-RTX en Windows x64 y OpenVINO en Windows, Linux y macOS ARM64 (CPU Intel/AMD e iGPU Intel UHD, Iris Xe y Arc).
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Traducción y reedición de manga: el pipeline detecta bocadillos, aplica OCR CJK+inglés y enmascara el texto original; después, el inpainting reconstruye el fondo para colocar la traducción encima.
- Limpieza de scans para archivo: el módulo de eliminación de marcas de agua en dos pasadas permite retirar sellos de escaneo o marcas de editorial sin dañar el trazo.
- Digitalización de manhwa para lectura en dispositivos: la clasificación de bocadillos en 20 clases facilita reflow y recolocación de texto en versiones verticales.
- Preprocesado para OCR de terceros: el enmascarado de trazos de texto a nivel de píxel aísla regiones limpias que pueden enviarse a motores OCR externos con mayor precisión.
- Herramientas de escritorio en equipos sin GPU dedicada: el pack OpenVINO funciona en CPU Intel de 6.ª generación en adelante y en iGPU Intel UHD, con aceleraciones declaradas de 1,7×–2,0× frente a ORT en CPU y 3,8×–4,2× en iGPU UHD de 64 EU.
- Integración en pipelines C++ de producción: la documentación incluye guías de integración en C++ para TensorRT-RTX y OpenVINO, con manifiestos SHA-256 para verificación de integridad.
- Procesado por lotes en estaciones RTX: los packs por SM (Turing, Ampere, Ada, Blackwell) permiten seleccionar automáticamente el motor adecuado según la GPU, con un tamaño aproximado de 1,73 GiB por pack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara aceleraciones relativas del backend OpenVINO frente a ORT en CPU (1,7×–2,0×) y en iGPU Intel UHD de 64 EU (3,8×–4,2×), sin cifras absolutas de latencia ni métricas de precisión de los modelos.

## Requisitos de hardware

- VRAM/RAM: los packs TensorRT-RTX ocupan aproximadamente 1,73 GiB cada uno; el pack OpenVINO ocupa aproximadamente 1,51 GiB. El repositorio completo suma 8,9 GB.
- GPU NVIDIA compatibles: RTX 20-series (SM 7.5), RTX 30-series (SM 8.6), RTX 40-series (SM 8.9) y RTX 50-series (SM 12.0), además de Quadro RTX, RTX A-series y RTX PRO Blackwell según la tabla de la model card.
- Hardware Intel/AMD: CPU Intel Core de 6.ª generación (Skylake) o superior, Core Ultra y AMD Ryzen; iGPU Intel UHD, Iris Xe y Arc.
- Cabe en GPU de consumo: sí, cualquier RTX 20-series o superior; el pack está pensado para `B = 1` y bajo consumo de memoria.
- Opciones de despliegue: TensorRT-RTX 1.8.2.18 (Windows x64) y OpenVINO 2026.5 IR (Windows x64, Linux x64, macOS ARM64), con guías de integración en C++.
- Latencia y throughput: no disponibles más allá de las aceleraciones relativas citadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (packs de visión para limpieza de manga) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- Restricción a lote `B = 1`: los motores están compilados con formas de tensor fijas, por lo que no admiten procesado por lotes sin recompilación.
- Cobertura de plataformas limitada: TensorRT-RTX solo en Windows x64; OpenVINO en Windows, Linux y macOS ARM64. No hay backend documentado para macOS Intel ni para GPU AMD.
- Idiomas del OCR limitados a CJK e inglés según la model card; no se detalla la lista exacta de idiomas ni la calidad por idioma.
- Riesgo de alucinación en OCR y clasificación: no se publican métricas de precisión, por lo que el rendimiento real en páginas complejas es desconocido.
- Sesgos: no disponibles; no se documenta la composición del dataset de entrenamiento.
- Madurez del repositorio: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo día (2026-12-31), sin pipeline declarado; conviene tratarlo como material experimental.
- Tamaño del repositorio (8,9 GB) elevado para su uso en entornos con almacenamiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manga-cleaner-dev/axis-models
- Documentación de integración TensorRT-RTX: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/tensorrt_rtx.md
- Documentación de integración OpenVINO: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/openvino.md
- Documentación de RF-DETR: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/rfdetr.md
- Documentación de HISA: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/hisam.md
- Documentación de OCR: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/ocr.md
- Documentación de PatchWiper: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/patchwiper.md
- Documentación de LaMa: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/lama.md
- Documentación de Moebius: https://huggingface.co/manga-cleaner-dev/axis-models/blob/main/docs/moebius.md
