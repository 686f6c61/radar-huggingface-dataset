# MadameMinty/Emanata

## Resumen

Emanata es un repositorio agregador de modelos de vision por computador publicado por el usuario MadameMinty en Hugging Face, disenado como back-end de descarga bajo demanda para el lector de comics Emanata. No es un modelo unico, sino una coleccion de mas de veinte carpetas, cada una con un modelo independiente en formato ncnn (y algunos ONNX), orientados a super-resolucion, restauracion de imagen, eliminacion de artefactos JPEG, descreen de tramas de impresion y deteccion de texto en paginas de manga y comic.

Los modelos provienen de proyectos upstream conocidos: OpenComic AI (Oleguer Llopart Mora), waifu2x (nagadomi, conversion a ncnn de nihui), Real-ESRGAN (Xintao Wang), Philip Hofmann (Helaman), PaddlePaddle (PP-OCRv5), CuNNy (funnyplanter) y ArtCNN (Joao Chrisostomo). La aplicacion descarga cada fichero por URL fijada y verifica su SHA-256, lo que explica que el repositorio tenga 0 GB reportados en el momento de la consulta: los pesos se distribuyen por carpeta con su propio SOURCE.md y LICENSE.md.

Su relevancia practica radica en que empaqueta en un solo lugar modelos pequenos de restauracion optimizados para inferencia en CPU y movil mediante ncnn, con licencias heterogeneas y trazabilidad de procedencia (SHA-256 por fichero), algo poco comun en repositorios de super-resolucion. No hay informacion sobre parametros, contexto ni idiomas porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de redes convolucionales de super-resolucion y restauracion (SRVGG compact, UpConv7 de waifu2x, Real-ESRGAN AnimeVideo v3, CuNNy, ArtCNN) y detector de texto PP-OCRv5 mobile |
| Parametros totales | no disponible (no se publican recuentos por modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de imagen) |
| Tipos de cuantizacion | ncnn fp16 en varios modelos (4xLSDIRCompactC3, 2xNomosUni_compact_multijpg, PP-OCRv5_mobile_det); resto de precisiones no disponible |
| Idiomas soportados | no disponible (no es modelo de texto; la deteccion OCR cubre texto de imagenes) |
| Licencia | per-folder: CC-BY-4.0, MIT, BSD-3-Clause, Apache-2.0, LGPL-3.0-or-later; sin licencia global del repositorio |
| Formato de pesos | ncnn, ONNX, GLSL (shaders mpv), ficheros de inferencia de PaddlePaddle |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: agrupa artefactos de terceros y, en varios casos, conversiones a ncnn realizadas por el autor o por terceros. Las familias incluidas son: OpenComic AI (variantes compact v2 y v3 para eliminacion de artefactos JPEG, descreen y upscale 2x/3x/4x), waifu2x UpConv7 con niveles de denoise 0 a 3, Real-ESRGAN AnimeVideo v3 en factores 2x, 3x y 4x, SRVGG compact de Helaman (4xLSDIRCompactC3 y 2xNomosUni_compact_multijpg, este ultimo entrenado con degradacion JPEG), PP-OCRv5 mobile det como detector de texto, CuNNy-8x32-DS y variantes ligeras (faster, fast, 4x12) convertidas desde el shader de mpv, y ArtCNN C4F32 DS.

Las conversiones a ncnn buscan ejecucion en CPU y dispositivos sin GPU dedicada, con precision fp16 cuando el upstream lo permite. Cada carpeta incluye SOURCE.md con el origen exacto, los SHA-256 y bytes de cada fichero, la licencia y los cambios aplicados; SHA256SUMS agrega las sumas de todos los modelos y scripts. No se dispone de informacion sobre volumenes de entrenamiento, composicion de datasets ni tecnicas de alineacion, ya que corresponden a los proyectos upstream y no se detallan en la model card.

## Capacidades

- Super-resolucion de imagenes de comic y manga en factores 2x, 3x y 4x.
- Eliminacion de artefactos de compresion JPEG (OpenComic AI Artifact Removal Fast v2, 1x).
- Descreen, es decir, eliminacion del patron de trama de impresion (OpenComic AI Descreen Hard Fast v2 y v3, 1x).
- Reduccion de ruido con niveles seleccionables 0 a 3 (waifu2x UpConv7 denoise).
- Restauracion de fotos con degradacion JPEG (4xLSDIRCompactC3, 2xNomosUni_compact_multijpg).
- Deteccion de texto en imagen con PP-OCRv5 mobile det, tanto en ncnn como en formato oficial de PaddlePaddle.
- Upscaling con modelos derivados de shaders de mpv (CuNNy, ArtCNN), utiles para comparativas y mediciones de tiempo.
- Funcionamiento sin GPU gracias a los binarios ncnn.
- No dispone de capacidades de generacion de texto, razonamiento, tool calling, agentes ni vision multimodal.

## Casos de uso

- Lector de comics y manga en escritorio o movil: el lector Emanata descarga bajo demanda los modelos ncnn y aplica upscale o descreen a cada pagina antes de mostrarla, con verificacion SHA-256 para garantizar integridad.
- Digitalizacion de tomos escaneados: combinar primero OpenComic AI Descreen con Artifact Removal y despues un upscaler 2x reduce el moire y los bloques JPEG antes de archivar la pagina.
- Restauracion de webcomics comprimidos: 2xNomosUni_compact_multijpg y 4xLSDIRCompactC3 estan entrenados con degradacion JPEG y ofrecen resultados mas limpios sobre fotos y tramas que un upscaler generico.
- Deteccion de globos y texto para traduccion automatica: PP-OCRv5 mobile det localiza cajas de texto en la pagina, que luego pueden recortarse y enviarse a un OCR o traductor externo.
- Reescalado de fondos para pantallas de alta densidad: Real-ESRGAN AnimeVideo v3 en 2x, 3x o 4x permite adaptar ilustraciones a resoluciones mayores con menor coste computacional que un modelo generativo.
- Procesado por lotes en servidor sin GPU: las variantes ncnn fp16 y los modelos compactos se ejecutan en CPU, lo que permite integrar la restauracion en pipelines de preprocesado de una biblioteca de comics.
- Exploracion de shaders de video: los modelos CuNNy y ArtCNN, junto con su shader upstream, permiten reproducir en tiempo real el mismo procesado que aplica el reproductor mpv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Vram estimada: no disponible; los modelos son de tipo convolucional compacto y estan pensados para ejecucion en CPU mediante ncnn, por lo que el consumo de memoria es bajo en terminos generales, aunque no se publican cifras.
- GPU recomendadas: no disponibles; ncnn puede aprovechar Vulkan en GPU tanto integradas como dedicadas, pero no se ofrecen recomendaciones concretas.
- Cabe en GPU de consumo: si, al ser modelos de imagen compactos en ncnn, aunque no se especifican modelos concretos.
- Opciones de despliegue: biblioteca ncnn, runtime ONNX, inferencia de PaddlePaddle para PP-OCRv5, reproductor mpv con shaders GLSL. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles. El repositorio incluye carpetas de variantes explicitamente destinadas a "checks and timing" (cunny-8x32-ds-variants, artcnn-c4f32-ds-variants), pero no se publican cifras.

## Comparativa con modelos similares

La comparativa se realiza entre las familias incluidas en el propio repositorio, ya que no se han documentado referencias externas en la informacion disponible.

| Familia | Factores | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenComic AI compact v2/v3 | 1x, 2x, 3x, 4x | Descreen, eliminacion de JPEG, upscale | CC-BY-4.0 | Carpeta del repositorio |
| waifu2x UpConv7 | 2x | Upscale de arte anime con denoise 0-3 | MIT | Carpeta del repositorio |
| Real-ESRGAN AnimeVideo v3 | 2x, 3x, 4x | Upscale de video y anime | BSD-3-Clause | Carpeta del repositorio |
| SRVGG compact (Helaman) | 2x, 4x | Fotos con degradacion JPEG | CC-BY-4.0 | Carpeta del repositorio |
| CuNNy y ArtCNN | 2x | Upscale en shader de mpv y comparativas | LGPL-3.0-or-later / MIT | Carpeta del repositorio |
| PP-OCRv5 mobile det | no aplica | Deteccion de texto | Apache-2.0 | Carpeta del repositorio |

## Limitaciones y advertencias

- La licencia es per-folder y no existe licencia global: cada modelo hereda la de su carpeta (CC-BY-4.0, MIT, BSD-3-Clause, Apache-2.0 o LGPL-3.0-or-later). El uso comercial exige revisar cada LICENSE.md; las variantes LGPL-3.0-or-later de CuNNy imponen obligaciones de redistribucion.
- Las carpetas con licencia CC-BY-4.0 requieren atribucion al autor upstream (OpenComic AI, Oleguer Llopart Mora; Philip Hofmann). La model card indica que no se implica respaldo de ningun autor upstream.
- No se publican parametros, VRAM, latencia ni benchmarks, lo que dificulta estimar coste y calidad sin medir por cuenta propia.
- El repositorio reporta 0 GB de tamano y 0 descargas en el momento del analisis: los pesos pueden no estar alojados o se distribuyen por otra via, por lo que la disponibilidad efectiva debe comprobarse.
- Los modelos de super-resolucion pueden alucinar texturas y detalles inexistentes en comic y fotografia, especialmente en zonas muy comprimidas.
- PP-OCRv5 mobile det solo detecta cajas de texto, no reconoce caracteres; se necesita un modelo de reconocimiento adicional.
- No hay informacion sobre sesgos, idiomas soportados por el detector de texto ni limites de resolucion de entrada.
- La entrada de uno de los modelos (cunny-8x32-ds-rp) proviene de un shader de mpv y aplica relleno de borde por capa; usar otra variante sin el mismo padding puede alterar el resultado.

## Enlaces

- Hugging Face: https://huggingface.co/MadameMinty/Emanata
- Upstream OpenComic AI (Oleguer Llopart Mora): no disponible
- Upstream waifu2x (nagadomi): no disponible
- Upstream Real-ESRGAN (Xintao Wang): no disponible
- Upstream Philip Hofmann (Helaman): no disponible
- Upstream PaddlePaddle PP-OCRv5: no disponible
- Upstream CuNNy (funnyplanter): no disponible
- Upstream ArtCNN (Joao Christostomo, como figura en la model card): no disponible
