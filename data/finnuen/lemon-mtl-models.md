# finnuen/lemon-mtl-models

## Resumen

Lemon MTL models es un repositorio de pesos publicado por el desarrollador finnuen que reúne los modelos que consume la aplicación Android Lemon MTL, una herramienta de traducción automática de cómics y manga. No se trata de un modelo único, sino de una colección de 25 archivos de pesos (unos 1,7 GiB en total, de los cuales 1,1 GiB corresponden al índice actual de la app) organizados por etapas de un pipeline: detección de layout y bocadillos, OCR especializado en texto de manga e inpainting para eliminar el texto original. Los formatos son ONNX y TFLite, pensados para inferencia en dispositivo.

La relevancia de este repositorio es práctica: documenta de forma explícita el contrato entre la app y los pesos (tamaños, hashes SHA-256, nombres derivados del contenido) y muestra qué combinación de modelos pequeños basta para un pipeline de traducción de manga completo. Incluye desde detectores YOLO12 de varios tamaños (de 10 MB a 225 MB) hasta un OCR basado en un tower SigLIP2 cuantizado a INT4 y un modelo de inpainting de solo 1,78 M de parámetros.

Conviene subrayar que el repositorio no es un modelo entrenado por el autor: los pesos son espejos byte a byte de proyectos de terceros (deepghs, mayocream, muscgab, JustANormalTinkerer, entre otros), con licencias heterogéneas que incluyen AGPL-3.0, GPL-3.0, MIT, Apache-2.0 y CC BY-NC-SA 4.0. La licencia declarada del repositorio (Apache-2.0) no sustituye a la de cada archivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: RF-DETR Seg, YOLO12, YOLO11, RT-DETR, CharSpot (OCR), SigLIP2 + decoder (OCR), LaMa y UNet resnet18 (inpainting/masking) |
| Parámetros totales | No disponible (por archivo; el menor declarado es Hayai Inpaint Nano con 1,78 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantización | INT8 (pesos con cómputo float en LaMa), INT4 (tower SigLIP2 de Hayai prefill), FP32/FP16 según export ONNX/TFLite |
| Idiomas soportados | Japonés (CharSpot, Hayai OCR); chino y latino en PaddleOCR tiny (sin kana, retirado); el resto no disponible |
| Licencia | Apache-2.0 declarada en el repo, pero cada archivo tiene la suya: AGPL-3.0, GPL-3.0, MIT, CC BY-NC-SA 4.0, Apache-2.0 |
| Formato de pesos | ONNX y TFLite |

## Arquitectura y entrenamiento

El repositorio no entrena nada: agrupa exports de inferencia de modelos ya entrenados por terceros. La etapa de detección combina RF-DETR Seg 2XL a 528 px (layout con máscaras por instancia de texto), cinco variantes de AnimeText YOLO12 (de N a X) para bloques de texto, un RT-DETR pequeño a 640 px para bocadillos y un YOLO11n a 1600 px sobre Manga109 para segmentación de bocadillos (solo se usan las cajas). La etapa OCR ofrece CharSpot small y nano (spotting de caracteres con orden de lectura aprendido, solo japonés) y Hayai OCR v2.7, un pipeline de dos grafos: un tower SigLIP2 NaFlex en INT4 para prefill y un decoder INT8 con KV cache que genera token a token. La etapa de inpainting incluye LaMa a 512x512 fijo con pesos INT8 y cómputo float, y Hayai Inpaint Nano (1,78 M de parámetros, dos tensores de entrada: recorte y agujero), declarado unas ocho veces más rápido que LaMa. Para el enmascarado fino se usa una UNet resnet18 a 384 px.

No hay datos publicados sobre tokens de entrenamiento, composición de datasets ni procesos de RLHF/DPO, porque son modelos heredados. La innovación destacable es de ingeniería de despliegue: nombres de archivo derivados del contenido (`lama_512_int8-cab19978.onnx`), verificación de tamaño y SHA-256 en el manifiesto `assets/models_remote.json` de la app, y descarga selectiva por etapa (unos 37 MB para el conjunto por defecto).

## Capacidades

- Detección de layout de página de manga: texto, bocadillos, paneles y onomatopeyas, con máscara por instancia de texto (RF-DETR Seg 2XL).
- Detección de bloques de texto con cinco niveles de precisión/coste (AnimeText YOLO12 N, S, M, L, X).
- Detección de bocadillos de diálogo con dos opciones (RT-DETR int8 y YOLO11n sobre Manga109).
- OCR de japonés con spotting de caracteres y orden de lectura aprendido (CharSpot small y nano).
- OCR de burbujas con pipeline visión-lenguaje (Hayai OCR v2.7: prefill SigLIP2 INT4 + decoder INT8 con KV cache).
- Inpainting para borrar el texto original: LaMa (calidad SOTA, 512x512 fijo) o Hayai Inpaint Nano (rapidez, 1,78 M de parámetros).
- Enmascarado fino de lettering por caja de texto (UNet resnet18 a 384 px).
- No soporta tool calling, agentes ni generación de texto libre: son modelos de visión y OCR, no un LLM.

## Casos de uso

- Traducción de manga en dispositivo: el pipeline completo (detección de layout, OCR japonés, inpainting y relettering) cabe en unos 37 MB de descarga inicial, lo que permite traducir páginas sin enviar imágenes a un servidor.
- Aplicaciones Android con presupuesto de almacenamiento ajustado: la descarga selectiva por etapa permite ofrecer solo detección (10 MB con YOLO12N) o solo inpainting (8,8 MB con Hayai Nano) según el modo de uso.
- Escaneo y digitalización de cómics: el detector de layout RF-DETR Seg 2XL con máscaras por instancia sirve para segmentar paneles y bocadillos antes de un OCR genérico o de un proceso de archivado.
- Limpieza de páginas para relettering profesional: LaMa a 512x512 con pesos INT8 rellena las zonas de texto con coherencia de trama, útil para editar traducciones manteniendo el dibujo original.
- Extracción de texto para corpus o subtitulado: CharSpot small con orden de lectura aprendido permite obtener transcripciones ordenadas de bocadillos japoneses sin heurísticas geométricas adicionales.
- Prototipado de pipelines OCR de bajo coste: Hayai OCR v2.7 separa prefill y decode en dos grafos ONNX, lo que facilita medir y optimizar latencia por etapa en hardware móvil.
- Investigación en visión para manga: los pesos espejo byte a byte de deepghs y otros permiten reproducir resultados sin depender de ModelScope.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta comparaciones cualitativas: AnimeText YOLO12L queda "a un punto de X" en el benchmark del autor con la mitad de tamaño, y Hayai Inpaint Nano es "unas ocho veces más rápido" que LaMa. No se ofrecen cifras absolutas de mAP, precisión de OCR ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras; al ser modelos ONNX/TFLite de 8,8 MB a 225 MB por archivo, el conjunto por defecto (37 MB) cabe holgadamente en memoria de móvil.
- GPU recomendadas: no disponibles; el destino declarado es Android (TFLite y ONNX Runtime Mobile).
- Cabe en GPU de consumo: sí, cualquier modelo individual cabe en GPUs de 4 GB o menos; el pipeline completo también, dado el tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime (móvil y escritorio), TFLite, y los proyectos de origen (LemonMTL en Android, koharu en escritorio para el layout).
- Latencia y throughput: no disponibles con cifras; solo la comparación relativa de Hayai Inpaint Nano frente a LaMa (unas ocho veces más rápido).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lemon MTL models (este repo) | Colección de pipelines manga | 8,8 MB a 225 MB por archivo | No aplica | Mixta por archivo | Hugging Face |
| koharu (mayocream/koharu-layout-highres) | Layout de manga | Origen del layout.tflite (131 MB) | No aplica | AGPL-3.0 | Hugging Face / escritorio |
| AnimeText YOLO (deepghs) | Detección de texto en manga | 10 MB a 225 MB según variante | No aplica | GPL-3.0 | ModelScope |
| PaddleOCR (PP-OCRv6 tiny) | OCR de líneas | 1,7 MB det + 4,3 MB rec | No aplica | Apache-2.0 | PaddlePaddle |

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos son espejos de terceros y la licencia Apache-2.0 del repositorio no cubre los archivos con AGPL-3.0, GPL-3.0 o CC BY-NC-SA 4.0.
- CharSpot small y nano están bajo CC BY-NC-SA 4.0: prohibido uso comercial y obligación de compartir igual.
- El layout RF-DETR Seg 2XL es AGPL-3.0 y AnimeText YOLO es GPL-3.0: cualquier producto derivado debe cumplir esas licencias, algo incompatible con apps propietarias.
- PaddleOCR tiny está retirado: el reconocedor no tiene kana y no puede leer japonés.
- El OCR CharSpot es solo japonés; no hay soporte multilingüe documentado.
- LaMa trabaja a 512x512 fijo y con cuatro canales: no admite resoluciones arbitrarias sin reescalado.
- Reemplazar un archivo sin actualizar el manifiesto de la app provoca que todas las instalaciones lo descarguen y lo rechacen por hash.
- Riesgo de alucinación en OCR: la model card advierte que CharSpot nano es "un poco menos seguro en líneas largas".
- No hay benchmarks publicados, por lo que la calidad real frente a alternativas no está cuantificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finnuen/lemon-mtl-models
- Proyecto Android LemonMTL: https://github.com/finnuen/LemonMTL
- Layout de origen (koharu): https://huggingface.co/mayocream/koharu-layout-highres
- AnimeText YOLO (deepghs, ModelScope): https://modelscope.cn/models/deepghs/AnimeText_yolo
- Detector de bocadillos: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Segmentación de bocadillos Manga109: https://huggingface.co/huyvux3005/manga109-segmentation-bubble
- CharSpot small: https://huggingface.co/muscgab/manga-ocr-charspot-small
- CharSpot nano: https://huggingface.co/muscgab/manga-ocr-charspot-nano
- Hayai OCR v2.7: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova-onnx
- Hayai Inpaint Nano: https://huggingface.co/JustANormalTinkerer/hayai-inpaint-nano
- LaMa manga ONNX: https://huggingface.co/mayocream/lama-manga-onnx
- Máscara de texto de cómic: https://huggingface.co/TareHimself/comic-text-mask
- PaddleOCR PP-OCRv6 tiny: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx
