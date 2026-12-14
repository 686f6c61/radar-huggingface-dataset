# Duecki/CalibRaw-Artifacts

## Resumen

CalibRaw-Artifacts es un repositorio espejo de artefactos de terceros publicado por el usuario Duecki en Hugging Face. No contiene un modelo entrenado por su autor, sino una coleccion estable de pesos ONNX y binarios de runtime (ONNX Runtime) de los que depende la aplicacion CalibRaw, una herramienta de revelado RAW con procesado por IA. El objetivo es permitir que las descargas de la aplicacion se fijen a una revision inmutable del repositorio, garantizando reproducibilidad y evitando que cambios en los repositorios upstream rompan la aplicacion.

El repositorio agrupa mas de una docena de modelos especializados en vision por computador: segmentacion de sujeto y fondo (BiRefNet), segmentacion de cielo (SkySeg), segmentacion de objetos con prompt (SAM 2.1 y HQ-SAM 2), refinado de mascaras (CascadePSP), estimacion de profundidad (Depth Anything V2 y 3, Distill-Any-Depth), normales de superficie (MoGe-2), inpainting (Big-LaMa), deteccion de personas (RF-DETR-Seg), segmentacion de partes del cuerpo (Sapiens2), reduccion de ruido y demosaicing RAW (Greycard, RawNIND). El tamano total del repositorio es de 9,7 GB.

Es relevante para desarrolladores que quieran construir pipelines de procesado fotografico o de vision con modelos ONNX portables y con procedencia auditada (digests SHA-256 y mapa de artefactos), pero no es un modelo de lenguaje ni un modelo generativo de proposito general. La licencia es mixta: cada artefacto conserva la licencia de su proyecto upstream, con predominio de MIT y Apache-2.0, pero con presencia de GPL-3.0 y de la licencia propietaria Sapiens2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de redes ONNX: transformers de vision (ViT), U-Net, redes de segmentacion y profundidad, modelos de inpainting y demosaicing |
| Parametros totales | no disponible (depende de cada artefacto; el mayor es Sapiens2-0.4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin contexto textual) |
| Tipos de cuantizacion | FP32 y FP16 en los pesos distribuidos; cuantizacion adicional a cargo del runtime ONNX |
| Idiomas soportados | no aplica (procesado de imagen; sin capacidades linguisticas) |
| Licencia | Mixta: MIT, Apache-2.0, GPL-3.0 / GPL-3.0-or-later, Sapiens2 License (no open source) |
| Formato de pesos | ONNX (modelos) y archivos de runtime ONNX Runtime por sistema operativo y CPU; paquete `.dtmodel` en RawNIND |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un espejo de inferencia. Cada artefacto corresponde a un proyecto upstream distinto y conserva su arquitectura original. Entre los componentes destacan BiRefNet (segmentacion sujeto/fondo, releases v1 con variantes General-Lite, Lite-2K y HR), SAM 2.1 con encoder Hiera Tiny y HQ-SAM 2 con Hiera Large y decodificador de mascara de alta calidad, CascadePSP para refinado de bordes de mascara en una pasada, y la familia de profundidad compuesta por Depth Anything 3 Mono Large (entrada 700x700), Depth Anything V2 Small (518 px) y Distill-Any-Depth Small con entrada dinamica. MoGe-2 aporta normales de superficie y cielo en variantes ViT-S y ViT-L.

El resto de artefactos cubre tareas auxiliares del pipeline de revelado: Big-LaMa para inpainting, RF-DETR-Seg Medium (checkpoint COCO de rfdetr 1.11.2) para deteccion de personas, Sapiens2-0.4B para segmentacion de partes del cuerpo, SkySeg U2Net para cielo, y Greycard y RawNIND para reduccion de ruido y demosaicing RAW. Algunos modelos fueron exportados a ONNX por el propio proyecto CalibRaw (HQ-SAM 2, CascadePSP, Distill-Any-Depth), mientras que otros provienen de exportaciones comunitarias o de los autores originales. No se dispone de informacion sobre volumen de datos de entrenamiento, composicion de datasets ni tecnicas de alineacion, ya que esa informacion pertenece a cada proyecto upstream y no se detalla en la model card.

## Capacidades

- Segmentacion de sujeto y fondo de imagenes con BiRefNet en tres variantes de calidad.
- Segmentacion de cielo con SkySeg U2Net.
- Segmentacion de objetos guiada por prompt (puntos o cajas) con SAM 2.1 Hiera Tiny y HQ-SAM 2 Hiera Large.
- Refinado de bordes de mascara con CascadePSP en calidad alta.
- Estimacion de profundidad monoculo con Depth Anything 3 Mono Large, Depth Anything V2 Small y Distill-Any-Depth Small, incluyendo generacion de mascaras de profundidad y efectos de niebla.
- Estimacion de normales de superficie y cielo con MoGe-2 ViT-S y ViT-L para efectos de escena.
- Inpainting de imagenes con Big-LaMa.
- Deteccion de personas con RF-DETR-Seg Medium para generar mascaras de personas.
- Segmentacion de partes del cuerpo con Sapiens2-0.4B para mascaras de personas de alta precision.
- Reduccion de ruido y demosaicing de archivos RAW con Greycard (Bayer y X-Trans) y RawNIND.
- Ejecucion portable mediante ONNX Runtime con soporte de distintos execution providers (CPU, WebGPU, etc.).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Revelado RAW automatizado: integracion de Greycard y RawNIND en un pipeline de revelado para reduccion de ruido y demosaicing en archivos Bayer y X-Trans, con modelos ONNX ejecutables en CPU o GPU segun el runtime disponible.
- Enmascarado de sujeto para retrato: uso de BiRefNet para separar sujeto y fondo y CascadePSP para refinar los bordes de la mascara, adecuado para recortes de retrato con bordes finos como cabello.
- Segmentacion interactiva de objetos: SAM 2.1 y HQ-SAM 2 permiten generar mascaras a partir de prompts del usuario, util para herramientas de edicion fotografica con seleccion asistida.
- Efectos de profundidad y desenfoque: Depth Anything 3 y Distill-Any-Depth generan mapas de profundidad que permiten aplicar desenfoque de fondo simulado o efectos de niebla en la imagen.
- Correccion de cielo en paisajes: SkySeg U2Net segmenta el cielo para sustituirlo o ajustarlo, y MoGe-2 aporta normales de superficie para iluminar la escena de forma coherente.
- Eliminacion de objetos no deseados: Big-LaMa realiza inpainting sobre las regiones enmascaradas, combinable con las mascaras de SAM 2.1 o BiRefNet para un flujo de eliminacion completo.
- Mascaras de personas en edicion: RF-DETR-Seg detecta personas y Sapiens2 segmenta sus partes del cuerpo, lo que permite tratamientos selectivos por region (piel, ropa, cabello).
- Distribucion reproducible de dependencias de IA: el repositorio sirve como fuente fijada por revision para que una aplicacion de escritorio o movil descargue pesos y runtimes verificables mediante SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 9,7 GB, pero cada artefacto se descarga por separado; el consumo de VRAM depende del modelo concreto y de la resolucion de entrada.
- Artefactos ligeros: SkySeg U2Net (176 MB), Depth Anything V2 Small (99 MB), Distill-Any-Depth Small (99-103 MB) y MoGe-2 ViT-S (141 MB) son aptos para GPU de consumo e incluso CPU.
- Artefactos medios: BiRefNet, CascadePSP (271 MB), SAM 2.1 Hiera Tiny, RF-DETR-Seg Medium (130 MB) y Big-LaMa pueden ejecutarse en GPU de consumo con VRAM moderada.
- Artefactos pesados: HQ-SAM 2 Hiera Large (852 MB de encoder), Depth Anything 3 Mono Large (731 MB), MoGe-2 ViT-L (1,3 GB) y Sapiens2-0.4B (820-826 MB en FP16) requieren GPU con mayor VRAM; Sapiens2 con atencion por bloques consume aproximadamente 3,4 GiB en WebGPU frente a 4,5 GiB en la version anterior.
- Distill-Any-Depth con atencion en bloques de filas de consulta reduce el consumo a unos 2 GiB en WebGPU frente a 6,3 GiB de la version sin bloques.
- Opciones de despliegue: ONNX Runtime con distintos execution providers (CPU, CUDA, DirectML, WebGPU); el repositorio incluye archivos oficiales de ONNX Runtime por sistema operativo y CPU.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CalibRaw-Artifacts | Coleccion de artefactos ONNX de vision | no disponible (heterogeneo) | no aplica | Mixta (MIT, Apache-2.0, GPL-3.0, Sapiens2) | Hugging Face, revision fijada |
| Repositorios individuales upstream (BiRefNet, SAM 2.1, Depth Anything, etc.) | Modelos de vision sueltos | Segun modelo | no aplica | Segun proyecto | Hugging Face y repositorios de cada autor |
| ONNX Model Zoo | Coleccion de modelos ONNX de referencia | Segun modelo | no aplica | Apache-2.0 mayoritariamente | GitHub |
| Modelos de vision integrados en suites de edicion (por ejemplo, paquetes de IA para darktable) | Colecciones de modelos para revelado | Segun modelo | no aplica | Variable | Distribuciones y repositorios comunitarios |

La comparativa directa es limitada porque CalibRaw-Artifacts no es un modelo unico sino un espejo curado. Su ventaja frente a descargar cada modelo por separado es la fijacion por revision, los digests SHA-256 y el mapa de procedencia; su desventaja es que no ofrece garantias de mantenimiento mas alla de lo que hagan los proyectos upstream.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La licencia es mixta y no unificada; antes de redistribuir cualquier artefacto debe consultarse `licenses/README.md` y la licencia upstream correspondiente.
- Sapiens2 se distribuye bajo la Sapiens2 License, que no es open source: permite uso, modificacion y redistribucion con copia de la licencia, pero prohibe usos como vigilancia, procesamiento biometrico e identificacion de personas.
- Greycard y RawNIND estan bajo GPL-3.0 / GPL-3.0-or-later, lo que impone obligaciones de copyleft si se integran en una aplicacion distribuida.
- Los artefactos no fueron creados por el mantenedor del espejo; la calidad, los sesgos y las limitaciones son responsabilidad de cada proyecto upstream.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a vision) ni evaluaciones de robustez en la model card.
- Algunos artefactos fueron exportados a ONNX por CalibRaw y pueden no coincidir exactamente con las exportaciones oficiales de los autores.
- El rendimiento depende del execution provider de ONNX Runtime y del hardware; no se publican latencias ni throughput de referencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Duecki/CalibRaw-Artifacts
- Proyecto CalibRaw: https://git.dueckis.de/duecki/CalibRaw
- Mapa de licencias del repositorio: `licenses/README.md` (dentro del repositorio)
- Procedencia y auditoria de artefactos: `ARTIFACTS.md` (dentro del repositorio)
- Digests SHA-256: `SHA256SUMS.txt` (dentro del repositorio)
- Licencia de Sapiens2: `models/sapiens2/LICENSE.md` (dentro del repositorio)
- ONNX Runtime: https://onnxruntime.ai/
