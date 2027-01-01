# Duecki/CalibRaw-Artifacts

## Resumen

CalibRaw-Artifacts es un repositorio espejo de artefactos de terceros publicado por Duecki en Hugging Face, con un tamano total de 15,7 GB. No es un modelo unico: es una coleccion de pesos ONNX y paquetes de runtime que la aplicacion de revelado RAW CalibRaw necesita para funcionar, fijados a una revision inmutable del repositorio para garantizar descargas reproducibles. La mayoria de los artefactos no han sido creados por el mantenedor del espejo, sino por proyectos upstream que conservan su licencia original.

El repositorio agrupa modelos de vision por computador especializados en tareas de fotografia computacional: segmentacion de sujeto y fondo (BiRefNet), segmentacion de cielo (SkySeg), segmentacion de objetos con prompts (SAM 2.1 y HQ-SAM 2), refinado de mascaras (CascadePSP), estimacion de profundidad (Depth Anything V2 y V3, Distill-Any-Depth), normales de superficie (MoGe-2), inpainting (Big-LaMa), deteccion de personas (RF-DETR-Seg), segmentacion de partes del cuerpo (Sapiens2), eliminacion de objetos (FLUX.2 Klein 4B) y revelado RAW (Greycard, RawNIND, Auto White Balance). Ademas incluye archivos oficiales de ONNX Runtime por sistema operativo y CPU.

Su relevancia radica en el patron de distribucion: un unico punto de descarga con digest SHA-256 por archivo y trazabilidad de procedencia (ARTIFACTS.md), lo que permite a una aplicacion de escritorio o Android desplegar un pipeline completo de vision sin depender de repositorios dispersos ni de cambios inesperados upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de modelos de vision (CNN, ViT, transformers de segmentacion y profundidad, difusion) exportados a ONNX |
| Parametros totales | No disponible como cifra global; por artefacto: Sapiens2 0,4B, FLUX.2 Klein 4B, SAM 2.1 Hiera Tiny y Hiera Large, MoGe-2 ViT-S y ViT-L, Depth Anything Small y Large, Distill-Any-Depth Small, RF-DETR-Seg Medium, Big-LaMa, BiRefNet, SkySeg U2Net, CascadePSP |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de vision; entradas de imagen, p. ej. 518 px en Depth Anything V2 Small, lado mayor dinamico de 504/756/1008 px en Depth Anything 3, 1540 px en Distill-Any-Depth) |
| Tipos de cuantizacion | FP32, FP16 y pesos de 8 bits (FLUX.2 Klein 4B); no se documentan otros formatos cuantizados |
| Idiomas soportados | No disponible (los artefactos no procesan texto de usuario) |
| Licencia | Coleccion multi-licencia: MIT, Apache-2.0, GPL-3.0, GPL-3.0-or-later y otras de terceros; no hay una licencia unica que sustituya a las upstream |
| Formato de pesos | ONNX (portable, dependiente del execution provider), paquete .dtmodel de darktable-ai y archivos de runtime ONNX Runtime |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que empaqueta arquitecturas diversas. Entre ellas hay redes de segmentacion tipo U-Net y U2Net (SkySeg), ViT con decodificadores de mascara (SAM 2.1 con encoder Hiera Tiny, HQ-SAM 2 con Hiera Large, BiRefNet en variantes General-Lite, Lite-2K y HR), modelos de profundidad monocular (Depth Anything V2 Small a 518 px, Depth Anything 3 Metric Large con pesos float16 y atencion por cabeza, Distill-Any-Depth Small), estimadores de normales (MoGe-2 ViT-S y ViT-L), un detector-segmentador (RF-DETR-Seg Medium, checkpoint COCO de rfdetr 1.11.2), un modelo de inpainting basado en Places2 (Big-LaMa) y un transformer de difusion en formato de 8 bits con VAE FP16 (FLUX.2 Klein 4B, adaptador fal removal, exportacion RapidOne).

No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens o imagenes, ni si hubo RLHF o DPO; cada artefacto conserva el entrenamiento de su proyecto upstream. Si se detallan innovaciones de despliegue: exportaciones ONNX realizadas por CalibRaw (HQ-SAM 2, CascadePSP, Depth Anything 3, Distill-Any-Depth), atencion troceada en bloques de filas de consulta para reducir memoria en WebGPU (Distill-Any-Depth pasa de unos 6,3 GiB a unos 2 GiB; Sapiens2 pasa de 4,5 GiB a unos 3,4 GiB en 24 bloques), CascadePSP con lados multiplo de 48 y una sola pasada de sus tres, y un modelo de balance de blancos propio (models/autowb/) bajo GPL-3.0-or-later.

## Capacidades

- Segmentacion de sujeto y fondo con BiRefNet (General-Lite, Lite-2K y HR).
- Segmentacion de cielo con SkySeg U2Net en FP32.
- Segmentacion de objetos guiada por prompts con SAM 2.1 (Hiera Tiny) y HQ-SAM 2 (Hiera Large, calidad media y alta).
- Refinado de bordes de mascara con CascadePSP.
- Estimacion de profundidad, cielo y normales derivadas con Depth Anything V2 Small, Depth Anything 3 Metric Large y Distill-Any-Depth Small.
- Estimacion de normales de superficie y cielo con MoGe-2 ViT-S y ViT-L.
- Inpainting de imagenes con Big-LaMa (Places2 FP32).
- Eliminacion de objetos asistida con FLUX.2 Klein 4B y el adaptador fal removal.
- Deteccion de personas para generacion de mascaras con RF-DETR-Seg Medium.
- Segmentacion de partes del cuerpo con Sapiens2 0.4B en float16.
- Revelado RAW: reduccion de ruido y demosaicado con Greycard Fast (v19) y Best (v20), cada uno con variante X-Trans, y con RawNIND 5.6.0 (Bayer y Linear Rec.2020 UtNet2).
- Balance de blancos automatico (Neutralize) con el modelo ONNX propio models/autowb/.
- Ejecucion portable mediante ONNX Runtime, con archivos oficiales de runtime por sistema operativo y CPU incluidos en el repositorio.
- Verificacion de integridad mediante SHA256SUMS.txt y auditoria de procedencia en ARTIFACTS.md.

## Casos de uso

- Aplicacion de escritorio de revelado RAW: CalibRaw descarga el repositorio fijado a una revision inmutable y obtiene en un solo paso los modelos de demosaicado, denoising y balance de blancos, evitando roturas por cambios upstream.
- Edicion fotografica con mascaras automaticas: combinar BiRefNet para el recorte inicial, SAM 2.1 o HQ-SAM 2 para seleccion por prompt y CascadePSP para refinar el borde, todo en ONNX y ejecutable con el mismo runtime.
- Efectos de profundidad y niebla: Depth Anything V2 Small (99 MB, 518 px) para movil Android y Depth Anything 3 Metric Large (673 MB) para escritorio, con Distill-Any-Depth como alternativa de lado mayor dinamico hasta 1540 px.
- Eliminacion de objetos en fotografia: deteccion de personas con RF-DETR-Seg Medium, mascara con SAM 2.1 y relleno con Big-LaMa, o la via generativa con FLUX.2 Klein 4B y el adaptador fal removal.
- Segmentacion de cielo y sustitucion de fondos: SkySeg U2Net aislado a 176 MB permite procesar cielos en tiempo casi real en equipos modestos.
- Retoque de retrato y partes del cuerpo: Sapiens2 0.4B en float16 con atencion troceada (unos 3,4 GiB en WebGPU) para mascaras anatomicas en el navegador.
- Distribucion reproducible en CI: el par SHA256SUMS.txt y ARTIFACTS.md permite fijar digests en un pipeline de build y auditar la procedencia de cada peso antes de empaquetarlo.
- Procesamiento en el navegador: las exportaciones con atencion en bloques reducen el pico de memoria en WebGPU, lo que hace viable Distill-Any-Depth y Sapiens2 sin servidor GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 15,7 GB; la descarga puede limitarse a los artefactos necesarios por caso de uso.
- Modelos ligeros (Depth Anything V2 Small 99 MB, Distill-Any-Depth Small 99-103 MB, RF-DETR-Seg Medium 130 MB, MoGe-2 ViT-S 141 MB, SkySeg 176 MB, CascadePSP 271 MB) caben en GPU de consumo e incluso en CPU con ONNX Runtime.
- Modelos medios (Depth Anything 3 Metric Large 673 MB, Sapiens2 0.4B 820-826 MB, HQ-SAM 2 Hiera Large 852 MB + 17 MB de decodificador, MoGe-2 ViT-L 1,3 GB) requieren GPU con al menos 4-8 GB de VRAM segun el execution provider.
- FLUX.2 Klein 4B con pesos de 8 bits y VAE FP16 es el artefacto mas exigente; no se especifica VRAM minima en la informacion disponible.
- Picos de memoria documentados en WebGPU: unos 2 GiB para Distill-Any-Depth con atencion troceada (frente a 6,3 GiB sin trocear) y unos 3,4 GiB para Sapiens2 en 24 bloques (frente a 4,5 GiB).
- Despliegue: ONNX Runtime (ejecucion portable y por execution provider), con archivos oficiales de runtime incluidos para distintos sistemas operativos y CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos artefactos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo unico y la informacion proporcionada no incluye comparativas de rendimiento con alternativas.

| Aspecto | CalibRaw-Artifacts | Alternativa equivalente |
|---|---|---|
| Naturaleza | Espejo multi-modelo de artefactos ONNX | Repositorios individuales por modelo upstream |
| Parametros | Variables por artefacto (0,4B a 4B) | No disponible |
| Contexto | No aplica (vision) | No disponible |
| Rendimiento | Sin benchmarks publicados | No disponible |
| Licencia | Multi-licencia (MIT, Apache-2.0, GPL-3.0, other) | La de cada proyecto upstream |
| Disponibilidad | Hugging Face, revision inmutable con SHA-256 | Hugging Face y repositorios upstream |

## Limitaciones y advertencias

- No es un modelo generativo de texto: no tiene pipeline, idiomas ni ventana de contexto; cualquier evaluacion debe hacerse por artefacto individual.
- La licencia "other" del repositorio es una coleccion multi-licencia; antes de redistribuir hay que consultar licenses/README.md, ya que cada artefacto mantiene sus terminos (MIT, Apache-2.0, GPL-3.0, GPL-3.0-or-later u otros).
- Varios artefactos son de terceros y no han sido creados por el mantenedor del espejo; la responsabilidad de su comportamiento y entrenamiento recae en los proyectos upstream.
- Los modelos de profundidad y segmentacion pueden producir mascaras erróneas en escenas con oclusiones complejas, objetos transparentes o iluminacion extrema; no se documentan tasas de error.
- Las exportaciones ONNX dependen del execution provider; el rendimiento y la precision numerica pueden variar entre CPU, CUDA, DirectML y WebGPU.
- Los pesos FP16 y de 8 bits (Depth Anything 3, Sapiens2, FLUX.2 Klein 4B) introducen perdida de precision frente a FP32; no se cuantifica en la informacion disponible.
- El repositorio conserva nombres historicos (models/briefnet/) y nombres de archivo por compatibilidad, lo que puede confundir en auditorias.
- No se documentan sesgos, limitaciones idiomaticas ni riesgos de alucinacion, que no aplican del mismo modo a modelos de vision, pero tampoco se aportan evaluaciones de robustez.
- El tamano de 15,7 GB y la dependencia de revisiones fijadas implican costes de almacenamiento y de actualizacion en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Duecki/CalibRaw-Artifacts
- Proyecto CalibRaw: https://git.dueckis.de/duecki/CalibRaw
- Mapa de licencias: licenses/README.md (dentro del repositorio)
- Procedencia y auditoria por archivo: ARTIFACTS.md (dentro del repositorio)
- Digests SHA-256: SHA256SUMS.txt (dentro del repositorio)
- README de FLUX.2 Klein 4B: models/flux-remove-1/README.md
- README de Greycard: models/greycard/README.md
