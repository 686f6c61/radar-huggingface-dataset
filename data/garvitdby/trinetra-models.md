# GarvItdby/trinetra-models

## Resumen

TriNetra models es un repositorio de modelos ONNX de deteccion de objetos publicado por el usuario GarvItdby, pensado como runtime de inferencia para TriNetra, una aplicacion de analitica de CCTV orientada a la privacidad. El paquete no contiene un unico modelo, sino un conjunto de siete ficheros: dos detectores YOLO11n ajustados respectivamente a armas y a fuego/humo, sus versiones en punto flotante de 32 bits, dos variantes del YOLO11n preentrenado en COCO sin pesos modificados, y un clasificador CNN de accidentes en imagen fija. Todos comparten el mismo formato de entrada (tensor float32 de 640x640 RGB normalizado 0..1 con letterboxing) salvo el clasificador, que recibe 250x250x3 en rango 0..255.

El interes practico del paquete es que empaqueta una cadena completa de vigilancia automatizada con modelos ligeros (YOLO11n, la variante nano, de unos 2,6 millones de parametros) exportados a ONNX, lo que permite ejecutarlos en CPU o en GPU sin depender de PyTorch ni de Ultralytics en tiempo de inferencia. El autor lo presenta explicitamente como soporte a la decision, no como sistema autonomo de alerta, y remite a un documento de metricas y modos de fallo en el repositorio del proyecto.

La relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, se creo el 18 de diciembre de 2026 y la model card no publica resultados de benchmarks. Las licencias son mixtas y parcialmente desconocidas, lo que condiciona seriamente su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos convolucional) en seis ficheros; CNN Keras pequena para `accident_cnn.onnx` |
| Parametros totales | no disponible (repositorio de 0,1 GB en total; YOLO11n estandar ronda los 2,6 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 y FP32; los ficheros FP16 conservan entradas y salidas en float32 |
| Idiomas soportados | no disponible (sin capacidades linguisticas) |
| Licencia | Mixta (`mixed-see-card`): pesos YOLO11n y derivados bajo AGPL-3.0; `accident_cnn.onnx` con licencia sin confirmar |
| Formato de pesos | ONNX |

Tabla de ficheros incluidos:

| Fichero | Funcion | Entrada | Salida | Licencia |
|---|---|---|---|---|
| `weapon_yolo11n_fp16.onnx` | YOLO11n: pistola, arma pesada, cuchillo (cuchillo poco fiable) | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,7,8400] | AGPL-3.0 |
| `fire_smoke_yolo11n_fp16.onnx` | YOLO11n: humo, fuego | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,6,8400] | AGPL-3.0 |
| `weapon_yolo11n.onnx` | Version FP32 del detector de armas | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,7,8400] | AGPL-3.0 |
| `fire_smoke_yolo11n.onnx` | Version FP32 del detector de fuego y humo | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,6,8400] | AGPL-3.0 |
| `yolo11n_coco_fp16.onnx` | YOLO11n preentrenado en COCO, pesos sin modificar | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,84,8400] | AGPL-3.0 |
| `yolo11n_coco.onnx` | Version FP32 del YOLO11n COCO | float32 [1,3,640,640] RGB 0..1, letterboxed | [1,84,8400] | AGPL-3.0 |
| `accident_cnn.onnx` | Clasificador experimental de accidentes en imagen fija | float32 [1,250,250,3] RGB 0..255 | [1,2] | Desconocida |

## Arquitectura y entrenamiento

Los seis detectores son YOLO11n de Ultralytics, una arquitectura de deteccion en una sola etapa basada en convoluciones. Los dos modelos de dominio (armas y fuego/humo) son ajustes finos sobre la variante nano de YOLO11 y comparten el mismo espacio de salida de 8.400 anclas: 7 canales en el caso de armas (cuatro de caja mas tres clases: pistola, arma pesada, cuchillo) y 6 canales en el de fuego y humo (cuatro de caja mas dos clases). El modelo COCO conserva los 84 canales habituales del formato YOLO (cuatro de caja mas ochenta clases).

Los datos de ajuste fino provienen de fuentes publicas documentadas: el conjunto `weapon-detection-m7qso` v16 de Roboflow Universe, bajo CC BY 4.0, para el detector de armas; y el conjunto D-Fire de Venancio et al. (2022), bajo CC0 1.0, para fuego y humo, con la salvedad de que algunas imagenes de origen conservan las condiciones de sus proveedores. No se documentan hiperparametros, numero de epocas, aumentos de datos ni estrategias de entrenamiento. El clasificador de accidentes se entreno a partir de un cuaderno publico de Kaggle sobre un conjunto de imagenes fijas, sin que se haya podido confirmar la licencia del resultado.

Los ficheros FP16 mantienen las entradas y salidas en float32, de modo que el flujo de preprocesado y postprocesado no cambia respecto a las versiones FP32. No se describe ninguna innovacion tecnica adicional. El repositorio publica sumas SHA-256 de los siete ficheros para verificar integridad.

## Capacidades

- Deteccion de objetos en imagen y en fotogramas de video en formato ONNX, con tres clases de arma (pistola, arma pesada, cuchillo) y dos de fuego/humo.
- Deteccion generica de las ochenta clases de COCO mediante el modelo preentrenado sin modificar, pensado para la funcionalidad "Guarded Object" de TriNetra.
- Clasificacion binaria experimental de imagenes fijas como accidente o no accidente.
- Inferencia con una unica forma de entrada fija: 640x640 con letterboxing para los detectores y 250x250 sin redimension documentada para el CNN.
- Ejecucion sin dependencia de PyTorch en tiempo de inferencia, al distribuirse unicamente en ONNX.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidad de agentes, soporte multilingue ni procesamiento de audio. No es un modelo de lenguaje.

## Casos de uso

- Vigilancia de CCTV con deteccion de armas: los fotogramas se redimensionan a 640x640 con letterboxing y se pasan por `weapon_yolo11n_fp16.onnx`; la salida [1,7,8400] se decodifica con NMS para generar alertas de soporte a la decision que un operador humano revisa.
- Deteccion temprana de incendios en camaras fijas: `fire_smoke_yolo11n_fp16.onnx` detecta humo antes que llama, lo que permite activar un protocolo de verificacion en planta.
- Seguimiento de objetos custodiados ("Guarded Object"): `yolo11n_coco_fp16.onnx` aporta las ochenta clases de COCO sin reentrenamiento, util para comprobar si un objeto vigilado permanece en su zona.
- Triaje de imagenes de accidentes: `accident_cnn.onnx` actua como primer filtro sobre capturas fijas para priorizar la revision manual, con la advertencia de que es experimental y su licencia no esta confirmada.
- Despliegue en dispositivos de borde: al ser ONNX y con pesos FP16, los modelos se pueden ejecutar en CPU mediante ONNX Runtime o en mini-PC y Jetson, sin necesidad de GPU dedicada.
- Integracion en pipelines multiplataforma: la misma sesion ONNX Runtime sirve en Windows, Linux o navegador (via ONNX Runtime Web), lo que facilita compartir el modelo entre servidor y cliente.
- Analisis forense posterior a un incidente: procesado por lotes de grabaciones archivadas para localizar fotogramas con fuego, humo o armas y reducir el material a revisar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las metricas medidas y los modos de fallo se encuentran en `docs/metrics.md` del repositorio del proyecto, documento que no forma parte de la informacion proporcionada. Como unica indicacion cualitativa, el autor senala que la deteccion de cuchillo es poco fiable.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del repositorio (0,1 GB para siete ficheros) y la arquitectura YOLO11n, la huella de inferencia es del orden de decenas de megabytes en FP16, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible. Cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT) es suficiente; no se especifican modelos concretos.
- GPU de consumo: por el tamano de los pesos, es esperable que quepa en practicamente cualquier GPU de consumo, y tambien en CPU, aunque el autor no publica requisitos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML), y por el formato de los ficheros, cualquier runtime compatible con ONNX. No se distribuyen pesos GGUF ni safetensors, por lo que llama.cpp y Ollama no aplican.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriNetra models (YOLO11n ajustado) | no disponible (YOLO11n) | no aplica | no disponible | Mixta: AGPL-3.0 y desconocida | ONNX, 0 descargas |
| YOLO11n oficial de Ultralytics | no disponible en esta ficha | no aplica | metricas publicadas por Ultralytics, no incluidas aqui | AGPL-3.0 | PyTorch y exportaciones ONNX |
| D-Fire baselines (Venancio et al. 2022) | no disponible | no aplica | publicados en el articulo, no incluidos aqui | CC0 1.0 (datos) | Repositorio academico |

Los dos detectores ajustados son, en esencia, derivados de YOLO11n oficial, por lo que la comparativa relevante es frente al modelo base de Ultralytics y frente a los baselines del conjunto D-Fire. No se dispone de datos numericos para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia es mixta: los pesos derivados de YOLO11 estan bajo AGPL-3.0, lo que obliga a liberar el codigo de las aplicaciones en red que los usen; `accident_cnn.onnx` tiene licencia sin confirmar y el autor recomienda no reutilizarlo fuera de TriNetra.
- El propio autor califica el uso como soporte a la decision; no debe emplearse como sistema autonomo de alerta ni de seguridad.
- La deteccion de cuchillo esta declarada como poco fiable.
- El clasificador de accidentes es experimental, se entreno con un cuaderno de Kaggle y no tiene metricas publicadas en la informacion disponible.
- No se publican benchmarks ni metricas en la model card; las metricas remitidas a `docs/metrics.md` no se han podido verificar.
- Todos los detectores tienen una forma de entrada fija (640x640 con letterboxing) y el CNN 250x250, lo que limita el uso con resoluciones o relaciones de aspecto muy distintas sin preprocesado.
- Algunas imagenes de origen del conjunto D-Fire conservan las condiciones de sus proveedores, lo que puede afectar al uso comercial de los datos subyacentes.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en deteccion: no hay tasas de error publicadas.
- Repositorio sin traccion (0 descargas, 0 likes) y con documentacion limitada a la model card, lo que reduce la confianza en su mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/GarvItdby/trinetra-models
- Modelo base YOLO11 de Ultralytics: repositorio y documentacion de Ultralytics (no se proporciona URL concreta en la informacion disponible)
- Conjunto D-Fire: Venancio et al. 2022, publicado en un repositorio de datos (no se proporciona URL concreta en la informacion disponible)
- Conjunto de armas: Roboflow Universe, proyecto `weapon-detection-m7qso`, version 16 (no se proporciona URL concreta en la informacion disponible)
- Documento de metricas del proyecto: `docs/metrics.md` en el repositorio del proyecto TriNetra (repositorio no identificado en la informacion disponible)
