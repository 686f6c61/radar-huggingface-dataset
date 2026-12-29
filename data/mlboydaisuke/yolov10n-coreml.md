# mlboydaisuke/YOLOv10n-CoreML

## Resumen

YOLOv10n-CoreML es la conversion a formato Core ML de YOLOv10 nano, el modelo de deteccion de objetos en tiempo real desarrollado por el grupo THU-MIG (Tsinghua University) en 2024 y publicado en el articulo arXiv:2405.14458. La conversion la firma mlboydaisuke (Daisuke Majima / john-rocky) dentro de su proyecto Core ML Model Zoo y esta pensada para inferencia on-device en iPhone, iPad y Mac.

El modelo resuelve la deteccion de objetos sobre imagenes de 640x640 sin necesidad de supresion de no maximos (NMS-free), gracias a la estrategia de doble asignacion introducida en YOLOv10. Al estar empaquetado como `.mlpackage` de 4 MB, se puede integrar en aplicaciones Swift/Xcode y ejecutar en Neural Engine, GPU o CPU de los SoC Apple sin conexion a red.

Su relevancia actual es practica: permite desplegar deteccion en tiempo real en dispositivos Apple con un consumo de RAM de unos 300 MB y un tamano de descarga minimo, evitando el paso por servidor. El paquete es stateless, de modo que toda la logica de secuenciacion y buffering (por ejemplo, seguimiento entre fotogramas) debe implementarse en codigo Swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 nano (detector convolucional, dual-assignment, NMS-free) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no aplica (vision por computador, entrada 640x640) |
| Tipos de cuantizacion | FP16 (verificado con `computeUnits = .all`); otros no disponibles |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Core ML `.mlpackage` (comprimido en `YOLOv10N.mlpackage.zip`, 4 MB) |

## Arquitectura y entrenamiento

YOLOv10n es la variante nano de la familia YOLOv10, un detector de objetos de una sola etapa basado en convoluciones. La innovacion principal del paper original es la estrategia de doble asignacion (dual-assignment): durante el entrenamiento se combinan una cabeza con asignacion uno-a-uno (como en DETR) y otra con asignacion uno-a-muchos (como en YOLO clasico), de forma que el modelo aprende a producir predicciones sin solapamiento y puede prescindir del paso de NMS en inferencia. Esto reduce latencia de extremo a extremo.

La informacion proporcionada no detalla el dataset de entrenamiento, el numero de tokens ni el uso de tecnicas como RLHF o DPO (no aplicables a un detector). Lo que si se indica es el proceso de conversion: se realizo con `coremltools` sobre el modelo upstream `THU-MIG/yolov10`, verificando la configuracion de `compute_units = all`. La model card advierte de problemas conocidos durante la conversion, como overflow en FP16 y limites de buffer en la Neural Engine.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 con salida sin NMS.
- Inferencia on-device en iPhone, iPad y Mac (requiere iOS 17.0 o superior).
- Ejecucion sobre Neural Engine, GPU y CPU segun `MLModelConfiguration.computeUnits`.
- Empaquetado stateless: no gestiona estado entre llamadas; la logica de secuencia queda en Swift.
- Integracion en Xcode como `.mlpackage` compilado en build o compilado en runtime con `MLModel.compileModel(at:)`.
- Compatible con la app Models Zoo de App Store para ejecucion sin compilacion.

## Casos de uso

- Deteccion en tiempo real en apps de camara: el modelo procesa fotogramas de 640x640 directamente en el dispositivo, manteniendo la latencia baja y sin enviar video a un servidor. Es adecuado por su tamano de 4 MB y el consumo de aproximadamente 300 MB de RAM.
- Escaneo de documentos o productos en movilidad: detectar bounding boxes de codigos, etiquetas o articulos en aplicaciones de retail, con inferencia local que funciona sin conectividad.
- Sistemas de seguridad y control de accesos en Mac: procesar imagenes de camaras IP dentro de una aplicacion macOS, evitando el envio de datos sensibles fuera del equipo.
- Automatizacion industrial en Mac mini o portatiles: inspeccion visual de piezas en linea, con el modelo integrado en un pipeline Swift que abre imagenes y registra resultados.
- Funciones de accesibilidad: localizar personas u objetos en escenas para aplicaciones asistivas en iOS, ejecutando en Neural Engine.
- Pipeline de anotacion asistida: usar el modelo como pre-etiquetador en herramientas de etiquetado, generando bounding boxes iniciales que despues revisa un humano.
- Prototipado rapido con la app Models Zoo: evaluar la deteccion de YOLOv10n en un dispositivo Apple sin escribir codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 300 MB de pico de RAM segun la model card.
- Plataformas objetivo: iPhone, iPad y Mac con iOS 17.0 o superior.
- GPU recomendadas: no aplica; el modelo esta pensado para Neural Engine, GPU Apple y CPU en silicio Apple. No se documenta soporte para GPU NVIDIA/AMD.
- Despliegue: Core ML nativo en Swift; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a Core ML).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia: cambiar `computeUnits` respecto a `all` puede alterar la numerica (overflow FP16) o provocar fallos en GPU.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv10n-CoreML | `.mlpackage` | 4 MB | Apple (iOS 17+/macOS) | AGPL-3.0 | Conversion de YOLOv10n, NMS-free |
| THU-MIG/yolov10 (upstream) | PyTorch | no disponible | Linux/GPU | AGPL-3.0 | Modelo original; no on-device |
| YOLOv8n (Ultralytics) | PyTorch / CoreML | no disponible en la fuente | Multiplataforma | AGPL-3.0 | Requiere NMS en inferencia |
| YOLOv9-t / YOLO11n | no disponible | no disponible | Multiplataforma | AGPL-3.0 | No convertidos aqui a Core ML |

La comparacion se limita a lo documentado en la informacion disponible; no se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones copyleft para uso comercial y red, hay que revisarla antes de distribuir en productos propietarios.
- Modelo nano: precision inferior a variantes medias o grandes del propio YOLOv10 (no se documentan cifras).
- Paquete stateless: no gestiona tracking ni estado entre fotogramas; requiere codigo adicional.
- Cambiar `computeUnits` puede provocar errores silenciosos de numerica (FP16 overflow) o crashes.
- Requiere iOS 17.0 o superior; no funciona en versiones anteriores.
- Riesgo de falsos positivos en escenas con objetos pequenos o solapados, comun en detectores nano (no cuantificado en la fuente).
- No soporta audio, texto ni razonamiento; es exclusivamente un detector de objetos.
- Sesgos en la deteccion segun clases y datos de entrenamiento (no documentados en la card).

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/YOLOv10n-CoreML
- Upstream THU-MIG/yolov10: https://github.com/THU-MIG/yolov10
- Paper YOLOv10: https://arxiv.org/abs/2405.14458
- CoreML-Models repo: https://github.com/john-rocky/CoreML-Models
- Sample app: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOv10Demo
- Notas de conversion Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Models Zoo (App Store): https://apps.apple.com/app/id6762083207
- Petitions / requests: https://github.com/john-rocky/on-device-requests
- Core ML Model Zoo (coleccion): https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
