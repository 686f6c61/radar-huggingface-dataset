# mlboydaisuke/YOLO-World-V2-S-CoreML

## Resumen

YOLO-World-V2-S-CoreML es la conversion a Core ML del modelo YOLO-World V2-S de deteccion de objetos de vocabulario abierto (open-vocabulary), desarrollado originalmente por AILab-CVC y migrado posteriormente al paquete Ultralytics. El modelo permite detectar objetos descritos mediante texto libre en el momento de la inferencia, sin reentrenamiento: se introduce una consulta textual, se codifica con CLIP ViT-B/32 y el detector localiza las instancias correspondientes en la imagen. La conversion la firma mlboydaisuke y esta pensada para ejecucion local en iPhone, iPad y Mac mediante el framework Core ML de Apple.

La relevancia del artefacto es practica: frente a los checkpoints originales en PyTorch, esta version entrega dos paquetes `.mlpackage` homeostasis listos para incrustar en un proyecto Xcode, con un total de 134 MB de descarga y un pico de memoria de aproximadamente 600 MB. El proceso de conversion se ha validado con configuraciones concretas de `compute_units` (`.all` para el detector, `cpuOnly` para el codificador de texto), ya que cambiar esa configuracion puede alterar la numerica o provocar fallos en GPU. No es un modelo de lenguaje: no tiene parametros activos MoE ni ventana de contexto en el sentido de los LLM, sino arquitectura YOLO con cabeza abierta acoplada a un encoder CLIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World V2-S (detector YOLOv8s-worldv2) + CLIP ViT-B/32 como codificador de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es modelo de lenguaje; la ventana es la longitud maxima de la consulta textual aceptada, no disponible) |
| Tipos de cuantizacion | no disponible (los paquetes cuantizados a FP16 segun las notas de conversion; no se documentan variantes INT8/INT4) |
| Idiomas soportados | no disponibles (el codificador CLIP ViT-B/32 es multilingue en la practica, pero la model card no declara lista de idiomas) |
| Licencia | gpl-3.0-and-agpl-3.0-and-mit (combinacion de las tres: GPL-3.0 por el codigo AILab-CVC, AGPL-3.0 por los pesos Ultralytics, MIT por CLIP) |
| Formato de pesos | Core ML `.mlpackage` (dos paquetes comprimidos en `.zip`) |

## Arquitectura y entrenamiento

El modelo combina dos componentes encadenados. El primero es el detector `yoloworld_detector`, derivado de `yolov8s-worldv2`, con arquitectura YOLO de una etapa y una cabeza de deteccion entrenada para alinear embeddings visuales con embeddings textuales provenientes de CLIP. El segundo es `clip_text_encoder`, la torre de texto de OpenAI CLIP ViT-B/32, que convierte la consulta del usuario en un vector que condiciona las predicciones del detector. Ambos paquetes son apatridas (stateless): todo el secuenciado y el buffering de tensores deben implementarse en Swift, cargando un modelo, copiando las salidas de los buffers `MLMultiArray` y liberando el anterior antes de cargar el siguiente.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO. Tampoco se detallan innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.), ya que no son aplicables a un detector. La innovacion principal del artefacto es operativa: la exportacion a Core ML con `coremltools`, que permite inferencia en el Neural Engine y en GPU de Apple sin salir del dispositivo. Las notas de conversion documentan problemas reales encontrados durante el proceso (desbordamiento en atencion FP16, limites de buffer del ANE y manejo de strides).

## Capacidades

- Deteccion de objetos de vocabulario abierto (zero-shot): cualquier categoria descrita con texto libre, sin reentrenamiento.
- Consulta textual arbitraria a traves de CLIP ViT-B/32; el usuario define las clases en ejecucion.
- Deteccion con cajas delimitadoras y etiquetas; el pipeline declarado es `zero-shot-object-detection`.
- Inferencia completamente en dispositivo (on-device) en iPhone, iPad y Mac con iOS 17.0 como minimo.
- Ejecucion sobre los compute units de Apple (Neural Engine, GPU y CPU), con configuracion validada `.all` para el detector y `cpuOnly` para el codificador de texto.
- Integracion con SwiftUI y Xcode; los `.mlpackage` se compilan en tiempo de compilacion o en runtime mediante `MLModel.compileModel(at:)`.
- No dispone de generacion de texto, razonamiento conversacional, tool calling, vision generativa, audio ni capacidades de agente: es exclusivamente un detector.

## Casos de uso

- Busqueda visual en fototeca: el usuario escribe "bicicleta roja" o "perro golden retriever" y el modelo localiza las instancias en las imagenes del dispositivo sin enviar datos a la nube; encaja porque la consulta es textual y no requiere reentrenar el detector.
- Escaneo logistico y de inventario: identificar cajas, palets o productos por descripcion en una app de iPad; el modelo opera con ~600 MB de pico de RAM y 134 MB de descarga, adecuado para terminales portatiles.
- Accesibilidad en iOS: describir objetos de la escena a usuarios con discapacidad visual, definiendo clases personalizadas segun el contexto del usuario.
- Seguridad y control de calidad industrial: deteccion de defectos o elementos especificos en linea de montaje descritos mediante prompt textual, aprovechando que no hace falta reentrenar con cada nueva categoria.
- Cumplimiento de privacidad en aplicaciones de salud o banca: deteccion de documentos, tarjetas o elementos sensibles antes de permitir capturas, sin salida de datos del dispositivo.
- Prototipado de vision por computador: evaluar la viabilidad de un detector open-vocabulary antes de invertir en un pipeline de entrenamiento especifico, usando el sample app en SwiftUI como base.
- Automatizacion de tareas en macOS: etiquetado de activos multimedia o clasificacion de capturas en flujos de trabajo locales, dado que el modelo corre en Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta unicamente cifras de despliegue (134 MB de descarga total, 23 MB para el detector y 111 MB para el codificador de texto; pico de RAM aproximado de 600 MB; iOS 17.0 como minimo).

## Requisitos de hardware

- Pico de RAM estimado: aproximadamente 600 MB, segun la model card.
- Plataforma obligatoria: iOS 17.0 o superior, iPadOS y macOS; compilado para los compute units de Apple (ANE, GPU, CPU).
- No cabe en GPUs consumer de NVIDIA ni en despliegues CUDA: el formato es Core ML y no se distribuyen pesos GGUF ni safetensors.
- Configuracion de computo validada: `compute_units = .all` para `yoloworld_detector` y `cpuOnly` para `clip_text_encoder`; cambiar esta configuracion puede alterar la numerica (desbordamiento FP16) o provocar cierres en GPU.
- Gestion de memoria critica: los dos paquetes no pueden residir simultaneamente en un iPhone; hay que ejecutarlos en secuencia copiando las salidas y liberando cada modelo antes de cargar el siguiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Opciones de despliegue: aplicacion propia en Swift/SwiftUI, integracion en Xcode, o ejecucion dentro de la app Models Zoo en App Store sin compilacion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Licencia | Formato | Ejecucion | Notas |
|---|---|---|---|---|---|
| YOLO-World-V2-S-CoreML | YOLOv8s-worldv2 + CLIP ViT-B/32 | GPL-3.0 + AGPL-3.0 + MIT | Core ML `.mlpackage` | On-device Apple | 134 MB, ~600 MB RAM pico |
| AILab-CVC/YOLO-World (upstream) | YOLO-World V2-S + CLIP | GPL-3.0 | PyTorch | Servidor/GPU | Base de la conversion; requiere entorno CUDA o CPU |
| Ultralytics `yolov8s-worldv2` | YOLOv8s-worldv2 | AGPL-3.0 | PyTorch / exportaciones | Entorno Python | Mismos pesos migrados; la licencia AGPL condiciona el uso comercial |

No se dispone de datos comparativos de precision (mAP) ni de latencia entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia triple (GPL-3.0, AGPL-3.0, MIT): la componente AGPL-3.0 de Ultralytics tiene implicaciones fuertes para uso comercial y para distribucion de aplicaciones; conviene revisar el enlace de licencia antes de embarcar el modelo en un producto cerrado.
- Alucinacion y falsos positivos: como detector zero-shot, el recuerdo depende de la calidad de la consulta textual; descripciones ambiguas o clases muy cercanas semanticamente pueden producir detecciones erroneas.
- Riesgo de sesgo: CLIP ViT-B/32 y el detector heredan sesgos de sus datos de entrenamiento originales, no documentados en esta ficha.
- Limites de memoria: cargar ambos paquetes a la vez provoca OOM en iPhone; la secuencia de carga y liberacion es obligatoria.
- Fragilidad de la configuracion de computo: mover un paquete a unos compute units distintos de los validados puede cambiar los resultados silenciosamente o provocar cierres.
- Idiomas: la model card no declara lista de idiomas soportados; no hay garantia documentada sobre consultas en castellano.
- Sin datos de rendimiento publicados: no hay mAP, latencia ni throughput medidos en la informacion disponible.
- No apta para tareas fuera de la deteccion de objetos: no genera texto, no razona y no soporta tool calling.
- Paquetes stateless: toda la logica de secuenciado, umbrales y filtrado NMS debe implementarse en la aplicacion Swift.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML
- Seccion de licencia del modelo: https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML#license
- Upstream AILab-CVC/YOLO-World: https://github.com/AILab-CVC/YOLO-World
- Paper referenciado (arXiv:2401.17270): https://arxiv.org/abs/2401.17270
- Ultralytics: https://github.com/ultralytics/ultralytics
- OpenAI CLIP: https://github.com/openai/CLIP
- Repositorio CoreML-Models: https://github.com/john-rocky/CoreML-Models
- Notas de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Sample app YOLOWorldDemo: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOWorldDemo
- Core ML Model Zoo (coleccion): https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- App Models Zoo en App Store: https://apps.apple.com/app/id6762083207
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
- Imagen de demo: https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML/resolve/main/media/7f0b0e40ee.png
