# mobilint/YOLO26x_pose

## Resumen

YOLO26x_pose es un modelo de estimacion de pose (deteccion de keypoints) publicado por mobilint en Hugging Face, derivado del modelo Ultralytics/YOLO26 en su variante "x" (la mas grande de la familia). Se distribuye como un paquete cuantizado en formato MXQv7, pensado para ejecutarse en el runtime de mobilint (libreria `mobilint`, variante `asym-min16`) y en su hardware objetivo identificado por la etiqueta `aries-rb`.

El modelo resuelve la tarea de estimacion de pose humana sobre imagenes, prediciendo las coordenadas de los keypoints corporales. Su relevancia practica reside en que ofrece una version cuantizada y verificada del YOLO26x_pose original, con una evaluacion reproducible sobre COCO val2017 (5000 muestras) que reporta un mAP50-95 de 0,70228 y una retencion del 98,77 % respecto al modelo de referencia.

El repositorio es pequeno (0,1 GB) y contiene los pesos compilados en `aries-rb/`, con soporte para cuatro modos de ejecucion del core (`single`, `multi`, `global4`, `global8`). La licencia es AGPL-3.0, heredada del proyecto Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de keypoints (familia YOLO26, variante x), no disponible el detalle interno de capas |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; el fichero MXQ pesa 67.049.702 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 con variante `asym-min16` (cuantizacion asimetrica de 16 bits, segun la nomenclatura del autor) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); etiqueta `onnx` en los metadatos del repo |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada de Ultralytics/YOLO26 en su variante "x" para la tarea de estimacion de pose. La arquitectura subyacente es la de un detector YOLO de una sola etapa con cabeza de keypoints, aunque la model card no detalla el numero de capas, canales ni el esquema exacto de la cabeza de pose. El proceso de cuantizacion se realizo con el toolchain de mobilint (hash `2ce0bc8a4676`, release 1.5.1) y produce un artefacto MXQv7 de 67.049.702 bytes con SHA-256 `a8ff8f678d94e1ce27b583dcddc669849063b90431ef268328148518d984b597`.

No se proporcionan datos sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO no aplica al tratarse de vision). La unica informacion de evaluacion disponible indica que el modelo cuantizado se valido sobre COCO val2017 completo (5000 muestras) bajo el protocolo `coco/coco-keypoint-map@1`, obteniendo un mAP50-95 de 0,70228 y una retencion del 98,77 % respecto al modelo sin cuantizar. El esquema de inferencia compilado es `all`.

## Capacidades

- Estimacion de pose humana mediante deteccion de keypoints sobre imagenes.
- Ejecucion en cuatro modos de core: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o agrupacion en el hardware de mobilint.
- Inferencia cuantizada en formato MXQv7 optimizada para el runtime `mobilint`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades linguisticas.
- No dispone de tool calling, soporte de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision multimodal (captioning, VQA); su unica salida son keypoints.

## Casos de uso

- Analisis de movimiento deportivo: el modelo puede procesar fotogramas de video de atletas y extraer keypoints corporales para calcular angulos articulares y detectar compensaciones posturales, aprovechando su mAP50-95 de 0,70228 en COCO keypoints.
- Monitorizacion de ergonomia en puestos de trabajo: integrado en una camara fija, el modelo estima la postura del trabajador en tiempo real para alertar de posturas forzadas o prolongadas.
- Rehabilitacion fisioterapeutica: permite comparar la trayectoria de keypoints del paciente frente a una referencia para cuantificar la amplitud de movimiento en ejercicios guiados.
- Animacion y captura de movimiento de bajo coste: a partir de video monocular, los keypoints extraidos pueden alimentar rigs 2D o 3D en pipelines de animacion, sustituyendo sistemas de captura con marcadores.
- Control gestual e interaccion hombre-maquina: el modelo puede detectar poses de brazos y manos (dentro de los keypoints corporales de COCO) para activar comandos en interfaces sin contacto.
- Analisis de aforo y comportamiento en espacios publicos: combinado con un detector de personas, la estimacion de pose permite clasificar actividades (de pie, sentado, caminando) en estudios de flujo peatonal.
- Verificacion de seguridad industrial: deteccion de poses compatibles con caidas o situaciones de riesgo en entornos de planta, con la ventaja de ejecutarse en el hardware aries-rb de mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| COCO keypoints | mAP50-95 | 0,70228 | coco/val2017/all | 5000 |
| Retencion tras cuantizacion | mAP50-95 retention | 98,77 % | coco/val2017/all | 5000 |

Los datos provienen del release check 1.5.1 (run `20261205T091501Z-c4fea898`, toolchain `2ce0bc8a4676`). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ pesa 67 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer moderna (menos de 1 GB de memoria adicional para pesos).
- GPU recomendadas: el modelo esta compilado para el hardware `aries-rb` de mobilint; no se indica compatibilidad con GPUs NVIDIA/AMD estandar.
- Cabe en GPU consumer: si el runtime `mobilint` soporta el dispositivo, el tamano de pesos (67 MB) es compatible con cualquier GPU con al menos 1 GB de VRAM; no obstante, no se confirma soporte fuera del hardware objetivo.
- Opciones de despliegue: runtime `mobilint` (libreria `mobilint`), con los modos de core `single`, `multi`, `global4` y `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO26x_pose | no disponible (67 MB en MXQ) | no aplica | mAP50-95 0,70228 en COCO val2017 | AGPL-3.0 | Hugging Face (repo mobilint) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otros modelos de pose YOLO (p. ej. YOLOv8-pose, YOLO11-pose) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |

La comparativa se limita al modelo base declarado (Ultralytics/YOLO26) y a la familia YOLO-pose de Ultralytics; no se dispone de cifras de rendimiento de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribucion del modelo (incluido el modelo cuantizado) obliga a liberar el codigo fuente bajo la misma licencia; es un caveat importante para integracion en productos propietarios.
- El modelo esta compilado en formato MXQv7 y depende del runtime `mobilint`; no es directamente ejecutable con ONNX Runtime, TensorRT ni PyTorch sin un paso de conversion no documentado.
- La evaluacion se limita a COCO val2017 (5000 muestras) y al protocolo de keypoints de COCO; no hay datos de robustez en dominios distintos (iluminacion, oclusion, resolucion baja).
- No se documentan sesgos del modelo base ni del proceso de cuantizacion; al ser un derivado de YOLO26, hereda los sesgos del dataset COCO (predominancia de personas en poses y contextos de fotografias web).
- La cuantizacion `asym-min16` puede introducir perdidas de precision no cuantificadas en escenarios de oclusion severa; la retencion global del 98,77 % no garantiza el mismo comportamiento por subconjunto.
- No se especifican limitaciones de resolucion de entrada ni rango de tamanos de imagen soportados.
- El modelo no procesa texto ni audio; su uso queda restringido a vision por computador.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26x_pose
- Repositorio de artefactos de mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26x_pose
- Proyecto Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO26
