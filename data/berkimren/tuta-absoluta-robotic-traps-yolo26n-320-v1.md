# berkimren/tuta-absoluta-robotic-traps-yolo26n-320-v1

## Resumen

`tuta-absoluta-robotic-traps-yolo26n-320-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26N, en su variante nano, publicado por el usuario de Hugging Face `berkimren`. Su proposito declarado es la deteccion de la polilla del tomate (*Tuta absoluta*) en imagenes de trampas roboticas, una clase unica, dentro del dataset PestNu. Se trata de un baseline entrenado desde pesos preentrenados en COCO a una resolucion de 320 px durante un maximo de 1 epoca sobre una GPU.

El propio autor advierte de forma explicita que el entrenamiento no produjo un detector utilizable: todas las metricas de validacion son 0.0 %. El modelo se publica unicamente por transparencia y no debe emplearse para inferencia real. Esta advertencia es la informacion mas relevante de la ficha, por encima de cualquier caracteristica tecnica.

A pesar de no ser funcional, el registro resulta util como referencia de reproducibilidad: documenta la configuracion minima (YOLO26N, 320 px, 1 epoca, 109 imagenes, 6786 cajas) y el pipeline de entrenamiento sobre la plataforma EVREN, ademas de los problemas conocidos del dataset (duplicados casi identicos entre train y validacion por la acumulacion diaria de insectos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26N (detector de objetos de una etapa, familia YOLO26 en variante nano) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en `best.pt`, formato PyTorch para Ultralytics) |
| Idiomas soportados | No disponible (tarea de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); el dataset de entrenamiento es CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (compatible con la libreria `ultralytics`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Ultralytics YOLO26N, un detector de objetos de una sola etapa con backbone y cabeza de deteccion propios de la familia YOLO26 en su variante mas ligera (sufijo `n`). Se inicializo desde pesos preentrenados en COCO y se ajusto a una unica clase, *Tuta absoluta*, con imagenes de entrada a 320 px de resolucion. El entrenamiento se ejecuto durante un maximo de 1 epoca sobre 1 GPU en la plataforma EVREN; no se especifican hiperparametros, optimizador, funcion de perdida ni si hubo tecnicas adicionales como decodificacion especulativa, attention lineal u otra innovacion, dado que no aplican a este tipo de detector.

Los datos proceden del dataset `berkimren/tuta-absoluta-robotic-traps-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13134110), que contiene 109 imagenes y 6786 cajas anotadas, con la particion original de 87 imagenes de entrenamiento y 22 de validacion. El autor advierte de que se tomo una imagen por dia y los insectos se acumulan sobre la lamina, de modo que dias consecutivos son casi duplicados presentes en ambas particiones, lo que infla las metricas de validacion. En este caso, pese a esa inflacion, los resultados son nulos.

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection` de Ultralytics), con una unica clase objetivo: *Tuta absoluta*.
- En teoria, soporta inferencia con `model.predict(..., imgsz=320)` a traves de la libreria `ultralytics`.
- **Estado real: no funcional.** Las metricas de validacion (mAP@50, mAP@50-95, precision y recall) son 0.0 %, por lo que no detecta la clase ni en el conjunto de validacion.
- No dispone de soporte de tool calling, agentes, multi-step reasoning ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se han declarado capacidades de vision adicionales (segmentacion, pose, clasificacion) ni modo de razonamiento.

## Casos de uso

- **Reproducibilidad de baseline de entrenamiento**: sirve como punto de partida documentado para verificar que la configuracion minima (YOLO26N, 320 px, 1 epoca) no alcanza para aprender un detector, y para justificar epocas adicionales, mayor resolucion o aumentacion de datos en experimentos posteriores.
- **Referencia para pipelines de MLOps agricolas**: el ejemplo de carga con `hf_hub_download` y `ultralytics.YOLO` puede integrarse como plantilla de evaluacion automatica en un CI que valide si nuevas versiones del modelo superan el umbral minimo de mAP.
- **Auditoria de sesgos del dataset**: el hallazgo de casi duplicados entre train y validacion por acumulacion diaria de insectos en la lamina es directamente aplicable al diseno de splits en proyectos de trampas roboticas con capturas periodicas.
- **Trazabilidad de licencias AGPL-3.0 en vision industrial**: permite estudiar las implicaciones de usar pesos derivados de Ultralytics en productos comerciales y decidir si conviene una licencia Enterprise.
- **Documentacion de problemas de datos en agricultura de precision**: el informe de 109 imagenes y 6786 cajas con una sola clase sirve como caso practico para justificar la necesidad de mayor variedad de condiciones de captura en futuros conjuntos de datos.
- **Evaluacion comparativa de configuraciones**: util como referencia negativa (mAP 0.0) frente a versiones posteriores del mismo modelo (mas epocas, mayor `imgsz`, etc.) en estudios de ablation.

## Benchmarks y rendimiento

Resultados declarados en el `model-index` y en la model card del autor (dataset de validacion: *Tomato leafminer (Tuta absoluta) detection in robotic traps (PestNu, 1 class)*, tipo `berkimren/tuta-absoluta-robotic-traps-yolo`, metrica no verificada):

| Metrica | Caja |
|---|---|
| mAP@50 | 0.0 % |
| mAP@50-95 | 0.0 % |
| Precision | 0.0 % |
| Recall | 0.0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Tuta absoluta | no disponible | 0.0 % | 0.0 % |

El autor indica que estos resultados no son utiles y que el modelo no debe usarse para predicciones. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la model card. Para un YOLO26N a 320 px, la inferencia cabria en cualquier GPU de consumo de gama media-baja, pero no se aportan medidas por el autor.
- **GPU recomendadas**: no disponibles. El autor solo indica que el entrenamiento se realizo con 1 GPU en la plataforma EVREN, sin especificar modelo.
- **Compatibilidad con GPU de consumo**: no confirmada por el autor; por el tamano de la variante `n` y la resolucion de 320 px seria esperable, pero no hay dato verificado.
- **Opciones de despliegue**: la unica via documentada es la libreria `ultralytics` mediante `YOLO(hf_hub_download(...))` con `imgsz=320` en `model.predict`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO, ni despliegue con vLLM/llama.cpp/Ollama (no aplicables a un detector de objetos).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. La ficha solo documenta esta ejecucion concreta y el dataset asociado; no se ofrecen alternativas del mismo autor ni de terceros para la deteccion de *Tuta absoluta* en trampas roboticas.

| Modelo | Tarea | Parametros | Contexto | Rendimiento (mAP@50) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tuta-absoluta-robotic-traps-yolo26n-320-v1 | Deteccion de objetos (1 clase) | No disponible | No aplica | 0.0 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Modelo no funcional**: todas las metricas (mAP@50, mAP@50-95, precision, recall) son 0.0 %. El autor desaconseja explicitamente usarlo para predicciones.
- **Entrenamiento insuficiente**: solo 1 epoca, 109 imagenes y 320 px de resolucion, lo que explica la ausencia de aprendizaje efectivo.
- **Fuga de datos en el dataset**: al capturarse una imagen diaria con insectos acumulados en la lamina, los dias consecutivos son casi duplicados presentes en train y validacion; las metricas de validacion son optimistas incluso antes de considerar el bajo resultado real.
- **Sesgos conocidos**: no disponibles; al no entrenarse con exito no se puede evaluar sesgo, pero el conjunto de datos limitado (109 imagenes, una unica condicion de captura) sugiere pobreza de dominio.
- **Riesgo de alucinacion**: como detector de objetos no genera texto, pero su estado degenerado implica un riesgo real de falsos positivos y falsos negativos en cualquier uso productivo si se ignorase la advertencia.
- **Restriccion de licencia**: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; cualquier uso comercial requiere una licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y obliga a citar a los autores (Kapetas, D., Christakakis, P., & Pechlivani, E. (2024)).
- **Trazabilidad y disponibilidad**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- **Caveat para produccion**: no debe integrarse en pipelines de produccion en su estado actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/tuta-absoluta-robotic-traps-yolo26n-320-v1
- Dataset en Hugging Face: https://huggingface.co/datasets/berkimren/tuta-absoluta-robotic-traps-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.13134110
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/domates-guvesi-tuta-absoluta-tespiti-robotik-tuzak-pestnu-1-sinif-cc-by-40-yolo26n
- Libreria Ultralytics: no disponible en la informacion proporcionada.
