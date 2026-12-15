# mobilint/NanoDet_RepVGG_A0_416

## Resumen

NanoDet_RepVGG_A0_416 es un modelo de deteccion de objetos en imagenes publicado por mobilint, derivado del proyecto upstream NanoDet de RangiLyu y empaquetado en formato MXQ para su uso con el toolchain y las aceleradoras NPU de mobilint (referidas como "aries-rb"). El modelo combina la arquitectura ligera NanoDet con un backbone RepVGG-A0 y una resolucion de entrada de 416x416, orientado a inferencia de deteccion en tiempo real con coste computacional reducido.

La publicacion en Hugging Face no contiene pesos en el formato habitual (safetensors o GGUF) sino un contenedor MXQv7 de aproximadamente 7,75 MB, generado y verificado por el pipeline de release de mobilint. La model card reporta un unico resultado de evaluacion: mAP50-95 de 0,25522 sobre COCO val2017 (5000 muestras), con una retencion del 99,04 % respecto al modelo de referencia.

Su relevancia es acotada pero concreta: es un artefacto de despliegue para el ecosistema de hardware de mobilint, no un modelo generalista. Resulta util para desarrolladores que trabajen con esas NPU o que necesiten una referencia de deteccion compacta con licencia Apache-2.0, pero no para quien busque un detector de proposito general en PyTorch/ONNX estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanoDet con backbone RepVGG-A0, entrada 416x416 (anchor-free, head ligera) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el artefacto es MXQv7; se mencionan modos de core `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (contenedor propietario de mobilint); el tag de la repo indica tambien `onnx` |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos anchor-free de una sola etapa disenado para inferencia en dispositivos con recursos limitados. En esta variante el backbone es RepVGG-A0, una red convolucional reparametrizable que en inferencia se pliega en una estructura de convoluciones 3x3 secuenciales, lo que reduce el coste de ejecucion. La cabeza de deteccion de NanoDet distribuye la prediccion de cajas y clases sobre multiples niveles de la piramide de caracteristicas con una head ligera (tipicamente convoluciones separables en profundidad), y la asignacion de objetivos se realiza sin anchors.

La model card no documenta el proceso de entrenamiento: no indica numero de tokens (no aplica), composicion de datos, epocas, aumento de datos ni si hubo destilacion desde un modelo mayor. Tampoco detalla si el artefacto MXQ se genero a partir de los pesos originales de NanoDet o de un reentrenamiento propio de mobilint. La unica informacion de evaluacion es la del release check 1.5.1 (run `20261205T091500Z-b991c368`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras, que reporta mAP50-95 = 0,25522 y una retencion del 99,04 % frente a la referencia, lo que sugiere que la compilacion a MXQ introduce una perdida de precision inferior al 1 %.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes y clases) sobre las 80 categorias de COCO.
- Inferencia anchor-free de una sola etapa, adecuada para escenarios de baja latencia.
- Entrada fija de 416x416 pixeles.
- Ejecucion sobre el runtime y las NPU de mobilint (modos de core `single`, `multi`, `global4`, `global8`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje: es exclusivamente un detector visual.
- No se documentan capacidades de segmentacion, pose, OCR ni clasificacion fine-grained.

## Casos de uso

- Deteccion en dispositivos edge con NPU de mobilint: el modelo esta compilado en MXQv7 para el runtime de mobilint, por lo que su uso natural es la inferencia embebida en camaras, robots o equipos industriales con esas aceleradoras, donde el bajo coste de computo de NanoDet permite procesar video en tiempo real.
- Conteo y localizacion de personas u objetos en aplicaciones de aforo: con entrada 416x416 y una head ligera, el modelo puede ejecutarse a alta frecuencia sobre frames de camara para contar personas o vehiculos en escenas controladas.
- Automatizacion de inspeccion visual en linea de produccion: deteccion de piezas o defectos macroscopicos en cinta transportadora, aprovechando la licencia Apache-2.0 para integrarlo en productos comerciales.
- Preprocesado para pipelines de analitica de video: usar el detector como primera etapa que recorta regiones de interes para un clasificador posterior, reduciendo el coste total frente a ejecutar un modelo grande sobre el frame completo.
- Prototipado de sistemas de vigilancia o seguridad perimetral: deteccion de intrusiones en zonas delimitadas mediante post-procesado de las cajas devueltas.
- Robotica movil y drones de bajo consumo: deteccion de obstaculos o marcadores visuales en plataformas con presupuesto energetico ajustado, donde un backbone RepVGG-A0 reparametrizado minimiza las operaciones en inferencia.
- Evaluacion comparativa de toolchains de compilacion: como artefacto de referencia con hash y metricas de retencion publicadas, sirve para validar que un despliegue en NPU de mobilint reproduce el rendimiento esperado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 | 0,25522 | COCO val2017 (5000 muestras) | Release check 1.5.1, protocolo `coco/coco-bbox-map@1` |
| Retencion mAP50-95 | 99,04 % | COCO val2017 | Respecto a la referencia previa a la compilacion MXQ |

No se han publicado en la informacion disponible resultados de mAP50, mAP75, latencia, throughput ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explicita; el artefacto MXQv7 ocupa 7.748.608 bytes (aproximadamente 7,4 MiB), por lo que la huella de memoria del modelo es muy reducida.
- GPU recomendadas: no aplica para el artefacto MXQ, que esta pensado para las NPU de mobilint (aries-rb). No se documenta ejecucion en GPU NVIDIA.
- GPU consumer: no se indica compatibilidad con GPU consumer; el formato MXQv7 no es estandar y requiere el runtime de mobilint.
- Opciones de despliegue: runtime de mobilint con soporte MXQv7 y modos de core `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mAP COCO | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NanoDet_RepVGG_A0_416 (mobilint) | no disponible | 416x416 | 0,25522 (mAP50-95) | Apache-2.0 | MXQv7, Hugging Face |
| NanoDet-Plus (upstream RangiLyu) | no disponible en esta ficha | variable | no disponible en esta ficha | Apache-2.0 | PyTorch/ONNX, GitHub |
| YOLOv5n | no disponible en esta ficha | 640x640 | no disponible en esta ficha | GPL-3.0 (uso comercial restringido) | PyTorch/ONNX, Ultralytics |
| YOLOX-Nano | no disponible en esta ficha | 416x416 | no disponible en esta ficha | Apache-2.0 | PyTorch/ONNX, GitHub |

La comparativa se limita a senalar alternativas de la misma categoria (detectores ligeros anchor-free o de una etapa); no se dispone de sus metricas en la informacion proporcionada para una comparacion numerica rigurosa.

## Limitaciones y advertencias

- El artefacto esta en formato MXQv7, propietario de mobilint; sin el runtime y el hardware compatibles no es directamente utilizable. El tag `onnx` de la repo no garantiza que se publiquen pesos ONNX estandar.
- La model card no documenta el dataset de entrenamiento ni el proceso de obtencion de los pesos, por lo que no se puede verificar la procedencia exacta respecto al NanoDet original.
- El rendimiento reportado (mAP50-95 = 0,255) es bajo en terminos absolutos para deteccion general; es coherente con un modelo muy compacto, pero limita su uso a escenarios con objetos bien visibles y sin requisitos de precision alta.
- Riesgo de sesgos heredados del conjunto COCO (desequilibrio de clases, sesgos de dominio y de representacion de personas); no se documenta ninguna mitigacion.
- No hay informacion sobre robustez frente a condiciones adversas (iluminacion, oclusion, resolucion baja) ni sobre calibracion de confianza.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del proyecto upstream NanoDet y de los pesos originales antes de redistribuir.
- No se publican latencias ni throughput, por lo que no se puede estimar el rendimiento en produccion sin medirlo en el hardware objetivo.
- El modelo no realiza ninguna tarea mas alla de deteccion de cajas; no debe esperarse clasificacion fina, segmentacion ni descripcion textual.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_RepVGG_A0_416
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_RepVGG_A0_416
- Proyecto upstream NanoDet: https://github.com/RangiLyu/nanodet
