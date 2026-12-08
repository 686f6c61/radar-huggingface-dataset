# bonsaiai/YuNet

## Resumen

YuNet es un detector facial ligero originalmente desarrollado dentro de OpenCV Zoo y publicado en Hugging Face bajo el identificador `opencv/face_detection_yunet`. El repositorio `bonsaiai/YuNet` no contiene el modelo original ni una nueva versión del mismo, sino una conversión cuantizada del mismo empaquetada específicamente para su ejecución sobre unidades de procesamiento neuronal (NPU) mediante la herramienta bonsaiai. El modelo devuelve cajas delimitadoras de rostros y cinco puntos de referencia faciales (ojos, nariz y comisuras de la boca).

La relevancia de este repositorio es fundamentalmente de despliegue: permite ejecutar un detector facial ya conocido sobre aceleradores de hardware específicos (AMD XDNA2 en Ryzen AI, Apple Neural Engine y CPU mediante Core ML) sin necesidad de realizar la conversión previamente. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una red convolucional de detección de objetos de muy pequeño tamaño.

El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni interacciones en el momento de la consulta. La información disponible sobre arquitectura interna, parámetros y datos de entrenamiento es escasa, ya que la model card remite a la ficha del modelo original para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para deteccion de objetos (detalle interno no disponible en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | Cuantizacion para NPU (export IRON para AMD XDNA2); exportaciones FP16 para Core AI y Core ML |
| Idiomas soportados | no disponible (no aplica; detecta rostros independientemente del idioma) |
| Licencia | MIT |
| Formato de pesos | Exportaciones propietarias de bonsaiai: `amd-xdna2` (IRON), `coreai` (Core AI), `coreml` (.mlpackage); no es safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo original. Se trata de un detector facial de OpenCV Zoo, del que la model card de este repositorio solo indica que devuelve cajas de rostros y cinco puntos de referencia (ojos, nariz y comisuras de la boca). No se especifican el numero de capas, el numero de parametros, el volumen de datos de entrenamiento ni si se emplearon tecnicas de ajuste fino o destilacion.

La innovacion tecnica de este repositorio no reside en el modelo en si, sino en el empaquetado: bonsaiai exporta los pesos cuantizados a formatos especificos de NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine y Core ML para CPU) y organiza los artefactos en carpetas por acelerador. Incluye dos resoluciones de entrada, 320x256 y 640x480, en las exportaciones Core AI y Core ML. La compilacion para el chip Apple concreto puede hacerse en el primer uso o por adelantado mediante las carpetas `coreai-<chip>`.

## Capacidades

- Deteccion de rostros en imagenes: devuelve cajas delimitadoras por cada rostro detectado.
- Localizacion de cinco puntos de referencia faciales: ojos, nariz y comisuras de la boca.
- Ejecucion sobre NPU de AMD Ryzen AI (XDNA2, Strix Point y posteriores) mediante el export IRON.
- Ejecucion sobre Apple Neural Engine en macOS 27 y posteriores mediante Core AI.
- Ejecucion sobre CPU en cualquier sistema operativo soportado por bonsaiai mediante Core ML.
- Dos resoluciones de entrada disponibles (320x256 y 640x480) en los exports Core AI y Core ML.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Control de acceso y autenticacion presencial: deteccion de rostros en tiempo real en equipos con NPU AMD o Apple Silicon, aprovechando la ejecucion sobre acelerador para reducir latencia en flujos de verificacion.
- Moderacion y anonimizacion de imagenes: localizacion de rostros para aplicar desenfoque automatico en fotografias antes de su publicacion, con las cinco referencias faciales para alinear el difuminado.
- Analitica de aforo y presencia: conteo de personas en imagenes o fotogramas de camara mediante deteccion de cajas, ejecutandose en el propio dispositivo sin enviar imagenes a la nube.
- Preprocesado en pipelines de reconocimiento facial: deteccion y recorte de rostros y alineacion mediante los cinco puntos de referencia antes de pasar la imagen a un modelo de identificacion.
- Aplicaciones de fotografia en macOS: integracion en herramientas nativas que aprovechan el Neural Engine para deteccion de caras en el momento de la captura o la edicion.
- Automatizacion de escritorio y pruebas de interfaz: deteccion de rostros en capturas de pantalla o flujos de video dentro de herramientas de QA, con despliegue en CPU cuando no hay NPU disponible.
- Sistemas embebidos en equipos Ryzen AI: procesamiento local de video en portatiles y mini-PC con NPU XDNA2 para tareas de vision sin depender de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo original (`opencv/face_detection_yunet`) para conocer su precision y comportamiento, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- Memoria en ejecucion: aproximadamente 0,03 GB en AMD XDNA2 y 0,09 GB en Apple Neural Engine, segun la tabla de la model card.
- Memoria minima de maquina para la seleccion del modelo: 8 GB en AMD Ryzen AI y en Apple Neural Engine.
- GPUs: no aplica; el modelo esta disenado para NPU y CPU, no para GPU dedicada.
- Cabe en cualquier equipo consumer con NPU AMD XDNA2 (Strix Point o posterior) o con Apple Silicon (M1 a M5 y variantes c/s/d).
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-image face-detect -m YuNet`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Descarga: 0,03 GB en AMD XDNA2 y 0,09 GB en Apple Neural Engine; en CPU se usan los paquetes Core ML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/YuNet | Detector facial CNN (export NPU) | no disponible | no aplica | MIT | Hugging Face, solo via bonsaiai |
| opencv/face_detection_yunet | Detector facial CNN (original) | no disponible | no aplica | MIT | Hugging Face, OpenCV Zoo |
| MediaPipe Face Detection | Detector facial (Google) | no disponible | no aplica | Apache 2.0 | MediaPipe, TensorFlow Lite |
| RetinaFace | Detector facial CNN | no disponible | no aplica | MIT (varia por implementacion) | Multiples repositorios |

La comparativa se limita a la categoria de deteccion facial. Frente al modelo original de OpenCV, este repositorio anade los formatos para NPU y la integracion con bonsaiai, pero no modifica el modelo subyacente. No se dispone de datos de precision comparada entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo funciona con la herramienta bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es un fichero de configuracion de transformers.
- Requiere hardware especifico para aprovechar la NPU: AMD XDNA2 (Strix Point o posterior) o Apple Neural Engine con macOS 27 o posterior. En otros equipos se ejecuta en CPU mediante Core ML.
- El soporte en Windows a traves de XRT para AMD XDNA2 figura como no verificado en la model card.
- No se han publicado datos de precision, sesgo ni robustez en este repositorio; deben consultarse en la ficha del modelo original.
- Riesgo de falsos positivos y negativos inherente a la deteccion facial, sin cifras disponibles para cuantificarlo.
- La licencia MIT permite uso comercial, pero se hereda del modelo original y se aplica a los pesos derivados y cuantizados.
- Al ser un modelo de vision, no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de modelos de lenguaje.
- La informacion sobre el proceso de cuantizacion y su impacto en la precision no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/YuNet
- Modelo original: https://huggingface.co/opencv/face_detection_yunet
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
- Licencia del modelo original en OpenCV Zoo: https://github.com/opencv/opencv_zoo/blob/main/models/face_detection_yunet/LICENSE
