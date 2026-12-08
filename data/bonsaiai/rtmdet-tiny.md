# bonsaiai/RTMDet-tiny

## Resumen

RTMDet-tiny es un detector de objetos de una etapa desarrollado originalmente por el equipo de OpenMMLab dentro del ecosistema MMDetection. El modelo identifica objetos en imagenes y devuelve cajas delimitadoras junto con las 80 clases del conjunto COCO, alcanzando 41,1 de AP de caja con tan solo 4,8 millones de parametros y una resolucion de entrada de 640x640 pixeles. Su diseno prioriza la eficiencia computacional, lo que lo hace adecuado para despliegue en dispositivos con recursos limitados.

La version publicada por bonsaiai no es un modelo en formato transformers ni ONNX, sino una conversion cuantizada del RTMDet-tiny original (derivado de `bukuroo/RTMDet-ONNX`) empaquetada para ejecutarse en unidades de procesamiento neuronal (NPU). Concretamente, incluye exportaciones para el Apple Neural Engine mediante Core AI y para CPU mediante Core ML, gestionadas por la herramienta bonsaiai. El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos compilados especificos de plataforma.

Es relevante ahora porque demuestra un flujo de despliegue de deteccion de objetos en NPUs de consumo (chips Apple M1 a M5) sin necesidad de conversion previa por parte del usuario, con un peso de descarga de apenas 0,01 GB y un consumo en ejecucion de 0,16 GB. Esto facilita la inferencia local de vision por computador en portatiles y equipos de sobremesa con Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RTMDet (detector de objetos de una etapa, familia CNN) |
| Parametros totales | 4,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | conversion cuantizada para NPU; exportaciones en fp16 (segun nombre de artefacto `fp16-640`) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (`.coreai`), Core ML (`.mlpackage`), con ficheros `.onnxpart` auxiliares; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

RTMDet es un detector de objetos de una sola etapa basado en una columna vertebral CNN con bloques de atencion eficiente y un cuello de agregacion de caracteristicas, disenado para equilibrar precision y velocidad. La variante tiny reduce la profundidad y el ancho de la red hasta los 4,8 millones de parametros, manteniendo la entrada a 640x640 pixeles y prediciendo cajas y las 80 clases de COCO. El modelo original fue entrenado sobre el conjunto de datos COCO, aunque la model card de esta conversion no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento.

La innovacion de este repositorio no reside en el entrenamiento, sino en el empaquetado para inferencia en hardware especifico. bonsaiai realiza una conversion cuantizada del modelo ONNX original y genera artefactos compilados para el Apple Neural Engine (carpetas `coreai` y `coreai-<chip>` por generacion de chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5) y para CPU via Core ML. No se documentan procesos de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no se trata de un modelo generativo de lenguaje.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras y etiquetas de las 80 clases de COCO.
- Inferencia en Apple Neural Engine en cualquier Mac con Core AI (macOS 27 o posterior).
- Ejecucion en CPU mediante Core ML en cualquier sistema operativo que soporte bonsaiai.
- Compilacion anticipada por chip (`coreai-<chip>`) para evitar la compilacion en el primer uso en M1, M2, M3, M4 y M5.
- Entrada de imagen fija a 640x640 pixeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de escritorio para macOS: el modelo se ejecuta en el Apple Neural Engine con 0,16 GB de memoria, lo que permite procesar fotogramas de camara o capturas sin cargar la CPU.
- Etiquetado automatico de imagenes en herramientas de gestion de fototecas: gracias a las 80 clases de COCO, se pueden generar metadatos de contenido (personas, vehiculos, animales, mobiliario) para indexar y buscar en colecciones locales.
- Preprocesado en pipelines de vision por computador: el modelo sirve como etapa de deteccion previa a tareas de reconocimiento, seguimiento o recorte, integrándose en scripts que invocan `bonsaiai-image detect -m RTMDet-tiny`.
- Prototipado rapido en investigacion: al no requerir conversion manual ni entorno transformers, un investigador puede validar hipotesis de deteccion en un portatil Apple Silicon con una sola orden.
- Aplicaciones de conteo y monitorizacion: conteo de personas o vehiculos en imagenes estaticas o secuencias, con la ventaja de que el modelo cabe en 0,01 GB de descarga y no necesita GPU dedicada.
- Demos educativas de vision por computador: el bajo coste de despliegue (sin dependencias de CUDA ni frameworks pesados) facilita su uso en aulas o talleres sobre inferencia en NPU.
- Automatizacion de control de calidad visual: deteccion de objetos esperados o ausentes en imagenes de producto dentro de flujos locales, aprovechando la ejecucion en CPU o NPU sin conexion a la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Box AP (COCO) | 41,1 |

La model card solo reporta el AP de caja sobre COCO (41,1). No se han publicado en la informacion disponible resultados de otros benchmarks (mAP por clase, latencia, throughput) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- Memoria en ejecucion: 0,16 GB.
- Descarga: 0,01 GB (el artefacto de conversion tal como se distribuye).
- Memoria minima de maquina recomendada por bonsaiai: 8 GB.
- Apple Neural Engine: cualquier Mac con Core AI (macOS 27 o posterior); chips soportados de forma nativa: M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y sus variantes c/s/d.
- CPU: cualquier sistema operativo que ejecute bonsaiai, mediante el paquete Core ML.
- No requiere GPU dedicada (A100, H100, RTX 4090) ni CUDA.
- Despliegue mediante la herramienta bonsaiai (`bonsaiai-image detect -m RTMDet-tiny`), que descarga automaticamente solo lo que la NPU de la maquina ejecuta. Tambien permite descarga manual por carpeta con `hf download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Box AP (COCO) | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| RTMDet-tiny (bonsaiai) | 4,8 M | 640x640 | 41,1 | Apache 2.0 | Core AI / Core ML (NPU Apple, CPU) |
| RTMDet-tiny (original MMDetection) | 4,8 M | 640x640 | 41,1 | Apache 2.0 | PyTorch / ONNX |
| bukuroo/RTMDet-ONNX | 4,8 M | 640x640 | 41,1 (heredado) | Apache 2.0 | ONNX |

Las alternativas comparadas comparten arquitectura y pesos de origen; la diferencia principal es el formato de despliegue y el publico objetivo (NPU Apple frente a frameworks genericos). No se dispone de datos de otros detectores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con la herramienta bonsaiai; no es compatible con transformers, llama.cpp ni ONNX Runtime directamente.
- El `config.json` incluido es la lista de contenidos de bonsaiai, no una configuracion de transformers.
- Limitado a las 80 clases de COCO; no detecta categorias fuera de ese conjunto.
- Entrada fija a 640x640 pixeles; imagenes de otra resolucion requieren redimensionado previo.
- La conversion esta cuantizada, por lo que puede existir una perdida de precision respecto al modelo original en punto flotante (no cuantificada en la informacion disponible).
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Requiere macOS 27 o posterior para el Apple Neural Engine; en otros sistemas operativos solo se ejecuta en CPU.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir detecciones falsas o cajas imprecisas en escenas complejas, como cualquier detector.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion correspondiente al proyecto OpenMMLab/MMDetection.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/RTMDet-tiny
- Modelo base: https://huggingface.co/bukuroo/RTMDet-ONNX
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original (MMDetection): https://github.com/open-mmlab/mmdetection/blob/main/LICENSE
