# manateelazycat/YOLO26-AIPod

## Resumen

YOLO26-AIPod es un paquete de despliegue de la familia completa de modelos de visión Ultralytics YOLO26 (25 variantes oficiales) empaquetado por el autor manateelazycat para su uso en el dispositivo NVIDIA Jetson AGX Thor (T5000, arquitectura `sm_110`). No se trata de un modelo de lenguaje, sino de un conjunto de modelos de visión por computador para tareas de detección de objetos, segmentación de instancias, estimación de pose, detección con cajas rotadas y clasificación de imágenes.

El repositorio distribuye los modelos en formato ONNX junto con un `metadata.json` por variante, y el servicio construye en el propio dispositivo un motor TensorRT 10.16 en precisión FP16 con CUDA Graph, con caché persistente del `.engine` (45-120 segundos en el primer arranque y aproximadamente 1,4 segundos en cargas en caliente). El paquete expone una API HTTP en el puerto 18526 con endpoints de predicción, anotación de imagen, salud y métricas Prometheus.

Su relevancia radica en que cubre las cinco tareas de visión de YOLO26 con selección de tamaño (n/s/m/l/x), tamaño de lote (1/4/8) y proveedor de descarga (ModelScope o Hugging Face) mediante parámetros de despliegue, orientado a escenarios de borde con aceleración TensorRT en Jetson Thor. No hay información sobre licencia, idiomas ni parámetros totales en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion/segmentacion/pose/clasificacion de la familia Ultralytics YOLO26 (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640x640, 1024x1024 o 224x224 segun tarea) |
| Tipos de cuantizacion | FP16 (TensorRT 10.16); no se documentan otras precisiones |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx` + `metadata.json`); motor TensorRT `.engine` generado en dispositivo |

## Arquitectura y entrenamiento

Los modelos son las variantes oficiales de Ultralytics YOLO26 en cinco tareas: `detect` (deteccion de objetos 640x640 sobre las 80 clases de COCO, con salida extremo a extremo sin NMS), `seg` (segmentacion de instancias 640x640 con cajas y poligonos), `pose` (estimacion de pose 640x640 con 17 puntos clave de COCO), `obb` (deteccion con cajas orientadas 1024x1024 sobre las 15 clases de DOTA v1, con salida `xywhr` y coordenadas de las cuatro esquinas) y `cls` (clasificacion de imagenes 224x224 sobre las 1000 clases de ImageNet con Top-K). Cada tarea ofrece cinco tamanos: `n` (Nano), `s` (Small, por defecto), `m` (Medium), `l` (Large) y `x` (Extra-Large).

El repositorio no documenta el proceso de entrenamiento (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento, RLHF/DPO u otras). La innovacion tecnica del paquete es de despliegue: compilacion a TensorRT 10.16 en FP16 con CUDA Graph, inyeccion sincronizada de TensorRT Optimization Profile segun `maxBatch` y presupuesto de memoria de video, y cache persistente del motor compilado para reducir el tiempo de arranque en caliente a aproximadamente 1,4 segundos. El autor referencia una comparativa de consistencia numerica FP16 y una matriz de memoria de video en frio en `docs/THOR_BENCHMARK_AND_NSIGHT.md`.

## Capacidades

- Deteccion de objetos en 640x640 sobre COCO 80 clases con salida extremo a extremo sin NMS.
- Segmentacion de instancias 640x640 con cajas delimitadoras y contornos poligonales.
- Estimacion de pose 640x640 con 17 puntos clave de COCO.
- Deteccion con cajas orientadas 1024x1024 sobre DOTA v1 (15 clases), con salida `xywhr` y coordenadas de las cuatro esquinas.
- Clasificacion de imagenes 224x224 sobre ImageNet 1000 clases con Top-K configurable.
- Seleccion de tamano de modelo (n/s/m/l/x) y de lote maximo (1/4/8) en el despliegue.
- API HTTP con endpoints `/v1/predict`, `/v1/predict/raw` y `/v1/predict/annotate` (imagen JPEG anotada), ademas de `/health`, `/ready`, `/v1/models` y `/metrics` (Prometheus).
- Pagina web interactiva minima para arrastrar imagenes, visualizar resultados y ajustar el umbral de confianza.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de vision puro.

## Casos de uso

- **Vigilancia y conteo de personas en borde**: desplegando la variante `detect` en un Jetson AGX Thor con lote 4 u 8, el servicio procesa fotogramas de camaras IP y devuelve cajas con umbral de confianza ajustable, sin necesidad de NMS por la salida extremo a extremo.
- **Analisis de escenas para robos o drones**: con `seg` se obtienen mascaras poligonales de objetos para planificacion de trayectorias o calculo de areas ocupadas, usando la imagen anotada de `/v1/predict/annotate` para inspeccion humana.
- **Monitorizacion de postura en entornos industriales o deportivos**: la variante `pose` con 17 puntos clave permite detectar posturas ergonomicas o gestos en tiempo real sobre el dispositivo, con el perfil de lote configurable segun el numero de camaras.
- **Deteccion aerea y de satelite**: la variante `obb` a 1024x1024 sobre las 15 clases de DOTA v1 sirve para localizar barcos, vehiculos o aviones con cajas orientadas y coordenadas de las cuatro esquinas, util en pipelines de teledeteccion.
- **Clasificacion rapida de imagenes en la frontera**: la variante `cls` a 224x224 con Top-K devuelve las clases mas probables de ImageNet para filtrado previo o enrutado de imagenes antes de un analisis mas costoso.
- **Servicio de inferencia local con observabilidad**: el endpoint `/metrics` con contadores `aipod:requests_total` y `aipod:work_total` permite integrar el servicio en un stack Prometheus/Grafana para monitorizar latencia y carga en produccion.
- **Prototipado rapido con interfaz web**: la pagina de test integrada en `GET /` permite validar umbrales de confianza y visualizar resultados sin escribir cliente, util para pruebas de campo.

## Benchmarks y rendimiento

El autor remite a `docs/THOR_BENCHMARK_AND_NSIGHT.md` para la matriz completa de 25 modelos, la consistencia numerica FP16, la memoria de video en frio y el perfilado con Nsight Systems (`nsys`). En la informacion disponible no se incluyen cifras concretas de mAP, latencia ni throughput.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson AGX Thor (T5000, `sm_110`), con TensorRT 10.16 y CUDA Graph. No se documenta soporte para otras GPU.
- Memoria de video: no se publican cifras por variante en la informacion disponible; el despliegue aplica un presupuesto de memoria de video segun `maxBatch` (1, 4 u 8).
- No cabe en GPU de consumo (RTX 4090, etc.) segun la documentacion, que solo menciona Jetson AGX Thor.
- Opciones de despliegue: servicio propio en el puerto 18526 con API HTTP; compilacion a TensorRT en el dispositivo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponible. Se indica un tiempo de compilacion del motor de 45-120 segundos en el primer arranque y aproximadamente 1,4 segundos de carga en caliente.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-AIPod (este) | Deteccion, segmentacion, pose, OBB, clasificacion | no disponible | 640x640 / 1024x1024 / 224x224 | no disponible | Hugging Face (ONNX) |
| Ultralytics YOLO26 oficial | Las mismas cinco tareas | no disponible | Las mismas resoluciones | no disponible en esta ficha | Repositorio Ultralytics |
| Otras variantes YOLO (p. ej. YOLOv8/YOLO11) | Deteccion, segmentacion, pose, clasificacion | no disponible | 640x640 / 224x224 | no disponible en esta ficha | Multiples repositorios |

No se dispone de datos de rendimiento (mAP, latencia) para establecer una comparativa cuantitativa con alternativas. La diferencia principal de este paquete frente a los modelos YOLO26 oficiales es el empaquetado para Jetson AGX Thor con TensorRT FP16, CUDA Graph y API HTTP lista para produccion.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- Solo se documenta despliegue en NVIDIA Jetson AGX Thor (`sm_110`); no hay informacion sobre compatibilidad con otras GPU o CPU.
- La licencia no esta declarada en la ficha de Hugging Face; antes de uso comercial es necesario verificar la licencia de los modelos YOLO26 subyacentes de Ultralytics y la del propio paquete.
- No se publican cifras de precision (mAP) ni de memoria de video por variante en la informacion disponible.
- El primer arranque requiere compilar el motor TensorRT (45-120 segundos), lo que introduce una latencia inicial no despreciable.
- La salida extremo a extremo sin NMS de la tarea `detect` puede afectar a la precision en escenas muy densas; no se documenta comportamiento en ese caso.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.
- No se documentan sesgos conocidos ni tasas de error por clase.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/YOLO26-AIPod
- Documento de benchmarks y perfilado citado en la model card: `docs/THOR_BENCHMARK_AND_NSIGHT.md` (ruta relativa dentro del repositorio; no se proporciona URL absoluta)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
