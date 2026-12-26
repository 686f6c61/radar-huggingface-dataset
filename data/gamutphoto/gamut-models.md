# GamutPhoto/gamut-models

## Resumen

`GamutPhoto/gamut-models` es un repositorio de modelos ONNX que el proyecto Gamut emplea para ejecutar en local las mascaras de sujeto, cielo y profundidad de su aplicación de edición fotográfica. No es un modelo único entrenado por Gamut: es un paquete curado de cinco pesos de terceros, redistribuidos sin modificar y verificados por checksum para que todas las instalaciones descarguen exactamente los mismos archivos.

El repositorio reúne modelos orientados a tareas de visión por computador muy concretas: BiRefNet (lite) en precisión completa y fp16 para segmentación forense del sujeto, SAM 2.1 Hiera Tiny para selección de sujeto por indicación del usuario, Depth Anything V2 Small para estimación de profundidad y un modelo U²-Net de segmentación de cielo. Todos se ejecutan en el equipo del usuario, sin envío de imágenes a servidores externos.

Es relevante ahora porque muestra un patrón práctico de despliegue de inferencia de visión en el dispositivo: modelos pequeños, exportados a ONNX, con licencias heterogéneas y trazabilidad explícita de autoría. El tamaño total del repositorio es de 0,8 GB y no se dispone de información sobre volúmenes de descarga ni valoraciones de la comunidad (0 descargas y 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: BiRefNet lite (segmentacion dicotomica), SAM 2.1 Hiera tiny (encoder/decoder), Depth Anything V2 Small (depth estimation), U²-Net (sky segmentation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | ONNX fp32 y ONNX fp16 (solo `birefnet_lite_fp16.onnx` en mitad de precision) |
| Idiomas soportados | no disponible (no aplica, modelos de imagen) |
| Licencia | Mixta: MIT (BiRefNet, skyseg), Apache-2.0 (SAM 2.1 Hiera tiny, Depth Anything V2 Small) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa cinco artefactos ONNX de arquitecturas distintas. `birefnet_lite.onnx` y `birefnet_lite_fp16.onnx` derivan de BiRefNet (lite) de Peng Zheng et al., una arquitectura de referencia bilateral para segmentacion dicotomica de alta resolucion (CAAI AIR 2024); la variante fp16 procede de una conversion de `moonbox-dev/BiRefNet_lite-ONNX`, orientada a dispositivos con menos memoria. Los dos archivos de SAM 2.1 (`sam2.1_hiera_tiny_encoder.onnx` y `sam2.1_hiera_tiny_decoder.onnx`) provienen de la exportacion a ONNX de Viet-Anh Nguyen con samexporter y permiten la segmentacion guiada por punto del sujeto que el usuario indica.

`depth_anything_v2_small.onnx` corresponde a Depth Anything V2 Small de Lihe Yang et al., con la particularidad de que solo la variante Small se distribuye bajo Apache-2.0; las variantes Base, Large y Giant son CC-BY-NC-4.0 y quedan explicitamente excluidas del repositorio. Por ultimo, `skyseg.onnx` es un modelo de segmentacion de cielo basado en la arquitectura U²-Net de Qin et al., distribuido bajo MIT. No hay informacion sobre datos de entrenamiento propios, regimen de ajuste (RLHF, DPO, fine-tuning) ni innovaciones adicionales introducidas por Gamut: los pesos son copias sin modificar de los originales nombrados en la tabla.

## Capacidades

- Segmentacion del sujeto principal de una fotografia (`birefnet_lite.onnx` y `birefnet_lite_fp16.onnx`).
- Segmentacion guiada por indicacion del usuario mediante SAM 2.1 Hiera tiny (seleccion por punto sobre el sujeto).
- Estimacion de profundidad monocular (mapas de cerca y lejos) con Depth Anything V2 Small.
- Segmentacion de cielo mediante U²-Net (`skyseg.onnx`).
- Inferencia completamente local en el equipo del usuario; Gamut descarga cada modelo solo cuando la persona decide usar mascaras y no envia ningun tipo de fotografia.
- Verificacion por checksum de los archivos descargados, de modo que todas las copias de Gamut usan exactamente los mismos pesos.
- Todo el repositorio se entrega en formato ONNX, disponible para ejecucion con runtimes compatibles con ONNX.

## Casos de uso

- Edicion fotografica con mascara automatica de sujeto: aplicaciones de retoque (cambio de fondo, sustitucion de cielo, ajustes selectivos) pueden invocar `birefnet_lite.onnx` para obtener una mascara del sujeto y aplicar correcciones solo sobre el.
- Seleccion manual de objeto por punto: la combinacion encoder/decoder de SAM 2.1 Hiera tiny permite que el usuario indique un punto sobre el objeto que quiere aislar y el modelo devuelve la mascara correspondiente, adecuada para interfaces interactivas.
- Sustitucion de cielo en paisajes: `skyseg.onnx` aísla la region de cielo y permite componer un cielo nuevo sin afectar a la vegetacion o a los edificios.
- Generacion de mapas de profundidad para efectos creativos: Depth Anything V2 Small permite aplicar desenfoques selectivos, fondos sinteticos o efectos de paralaje con informacion de distancia en un ordenador personal.
- Inferencia en el dispositivo sin conexion: un equipo de escritorio o portatil con runtime ONNX puede procesar lotes de fotografias sin conexion a Internet, algo relevante porque todo el pipeline es local y no expone las imagenes a servicios externos.
- Redistribucion trazable en productos derivados: al reunir pesos de terceros con sus licencias y creditos identificados (MIT, Apache-2.0), el repositorio sirve como ejemplo de empaquetado reproducible de modelos pequeños con verificacion de integridad para aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma detallada; el repositorio pesa 0,8 GB, lo que sugiere que los pesos caben con holgura en GPU de consumo de gama media o alta, aunque no se indican cifras de memoria activa por modelo.
- GPU recomendadas: no disponible. No se mencionan GPU concretas (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. La existencia de `birefnet_lite_fp16.onnx` indica intencion de reducir memoria en equipos con menos recursos, pero no se publican requisitos concretos.
- Opciones de despliegue: ejecucion en local con runtimes compatibles con ONNX, como ONNX Runtime, sobre el equipo del usuario. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Aspecto | GamutPhoto/gamut-models | SAM 2.1 oficial (Meta) | Depth Anything V2 (Small) | BiRefNet (lite) |
|---|---|---|---|---|
| Naturaleza | Paquete curado de ONNX de terceros | Modelo base para segmentacion de imagenes y video | Modelo de estimacion de profundidad monocular | Modelo de segmentacion dicotomica de alta resolucion |
| Parametros | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |
| Contexto | no aplica | no aplica | no aplica | no aplica |
| Rendimiento | no disponible | no disponible | no disponible | no disponible |
| Licencia | Mixta (MIT y Apache-2.0) | Apache-2.0 | Apache-2.0 en Small; CC-BY-NC-4.0 en Base/Large/Giant | MIT |
| Disponibilidad | ONNX via Hugging Face | Repositorio oficial y conversiones ONNX | Hugging Face y ONNX | Hugging Face y ONNX |

Los modelos incluidos en el repositorio son precisamente las alternativas de referencia de cada tarea (BiRefNet, SAM 2.1, Depth Anything V2 y U²-Net), reempaquetadas en ONNX. No se dispone de datos comparativos de rendimiento entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo original entrenado por Gamut: es una copia sin modificar de pesos de terceros, por lo que las limitaciones de cada modelo original aplican integramente.
- Licencia mixta: cada archivo conserva su licencia propia (MIT o Apache-2.0). No se relicencia nada; quien utilice los pesos debe respetar la licencia y la atribucion de cada modelo original.
- Solo la variante Small de Depth Anything V2 es Apache-2.0; las variantes Base, Large y Giant son CC-BY-NC-4.0 y quedan excluidas de este repositorio. Utilizar modelos grandes de forma comercial implicaria restricciones de no comercio.
- No se especifica el idioma ni soporte multilingue porque son modelos de vision; cualquier texto que se genere o se muestre depende de la aplicacion que los encapsula.
- No hay informacion sobre sesgos, tasas de error o comportamiento en dominios fuera de la fotografia general.
- No hay informacion sobre requisitos de hardware minimos, latencia ni throughput, por lo que evaluar el despliegue en produccion requiere medirlo en cada equipo.
- En el momento de la consulta el repositorio no cuenta con descargas ni "likes" y no se han publicado benchmarks propios.

## Enlaces

- Hugging Face: https://huggingface.co/GamutPhoto/gamut-models
- BiRefNet (lite) original: `ZhengPeng7/BiRefNet_lite` (Hugging Face)
- Conversion ONNX de BiRefNet (lite): `onnx-community/BiRefNet_lite-ONNX` (Hugging Face)
- Conversion fp16 de BiRefNet (lite): `moonbox-dev/BiRefNet_lite-ONNX` (Hugging Face)
- Segment Anything 2.1 en ONNX: `vietanhdev/segment-anything-2.1-onnx-models` (Hugging Face)
- Depth Anything V2 Small en ONNX: `onnx-community/depth-anything-v2-small` (Hugging Face)
- Repositorio de segmentacion de cielo: `xiongzhu666/Sky-Segmentation-and-Post-processing` (GitHub)
- Copia de skyseg en Hugging Face: `JianyuanWang/skyseg`
- Paper BiRefNet: Zheng et al., CAAI AIR 2024
- Paper SAM 2: Ravi et al., ICLR 2025
- Paper Depth Anything V2: Yang et al., NeurIPS 2024
- Paper U²-Net: Qin et al., Pattern Recognition 2020
