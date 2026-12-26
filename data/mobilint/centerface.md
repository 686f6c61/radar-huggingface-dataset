# mobilint/CenterFace

## Resumen
CenterFace es un modelo de deteccion de rostros publicado por Mobilint en Hugging Face bajo el identificador `mobilint/CenterFace`. Se trata de un detector facial derivado del proyecto de codigo abierto Star-Clouds/CenterFace, empaquetado y verificado por Mobilint para su ejecucion en su toolchain propietaria con formato MXQ. El modelo resuelve la tarea de localizacion de caras en imagenes, con evaluacion publicada sobre el conjunto WiderFace en su subconjunto `hard`.

La ficha resultante es inusual porque el artefacto distribuido en Hugging Face no es un checkpoint en safetensors ni GGUF, sino un binario MXQv7 de 3,20 MB (3.200.375 bytes, SHA-256 `b6c8cba3b7e5539ffb515fce0f339931385c889335cdd3f1d39e36666babbfca`). El pipeline declarado es `object-detection`, la licencia es MIT y la libreria asociada es `mobilint`. La relevancia actual reside en que el modelo forma parte de un catalogo de modelos compilados para hardware y runtime de Mobilint, con evaluacion reproducible documentada mediante hashes de anotaciones y de la lista de muestras.

No hay informacion sobre la arquitectura interna, el numero de parametros, la longitud de contexto ni los idiomas del modelo, ya que se trata de un modelo de vision para deteccion de objetos y no de un modelo de lenguaje. La model card solo documenta el origen del modelo, el modo de compilacion, el resultado de evaluacion y los metadatos del release check.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de objetos para vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de vision) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato compilado MXQv7 |
| Idiomas soportados | no disponible (no aplica: modelo de vision) |
| Licencia | MIT |
| Formato de pesos | MXQ (MXQv7), requisito de la libreria `mobilint`; no incluye safetensors ni GGUF |
| Tarea (pipeline) | object-detection (face-detection) |
| Tamano del artefacto | 3.200.375 bytes (~3,20 MB) |
| SHA-256 | `b6c8cba3b7e5539ffb515fce0f339931385c889335cdd3f1d39e36666babbfca` |
| Modos de compilacion soportados | `single`, `multi`, `global4`, `global8` |
| Versiones de release check | 1.5.1; run `20261205T091459Z-0b7b7e5d`; toolchain `2ce0bc8a4676` |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura del modelo. Indica que CenterFace procede del repositorio Star-Clouds/CenterFace y que el artefacto disponible en Hugging Face es un MXQ generado por el release check de Mobilint, con los modos de compilacion `single`, `multi`, `global4` y `global8`. El campo `compile.inference_scheme` del JSON de metadatos tiene valor `all`. No se proporciona informacion sobre tipo de red, backbone, datos de entrenamiento, numero de tokens, uso de tecnicas como DPO o RLHF ni innovaciones tecnicas concretas.

La unica informacion detallada sobre el proceso es la relativa a evaluacion y trazabilidad: el modelo se evaluo sobre WiderFace con 3226 muestras (`widerface/val/all-3226`), con el protocolo `widerface/widerface-hard-ap@1`, y se documentan hashes de anotaciones (`b44173635d44fa93cae64ca09c1661ce3f52b82360c1a92c461b64db1e1b7f80`) y de la lista de muestras (`0ce7f38ea923e6a979046aaf9b36bfaa722351c4624c8a5cb3e6db91ffa8a9a8`). El campo `retention_percent` documenta una retencion del 99,2776 % en `hard_ap` respecto a la referencia del release check.

## Capacidades
- Deteccion de rostros en imagenes (tarea principal `face-detection`, pipeline `object-detection`).
- Ejecucion compilada para la toolchain y el runtime de Mobilint en formato MXQv7.
- Compatibilidad con cuatro modos de compilacion declarados: `single`, `multi`, `global4` y `global8`.
- Evaluacion reproducible sobre WiderFace con `hard_ap` como metrica primaria.
- No dispone de capacidad de generacion de texto, razonamiento linguistico, codigo, vision general (captioning/VQA), tool calling, agentes, ni capacidades multilingues, por tratarse de un detector facial.

## Casos de uso
- Control de acceso biometrico en sistemas de entrada: el modelo detecta rostros en imagenes de camara para activar etapas posteriores de reconocimiento o verificacion; su tamano (~3,20 MB) permite desplegarlo en dispositivos con recursos limitados.
- Anonimizacion de caras en imagenes: deteccion previa al desenfoque o pixelado, util en pipelines de privacidad para datasets o imagenes de camaras de vigilancia.
- Analisis de densidad facial en recuentos: deteccion de caras en imagenes de grupo como paso previo a conteo de personas en estudios de aforo.
- Preprocesado en pipelines de reconocimiento facial: localizacion y recorte de rostros antes de alimentar a modelos de identificacion o verificacion.
- Etiquetado asistido de datasets de caras: generacion de cajas delimitadoras iniciales que luego se revisan manualmente para entrenar nuevos modelos.
- Seleccion de frames relevantes en video: deteccion rapida para filtrar fotogramas con presencia humana antes de procesarlos con modelos mas costosos.
- Integracion en aplicaciones de edicion fotografica: deteccion de caras para aplicar retoques localizados o filtros por region.

## Benchmarks y rendimiento
| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| hard_ap | 0,58407 | WiderFace (3226 muestras, `val/all-3226`) | `widerface/widerface-hard-ap@1` |
| Retencion (hard_ap) | 99,2776 % | WiderFace | `retention_percent.hard_ap` |

No se han publicado resultados comparativos adicionales (facil o medio en WiderFace, otros conjuntos) en la informacion disponible. Los datos anteriores corresponden al release check 1.5.1, run `20261205T091459Z-0b7b7e5d`, toolchain `2ce0bc8a4676`.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El artefacto MXQv7 ocupa 3.200.375 bytes (~3,20 MB), pero no se detalla el consumo en runtime ni el modelo intermedio en memoria.
- GPU recomendadas: no disponible; el despliegue requiere el runtime y la toolchain de Mobilint (libreria `mobilint`), por lo que las GPU compatibles dependen de esa plataforma.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: ejecucion mediante la libreria `mobilint` con artefactos MXQv7 en los modos `single`, `multi`, `global4` y `global8`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, lo cual es coherente con que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Metrica principal | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/CenterFace | no disponible | no aplica | WiderFace hard_ap 0,58407 | MIT | MXQv7 |
| Star-Clouds/CenterFace (origen) | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | disponible en su repositorio GitHub (formato no especificado) |
| Alternativas de deteccion facial (p. ej. SCRFD, RetinaFace) | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay informacion suficiente en la ficha para establecer una comparativa numerica con alternativas de la misma categoria; las filas de modelos alternativos se dejan como no disponibles por falta de datos.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no documenta sesgos en el modelo.
- Riesgo de alucinacion: no aplica en un detector facial de forma directa, pero pueden producirse falsos positivos o detecciones espurias segun la escena y la calidad de imagen.
- Limitaciones de contexto o idioma: no aplica; el modelo es de vision y no procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion de aviso de copyright y texto de licencia, segun los terminos habituales de MIT.
- Caveat importante: el artefacto en Hugging Face es un binario MXQv7 que requiere la libreria/runtime de Mobilint. No es directamente usable con herramientas estandar como PyTorch, ONNX Runtime o vLLM sin conversor o runtime compatible.
- El modelo tiene solo 13 descargas y 0 likes en el momento de la consulta; la adopcion publica es muy baja y conviene validar el artefacto contra el SHA-256 proporcionado antes de usarlo en produccion.
- No se especifican los parametros del modelo ni la arquitectura, lo que limita la evaluacion tecnica independiente.

## Enlaces
- Hugging Face: https://huggingface.co/mobilint/CenterFace
- Repositorio original de CenterFace: https://github.com/Star-Clouds/CenterFace
- Carpeta del modelo en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/CenterFace
