# mymadhavyadav07/shiprs-yolo26m-obb

## Resumen
`shiprs-yolo26m-obb` es un modelo de deteccion de objetos orientados (OBB) desarrollado por el usuario de Hugging Face mymadhavyadav07, consistente en un fine-tuning de Ultralytics `yolo26m-obb.pt` sobre el dataset ShipRSImageNet V1.1. Su tarea es localizar buques en imagenes opticas de satelite y aereas de alta resolucion y clasificarlos en 50 tipos concretos (desde portaaviones y destructores hasta remolcadores y pesqueros), dibujando una caja rotada ajustada alrededor de cada buque para separar correctamente embarcaciones atracadas en paralelo.

El modelo parte de un backbone YOLO26 en variante `m` (medium) preentrenado en el dataset aereo DOTA y se ajusta con 2.198 imagenes de entrenamiento y 550 de validacion. El autor reporta en el split de test (687 imagenes, 3.610 buques) un mAP50 de 0,794 y un mAP50-95 de 0,630, con precision 0,812 y recall 0,779, metricas no verificadas de forma independiente.

Su relevancia practica radica en que ofrece una pipeline lista para produccion (pesos PyTorch y ONNX, fichero de clases y jerarquia de clases) para monitorizacion maritima, analisis de puertos y deteccion de flotas a partir de imagenes de teledeteccion, un nicho donde los detectores genericos con cajas axis-aligned rinden peor sobre objetos alargados y densamente agrupados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante medium, cabeza OBB (oriented bounding box) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `best.pt` y exportacion ONNX `best.onnx`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas de clase estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`) |

## Arquitectura y entrenamiento
Se trata de un detector de objetos de la familia YOLO26 de Ultralytics en tamano medium, con cabeza de deteccion orientada (OBB) que predice cajas rotadas mediante cuatro esquinas (`xyxyxyxy`) en lugar de rectangulos alineados a los ejes. El modelo base `yolo26m-obb.pt` fue preentrenado por Ultralytics sobre el dataset aereo DOTA, lo que aporta representaciones utiles para objetos vistos desde arriba.

El fine-tuning se realizo en dos fases sobre ShipRSImageNet V1.1, con Ultralytics 8.4.227 y dos GPU T4 en la capa gratuita de Kaggle. La primera fase consistio en 150 epocas a 1.024 pixeles con 8 imagenes por GPU, aplicando aumentos de rotacion y volteo (`degrees=180`, `flipud=0.5`, `fliplr=0.5`) justificados por la invariancia rotacional de la vista cenital; duro 4,4 horas y el mejor epoch fue el 132. La segunda fase anadio 50 epocas a 1.280 pixeles con 4 imagenes por GPU partiendo de los mejores pesos de la primera, con una duracion de 2 horas y 38 minutos. El autor indica que, pese al ultimo entrenamiento a 1.280 pixeles, el modelo puntua mejor a 1.024. No se documenta uso de RLHF, DPO ni tecnicas de destilacion.

## Capacidades
- Deteccion de objetos orientados (OBB): devuelve cuatro esquinas por instancia, adecuado para objetos alargados y agrupados.
- Clasificacion en 50 tipos de buque organizados en cuatro grupos de nivel 1: Warship (35 clases), Merchant (13), Other Ship (1) y Dock (1).
- Jerarquia de clases en tres niveles adicionales mediante `class_tree.json` (nivel 2 con 25 grupos, nivel 1 y nivel 0), lo que permite agregar predicciones finas a categorias mas gruesas.
- Entrada de imagen de tamano arbitrario en la exportacion ONNX; el autor recomienda `imgsz=1024` para obtener las mejores metricas.
- Ejecucion en navegador mediante ONNX Runtime, demostrada en un Space de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision mas alla de deteccion sobre imagen optica cenital.

## Casos de uso
- Monitorizacion de trafico maritimo en puertos: el modelo localiza y clasifica buques en imagenes satelitales con cajas rotadas, lo que permite contar y tipificar embarcaciones atracadas en muelles densos donde las cajas axis-aligned se solaparian.
- Analisis de flotas navales: las 35 clases de Warship (portaaviones Nimitz, destructores Arleigh Burke, fragatas Perry, submarinos, buques de asalto) permiten inventariar presencia militar en una zona a partir de imagenes opticas de satelite.
- Vigilancia de pesca ilegal: la distincion entre Fishing Vessel, Trawler y Motorboat, junto a la jerarquia de clases, sirve para generar alertas sobre actividad pesquera en areas protegidas.
- Gestion portuaria y logistica: la deteccion de Container Ship, Oil Tanker, RoRo y Barge facilita estimar ocupacion de atraques y planificar operaciones en terminales.
- Procesamiento por lotes de archivos historicos de teledeteccion: la exportacion ONNX con tamano de entrada flexible permite ejecutar inferencia sobre mosaicos de distinta resolucion sin reentrenar.
- Integracion en aplicaciones web o edge: el fichero `best.onnx` se ejecuta en el navegador (como en el Space del autor) o en entornos con onnxruntime, lo que habilita demos interactivas y despliegues sin GPU dedicada.
- Generacion de datasets etiquetados: las predicciones con confianza 0,25 y hasta 1.000 detecciones por imagen pueden usarse como preetiquetado para acelerar la anotacion manual de nuevas imagenes.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre ShipRSImageNet V1.1, split de test (687 imagenes, 3.610 buques), con el scoring de Ultralytics a 1.024 pixeles. Las metricas no estan verificadas de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP50 | 0,794 |
| mAP50-95 | 0,630 |
| Precision | 0,812 |
| Recall | 0,779 |

Desglose por buque individual (caja con confianza >= 0,25 e IoU >= 0,5):

| Categoria | Tipo correcto | Tipo incorrecto | Perdidos |
|---|---|---|---|
| Todos (3.610) | 73,9% | 14,7% | 11,4% |
| Grandes (>= 96 px) | 86,8% | 10,0% | 3,2% |
| Medianos (32-96 px) | 73,9% | 17,2% | 8,8% |
| Pequenos (< 32 px) | 54,8% | 18,4% | 26,7% |

Los tamanos se miden sobre la imagen escalada a 1.024 pixeles. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un detector YOLO de tamano medium a 1.024 pixeles se situa tipicamente en el rango de 2-4 GB en FP32/FP16, aunque el autor no publica mediciones.
- GPU recomendadas: el entrenamiento se realizo en dos NVIDIA T4 (16 GB cada una) con 8 y 4 imagenes por GPU; para inferencia basta una GPU consumer moderna.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU con onnxruntime, aunque con mayor latencia.
- Opciones de despliegue: Ultralytics (`YOLO(...)` con `best.pt`), onnxruntime con `best.onnx`, y ejecucion en navegador via ONNX Runtime Web (demostrada en el Space del autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se posiciona frente a otros detectores OBB de teledeteccion (variantes de YOLOv8-OBB, YOLO11-OBB y modelos basados en DOTA) por su especializacion en 50 clases de buque de ShipRSImageNet y por distribuir pesos ONNX listos para navegador, pero no hay cifras publicadas que permitan contrastar rendimiento.

## Limitaciones y advertencias
- Dominio restringido: espera imagenes opticas cenitales similares a las de entrenamiento, con buques de al menos varios pixeles; no esta disenado para imagenes SAR (radar) ni fotografias tomadas desde el suelo.
- Rendimiento degradado en buques pequenos: pierde aproximadamente una cuarta parte de los buques de menos de 32 pixeles y mas de la mitad de los de menos de 12 pixeles.
- Confusion entre embarcaciones pequenas parecidas: veleros y pesqueros se clasifican a menudo como Motorboat.
- Clases comodin con bajo rendimiento: Other Ship, Other Merchant y Other Warship obtienen puntuaciones bajas porque no tienen una forma propia que aprender.
- Sesgo de dataset: el comportamiento refleja la distribucion de ShipRSImageNet V1.1; el rendimiento puede caer en regiones, sensores o resoluciones no representadas.
- Riesgo de falsos positivos y negativos en escenas complejas (puertos densos, mala visibilidad, nubes); se recomienda umbral de confianza 0,25 y revision humana en aplicaciones criticas.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso en red; para productos comerciales cerrados puede requerir licencia alternativa de Ultralytics o revision legal.
- Seguridad al cargar pesos: `best.pt` es un pickle de Python que puede ejecutar codigo al cargarse; se recomienda usar `best.onnx` en entornos no confiables.
- Framing de inferencia: `predict()` de Ultralytics encuadra la imagen de forma ligeramente distinta al scoring oficial, lo que altera el resultado en buques borderline; el script `scripts/predict.py` del repositorio reproduce el encuadre exacto de la evaluacion.
- No es un modelo de lenguaje: no ofrece generacion de texto ni razonamiento; su salida son cajas y etiquetas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mymadhavyadav07/shiprs-yolo26m-obb
- Repositorio de codigo y documentacion: https://github.com/mymadhavyadav07/shiprs-yolo-obb
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/mymadhavyadav07/shiprs-ship-detector
