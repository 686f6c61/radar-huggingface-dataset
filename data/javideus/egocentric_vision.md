# JavideuS/egocentric_vision

## Resumen

`egocentric_vision` es un modelo de deteccion de objetos basado en RT-DETRv2-S (variante con backbone ResNet-18, 20,9 millones de parametros) y ajustado por el usuario JavideuS sobre el conjunto de datos EgoObjects de Meta AI. El modelo detecta objetos en imagenes con perspectiva en primera persona (egocentrica), cubriendo 638 categorias con una distribucion de cola larga marcada: 160 clases frecuentes, 50 comunes y 428 raras.

Su proposito es servir de motor de percepcion dentro del paquete ROS 2 `transformers_bridge`, de modo que un robot o dispositivo con camara pueda identificar objetos cotidianos desde su propio punto de vista. La relevancia practica radica en que los detectores preentrenados en COCO rinden practicamente cero sobre EgoObjects (el propio autor reporta ~0 mAP para la linea base COCO), por lo que un ajuste especifico sobre este dominio es imprescindible para cualquier aplicacion egocentrica real.

El checkpoint publicado es `round_rfs/best`, entrenado con repeat-factor sampling durante una epoca y con un mAP global de 0,092 sobre la validacion de EgoObjects. La licencia es CC BY-NC 4.0, heredada de las restricciones del dataset de origen, por lo que su uso queda limitado a investigacion y docencia no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2-S (`RTDetrV2ForObjectDetection`), detector transformer en tiempo real con backbone ResNet-18 |
| Parametros totales | 20.926.188 (~20,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada gestionada por el `AutoImageProcessor`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision sin componente textual) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors (libreria `transformers`, tamano del repo 0,1 GB) |
| Numero de clases | 638 categorias de EgoObjects |
| Modelo base | `PekingU/rtdetr_v2_r18vd` (Apache-2.0) |
| Pipeline | `object-detection` |
| Descargas / likes en el Hub | 22 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RT-DETRv2 en su variante S, un detector de objetos de tipo DETR (Detection Transformer) disenado para inferencia en tiempo real. A diferencia de los DETR clasicos, RT-DETRv2 elimina la necesidad de decodificacion NMS y utiliza un codificador hibrido con atencion eficiente y un decodificador con consultas de objeto aprendidas. El backbone es ResNet-18 (`rtdetr_v2_r18vd`), lo que explica el bajo numero de parametros (20,9 M) y su idoneidad para despliegue en dispositivos con recursos limitados.

El ajuste se realizo sobre EgoObjects, un dataset de Meta AI con imagenes en primera persona y anotaciones de instancias finas. El autor documenta cuatro rondas de entrenamiento: tres rondas iniciales con subconjuntos estratificados (`mini_frequent`, `mini_common`, `mini_rare`) y tasas de aprendizaje decrecientes (1e-4, 5e-5, 1e-5), seguidas de una ronda completa con dos configuraciones: entrenamiento estandar (8 epocas, lr 5e-5) y repeat-factor sampling (RFS, 3 epocas, lr 2e-5). El checkpoint publicado corresponde a la primera epoca de la ronda RFS, que obtuvo el mejor mAP global (0,092). No se documenta el numero total de tokens ni el uso de tecnicas de RLHF/DPO, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes con perspectiva egocentrica (camara en primera persona).
- Clasificacion en 638 categorias de EgoObjects, con especial atencion a clases de cola larga (428 clases raras).
- Inferencia en tiempo real gracias a la arquitectura RT-DETRv2 sin NMS.
- Integracion con el ecosistema `transformers` mediante `AutoModelForObjectDetection` y `AutoImageProcessor`.
- Pensado para su uso dentro de un nodo ROS 2 (`transformers_bridge`), lo que facilita su integracion en pipelines roboticos.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Robotica asistencial en primera persona: un robot domestico o de compania equipado con camara montada en cabeza o torso puede detectar objetos cotidianos (utensilios, alimentos, articulos de hogar) desde su propio punto de vista, usando el modelo como nodo de percepcion en ROS 2 mediante `transformers_bridge`.
- Gafas inteligentes y dispositivos vestibles: el modelo cabe en 0,1 GB de pesos y 20,9 M de parametros, lo que permite desplegarlo en hardware embebido con GPU integrada para reconocer objetos que el usuario tiene delante en tiempo real.
- Automatizacion de tareas de manipulacion: en un brazo robotico, la deteccion egocentrica permite localizar el objeto objetivo antes de planificar la trayectoria de agarre, aprovechando la perspectiva natural de la camara del robot.
- Investigacion en vision egocentrica: sirve como linea base reproducible para experimentos sobre cola larga y deteccion en primera persona, dado que el autor publica el codigo de entrenamiento y las tablas de resultados por ronda.
- Docencia y formacion: por su licencia no comercial y su tamano reducido, es adecuado para practicas de ajuste fino de detectores transformer y para explicar tecnicas como repeat-factor sampling en datasets desbalanceados.
- Analisis de imagenes de camaras corporales o de casco en entornos industriales: deteccion de herramientas y piezas desde la perspectiva del operario para auditoria o asistencia en tareas de montaje.
- Prototipado rapido de aplicaciones de realidad aumentada: superposicion de etiquetas sobre objetos detectados en el campo de vision del usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la validacion de EgoObjects (mAP):

| Checkpoint | Frequent (160) | Common (50) | Rare (428) | Overall mAP |
|---|---|---|---|---|
| COCO baseline | ~0 | ~0 | ~0 | ~0 |
| Round 1 — mini_frequent, lr=1e-4, 6 ep | 0,100 | 0,020 | 0,005 | ~0,060 |
| Round 2 — mini_common, lr=5e-5, 10 ep | 0,101 | 0,061 | 0,008 | 0,068 |
| Round 3 — mini_rare, lr=1e-5, 5 ep | 0,098 | 0,056 | 0,008 | 0,066 |
| Round full/best (ep1) — full train, lr=5e-5, 8 ep | 0,125 | 0,073 | 0,020 | 0,087 |
| Round full/last (ep8) — same run | 0,125 | 0,087 | 0,024 | 0,091 |
| Round rfs/best (ep1) — RFS, lr=2e-5, 3 ep | 0,125 | 0,094 | 0,024 | 0,092 |
| Round rfs/last (ep3) — same run | 0,123 | 0,090 | 0,023 | 0,090 |

El checkpoint publicado (`round_rfs/best`) alcanza 0,125 mAP en clases frecuentes, 0,094 en comunes y 0,024 en raras, con un global de 0,092. No se han publicado resultados de benchmarks adicionales (COCO, LVIS u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 20,9 M de parametros en precision fp32, los pesos ocupan aproximadamente 84 MB; con activaciones y buffers de inferencia, el consumo tipico se situa en torno a 0,5-1,5 GB de VRAM dependiendo de la resolucion de entrada.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente; se puede ejecutar en NVIDIA RTX 3060, RTX 4090, A100 o H100 sin problema, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos anos (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos, dado el bajo numero de parametros.
- Opciones de despliegue: `transformers` (via `AutoModelForObjectDetection`), exportacion a ONNX, TensorRT o integracion directa en ROS 2 mediante `transformers_bridge`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de deteccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; RT-DETRv2-S esta disenado para inferencia en tiempo real, pero no se aportan cifras concretas de FPS para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JavideuS/egocentric_vision` | 20,9 M | 638 | EgoObjects (egocentrico) | CC BY-NC 4.0 | Hugging Face |
| `PekingU/rtdetr_v2_r18vd` (base) | ~20 M | 80 (COCO) | COCO (generico) | Apache-2.0 | Hugging Face |
| Detector COCO generico (p. ej. DETR/RT-DETR COCO) | variable | 80 | COCO | variable | Hugging Face |

La comparativa directa con alternativas egocentricas especificas no esta disponible en la informacion proporcionada. Frente a su modelo base, `egocentric_vision` cambia el dominio (COCO generico a EgoObjects egocentrico) y amplia el numero de clases de 80 a 638, a costa de una licencia mas restrictiva (CC BY-NC 4.0 frente a Apache-2.0) y de un mAP absoluto bajo (0,092) condicionado por la dificultad del dataset y la presencia de 428 clases raras.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: el mAP global de 0,092 y el 0,024 en clases raras indican que el modelo es un punto de partida experimental, no un detector listo para produccion sin validacion adicional.
- Sesgo hacia clases frecuentes: el mAP de las 160 clases frecuentes (0,125) es aproximadamente cinco veces mayor que el de las 428 clases raras (0,024), reflejo de la distribucion de cola larga de EgoObjects.
- Dependencia del dominio: el ajuste sobre EgoObjects puede degradar el rendimiento en imagenes de perspectiva no egocentrica o en categorias fuera de las 638 clases del dataset.
- Restriccion de licencia: CC BY-NC 4.0 prohibe el uso comercial. Cualquier despliegue en producto o servicio con animo de lucro requiere una licencia alternativa o reentrenamiento con datos propios.
- Herencia del dataset: al derivar de EgoObjects (Meta AI, CC BY-NC 4.0), la restriccion no comercial es estructural y no puede relajarse mientras se mantenga el ajuste sobre esos datos.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos en objetos visualmente similares o con oclusiones parciales, especialmente en clases raras con pocos ejemplos de entrenamiento.
- Documentacion limitada: no se especifican resolucion de entrada, umbrales de confianza recomendados, ni metricas de latencia; el autor no publica resultados en benchmarks estandar como COCO.
- Modelo de vision sin capacidades linguisticas: no debe emplearse para tareas de texto, razonamiento ni dialogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JavideuS/egocentric_vision
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Repositorio de entrenamiento: https://github.com/JavideuS/egocentric_vision
- Commit de entrenamiento: https://github.com/JavideuS/egocentric_vision/tree/a054d732b87cf3854828ec4e4d7911f3e30ea32c
- Paquete ROS 2 `transformers_bridge`: https://github.com/JavideuS/transformers_bridge
- Dataset EgoObjects (Meta AI): https://ai.meta.com/datasets/egoobjects-dataset/
- Paper EgoObjects: https://arxiv.org/abs/2309.08816
- Paper RT-DETRv2: https://arxiv.org/abs/2407.17140
