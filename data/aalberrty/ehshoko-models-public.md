# aalberrty/ehshoko-models-public

## Resumen

EhShoko page translation models es un repositorio de modelos de visión por computador convertidos a Core ML para su uso en dispositivo (iOS) dentro de la aplicación EhShoko, un lector de galerías de manga gratuito y no comercial. El repositorio no contiene modelos propios: reúne conversiones de terceros de detectores de maquetación, detectores de texto y bocadillos, sistemas OCR y modelos de inpainting, todos orientados al pipeline de traducción de páginas de manga.

Los modelos originales proceden de autores distintos (mayocream, ogkalu, fumetodev, muscgab, JustANormalTinkerer, dreMaz y los autores de LaMa en Samsung Research) y cada carpeta conserva su propia licencia, por lo que el repositorio no tiene una licencia única. Las conversiones se realizan a Core ML con precisión de 16 bits (salvo `inp-big-lama`, a 32 bits) y, en varios casos, requieren reescrituras de bloques concretos (deformable attention, normalizaciones, GELU) para que el grafo sea convertible.

El repositorio es relevante para desarrolladores que necesiten ejecutar OCR, detección de layout e inpainting de manga en hardware Apple sin conexión, con verificación de integridad por tamaño y SHA-256. No es un modelo de lenguaje: no hay pesos de generación de texto ni parámetros de contexto que reportar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de modelos de visión: detectores (RF-DETR Seg 2XL fine-tuned, detector de texto y bocadillos, RTMDet), OCR (encoder + decoder de un paso) e inpainting (LaMa y fine-tunes) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | Pesos en float16 en la mayoría de paquetes Core ML; `inp-big-lama` en float32; el detector `det-v4s` partía de un ONNX int8 reconstruido a float |
| Idiomas soportados | No disponible (los OCR están orientados a texto japonés de manga, según los modelos originales) |
| Licencia | Sin licencia única: Apache-2.0, CC BY-NC-SA 4.0 (no comercial) y MIT según la carpeta |
| Formato de pesos | Core ML (`.mlpackage`), más ficheros auxiliares `vocab.txt`, `hayai-vocab.txt`, `hayai-pos.f32`, `LICENSE`, `CREDITS.md` y `NOTICE` |

Tamaño del repositorio: 3,5 GB. Estructura: `<modelo>/<versión>/<ficheros>`.

## Arquitectura y entrenamiento

El repositorio agrupa ocho paquetes con arquitecturas distintas. `det-highres-768/1` es Koharu Layout HighRes, un RF-DETR Seg 2XL de Roboflow afinado por mayocream, convertido a 768 × 768 (el original opera a 1.920 × 1.920) y con la deformable attention reescrita para permitir la conversión. `det-v4s/1` es el detector de texto y bocadillos de ogkalu, reconstruido desde un ONNX int8 a float y convertido a float16. `det-rtmdet2/1` es el RTMDet de layout de manga de fumetodev a 1.024 px, convertido desde ONNX con un bloque reescrito.

Los dos OCR son `ocr-cpt2/1` (manga-ocr-base-CPT v2 de muscgab, derivado de kha-white/manga-ocr-base) y `ocr-hayai/1` (Hayai OCR v2.7 Supernova de JustANormalTinkerer). Ambos se convierten como encoder más decoder de un solo paso en float16; en Hayai se añaden cuatro prefills, uno por tamaño de imagen, y se reescriben normalizaciones y GELU para mantenerse en rango de 16 bits. Los tres modelos de inpainting son `inp-hayai-nano/1` (Hayai Inpaint Nano, 512 px), `inp-lama-manga/1` (lama_large_512px de dreMaz, fine-tune de LaMa sobre manga y anime) e `inp-big-lama/1` (big-lama de los autores de LaMa, convertido desde el export TorchScript usado por lama-cleaner, en float32).

No se dispone de información sobre volúmenes de datos de entrenamiento, composición de datasets ni procesos de alineación (RLHF/DPO) para estos modelos; son modelos de visión y no se documenta nada al respecto en la información proporcionada.

## Capacidades

- Detección de maquetación de página de manga: `det-highres-768/1` y `det-rtmdet2/1` localizan paneles y regiones a 768 px y 1.024 px respectivamente.
- Detección de texto y bocadillos: `det-v4s/1` identifica globos de diálogo y regiones con texto.
- OCR de texto japonés de manga: `ocr-cpt2/1` y `ocr-hayai/1` transcriben texto de las regiones detectadas; el segundo admite cuatro tamaños de imagen de entrada.
- Inpainting de regiones: `inp-hayai-nano/1`, `inp-lama-manga/1` e `inp-big-lama/1` eliminan texto y rellenan la zona a 512 × 512 píxeles.
- Ejecución en dispositivo en iOS mediante Core ML, sin conexión a red.
- Verificación de integridad: la aplicación acepta un fichero solo si su tamaño y su SHA-256 coinciden con el checksum que lleva.
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente ni soporte multilingüe documentado.

## Casos de uso

- Traducción de páginas de manga en iOS: el pipeline encadena detección de layout, detección de bocadillos, OCR e inpainting para sustituir el texto original por la traducción, todo en el dispositivo; es el caso de uso para el que se publican estos ficheros.
- Lector de manga sin conexión: al ejecutarse en Core ML sobre hardware Apple, el pipeline funciona sin red y sin enviar páginas a servidores externos.
- Limpieza de texto en digitalizaciones: `inp-lama-manga/1` y `inp-hayai-nano/1` rellenan las zonas de texto a 512 × 512, adecuados para páginas escaneadas con texto superpuesto.
- Extracción de texto para indexación o búsqueda: `ocr-cpt2/1` y `ocr-hayai/1` permiten transcribir diálogos y generar índices consultables de una colección.
- Segmentación de paneles para reflow o recorte: `det-rtmdet2/1` a 1.024 px y `det-highres-768/1` a 768 px proporcionan las cajas de panel necesarias para recortar viñetas o reorganizarlas.
- Detección de globos para traducción selectiva: `det-v4s/1` permite localizar únicamente las regiones con diálogo y evitar procesar el resto de la página.
- Distribución verificable de modelos: el esquema de versiones inmutables (`<modelo>/<versión>/<ficheros>`) y la comprobación por SHA-256 sirven como patrón para entregar modelos a una app cliente con integridad garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (3,5 GB, que incluye ocho paquetes y ficheros auxiliares).
- GPU recomendadas: no disponible. Los paquetes están en formato Core ML, orientados a ejecución en Apple Silicon y Neural Engine en iOS.
- Cabe en GPU de consumo: no disponible; el destino declarado es un dispositivo iOS, no una GPU de escritorio.
- Opciones de despliegue: Core ML en iOS (formato nativo de los `.mlpackage`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| EhShoko page translation models (este repo) | Conjunto de detectores, OCR e inpainting convertidos | 512 px, 768 px, 1.024 px según modelo | Mixta por carpeta (Apache-2.0, CC BY-NC-SA 4.0, MIT) | Core ML (`.mlpackage`) | Hugging Face, 360 descargas |
| mayocream/koharu-layout-highres | Detector de layout | 1.920 × 1.920 | Apache-2.0 | No disponible | Hugging Face |
| kha-white/manga-ocr-base | OCR de manga | No disponible | Apache-2.0 | No disponible | Hugging Face |
| advimman/lama (big-lama) | Inpainting | 512 × 512 | Apache-2.0 | TorchScript / checkpoint | GitHub y release de Sanster/models |

La diferencia principal frente a los originales es el formato (Core ML frente a PyTorch/ONNX) y, en `det-highres-768/1`, la resolución de entrada reducida de 1.920 a 768 px.

## Limitaciones y advertencias

- Ninguno de los modelos es obra del autor del repositorio; son conversiones de terceros y ningún autor original ha revisado ni respaldado estos ficheros.
- Licencias heterogéneas por carpeta: `ocr-cpt2/1` es CC BY-NC-SA 4.0 y prohíbe el uso comercial; el resto son Apache-2.0 o MIT, pero deben conservarse los textos de licencia y `NOTICE` correspondientes y declarar los cambios realizados.
- `det-highres-768/1` se entrenó con imágenes de Manga109, que no se distribuyen con el modelo y siguen sujetas a los términos de Manga109.
- La resolución de entrada de `det-highres-768/1` baja de 1.920 × 1.920 a 768 × 768, lo que puede afectar a la detección en páginas densas.
- Varias conversiones requirieron reescrituras de bloques (deformable attention, normalizaciones, GELU); no se documenta la pérdida de precisión resultante.
- Los modelos OCR están orientados a texto japonés de manga; no hay datos sobre otros idiomas.
- No hay benchmarks publicados que permitan estimar latencia, throughput ni exactitud en producción.
- El recuento de parámetros no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir del tamaño del repositorio.
- El repositorio no tiene una licencia única; debe revisarse la licencia de cada carpeta antes de reutilizar cualquier modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aalberrty/ehshoko-models-public
- Aplicación EhShoko: https://github.com/aalberrty/EhShoko
- Koharu Layout HighRes: https://huggingface.co/mayocream/koharu-layout-highres
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Comic text and bubble detector: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- RTMDet manga layout ONNX: https://huggingface.co/fumetodev/rtmdet-manga-layout-onnx
- manga-ocr-base-CPT: https://huggingface.co/muscgab/manga-ocr-base-CPT
- manga-ocr-base: https://huggingface.co/kha-white/manga-ocr-base
- Hayai OCR v2.7 Supernova: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Hayai OCR v2.7 Supernova ONNX: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx
- Hayai Inpaint Nano: https://huggingface.co/JustANormalTinkerer/hayai-inpaint-nano
- AnimeMangaInpainting: https://huggingface.co/dreMaz/AnimeMangaInpainting
- LaMa: https://github.com/advimman/lama
- Pesos big-lama para lama-cleaner: https://github.com/Sanster/models/releases/tag/add_big_lama
