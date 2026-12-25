# mobilint/YOLOv8s

## Resumen

YOLOv8s es un detector de objetos de la familia YOLOv8 desarrollado originalmente por Ultralytics y redistribuido por Mobilint en un formato propietario cuantizado denominado MXQv7, optimizado para sus aceleradores NPU de la serie ARIES-RB. El artefacto publicado en Hugging Face no es un modelo de lenguaje ni un checkpoint en safetensors o GGUF, sino un binario de 13.470.972 bytes (unos 12,8 MiB) que almacena los pesos cuantizados y los modos de ejecución soportados (`single`, `multi`, `global4`, `global8`) por el runtime de Mobilint.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue específico de hardware, con 114 descargas y 0 likes en el momento de la consulta, y con la model card reducida a metadatos de compilación y resultados de release check. El dato diferencial es que Mobilint documenta una evaluación reproducible sobre COCO val2017 completo (5000 muestras) con un mAP@50-95 de 0,44456 y una retención del 98,93 % respecto al modelo base, lo que permite verificar la degradación introducida por la cuantización.

El modelo resuelve el problema de ejecutar detección de objetos YOLOv8s en hardware de borde con precisión verificada. Su utilidad práctica depende enteramente de disponer de un acelerador Mobilint ARIES-RB o del SDK/toolchain compatible, ya que el formato MXQv7 no es portable a runtimes estándar como ONNX Runtime, TensorRT o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos de una sola etapa (familia YOLOv8s de Ultralytics), cuantizada y compilada a formato MXQv7 |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base YOLOv8s de Ultralytics declara ~11,2 M de parametros; no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); entrada de imagen no documentada en la model card |
| Tipos de cuantizacion | Cuantizacion propietaria MXQv7; modos de ejecucion declarados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica a tarea de deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`), con tag adicional `onnx` en los metadatos del repositorio |
| Tamano del artefacto | 13.470.972 bytes (aprox. 12,8 MiB); tamano del repo 0,2 GB |
| SHA-256 | `1af2897dfe93281a70c9bbaf55afb0c5ef1dec87d09fcd4536a32eb87bdc541c` |
| Modelo base | Ultralytics/YOLOv8 (relacion: `quantized`) |
| Pipeline | object-detection |
| Libreria | `mobilint` |
| Release check | 1.5.1, run `20261205T091459Z-6db85f26`, toolchain `2ce0bc8a4676` |
| Fecha de creacion / actualizacion | 2025-12-10 / 2026-12-25 |

## Arquitectura y entrenamiento

El modelo base pertenece a YOLOv8, una arquitectura de deteccion en una sola etapa basada en una red troncal (backbone) convolucional con modulos C2f y cuello (neck) de fusion de caracteristicas multi-escala estilo PAN-FPN, seguida de cabezas de prediccion desacopladas para cajas (bounding boxes) y clases. El proceso de entrenamiento del modelo original es responsabilidad de Ultralytics y no se documenta en esta model card: no se indica numero de tokens, composicion del dataset ni uso de tecnicas como RLHF o DPO (que, por otra parte, no aplican a un detector de objetos). Tampoco se detallan las rectificaciones o aumentos de datos empleados.

La innovacion documentada en esta publicacion es la cadena de cuantizacion y compilacion de Mobilint. El binario MXQv7 se genera con la toolchain de Mobilint y se evalua mediante un release check reproducible con hashes SHA-256 de las anotaciones y de la lista de muestras (`evaluation.protocol: coco/coco-bbox-map@1`, `evaluation_set: coco/val2017/all`). El campo `compile.inference_scheme` vale `all` y se soportan cuatro modos (`single`, `multi`, `global4`, `global8`), que corresponden a esquemas de ejecucion/escalado del grafo en el compilador de Mobilint. La retencion declarada de mAP@50-95 respecto al modelo base es del 98,9296 %, es decir, una perdida aproximada del 1,07 %.

No se especifica en la informacion disponible si el artefacto contiene simultaneamente pesos ONNX o una representacion intermedia, ni la precision numerica efectiva (int8, int16 o mezcla) de cada uno de los modos `global4` y `global8`.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras y etiquetas de clase, evaluada sobre las 80 clases de COCO.
- Inferencia en cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`, seleccionables segun el compromiso entre huella de memoria y rendimiento en el acelerador.
- Ejecucion sobre aceleradores NPU Mobilint ARIES-RB mediante la libreria `mobilint`.
- Integracion en pipelines ONNX por los tags del repositorio (`onnx`, `object-detection`), si bien el artefacto servido es MXQv7.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision-lenguaje, audio ni modo de razonamiento extendido.
- No se documenta soporte multilingue porque la tarea no es linguistica; las etiquetas de clase son las de COCO.

## Casos de uso

- Monitorizacion de trafico y aforo en camaras de interior con placa embebida: el modelo se ejecuta sobre el NPU ARIES-RB con una ventana de entrada fija y devuelve detecciones por fotograma; su tamano (12,8 MiB) y la retencion del 98,93 % de mAP lo hacen viable cuando el presupuesto de memoria del dispositivo es de decenas de MiB.
- Deteccion de personas y objetos en dispositivos de vigilancia en el borde: se usa el modo `single` o `global4` segun el presupuesto de latencia del NPU y se filtra por clases relevantes (persona, vehiculo) antes de enviar eventos a la nube.
- Cribado industrial en linea de produccion: deteccion de piezas defectuosas o faltantes en cinta transportadora, donde la evaluacion reproducible sobre COCO da una referencia de precision (0,44456 mAP@50-95) que el equipo puede contrastar con su propio conjunto de validacion.
- Automatizacion de inventario en comercio minorista: conteo de productos en estanterias o cajas; el modelo se integra en un servicio que consume fotogramas y agrega conteos por region de interes.
- Control de flota y deteccion de obstaculos en robots de almacen con GPS deficiente: el detector alimenta un modulo de planificacion de trayectorias que solo requiere cajas por fotograma y umbrales de confianza calibrados.
- Investigacion en cuantizacion de hardware: el par (binario MXQv7, hashes de evaluacion) permite reproducir el release check 1.5.1 y medir el impacto de los modos `global4`/`global8` frente a `single` en la propia toolchain de Mobilint.
- Prototipado de pipelines de vision para validar el rendimiento del NPU ARIES-RB antes de portar modelos propietarios: YOLOv8s actua como referencia barata con metrica publicada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@50-95 | 0,44456 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091459Z-6db85f26`, toolchain `2ce0bc8a4676` |
| Retencion de mAP@50-95 | 98,9296 % | COCO val2017 | Respecto al modelo base Ultralytics/YOLOv8; perdida estimada 1,07 % |
| Protocolo | `coco/coco-bbox-map@1` | `coco/val2017/all` | Hashes de anotaciones y lista de muestras incluidos en los metadatos |
| Metricas secundarias | no disponible | - | El campo `secondary` esta vacio |

No se han publicado resultados de benchmarks adicionales (mAP@50, latencia, throughput ni comparativas con modelos similares) en la informacion disponible.

## Requisitos de hardware

- Acelerador objetivo: NPU Mobilint ARIES-RB, con la libreria `mobilint`. El formato MXQv7 no es ejecutable en GPU de proposito general sin una conversion previa no documentada.
- VRAM estimada: no disponible. El artefacto pesa 13.470.972 bytes (aprox. 12,8 MiB) en almacenamiento; no se indica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponibles para este artefacto. Para el modelo base Ultralytics YOLOv8s es habitual una GPU consumer de gama media, pero el autor no documenta requisitos para el binario MXQv7.
- Cabe en GPU consumer: no aplica al artefacto publicado; depende de la NPU ARIES-RB o de una conversion a otro formato.
- Opciones de despliegue: runtime y SDK de Mobilint con soporte de MXQv7. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama, TGI ni TensorRT; los tags incluyen `onnx`, lo que sugiere una via de exportacion al modelo base.
- Latencia y throughput estimados: no disponibles. La model card no publica tiempos de inferencia por fotograma ni FPS para ninguno de los cuatro modos.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Formato | Licencia | mAP@50-95 COCO | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/YOLOv8s (esta publicacion) | Deteccion de objetos | no disponible (~11,2 M en el base segun Ultralytics, no confirmado) | MXQv7 (tags `onnx`) | AGPL-3.0 | 0,44456 (val2017, 5000 muestras) | Hugging Face, 114 descargas, 0 likes |
| Ultralytics YOLOv8s (modelo base) | Deteccion de objetos | ~11,2 M | PyTorch / ONNX | AGPL-3.0 | Referencia del release check; la retencion declarada del 98,93 % implica un valor ligeramente superior al cuantizado | GitHub y Hugging Face de Ultralytics |
| YOLOv8n (modelo base) | Deteccion de objetos | ~3,2 M | PyTorch / ONNX | AGPL-3.0 | no disponible en esta ficha | Ultralytics |
| YOLOv8m (modelo base) | Deteccion de objetos | ~25,9 M | PyTorch / ONNX | AGPL-3.0 | no disponible en esta ficha | Ultralytics |

La comparativa se limita a la propia familia YOLOv8 porque la informacion proporcionada no incluye datos de modelos de otras familias (por ejemplo, detectores de una etapa o de dos etapas) que permitan una comparacion actualizada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft de red: el uso del modelo en un servicio ofrecido a terceros puede obligar a publicar el codigo fuente del servicio. Debe revisarse antes de cualquier despliegue comercial.
- El formato MXQv7 es propietario y no portable: sin un NPU Mobilint ARIES-RB o la toolchain correspondiente, el binario no es utilizable. No se documenta el procedimiento de importacion o reexportacion.
- El artefacto procede de un proceso de cuantizacion; la retencion del 98,93 % en mAP@50-95 frente al base es global y no garantiza el mismo comportamiento en clases poco representadas o en dominios distintos de COCO.
- Precisión medida solo en una configuracion de compilacion (`inference_scheme: all`, release check 1.5.1); no hay datos de rendimiento comparado entre los modos `single`, `multi`, `global4` y `global8`.
- Riesgo de falsos positivos y falsos negativos propio de un detector de tamano pequeño: el mAP@50-95 de 0,44456 implica una calidad moderada en objetos pequenos y solapados.
- Sesgos heredados de COCO: subrepresentacion de categorias raras, sesgo geografico hacia escenas de paises occidentales y ausencia de clases especificas de cada dominio.
- La model card no documenta resolucion de entrada, umbrales de confianza por defecto ni metricas de latencia, datos necesarios para un despliegue en produccion.
- Proyecto con muy baja actividad publica (114 descargas, 0 likes): no hay comunidad que haya validado el artefacto de forma independiente.
- La fecha de actualizacion del repositorio (2026-12-25) coincide con la fecha de consulta; no hay historial que permita evaluar la estabilidad de versiones.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s
- Repositorio de archivo de modelos de Mobilint (carpeta del modelo): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv8s
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLOv8
