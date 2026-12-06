# fireviewer/yolo11m-fire-smoke

## Resumen

YOLO11M Fire & Smoke es un detector de objetos basado en la arquitectura YOLO11 de Ultralytics, ajustado por el usuario fireviewer para la deteccion de dos clases: fuego (`fire`) y humo (`smoke`). El modelo parte de pesos preentrenados en COCO (`yolo11m.pt`) y se reentrena sobre el dataset FireViewer, un corpus nativo de imagenes de incendios con anotaciones de cajas delimitadoras. Su proposito es servir como componente de vision para sistemas de alerta temprana, vigilancia forestal o monitorizacion industrial.

El checkpoint publicado (`best.pt`) corresponde a la epoca 42 de un entrenamiento detenido manualmente en una NVIDIA A100-SXM4-80GB, con entrada RGB a 928 px y letterboxing de Ultralytics. Es un checkpoint de origen historico, conservado para reproducir la conversion publicada a Cadryl y para comparaciones historicas; el propio autor indica que no es el detector YOLO11M recomendado actualmente y que difiere del checkpoint A100 mejorado.

La relevancia practica del modelo reside en su tamano medio (variante M de YOLO11), su resolucion de entrada alta (928 px) y su licencia AGPL-3.0, que condiciona el uso comercial. Con 985 descargas y una validacion de 11.266 imagenes, es un ejemplo tipico de modelo de deteccion de dominio especifico publicado en Hugging Face con evidencia de validacion detallada por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante M), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; compatible con exportacion Ultralytics a otros formatos, no documentado en la ficha) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Resolucion de entrada | 928 px, letterboxing de Ultralytics |
| Clases | 0 = fire, 1 = smoke |
| Libreria | ultralytics 8.4.210 (version usada en el entrenamiento) |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

YOLO11 es una familia de detectores de una etapa que combina un backbone con bloques C3k2 y atencion espacial, un cuello de agregacion de caracteristicas y una cabeza de deteccion anclada libre. La variante M es la de tamano medio de la familia. El modelo parte de pesos COCO (`yolo11m.pt`) y se ajusta con dos clases sobre el dataset FireViewer, revision `8c8b197fa1c928217529a04bff434fb70a66614e`.

El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB con AdamW, learning rate inicial 0.0005, decaimiento coseno, 5 epocas de calentamiento, weight decay 0.0005 y precision AMP. El batch fisico fue 55 con batch nominal 64. Se desactivaron Mosaic, MixUp y Copy-Paste, y se aplico escala 0.3 como aumento. El entrenamiento se detuvo manualmente tras 42 epocas completas, con paciencia configurada de 7. El dataset de entrenamiento cuenta con 78.450 imagenes, 11.266 de validacion y 13.523 de test.

## Capacidades

- Deteccion de objetos en imagenes RGB con dos clases: fuego y humo.
- Salida de cajas delimitadoras en pixeles de la imagen original con formato `[x1, y1, x2, y2]` y puntuacion de confianza por caja.
- Inferencia por lotes mediante la API `YOLO.predict` de Ultralytics, con umbral de confianza configurable.
- Entrada a 928 px, adecuada para objetos pequenos o distantes en escenas de vigilancia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo procesa fotogramas a 928 px y emite cajas de fuego o humo que un sistema posterior filtra por persistencia temporal antes de generar una alerta.
- Monitorizacion industrial de plantas y almacenes: se integra en pipelines de video para detectar conatos de incendio o columnas de humo en entornos con camaras IP.
- Deteccion temprana de humo en torres de vigilancia: la clase `smoke` permite identificar columnas antes de que el fuego sea visible, con un AP50-95 de 40,44 % en validacion.
- Analisis forense de imagenes: el modelo puede asistir en la revision de material grafico para localizar regiones candidatas a fuego o humo, siempre con revision humana.
- Preprocesado para sistemas de extincion automatizados: las cajas detectadas pueden alimentar modulos de riego o extincion que actuen sobre la region senalada.
- Investigacion en vision artificial: sirve como linea base reproducible para comparar tecnicas de deteccion de incendios, dado que el autor publica el checkpoint, la revision del dataset y los parametros del entrenamiento.
- Prototipado rapido con Ultralytics: al cargarse con `YOLO(weights)` y `hf_hub_download`, permite validar un pipeline de deteccion de incendios en pocas lineas de codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion del dataset FireViewer (11.266 imagenes, 10.925 cajas de referencia). No verificados de forma independiente.

| Metrica | Global | fire | smoke |
|---|---:|---:|---:|
| Precision | 67,51 % | 65,26 % | 69,77 % |
| Recall | 61,98 % | 59,98 % | 63,98 % |
| F1 | 64,63 % | 62,51 % | 66,75 % |
| AP50 | 65,07 % | 62,56 % | 67,58 % |
| AP75 | 38,89 % | 37,53 % | 40,26 % |
| AP50-95 | 38,63 % | 36,83 % | 40,44 % |
| Cajas de referencia | 10.925 | 5.727 | 5.198 |

El autor menciona ademas un test externo comun "FireAndSmoke" con cinco checkpoints, pero no se aportan cifras numericas en la informacion disponible; solo se enlaza una imagen y un protocolo en GitHub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante M de YOLO11 y la resolucion de 928 px, se situa tipicamente en el rango de 2 a 4 GB en FP16, aunque el dato no esta confirmado en la ficha.
- GPU de entrenamiento documentada: NVIDIA A100-SXM4-80GB con batch fisico 55 a 928 px.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4 GB de VRAM; A100 o H100 para procesamiento por lotes de alta resolucion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, aunque el dato concreto de VRAM no esta documentado.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT o TorchScript mediante la propia libreria; no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros detectores de incendios o con otras variantes de YOLO11. El autor menciona un test externo "FireAndSmoke" con cinco checkpoints, pero no se aportan los nombres ni los resultados numericos de esos modelos, por lo que no es posible construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11M Fire & Smoke | no disponible | no aplica | mAP50-95 38,63 % (validacion propia) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Humo tenue o lejano, fuegos pequenos, reflejos, vapor, oclusion y cambios de dominio de camara pueden provocar omisiones y falsos positivos, segun el propio autor.
- El modelo no determina la causa, el origen geografico ni la peligrosidad real de un incendio.
- Las puntuaciones de validacion no cualifican una alarma de emergencia autonoma; se requiere supervision humana y validacion en el dominio de despliegue.
- Es un checkpoint de origen historico (epoca 42), no el detector YOLO11M recomendado actualmente; sus pesos difieren del checkpoint A100 mejorado.
- Licencia AGPL-3.0: el uso comercial exige cumplir las obligaciones de copyleft de la licencia, incluida la publicacion del codigo fuente de las modificaciones y de las obras derivadas que se distribuyan.
- Las condiciones de las imagenes de origen son independientes y permanecen ligadas al dataset; deben conservarse las revisiones del modelo, las etiquetas, el preprocesado y el dataset de forma conjunta.
- Riesgo de alucinacion en sentido estricto no aplica, pero si el riesgo de falsos positivos y falsos negativos en dominios no representados en el entrenamiento.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo visual de dominio especifico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Documentacion publica y protocolos de test: https://github.com/fireviewer/Fireviewer_doc/blob/main/docs/public/HUGGINGFACE.md
- Repositorio de documentacion: https://github.com/fireviewer/Fireviewer_doc
- Imagen de resultados del test externo FireAndSmoke: https://huggingface.co/spaces/fireviewer/README/resolve/main/docs/media/fireandsmoke-filtered-test.png
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
