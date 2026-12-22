# APLUX-Pandora/OBT-Hand3D

## Resumen

OBT-Hand3D es un modelo de estimación de pose de mano que predice 21 puntos clave en 2D (píxel) y 3D métrico relativo a la muñeca a partir de una imagen. Lo desarrolla APLUX-Pandora como un fine-tuning de `Yurup/open-body-tracker`, orientado específicamente a la ejecución en NPU de Qualcomm mediante el SDK propietario Pandora y el formato de pesos AIDEM.

El modelo no es un LLM ni un modelo multimodal generativo: es un estimador de pose especializado en manos, empaquetado para despliegue en SoC Qualcomm (QCS8550, QCS9075, QCS8625 y QCS8275) con cuantización `w8a16` y soporte opcional de encadenamiento con un detector `YOLOv8s-Pose` (`w8a8`) para estimación multi-mano. Su relevancia radica en ofrecer inferencia en dispositivo (on-device) con latencias de milisegundos en NPU, algo útil para aplicaciones de interacción, realidad aumentada o control por gestos sin depender de la nube.

El repositorio ocupa aproximadamente 0,1 GB e incluye los ficheros compartidos y las carpetas por target de dispositivo. La información pública disponible es escasa: no se detallan parámetros, arquitectura interna ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de estimación de pose de mano basado en `Yurup/open-body-tracker`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | `w8a16` (precisión usada en los ejemplos del SDK); el detector opcional `YOLOv8s-Pose` usa `w8a8` |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | `aplux-pandora-model-adaptations` (licencia "other"); los pesos y la arquitectura originales conservan Apache-2.0 |
| Formato de pesos | AIDEM (formato propio cargado por el SDK Pandora); carpetas por target QNN (`qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248`, `qcs8275_qnn248`) |
| Salida | 21 keypoints 2D (píxel), 21 keypoints 3D métricos relativos a la muñeca y scores por punto |
| Entrada | imagen BGR/RGB y, opcionalmente, bounding boxes y lado (`left`/`right`) |
| Hardware objetivo | NPU Qualcomm (QCS8550, QCS9075, QCS8625, QCS8275) con Aidlux LMS |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Se indica únicamente que el modelo deriva de `Yurup/open-body-tracker` mediante fine-tuning y que su pipeline es `image-to-3d`. La tarea concreta es la regresión de 21 keypoints de mano en 2D y 3D métrico relativo a la muñeca, con scores de confianza por punto.

No se especifican el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO (no aplicables en un modelo de visión de este tipo). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El empaquetado AIDEM y la compilación por target QNN son los elementos diferenciales de despliegue, no de arquitectura del modelo en sí.

## Capacidades

- Estimación de pose de mano con 21 keypoints en 2D (coordenadas en píxel) y en 3D métrico relativo a la muñeca.
- Predicción de scores de confianza por punto clave.
- Modo de mano única con indicación explícita de lado (`side="right"` o `"left"`).
- Modo batch con bounding boxes y lados, apto para múltiples manos en una misma imagen.
- Encadenamiento opcional con `YOLOv8s-Pose` (`w8a8`) para detección de personas y extracción automática de cajas de mano mediante `hand_boxes_from_pose`.
- Inferencia en NPU Qualcomm con latencia reportada en milisegundos (campo `inference_ms` en la respuesta).
- Integración mediante SDK Python (`pandora_obt_hand3d`) y demo web.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingües.

## Casos de uso

- Control por gestos en dispositivos embebidos: el modelo estima la pose 3D de la mano en NPU con latencia de milisegundos, lo que permite mapear gestos a comandos en interfaces de realidad aumentada o paneles táctiles virtuales sin enviar vídeo a la nube.
- Seguimiento de manos en tiempo real en cámaras industriales: con el modo batch y cajas proporcionadas por `YOLOv8s-Pose`, se pueden monitorizar operarios que manipulan piezas y verificar posturas o agarres.
- Rehabilitación y análisis clínico de movilidad: los 21 keypoints 3D métricos relativos a la muñeca permiten medir rangos de movimiento articular en sesiones grabadas o en directo sobre hardware Qualcomm de bajo consumo.
- Interacción en quioscos y terminales de autoservicio: el modelo se ejecuta localmente en el SoC del terminal (QCS8550 o similar), evitando problemas de privacidad y latencia de red al procesar la imagen de la mano en el propio dispositivo.
- Robótica de manipulación: la pose 3D de la mano sirve como señal de teleoperación o para imitar agarres humanos en brazos robóticos, aprovechando la salida métrica relativa a la muñeca.
- Animación y captura de movimiento de bajo coste: con una sola cámara y el modelo en NPU se obtienen esqueletos de mano para avatares o prototipos de animación en tiempo real.
- Sistemas de accesibilidad: reconocimiento de gestos manuales para personas con dificultades de habla en dispositivos empotrados con Qualcomm, con procesamiento local y sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo está diseñado para ejecutarse en NPU de Qualcomm, no en GPU convencional; los targets soportados son QCS8550, QCS9075, QCS8625 y QCS8275 (carpetas `qcs8550_qnn248`, `qcs9075_qnn248`, `qcs8625_qnn248` y `qcs8275_qnn248`).
- Requiere Aidlux LMS en el dispositivo (`sudo lms check` debe devolver verdadero); no es necesaria una instalación separada de QNN.
- Precisión de ejecución: `w8a16` para OBT-Hand3D y `w8a8` para el detector opcional `YOLOv8s-Pose`.
- No se indica VRAM ni memoria necesaria; el tamaño del repositorio es de 0,1 GB, lo que da una cota superior del espacio en disco de los pesos.
- No cabe en GPU de consumo en el sentido habitual: la carga se realiza a través del SDK Pandora sobre la NPU del SoC, no mediante vLLM, llama.cpp, Ollama ni TGI.
- Latencia: el SDK expone `res.inference_ms`, pero no se publican cifras concretas en la información disponible.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBT-Hand3D | Estimación de pose de mano 2D/3D en NPU Qualcomm | no disponible | no aplica | `aplux-pandora-model-adaptations` (base Apache-2.0) | Hugging Face y GitHub de APLUX-Pandora |
| `Yurup/open-body-tracker` (modelo base) | Seguimiento corporal | no disponible | no aplica | no disponible | Hugging Face |
| `APLUX-Pandora/YOLOv8-Pose` | Detección de pose corporal (complementario) | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. La comparación con alternativas de estimación de pose de mano en GPU (por ejemplo, modelos de la familia MediaPipe Hands o similares) no está disponible en la documentación consultada.

## Limitaciones y advertencias

- La documentación pública es muy escasa: no hay información sobre arquitectura, parámetros, dataset de entrenamiento ni evaluación, lo que dificulta valorar su precisión frente a alternativas.
- El modelo está atado al ecosistema Pandora y al formato AIDEM: requiere el SDK `pandora_obt_hand3d` y hardware Qualcomm con Aidlux LMS, por lo que no es portable a GPU o CPU convencionales sin trabajo adicional.
- La licencia `aplux-pandora-model-adaptations` es de tipo "other" y el acuerdo Pandora se aplica a las contribuciones que APLUX puede licenciar; es necesario revisar `LICENSES/Pandora-Model-SDK.en.txt` y `NOTICE` antes de uso comercial.
- Los pesos y la arquitectura originales conservan Apache-2.0, pero las adaptaciones de APLUX quedan bajo la licencia propia; conviene verificar la compatibilidad en productos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la grabación de demo está reservada para una publicación posterior: no hay evidencia pública de uso en producción.
- Al ser un estimador de pose, la precisión depende de la calidad de la imagen, la oclusión y la resolución; no se documentan umbrales de confianza recomendados ni tasas de fallo.
- La salida 3D es métrica relativa a la muñeca, no absoluta en el sistema de coordenadas de la cámara; para aplicaciones que requieran profundidad absoluta habrá que combinar con otra fuente.
- No se especifican sesgos conocidos ni riesgos de alucinación (no aplica en el sentido de un LLM), pero tampoco se documenta el sesgo del dataset de entrenamiento en cuanto a tonos de piel, iluminación o tipos de mano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/OBT-Hand3D
- Repositorio GitHub del demo y SDK: https://github.com/APLUX-Pandora/OBT-Hand3D
- Modelo base: https://github.com/yuru-lab/open-body-tracker
- Modelo base en Hugging Face: https://huggingface.co/Yurup/open-body-tracker
- Detector complementario YOLOv8s-Pose: https://huggingface.co/APLUX-Pandora/YOLOv8-Pose
- API Python del SDK: https://github.com/APLUX-Pandora/OBT-Hand3D/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/OBT-Hand3D/blob/main/examples/README.md
- Licencia Pandora: https://huggingface.co/APLUX-Pandora/OBT-Hand3D/blob/main/LICENSES/Pandora-Model-SDK.en.txt
