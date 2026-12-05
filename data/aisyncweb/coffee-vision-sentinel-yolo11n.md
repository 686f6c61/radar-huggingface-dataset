# AISYNCWEB/coffee-vision-sentinel-yolo11n

## Resumen

Coffee Vision Sentinel (YOLOv11 Nano) es un modelo de deteccion de objetos de vision artificial desarrollado por AISYNCWEB, orientado al sector del agronegocio del cafe. Se trata de un detector YOLOv11 en su variante nano, entrenado para resolver dos tareas simultaneamente en un unico modelo ultraligero: la evaluacion del punto de maduracion de los frutos de cafe y el diagnostico temprano de enfermedades foliares. El modelo emplea la arquitectura YOLO11 de Ultralytics y se distribuye en tres formatos de pesos (PyTorch, ONNX y TFLite) para cubrir despliegues en servidor, web y dispositivos moviles.

La relevancia del modelo reside en su tamano reducido (5,5 MB en pesos nativos PyTorch) y su enfoque en edge AI, lo que permite ejecutar inferencia en dispositivos con recursos limitados, como moviles Android o iOS sin conexion. Cubre nueve clases: cinco relativas a estados de maduracion del fruto (seco, sobremaduro, maduro, verde e intermedio) y cuatro relativas a enfermedades o plagas foliares (bicho minero, mancha de phoma, roya del cafeto y cercosporiosis).

La model card esta redactada en portugues y no proporciona informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados, ya que se trata de un modelo de vision y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante nano), detector de objetos de una etapa |
| Parametros totales | no disponible (variante nano de YOLO11; el peso PyTorch ocupa 5,5 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch, ONNX y TFLite; no se detallan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision; la model card esta en portugues) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (best.pt, 5,5 MB), ONNX (model.onnx, 10,8 MB), TFLite (model.tflite, 10,7 MB) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11 en su variante nano, una arquitectura de deteccion de objetos de una sola etapa desarrollada por Ultralytics. YOLO11 incorpora mejoras respecto a versiones anteriores en el backbone y el cuello de la red, orientadas a mejorar la relacion entre precision y coste computacional en dispositivos de borde. Al ser la variante nano, prioriza la ligereza y la velocidad de inferencia sobre la precision maxima, lo que explica su tamano de 5,5 MB en pesos PyTorch.

La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de aumento de datos, ajuste fino o destilacion. Si se indica que el conjunto de validacion empleado para reportar metricas consta de 247 imagenes con 2.016 instancias, y que el modelo fue entrenado para clasificar y localizar nueve clases simultaneamente. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa ni mecanismos de atencion lineal, que no aplican a este tipo de arquitectura.

## Capacidades

- Deteccion de objetos en imagenes de cafetales con nueve clases: cinco estados de maduracion del fruto (cherry_dry, cherry_overripe, cherry_ripe, cherry_unripe, cherry_semiripe) y cuatro enfermedades o plagas foliares (leaf_miner, leaf_phoma, leaf_rust, leaf_cercospora).
- Evaluacion del punto de maduracion del fruto de cafe mediante deteccion y clasificacion de instancias.
- Diagnostico temprano de enfermedades foliares del cafeto.
- Inferencia en dispositivos de borde gracias a los formatos ONNX y TFLite.
- Ejecucion offline en moviles Android e iOS mediante el artefacto TFLite compilado con Google LiteRT.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision puro.
- No incorpora modo thinking, vision generativa, audio ni otras capacidades multimodales mas alla de la deteccion de objetos.

## Casos de uso

- Monitorizacion de maduracion en campo: el modelo permite capturar imagenes de ramas de cafeto y clasificar los frutos en cinco estados de maduracion, lo que facilita decidir el momento optimo de recoleccion selectiva.
- Diagnostico temprano de roya del cafeto: con un mAP50 del 46,9 % en la clase leaf_rust, el modelo puede emplearse como primera senal de alerta en inspecciones periodicas, complementado con revision agronomica.
- Aplicacion movil offline para agricultores: el artefacto TFLite (10,7 MB) permite integrar el detector en una app Android o iOS que funcione sin conexion en parcelas rurales con cobertura limitada.
- Inspeccion automatizada con drones o robots agricolas: el modelo ONNX (10,8 MB) puede desplegarse en pipelines de servidor o en hardware embebido para procesar imagenes capturadas por vehiculos aereos o terrestres.
- Priorizacion de tratamientos fitosanitarios: la deteccion de bicho minero (mAP50 83,0 %) y mancha de phoma (56,7 %) permite generar mapas de incidencia por parcela y dirigir las intervenciones.
- Control de calidad en postcosecha: la clasificacion de frutos secos, sobremaduros y maduros (mAP50 superiores al 91 %) puede apoyar la separacion de lotes en planta de beneficio.
- Investigacion agronomica: el modelo sirve como linea base ligera para experimentos de vision artificial en cafeicultura y para comparar con detectores de mayor tamano.

## Benchmarks y rendimiento

Metricas de validacion reportadas por el autor sobre un conjunto de test de 247 imagenes y 2.016 instancias:

| Metrica | Valor |
|---|---|
| mAP50 general | 75,8 % |
| mAP50-95 general | 60,9 % |

Rendimiento por clase:

| Clase | Nombre operativo | Tipo | mAP50 | Recall |
|---|---|---|---|---|
| cherry_dry | Seco / pasa | Fruto | 95,8 % | 94,4 % |
| cherry_overripe | Sobremaduro | Fruto | 93,3 % | 92,0 % |
| cherry_ripe | Maduro / cereza | Fruto | 91,5 % | 91,5 % |
| cherry_unripe | Verde / inmaturo | Fruto | 91,1 % | 93,3 % |
| cherry_semiripe | Verde-cana / pinton | Fruto | 86,2 % | 87,0 % |
| leaf_miner | Bicho minero | Hoja | 83,0 % | 84,7 % |
| leaf_phoma | Mancha de phoma | Hoja | 56,7 % | 61,7 % |
| leaf_rust | Roya del cafeto | Hoja | 46,9 % | 56,0 % |
| leaf_cercospora | Cercosporiosis | Hoja | 37,6 % | 34,5 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 5,5 MB en pesos PyTorch y una variante nano de YOLO11, la huella de memoria es muy reducida; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo esta disenado para edge AI y puede ejecutarse en CPU, GPU integradas y aceleradores moviles.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: Ultralytics (Python), ONNX Runtime para servidores y web, TensorFlow Lite / LiteRT para Android e iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Coffee Vision Sentinel YOLO11n | no disponible (peso 5,5 MB) | no aplica | 75,8 % (test propio) | Apache 2.0 | Hugging Face |
| YOLO11n estandar (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 / comercial | Ultralytics |
| YOLOv8n (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 / comercial | Ultralytics |

No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de la misma categoria. La comparativa con YOLO11n y YOLOv8n estandar es estructural (misma familia de arquitectura), pero no se aportan metricas de esos modelos en la documentacion disponible.

## Limitaciones y advertencias

- El rendimiento en enfermedades foliares es bajo: cercosporiosis (mAP50 37,6 %, recall 34,5 %) y roya del cafeto (46,9 %, recall 56,0 %) presentan valores que limitan su uso como diagnostico autonomo en produccion.
- El conjunto de validacion es pequeno (247 imagenes, 2.016 instancias), lo que reduce la robustez estadistica de las metricas reportadas.
- No se documenta la composicion del dataset de entrenamiento ni su diversidad geografica, de iluminacion o de variedades de cafe, lo que impide evaluar el sesgo y la generalizacion.
- Riesgo de falsos negativos en enfermedades con recall bajo, especialmente relevante si se usa como unico sistema de alerta fitosanitaria.
- La model card esta en portugues y no documenta limitaciones explicitas ni sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de la licencia de Ultralytics YOLO11 subyacente, que puede tener requisitos adicionales segun el caso de uso.
- El modelo es exclusivamente de vision y deteccion; no genera texto, no razona y no soporta interaccion conversacional.
- No se dispone de informacion sobre cuantizaciones optimizadas ni sobre latencia en hardware especifico, lo que obliga a validar el rendimiento en el dispositivo objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/AISYNCWEB/coffee-vision-sentinel-yolo11n
- Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Google LiteRT (TensorFlow Lite): https://ai.google.dev/edge/litert
- ONNX Runtime: https://onnxruntime.ai/
