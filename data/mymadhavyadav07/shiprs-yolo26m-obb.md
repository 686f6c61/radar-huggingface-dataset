# mymadhavyadav07/shiprs-yolo26m-obb

## Resumen

shiprs-yolo26m-obb es un modelo de deteccion de objetos orientados (OBB, *oriented bounding box*) desarrollado por mymadhavyadav07 y publicado en Hugging Face. Se trata de un fine-tuning de Ultralytics `yolo26m-obb.pt` (preentrenado sobre el dataset aereo DOTA) especializado en la deteccion y clasificacion de barcos en imagenes satelitales y aereas de alta resolucion. El modelo dibuja una caja rotada alrededor de cada embarcacion, lo que permite separar barcos amarrados en paralelo, y clasifica cada instancia en una de 50 categorias agrupadas jerarquicamente (35 tipos de buque de guerra, 13 mercantes, "Other Ship" y "Dock").

El modelo se entreno sobre ShipRSImageNet V1.1 (2.198 imagenes de entrenamiento y 550 de validacion) en dos fases sobre dos GPU T4 de Kaggle, con Ultralytics 8.4.227. La relevancia actual radica en su aplicacion directa a analisis de imagenes de teledeteccion para vigilancia maritima, monitorizacion portuaria y conteo de flotas, con un rendimiento declarado de mAP50 = 0,794 y mAP50-95 = 0,630 sobre el split de test de 687 imagenes (3.610 barcos).

El repositorio ocupa 0,1 GB e incluye pesos en PyTorch (`best.pt`) y ONNX (`best.onnx`), la definicion de las 50 clases (`shiprs_l3.yaml`) y un arbol jerarquico de clases (`class_tree.json`). La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-OBB (Ultralytics, deteccion de objetos orientados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se distribuyen `best.pt` y `best.onnx` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`) |
| Tarea | Object detection / oriented object detection (OBB) |
| Dataset de entrenamiento | ShipRSImageNet V1.1 |
| Numero de clases | 50 tipos (35 buques de guerra, 13 mercantes, Other Ship, Dock) |
| Tamano del repositorio | 0,1 GB |
| Libreria | ultralytics 8.4.227 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26m-OBB de Ultralytics, una familia de detectores de una sola etapa con cabeza de prediccion orientada (OBB) que produce cajas rotadas con cuatro esquinas (`xyxyxyxy`) en lugar de cajas alineadas a los ejes. El backbone y la cabeza se heredan del checkpoint `yolo26m-obb.pt` preentrenado sobre DOTA, un dataset aereo de objetos orientados, lo que proporciona una inicializacion adecuada para imagenes con orientaciones arbitrarias.

El entrenamiento se realizo en dos fases sobre dos GPU T4 en la capa gratuita de Kaggle: primero 150 epocas a 1.024 pixeles con 8 imagenes por GPU (4,4 horas, mejor epoca 132) aplicando aumentos de rotacion y volteo (`degrees=180`, `flipud=0.5`, `fliplr=0.5`), justificados porque una vista cenital es valida en cualquier angulo; despues 50 epocas adicionales a 1.280 pixeles con 4 imagenes por GPU (2 horas 38 minutos) partiendo de los mejores pesos de la primera fase. El resto de hiperparametros se mantuvieron en los valores por defecto de Ultralytics. No se menciona el uso de RLHF/DPO (no aplica a un detector) ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos orientados (OBB) en imagenes satelitales y aereas de alta resolucion, con cajas rotadas que separan embarcaciones contiguas.
- Clasificacion en 50 tipos de barco, con jerarquia de tres niveles disponible en `class_tree.json` (Level 2 con 25 grupos, Level 1 y Level 0).
- Deteccion de embarcaciones de guerra (35 subtipos: portaaviones, destructores, fragatas, submarinos, buques de asalto, etc.) y mercantes (13 subtipos: portacontenedores, RoRo, carga, remolcador, ferry, yate, velero, pesquero, petrolero, etc.).
- Deteccion de la clase `Dock` (muelle) y de la clase generica `Other Ship`.
- Exportacion a ONNX (`best.onnx`) para inferencia con `onnxruntime`, con soporte de tamanos de imagen arbitrarios.
- Inferencia con Ultralytics `YOLO` en PyTorch, con API estandar de `predict` (`imgsz`, `conf`, `max_det`).
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- **Vigilancia maritima y monitorizacion de trafico**: el modelo detecta y clasifica barcos en imagenes satelitales con cajas rotadas, lo que permite inventariar embarcaciones en puertos y zonas costeras y distinguir tipos (petroleros, portacontenedores, pesqueros) para analisis de trafico o control de fronteras.
- **Monitorizacion portuaria y conteo de flotas**: con `max_det=1000` y `imgsz=1024`, el modelo puede contar y clasificar cientos de barcos en una sola imagen de puerto, usando la jerarquia de clases (`class_tree.json`) para agregar resultados por grupo (Warship, Merchant, Dock) sin reentrenar.
- **Analisis de imagenes de satelite para defensa e inteligencia**: la clasificacion detallada de 35 tipos de buque de guerra (Nimitz, Arleigh Burke DD, Ticonderoga, etc.) permite identificar clases de buques en imagenes de reconocimiento, aunque con las limitaciones de precision en barcos pequenos.
- **Integracion en pipelines de teledeteccion con ONNX**: `best.onnx` acepta cualquier tamano de imagen y se puede ejecutar con `onnxruntime` en entornos sin PyTorch, lo que facilita desplegar el detector en servicios de procesamiento por lotes de imagenes satelitales.
- **Investigacion en deteccion orientada**: el modelo sirve como baseline reproducible sobre ShipRSImageNet V1.1 (notebooks y scripts en el repositorio de GitHub), util para comparar tecnicas de deteccion OBB en escenas aereas.
- **Deteccion de barcos en imagenes aereas de dron o avion**: al estar entrenado con aumentos de rotacion de 180 grados y volteos, el modelo es robusto a la orientacion de la vista cenital, adecuado para plataformas aereas con camaras de alta resolucion.
- **Generacion de alertas en zonas de interes**: combinado con recortes georreferenciados, el modelo puede marcar la presencia de tipos concretos de buque (por ejemplo, petroleros o buques militares) en areas vigiladas para revision humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de ShipRSImageNet V1.1 (687 imagenes, 3.610 barcos), con el scoring de Ultralytics a 1.024 pixeles. Los valores no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP50 | 0,794 |
| mAP50-95 | 0,630 |
| Precision | 0,812 |
| Recall | 0,779 |

Desglose por tamano de barco (escala de imagen a 1.024 pixeles; se considera acierto una caja con confianza >= 0,25 e IoU >= 0,5):

| Tamano | Tipo correcto | Tipo incorrecto | Perdidos |
|---|---|---|---|
| Todos (3.610) | 73,9 % | 14,7 % | 11,4 % |
| Grandes (>= 96 px) | 86,8 % | 10,0 % | 3,2 % |
| Medianos (32-96 px) | 73,9 % | 17,2 % | 8,8 % |
| Pequenos (< 32 px) | 54,8 % | 18,4 % | 26,7 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se entreno con 8 imagenes por GPU a 1.024 px y 4 imagenes por GPU a 1.280 px sobre T4 (16 GB), lo que sugiere que la inferencia a 1.024 px cabe comodamente en GPU consumer de 8-16 GB.
- GPU recomendadas: T4 (usada en entrenamiento), A100, H100, RTX 4090; cualquier GPU con soporte CUDA para PyTorch o `onnxruntime-gpu`.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 (8-12 GB) o superiores a `imgsz=1024`; no se especifica el consumo exacto.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.227`) con PyTorch (`best.pt`), u `onnxruntime` con `best.onnx` (soporta cualquier tamano de imagen). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como alternativas de la misma categoria (deteccion OBB en teledeteccion) cabria considerar los checkpoints base de Ultralytics `yolo26m-obb.pt` (preentrenado en DOTA, sin fine-tuning en ShipRSImageNet) y otros detectores OBB de la familia YOLO (YOLOv8-OBB, YOLO11-OBB), pero no se dispone de datos de rendimiento de esos modelos en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shiprs-yolo26m-obb | no disponible | no aplica | mAP50 0,794 / mAP50-95 0,630 (ShipRSImageNet test) | AGPL-3.0 | Hugging Face |
| yolo26m-obb.pt (base) | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |
| Alternativas OBB (YOLOv8-OBB, YOLO11-OBB) | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Ultralytics |

## Limitaciones y advertencias

- El modelo espera imagenes opticas cenitales similares a los datos de entrenamiento, con barcos de al menos varios pixeles de longitud; no esta disenado para imagenes radar (SAR) ni fotos tomadas desde el suelo.
- Pierde aproximadamente una cuarta parte de los barcos de menos de 32 pixeles y mas de la mitad de los de menos de 12 pixeles.
- Confunde embarcaciones pequenas de aspecto similar: veleros y pesqueros se clasifican a menudo como Motorboat.
- Las clases genericas (`Other Ship`, `Other Merchant`, `Other Warship`) obtienen puntuaciones bajas porque no tienen una forma propia que aprender.
- Algunos tipos tienen muy pocos barcos en test, por lo que sus metricas individuales tienen alta incertidumbre (la model card se interrumpe en este punto).
- Licencia AGPL-3.0: el uso en productos o servicios propietarios requiere cumplir las obligaciones de copyleft de la AGPL, lo que puede impedir su integracion en software cerrado.
- `best.pt` es un pickle de Python que puede ejecutar codigo al cargarse; si no se confia en el origen, usar `best.onnx`.
- Usar `imgsz=1024`: el modelo se entreno por ultimo a 1.280 pixeles pero puntua mejor a 1.024.
- `predict()` de Ultralytics encuadra las imagenes de forma ligeramente mas ajustada que el scoring oficial, lo que cambia el resultado en algunos barcos fronterizos; el script `scripts/predict.py` del repositorio de GitHub reproduce el encuadre del scoring.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- Riesgo de alucinacion: no aplica como tal, pero si hay riesgo de falsos positivos y clasificaciones erroneas en barcos pequenos o de apariencia similar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mymadhavyadav07/shiprs-yolo26m-obb
- Repositorio de codigo y write-up: https://github.com/mymadhavyadav07/shiprs-yolo-obb
- Demo Space: https://huggingface.co/spaces/mymadhavyadav07/shiprs-ship-detector
