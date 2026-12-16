# beycanai/utility-models

## Resumen

`beycanai/utility-models` no es un modelo de lenguaje, sino un repositorio agregado de modelos utilitarios de vision por computador empaquetados para ComfyUI. Lo mantiene el usuario beycanai y agrupa pesos de segmentacion (SAM), reescalado de video (SeedVR2), deteccion de personas y pose (YOLOv10, ViTPose) e interpolacion de fotogramas (RIFE, FILM), organizados en carpetas que replican la estructura `models/` de ComfyUI.

El repositorio actua como espejo de conveniencia: cada archivo se copia sin cambios desde su fuente original (Comfy-Org, Meta, ByteDance-Seed, THU-MIG, Kijai, google-research) y conserva la licencia de dicha fuente, con dos excepciones marcadas como modificadas que convierten pesos ONNX a state dict nativo de PyTorch. Su relevancia practica es que los nodos personalizados ComfyUI-BCNodes y ComfyUI-BCVideoNodes descargan y usan estos archivos automaticamente, de modo que un unico `hf download` deja el entorno de video listo.

El tamano total del repositorio es de 16,5 GB, distribuido entre checkpoints safetensors, pesos ONNX y ficheros `.pth`. No hay informacion sobre parametros, contexto, idiomas ni arquitectura de un modelo base concreto, porque el repositorio es un contenedor heterogeneo de varios modelos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio agregado con multiples modelos (SAM ViT-B y SAM 3.1, SeedVR2 7B, YOLOv10m/x, ViTPose-H wholebody, RIFE 4.25, FILM-Net) |
| Parametros totales | no disponible (varia por archivo; SeedVR2 declarado como 7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16, fp32, int8 (solo el archivo de SeedVR2 `seedvr2_7b_sharp_int8_convrot.safetensors`) |
| Idiomas soportados | no disponible (modelos de vision, sin componente linguistico) |
| Licencia | other (contenedor); por archivo: Apache-2.0, SAM License, AGPL-3.0 y sin especificar en RIFE |
| Formato de pesos | safetensors, ONNX, PyTorch `.pth` |
| Tamano del repositorio | 16,5 GB |
| Etiquetas | onnx, comfyui, license:other, region:us |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-11-23 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: redistribuye artefactos de terceros. Las familias incluidas son: SAM (Segment Anything Model, transformer de segmentacion con encoder ViT-B en la variante `sam_vit_b_01ec64.pth` y un checkpoint SAM 3.1 multiplex en fp16); SeedVR2, un modelo de difusion de 7B para reescalado de video con VAE asociado, exportado en int8 con rotacion de canales (`convrot`) y fp16 respectivamente; YOLOv10 en variantes m (ONNX) y x (ONNX y safetensors fp32), detector de objetos en tiempo real con asignacion sin NMS; ViTPose-H wholebody en fp16, estimador de pose de cuerpo completo basado en Vision Transformer; y dos interpoladores de fotogramas, RIFE 4.25 y FILM-Net en fp16.

Las dos unicas transformaciones propias son las conversiones de `yolov10x_fp32.safetensors` y `vitpose_h_wholebody_fp16.safetensors`, generadas con el script `scripts/convert_models.py` de ComfyUI-BCVideoNodes: convierten pesos ONNX a un state dict nativo de PyTorch con la arquitectura descrita en los metadatos del fichero. No se documentan datos de entrenamiento, numero de tokens, datasets ni procesos de alineacion porque los modelos no son linguisticos y sus tarjetas originales no se reproducen en este repositorio.

## Capacidades

- Segmentacion de imagenes y video mediante SAM y SAM 3.1 (segmentacion promptable con puntos, cajas o mascaras).
- Deteccion de personas y objetos con YOLOv10m y YOLOv10x, en formato ONNX y PyTorch.
- Estimacion de pose de cuerpo completo con ViTPose-H wholebody en fp16.
- Reescalado y restauracion de video con SeedVR2 7B en int8 y su VAE en fp16.
- Interpolacion de fotogramas para aumentar la tasa de fotogramas con RIFE 4.25 y FILM-Net.
- Integracion directa con ComfyUI: las carpetas del repositorio coinciden con `models/`, de modo que los nodos ComfyUI-BCNodes y ComfyUI-BCVideoNodes localizan los pesos sin reconfiguracion.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Segmentacion de sujetos en pipelines de edicion de video: cargar `checkpoints/sam3.1_multiplex_fp16.safetensors` en ComfyUI y generar mascaras por prompt para rotoscopia o composicion, aprovechando la precision de SAM 3.1 en objetos multiples.
- Deteccion de personas en tiempo real: usar `detection/yolov10m.onnx` o `yolov10x.onnx` con ONNX Runtime para contar personas o filtrar fotogramas antes de etapas costosas de difusion.
- Analisis de movimiento y animacion: aplicar `detection/vitpose_h_wholebody_fp16.safetensors` para extraer esqueletos de cuerpo completo y transferirlos a personajes generados o para control de pose en video.
- Restauracion y reescalado de video antiguo: emplear SeedVR2 7B en int8 junto con su VAE fp16 para subir resolucion de clips de baja calidad manteniendo coherencia temporal.
- Conversion de video a 60 fps: combinar RIFE 4.25 o FILM-Net con un flujo de ComfyUI para interpolar fotogramas intermedios en material grabado a 24 o 30 fps.
- Automatizacion de postproduccion: los nodos ComfyUI-BCVideoNodes descargan estos pesos automaticamente, de modo que un flujo reproducible en CI o en una maquina de render puede preparar el entorno con un unico `hf download beycanai/utility-models --local-dir ComfyUI/models`.
- Segmentacion asistida en imagenes medicas o industriales: SAM ViT-B (Apache-2.0) permite segmentar objetos con prompts sencillos sin depender de la licencia SAM mas restrictiva de la version 3.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de mAP, IoU, PSNR ni FPS para los modelos redistribuidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del archivo cargado. SeedVR2 7B en int8 ronda los 7-8 GB de pesos mas activaciones y VAE, por lo que se recomienda al menos 12-16 GB de VRAM para video. YOLOv10m/x y ViTPose-H caben en GPUs consumer de 8 GB o menos. SAM ViT-B y los interpoladores RIFE/FILM son ligeros (menos de 2 GB en fp16).
- GPU recomendadas: RTX 3060 12 GB o superior para YOLOv10, ViTPose y SAM; RTX 4090 (24 GB) o A100/H100 para SeedVR2 7B en video de alta resolucion.
- Cabe en GPU consumer: si, la mayoria de los archivos en GPUs de 8-12 GB; SeedVR2 7B requiere 16 GB o mas para trabajar con comodidad.
- Opciones de despliegue: ComfyUI (destino principal, con ComfyUI-BCNodes y ComfyUI-BCVideoNodes), ONNX Runtime para los ficheros `.onnx`, y PyTorch nativo para los `.safetensors` y `.pth`.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beycanai/utility-models | Repositorio agregado de modelos de vision | no disponible (SeedVR2 7B incluido) | no aplica | other (por archivo: Apache-2.0, SAM, AGPL-3.0) | Hugging Face, 16,5 GB |
| Comfy-Org/sam3.1 | Segmentacion promptable | no disponible | no aplica | SAM License | Hugging Face |
| Comfy-Org/SeedVR2 | Difusion para reescalado de video | 7B | no aplica | Apache-2.0 | Hugging Face |
| THU-MIG/yolov10 | Deteccion de objetos en tiempo real | m y x (escalas) | no aplica | AGPL-3.0 | GitHub / Hugging Face |

El repositorio de beycanai no compite con estos modelos: los empaqueta. La comparativa relevante es entre el repositorio agregado y descargar cada modelo por separado desde su fuente original; la ventaja del agregado es la disposicion en carpetas compatibles con ComfyUI y la conversion de dos archivos ONNX a PyTorch.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo ni soporte multilingue.
- Licencia heterogenea: el campo `license: other` del repositorio no sustituye a las licencias por archivo. Los ficheros YOLOv10 estan bajo AGPL-3.0, cuya clausula de red obliga a publicar el codigo fuente si se ofrece un servicio en red que ejecute esos modelos.
- SAM 3.1 se distribuye bajo SAM License, con condiciones distintas a Apache-2.0; conviene revisar `licenses/sam3.1_LICENSE` antes de uso comercial.
- RIFE 4.25 no declara licencia en la tabla del repositorio, lo que introduce incertidumbre legal para uso comercial.
- Dos archivos estan modificados respecto a su fuente (conversion ONNX a PyTorch): los resultados pueden diferir ligeramente de los ONNX originales y la arquitectura depende de los metadatos del fichero.
- El repositorio no incluye benchmarks ni garantias de rendimiento; las cifras de VRAM y latencia son estimaciones basadas en el tamano de los pesos.
- Descargas y likes a cero en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento a largo plazo.
- El tamano de 16,5 GB exige espacio en disco y ancho de banda considerables; descargar solo los archivos necesarios es recomendable frente a clonar el repositorio completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/utility-models
- ComfyUI-BCNodes: https://github.com/0xBeycan/ComfyUI-BCNodes
- ComfyUI-BCVideoNodes: https://github.com/0xBeycan/ComfyUI-BCVideoNodes
- Script de conversion de modelos: https://github.com/0xBeycan/ComfyUI-BCVideoNodes/blob/main/scripts/convert_models.py
- Repositorio BiRefNet del autor: https://huggingface.co/beycanai/BiRefNet
- Repositorio Depth-Anything del autor: https://huggingface.co/beycanai/Depth-Anything
- Repositorio sapiens2-convrot del autor: https://huggingface.co/beycanai/sapiens2-convrot
- Fuente SAM 3.1: https://huggingface.co/Comfy-Org/sam3.1
- Fuente SeedVR2: https://huggingface.co/Comfy-Org/SeedVR2
- Fuente YOLOv10: https://github.com/THU-MIG/yolov10
- Fuente ViTPose en ComfyUI: https://huggingface.co/Kijai/vitpose_comfy
- Fuente Frame-Interpolation: https://huggingface.co/Comfy-Org/Frame-Interpolation
- Repositorio google-research/frame-interpolation: https://github.com/google-research/frame-interpolation
