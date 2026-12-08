# lynnir9009/nsfw-face-swap

## Resumen

`lynnir9009/nsfw-face-swap` es un pipeline de intercambio de caras (face swap) distribuido como repositorio de Hugging Face con licencia MIT, orientado a material para adultos y sin etapa de moderacion de contenido. No es un modelo de lenguaje ni una red neuronal entrenada por el autor: es una envoltura de codigo sobre el grafo InsightFace + ONNX Runtime (`buffalo_l` para deteccion y reconocimiento, `inswapper_128.onnx` para el intercambio) que ya utilizan herramientas como Roop, FaceFusion o ReActor. El autor lo reduce a un unico fichero legible, `swap.py`, con interfaz de linea de comandos para imagenes, video y fotogramas de GIF.

El interes tecnico del repositorio no esta en el modelo subyacente sino en la documentacion de los modos de fallo tipicos del face swap en cuerpos completos: caras pequenas (50-90 px), perdida de detalle de piel por el recorte fijo de 128x128 de `inswapper_128`, costuras en el pegado inverso, parpadeo temporal entre fotogramas y desviacion de color entre identidades. La model card propone remedios concretos (deteccion a `--det-size 1024`, restauracion con GFPGAN o CodeFormer, feathering de mascara con desenfoque gaussiano de 9-15 px, transferencia de estadisticos en espacio LAB, limitacion del swap a regiones de un face parser BiSeNet).

El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB (no aloja pesos) y esta marcado como `not-for-all-audiences`. Su relevancia es acotada: sirve como referencia de implementacion y como checklist de calidad para quien ya trabaja con el stack InsightFace, no como un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: detector SCRFD (`det_10g.onnx`) + reconocimiento ArcFace (`buffalo_l`) + modelo de intercambio `inswapper_128.onnx` sobre ONNX Runtime |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos ONNX en FP32 |
| Idiomas soportados | en (solo etiquetas y documentacion) |
| Licencia | MIT para el codigo del repositorio; `inswapper_128.onnx` es de investigacion y no comercial, alojado por terceros |
| Formato de pesos | ONNX (`inswapper_128.onnx` ~529 MB, `buffalo_l` ~289 MB); los pesos no se alojan en el repo |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Encadena componentes preentrenados de InsightFace: SCRFD para deteccion de caras y landmarks, ArcFace para extraccion de embedding de identidad y `inswapper_128` para la transferencia. El intercambio opera sobre un recorte de 128x128 px de la cara destino, lo que fija el techo de detalle del resultado independientemente de la resolucion de la imagen original. La ejecucion se realiza con ONNX Runtime, con `CPUExecutionProvider` por defecto y `CUDAExecutionProvider` opcional.

La aportacion del autor es de ingenieria de pipeline: alineacion del recorte, pegado inverso con mascara desenfocada, opcion de procesar solo cada N-esimo fotograma (`--every`) reutilizando el resultado intermedio, y recomendaciones para insertar una pasada de restauracion facial (GFPGAN, CodeFormer) entre el swap y la reconstruccion del video. No se documentan datos de entrenamiento, tokens ni procesos de RLHF/DPO porque no aplican.

## Capacidades

- Intercambio de cara en imagenes estaticas con seleccion de cara origen y destino por indice (`--source-face`, `--target-face`).
- Intercambio de todas las caras detectadas en un fotograma mediante `--all-faces`.
- Procesamiento de video con control de fotograma (`--every`, `--max-frames`) y salida `.mp4`.
- Procesamiento de fotogramas de GIF mediante extraccion y reconstruccion manual con ffmpeg.
- Deteccion configurable a 320, 640 o 1024 px de entrada para equilibrar velocidad y caras pequenas.
- Ejecucion local sin subida a servidores externos ni cola de moderacion.
- Sin soporte de texto, codigo, tool calling, agentes, vision general ni audio: es exclusivamente un pipeline de imagen a imagen.

## Casos de uso

- Prototipado de efectos visuales en local: el pipeline permite probar un intercambio de identidad sobre un fotograma de referencia antes de invertir en una herramienta comercial, con control total del codigo y sin dependencias de API.
- Investigacion sobre calidad de face swap: la model card documenta los modos de fallo y sus remedios, lo que lo convierte en una base reproducible para medir el impacto de la restauracion facial o del feathering de mascara.
- Procesamiento por lotes de fotogramas de video: con `--every` y reconstruccion posterior con ffmpeg, se puede aplicar el swap a un clip completo insertando una pasada de GFPGAN entre medias.
- Generacion de material artistico o editorial para adultos: el autor lo plantea explicitamente para escenas de cuerpo completo, traje de bano o baja luminosidad que los filtros automaticos rechazan.
- Benchmark de hardware para inferencia ONNX: las mediciones publicadas (27 s por imagen a 960x1696 en 2 vCPU, 4.2 s por fotograma a 378x600, pico de 1.6 GB de RSS) sirven como referencia para dimensionar despliegues en CPU.
- Base para integrar un face parser (BiSeNet) y limitar el swap a regiones de piel, nariz, ojos y cejas en escenas con oclusiones por manos, pelo o ropa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta mediciones de rendimiento en hardware concreto:

| Carga de trabajo | Resultado |
|---|---|
| Imagen estatica 960x1696, `det-size 640`, CPU | ~27 s (arranque en frio ~50 s con carga de modelos) |
| Pico de memoria RSS en imagen estatica | ~1.6 GB |
| Video 378x600, `det-size 320`, CPU | 4.2 s por fotograma (24 fotogramas en 100 s) |
| Similitud de identidad resultado vs origen (coseno ArcFace) | 0.82 - 0.89 |

Regla aproximada en CPU: `fotogramas x 4 s`. En GPU moderna, por debajo de un segundo por fotograma segun el autor.

## Requisitos de hardware

- VRAM: no se especifica; el pipeline usa ONNX Runtime y puede ejecutarse en CPU con ~1.6 GB de RSS en imagen estatica.
- GPU recomendadas: no disponibles en la informacion; el autor solo indica que una GPU CUDA es entre 10 y 30 veces mas rapida que CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de los modelos (menos de 1 GB en pesos), aunque no se aportan cifras de VRAM.
- Opciones de despliegue: script CLI propio (`swap.py`) sobre ONNX Runtime con `CPUExecutionProvider` o `CUDAExecutionProvider`; reconstruccion de video con ffmpeg.
- Latencia y throughput: ver tabla de rendimiento; en CPU, 4.2 s por fotograma a 378x600 y ~27 s por imagen a 960x1696.
- Requisitos de software: Python 3.10 o superior.

## Comparativa con modelos similares

| Herramienta | Enfoque | Moderacion | Licencia | Interfaz |
|---|---|---|---|---|
| `lynnir9009/nsfw-face-swap` | Script unico sobre InsightFace + ONNX Runtime | Ninguna | MIT (codigo); pesos `inswapper_128` no comerciales | CLI |
| Roop | Aplicacion de escritorio sobre InsightFace | Filtro NSFW en versiones oficiales | Licencia propia del proyecto | GUI/CLI |
| FaceFusion | Suite con multiples modelos y restauracion integrada | Configurable | Licencia propia del proyecto | GUI/CLI |
| ReActor (ComfyUI) | Nodo para ComfyUI sobre InsightFace | Configurable | Licencia propia del proyecto | Nodo de ComfyUI |

Los cuatro comparten el mismo grafo subyacente (`inswapper_128` + `buffalo_l`), por lo que la calidad base es equivalente; la diferencia esta en la ausencia de moderacion, la simplicidad del codigo y la documentacion de modos de fallo. No se dispone de comparativas de calidad objetivas entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo de intercambio opera a 128x128 px: el detalle de piel, pecas y texturas se pierde sin una pasada de restauracion externa.
- En cuerpos completos la cara puede ocupar 50-90 px; sin subir `--det-size` a 1024 y ampliar el recorte, el resultado es borroso.
- Sin etapa de segmentacion, el swap pinta sobre manos, pelo o ropa que ocluyan la cara.
- Parpadeo temporal en video al procesar cada fotograma de forma independiente; el autor propone reutilizar recortes cuando el cambio de pose sea inferior a ~5 grados.
- Desviacion de color entre identidades si no se normaliza en espacio LAB.
- `inswapper_128.onnx` es de investigacion y no comercial: su uso en produccion comercial no esta permitido por su licencia upstream, aunque el codigo del repositorio sea MIT.
- Riesgo grave de suplantacion de identidad y de generacion de material intimo no consentido; el autor exige edad 18+ y remite a su seccion de etica, pero el pipeline no incorpora ninguna salvaguarda tecnica.
- El repositorio esta marcado como `not-for-all-audiences` y no aloja pesos ni medios, solo codigo.
- Solo documentacion en ingles; no hay soporte multilingue ni modelos alternativos de deteccion incluidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lynnir9009/nsfw-face-swap
- InsightFace (repositorio upstream): https://github.com/deepinsight/insightface
- Pesos `buffalo_l`: https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip
- Pesos `inswapper_128.onnx` (host de terceros): https://huggingface.co/ezioruan/inswapper_128.onnx/resolve/main/inswapper_128.onnx
- Roop: https://github.com/s0md3v/roop
- Roop-Unleashed: https://github.com/C0untFloyd/roop-unleashed
- FaceFusion: https://github.com/facefusion/facefusion
- ReActor para ComfyUI: https://github.com/Gourieff/comfyui-reactor-node
