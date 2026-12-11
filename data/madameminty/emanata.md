# MadameMinty/Emanata

## Resumen

Emanata no es un modelo de lenguaje, sino un repositorio agregador de modelos de vision para restauracion y reescalado de imagenes orientado a la lectura de comics y manga. Lo mantiene el usuario MadameMinty y sirve como almacen de artefactos que la aplicacion Emanata (un lector de comics) descarga bajo demanda mediante URL fijada y verificacion SHA-256. El repositorio agrupa modelos de terceros (upscalers, eliminadores de artefactos JPEG, descreeners y detectores de texto OCR) empaquetados en formato ncnn y, en algunos casos, ONNX.

El valor practico del repositorio reside en la curacion: cada carpeta contiene los ficheros del modelo con sus nombres originales, el texto de licencia correspondiente y un fichero SOURCE.md con la procedencia upstream, el commit fijado, el SHA-256 y el numero de bytes de cada fichero, la licencia y los cambios aplicados. No hay licencia unica a nivel de repositorio: cada carpeta lleva la suya (CC-BY-4.0, MIT, BSD-3-Clause, Apache-2.0, LGPL-3.0-or-later), y el fichero SHA256SUMS permite verificar la integridad de todos los artefactos.

Es relevante para desarrolladores que construyan pipelines de procesamiento de imagenes de comics (limpieza de escaneos, reescalado, OCR) y necesiten artefactos reproducibles y ligeros, ejecutables en CPU o GPU via ncnn sin depender de frameworks pesados. El tamano del repositorio indicado es 0.0 GB, lo que sugiere que los pesos no estan alojados o son de muy baja huella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de vision: upscalers CNN, detectores OCR; sin transformer de lenguaje) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de imagen) |
| Tipos de cuantizacion | fp16 (indicado en varios artefactos ncnn); otras no disponibles |
| Idiomas soportados | No disponible (no es modelo linguistico; el OCR PP-OCRv5 soporta multiples idiomas segun upstream, no detallado aqui) |
| Licencia | Por carpeta: CC-BY-4.0, MIT, BSD-3-Clause, Apache-2.0, LGPL-3.0-or-later |
| Formato de pesos | ncnn (mayoria), ONNX (algunos upstream), PaddlePaddle inference (ppocrv5-mobile-det-official) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrega y convierte artefactos de terceros. La mayoria de las carpetas contienen redes convolucionales de reescalado (upscalers) y restauracion, empaquetadas en ncnn para inferencia ligera. Entre las familias incluidas figuran OpenComic AI (artifact removal, descreen, upscale 2x/3x/4x), waifu2x (UpConv7, variantes anime_style_art_rgb con niveles de denoise 0 a 3), Real-ESRGAN AnimeVideo v3 (x2, x3, x4), 4xLSDIRCompactC3 (SRVGG compact para fotos con compresion JPEG), CuNNy (8x32-DS, faster-DS, fast-DS, 4x12-DS, 4x16-DS, con variantes -rp, -luma, -gray), ArtCNN (C4F32 DS y variantes) y PP-OCRv5_mobile_det (detector de texto, version ncnn fp16 y version oficial PaddlePaddle).

Las conversiones documentadas incluyen detalles tecnicos relevantes: CuNNy se convierte replicando el padding de borde por capa tal como hace el shader original, mientras que ArtCNN usa zero padding como en el ONNX upstream. Se incluyen tambien los shaders y ONNX upstream sin modificar para trazabilidad y verificacion (cunny-8x32-ds-shader, artcnn-c4f32-ds-upstream). No se documentan datos de entrenamiento propios, tokens, RLHF ni innovaciones de arquitectura mas alla de las de los modelos upstream citados.

## Capacidades

- Superresolucion de imagenes de comics y manga en factores 2x, 3x y 4x (OpenComic AI, waifu2x, Real-ESRGAN AnimeVideo v3, CuNNy, ArtCNN).
- Eliminacion de artefactos de compresion JPEG (opencomic-ai-artifact-removal-compact-v2).
- Descreen (eliminacion de tramado/moiré de escaneos impresos) en versiones hard v2 y v3.
- Restauracion de fotos con compresion JPEG mediante 4xLSDIRCompactC3 (SRVGG compact).
- Deteccion de texto en imagenes mediante PP-OCRv5_mobile_det (ncnn fp16 y PaddlePaddle oficial).
- Variantes con y sin denoise (waifu2x niveles 0 a 3) y variantes de canal (RGB, luma, gray) para distintos flujos.
- Inferencia via ncnn en CPU/GPU; artefactos verificables por SHA-256 y con procedencia documentada.

## Casos de uso

- Limpieza de escaneos de comics: aplicar opencomic-ai-artifact-removal-compact-v2 y opencomic-ai-descreen-hard-fast-v3-256 para eliminar artefactos JPEG y moiré antes de la lectura o el OCR, reduciendo ruido que degrada la percepcion visual.
- Reescalado para pantallas de alta densidad: usar opencomic-ai-upscale-2x/3x/4x o Real-ESRGAN AnimeVideo v3 para adaptar paginas de baja resolucion a tablets y monitores 4K manteniendo trazos limpios.
- Restauracion de manga con denoise configurable: seleccionar entre las variantes waifu2x UpConv7 denoise 0 a 3 segun el nivel de ruido del original, equilibrando nitidez y suavizado.
- Preprocesado para OCR de dialogos: encadenar descreen, artifact removal y upscale 2x antes de pasar PP-OCRv5_mobile_det, mejorando la deteccion de bocadillos y rotulos.
- Procesamiento por lotes en servidor ligero: desplegar los modelos ncnn en un servicio de conversion que reciba paginas y devuelva versiones restauradas, aprovechando la baja huella de fp16 y la ausencia de dependencias de frameworks pesados.
- Integracion en lectores de comics de escritorio o moviles: la aplicacion Emanata descarga los artefactos por URL fijada y verifica SHA-256, garantizando que el modelo ejecutado es el esperado y reproducible en cada instalacion.
- Restauracion de fotografia escaneada: aplicar 4xLSDIRCompactC3 a imagenes con compresion JPEG para recuperar detalle en fotos de archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de redes convolucionales ligeras en ncnn fp16, la huella es reducida y apta para ejecucion en CPU.
- GPU recomendadas: no especificadas; ncnn permite ejecucion en GPU via Vulkan en GPUs de consumo (por ejemplo, series RTX y integradas compatibles).
- Cabe en GPU de consumo: previsiblemente si, dado el caracter compacto de los modelos (ncnn, fp16), aunque no se aportan cifras concretas.
- Opciones de despliegue: ncnn (formato principal), ONNX (algunos upstream), PaddlePaddle inference (ppocrv5-mobile-det-official).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Factor | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Emanata (agregador) | Multiples upscalers y OCR | 1x, 2x, 3x, 4x | Por carpeta | ncnn, ONNX, Paddle | Hugging Face (MadameMinty/Emanata) |
| waifu2x (upstream) | Upscaler anime | 2x | MIT | ncnn, otros | Repositorio nagadomi |
| Real-ESRGAN (upstream) | Upscaler general/anime | 2x, 3x, 4x | BSD-3-Clause | PyTorch, ncnn | Repositorio Xintao Wang |
| PP-OCRv5 (upstream) | Deteccion OCR | No aplica | Apache-2.0 | PaddlePaddle | PaddlePaddle |

## Limitaciones y advertencias

- No es un modelo unico ni un modelo de lenguaje: es un repositorio de artefactos de vision; no debe evaluarse como LLM.
- Licencia fragmentada por carpeta: el uso comercial depende de la licencia de cada subcarpeta (CC-BY-4.0, MIT, BSD-3-Clause, Apache-2.0, LGPL-3.0-or-later); LGPL-3.0-or-later impone obligaciones de copyleft sobre el codigo correspondiente.
- No hay licencia a nivel de repositorio ni terminos adicionales; el uso de cada artefacto se rige por su licencia upstream.
- No se implica endorsement de los autores upstream.
- Los pesos no estan alojados en el repositorio (tamano 0.0 GB): la aplicacion los descarga bajo demanda; sin red o con URLs caidas no hay inferencia.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto porque no aplican a modelos de imagen; el riesgo principal es la calidad variable segun el tipo de entrada (foto vs. linea, nivel de ruido).
- No se aportan benchmarks ni cifras de latencia; la idoneidad debe validarse empiricamente sobre el corpus propio.
- La fecha de creacion indicada (2026-11-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MadameMinty/Emanata
- Upstream OpenComic AI (Oleguer Llopart Mora): no disponible en la informacion proporcionada
- Upstream waifu2x (nagadomi): no disponible en la informacion proporcionada
- Upstream Real-ESRGAN (Xintao Wang): no disponible en la informacion proporcionada
- Upstream CuNNy (funnyplanter): no disponible en la informacion proporcionada
- Upstream ArtCNN (Joao Chrisostomo): no disponible en la informacion proporcionada
- Upstream PP-OCRv5 (PaddlePaddle): no disponible en la informacion proporcionada
- Upstream 4xLSDIRCompactC3 (Philip Hofmann / Helaman): no disponible en la informacion proporcionada
