# kenantabak/yolo26s-traffic-sign-navigation-tr

## Resumen

`yolo26s-traffic-sign-navigation-tr` es un modelo de deteccion de objetos basado en la arquitectura YOLO26S (variante "small" de la familia Ultralytics), entrenado especificamente para reconocer tres clases de senalizacion vial con orientacion: senal de stop, giro a la izquierda y giro a la derecha. Lo desarrolla Kenan Tabak y se publica a traves de la plataforma turca EVREN (SSYZ), con pesos distribuidos en Hugging Face bajo licencia CC BY 4.0. El modelo resuelve un problema concreto de los sistemas de asistencia a la conduccion (ADAS): distinguir senales de giro izquierda y derecha sin confusion por espejo horizontal, algo que la version anterior del entrenamiento no lograba (mAP@50 del 66,86 % por mezcla entre ambas clases).

La version v2 corrige ese cuello de botella desactivando el aumento de datos `fliplr` y la rotacion (`degrees=0.0`), y elevando la resolucion de entrada a 768x768. El resultado declarado por el autor es de 99,26 % mAP@50, 94,75 % mAP@50-95 y 98,19 % F1 sobre el conjunto de validacion del dataset "Yol ve Trafik Isareti Tespiti (3 Sinif)". El modelo es relevante para quien necesite un detector ligero, de 19,4 MB, orientado a inferencia en tiempo real sobre imagenes de carretera en contexto turco.

Se trata de un modelo puramente de vision por computador: no es un modelo de lenguaje ni procesa texto, por lo que las secciones de esta ficha adaptan los campos habituales (parametros, contexto, idiomas) al dominio de deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (familia Ultralytics, detector de una etapa, backbone CNN + cabeza de deteccion) |
| Parametros totales | no disponible (pesos de 19,4 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 768x768 en entrenamiento, 640 en el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos Ultralytics `.pt`; exportacion ONNX mencionada en tags) |
| Idiomas soportados | tr, en (etiquetas de clase y documentacion; el modelo no procesa lenguaje) |
| Licencia | CC BY 4.0 (el framework Ultralytics subyacente es AGPL-3.0) |
| Formato de pesos | `.pt` (Ultralytics/PyTorch); tag `onnx` indica soporte de exportacion a ONNX |
| Tarea | object-detection |
| Clases | 3: `Stop-sign`, `Turn-left-sign`, `Turn-right-sign` |
| Tamano del repo | 0,1 GB |
| Fecha de publicacion | 2026-11-21 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa con backbone convolucional y cabeza de prediccion densa, optimizado para latencia baja en inferencia. Se entrena sobre el dataset "Yol ve Trafik Isareti Tespiti (3 Sinif)" (calificado como Grade A por la plataforma EVREN), con tres clases orientadas. La innovacion principal respecto a la version anterior es la configuracion de aumento de datos: se fija `fliplr=0.0`, `flipud=0.0` y `degrees=0.0` para evitar que el espejo horizontal invierta la semantica de las senales de giro, y se aumenta la resolucion a `imgsz=768`. Los hiperparametros restantes incluyen `epochs=75`, `batch=24`, `patience=20`, `cos_lr=True`, `mosaic=0.7`, `close_mosaic=15`, `scale=0.35`, `erasing=0.0`, `hsv_h=0.005`, `hsv_s=0.2` y `hsv_v=0.3`.

El entrenamiento completo consumio 0,112 horas-GPU (aproximadamente 1,12 creditos en la plataforma EVREN) y el mejor epoch fue el 74 de 75. No se documenta en la informacion disponible el numero de imagenes del dataset, la composicion exacta ni si se aplicaron tecnicas de destilacion o ajuste fino adicional. Tampoco se detalla el esquema de anotacion ni el reparto train/val/test.

## Capacidades

- Deteccion de objetos en imagenes de carretera con tres clases orientadas: senal de stop, giro a la izquierda y giro a la derecha.
- Distincion robusta entre giro izquierda y derecha sin ambiguedad por espejo horizontal, gracias al entrenamiento sin `fliplr`.
- Inferencia en tiempo real compatible con la libreria Ultralytics (`YOLO(...).predict(...)`).
- Exportacion a otros formatos (el tag `onnx` sugiere soporte de ONNX; no se detalla en la model card).
- Entrada de imagen a 640 o 768 pixeles (el ejemplo de inferencia usa 640, el entrenamiento 768).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un detector visual.
- Capacidad multilingue limitada a etiquetas y documentacion en turco e ingles; el modelo no procesa texto.

## Casos de uso

- Asistencia a la conduccion (ADAS) en intersecciones: el modelo detecta senales de stop y de giro para alimentar al sistema de navegacion o de alerta al conductor, aprovechando su entrenamiento especifico en las tres clases orientadas.
- Navegacion autonoma en entornos urbanos turcos: integrado en el pipeline de percepcion de un vehiculo, permite decidir el carril o la maniobra en funcion de la senal detectada, con latencia compatible con tiempo real.
- Validacion de mapas y cartografia: procesamiento por lotes de imagenes de calle para verificar la presencia y orientacion de senales en bases de datos de mapas, usando la salida estructurada de cajas y clases.
- Auditoria de infraestructura vial: analisis de grabaciones de flotas para inventariar senales de stop y giros, detectando senales deterioradas o mal ubicadas.
- Sistemas de alerta en dashcams: inferencia embebida en dispositivos de bajo consumo gracias al tamano reducido del modelo (19,4 MB) y a la posibilidad de exportar a ONNX.
- Investigacion en vision por computador: linea base reproducible para experimentos de deteccion de senales orientadas, con hiperparametros y metricas documentados.
- Docencia y prototipado: ejemplo de ajuste fino de YOLO con correccion de sesgos de aumento de datos (desactivacion de `fliplr` para clases con orientacion).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del dataset "Yol ve Trafik Isareti Tespiti (3 Sinif)" (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,26 % |
| mAP@50-95 | 94,75 % |
| Precision | 97,18 % |
| Recall | 99,32 % |
| F1 | 98,19 % |
| Mejor epoch / total | 74/75 |

Rendimiento por clase:

| Clase | mAP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| `Turn-right-sign` | 99,50 % | 98,32 % | 100,00 % | 99,15 % |
| `Stop-sign` | 99,49 % | 100,00 % | 98,11 % | 99,05 % |
| `Turn-left-sign` | 99,15 % | 92,98 % | 100,00 % | 96,36 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (19,4 MB de pesos) la huella de memoria es muy reducida, del orden de cientos de MB incluyendo buffers de activacion a 640-768 px.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; el modelo es adecuado para GPUs de consumo como RTX 3060, RTX 4060 o superiores, y tambien para GPUs de datacenter (A100, H100) en escenarios de alto throughput.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer reciente; tambien es viable en CPU para inferencia por lotes no critica en latencia.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX (tag del repo), y por extension TensorRT, OpenVINO u otros runtimes compatibles con ONNX. No se documenta soporte nativo de vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26s-traffic-sign-navigation-tr` (este) | YOLO26S, 3 clases orientadas | 3 | 99,26 % (declarado) | CC BY 4.0 (framework AGPL-3.0) | Hugging Face |
| YOLO11s (generico COCO) | Detector de una etapa | 80 (COCO) | no disponible para este dataset | AGPL-3.0 | Ultralytics |
| YOLO26s base (sin ajuste) | Detector de una etapa | 80 (COCO) | no disponible para este dataset | AGPL-3.0 | Ultralytics |

No se dispone de resultados comparativos publicados frente a otros detectores especificos de senalizacion vial en la informacion proporcionada. La comparacion con las variantes base de Ultralytics es cualitativa: este modelo esta ajustado a tres clases orientadas y no es directamente intercambiable con detectores genericos COCO.

## Limitaciones y advertencias

- El modelo solo reconoce tres clases (`Stop-sign`, `Turn-left-sign`, `Turn-right-sign`); cualquier otra senal se ignorara o podria clasificarse erroneamente.
- Entrenado sobre un dataset turco concreto; el rendimiento puede degradarse en otros paises, condiciones de iluminacion, climatologia o estilos de senal distintos.
- Las metricas son declaradas por el autor y no han sido verificadas de forma independiente (`verified: false` en el model-index).
- Riesgo de falsos positivos y negativos en imagenes con oclusiones, senales deterioradas o angulos extremos; la precision de la clase `Turn-left-sign` (92,98 %) es la mas baja de las tres.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el framework Ultralytics subyacente esta bajo AGPL-3.0, lo que impone obligaciones adicionales de licencia para el codigo que lo integra.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso; su uso debe limitarse a deteccion visual.
- No se documenta el tamano del dataset, la composicion ni el reparto train/val/test, lo que dificulta evaluar la generalizacion.
- El ejemplo de inferencia usa `imgsz=640` mientras que el entrenamiento fue a 768; conviene validar el impacto de esa diferencia en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-traffic-sign-navigation-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/yol-ve-trafik-isareti-yon-tespiti-dur-sola-donus-saga-donus-v2
- Dataset de entrenamiento (EVREN): https://evren.ssyz.org.tr/datasets/u19979974710e/yol-ve-trafik-isareti-tespiti-3-sinif
- Perfil del autor en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador turcos: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
