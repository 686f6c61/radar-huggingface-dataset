# FishingROV/scallop_yolo26x_lr_1280_v2

## Resumen

Scallop YOLO26x L/R 1280 v2 es un detector de objetos basado en la arquitectura YOLO26x de Ultralytics, desarrollado por el proyecto independiente FishingROV para la identificacion de vieiras (Pecten maximus) en habitats marinos naturales. El modelo resuelve un problema de deteccion multiclase en imagenes submarinas capturadas mediante video descendente, distinguiendo cinco categorias: vieira viva, king, queen, muerta y en hueco (recessed). Se distribuye como pesos entrenados a partir del dataset abierto del estudio de UHI Shetland y la Universidad de St Andrews, y esta pensado como profesor o generador de pseudo-etiquetas dentro del pipeline de FishingROV.

La relevancia del modelo es acotada y debe entenderse en su contexto: la propia model card lo describe como una salida de investigacion provisional, no como una herramienta validada de sondeo o evaluacion de stock. El autor retiro las metricas anteriormente publicadas por problemas metodologicos en los conjuntos de evaluacion (escasa presencia de fondos marinos vacios y uso de recortes o teselas no representativas de fotogramas completos). El unico dato vigente es un F1 de aproximadamente el 50% sobre imagenes de test retenidas, incluyendo fondo marino vacio, lo que sitúa al modelo en un regimen de propuesta que requiere verificacion humana.

El flujo de trabajo L/R parte de fotogramas de 1920x1080 divididos en paneles izquierdo y derecho, cada uno reescalado a 1280 px para la deteccion. El repositorio ocupa 0,1 GB y contiene `best.pt`, `results.csv` y `class_eval_best.json`. No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuyen `best.pt` y TorchScript; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica a deteccion de imagenes) |
| Licencia | AGPL-3.0 para pesos y codigo; datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch/pickle) y TorchScript; el autor indica que las versiones nuevas son safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26x, un detector de objetos de una etapa de la familia Ultralytics, en su variante de mayor capacidad (sufijo `x`). La entrada se construye a partir de fotogramas de 1920x1080 divididos en paneles izquierdo y derecho, cada uno renderizado a escala 1280 px, lo que define el flujo L/R caracteristico del proyecto. La salida es una deteccion multiclase con cinco categorias: scallop, king, queen, dead y recessed.

Los datos de entrenamiento derivan del dataset abierto del estudio de identificacion de vieiras de Harlow, Ovchinnikova y James (2023, Zenodo; 2025, PLOS ONE), compuesto por imagenes de video descendente recogidas por NatureScot y Marine Scotland en el marco del proyecto EMFF. Las modificaciones aplicadas por FishingROV consisten en la division de fotogramas en paneles L/R a 1280 px y la conversion de etiquetas al formato YOLO con cinco clases. No se documentan en la informacion disponible el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento, destilacion o ajuste fino adicional. Tampoco se detalla ninguna innovacion tecnica especifica mas alla del propio flujo L/R.

## Capacidades

- Deteccion de objetos en imagenes submarinas con cinco clases: scallop, king, queen, dead y recessed.
- Funcion de profesor o generador de pseudo-etiquetas dentro del pipeline de FishingROV.
- Procesamiento de fotogramas de video descendente divididos en paneles izquierdo y derecho a 1280 px.
- Salida de detecciones en formato YOLO, integrable en flujos de anotacion y revision.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documentan capacidades de vision mas alla de la deteccion de objetos (sin segmentacion, sin descripcion de imagenes, sin audio).

## Casos de uso

- Pseudo-etiquetado para revision humana: el modelo genera propuestas de deteccion sobre fotogramas de sondeo que un anotador verifica y corrige, acelerando la construccion de nuevos conjuntos de datos etiquetados.
- Prellenado de datasets de investigacion marina: dado su F1 de aproximadamente el 50% incluyendo fondo vacio, resulta adecuado como primer paso de anotacion asistida, no como fuente de verdad.
- Deteccion preliminar de vieiras en video descendente: el flujo L/R a 1280 px permite procesar fotogramas de 1920x1080 divididos en paneles, util para triaje inicial de material de sondeo.
- Distincion de clases de interes biologico: la separacion entre scallop, king, queen, dead y recessed permite clasificar observaciones preliminares y priorizar la revision de ejemplares muertos o en hueco.
- Experimentacion academica con YOLO26x en dominio submarino: sirve como punto de partida reproducible para comparar variantes de deteccion en habitats marinos naturales.
- Integracion en pipelines de anotacion con Ultralytics: al usar la libreria Ultralytics, puede cargarse en scripts de inferencia por lotes para preprocesar grandes volumenes de fotogramas antes de la revision experta.
- Docencia y prototipado en vision subacuatica: util para demostrar el flujo completo desde datos abiertos hasta un detector funcional, con la advertencia explicita de que no es una herramienta de evaluacion de stock.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card retira expresamente las cifras anteriores y solo mantiene un F1 de aproximadamente el 50% sobre imagenes de test retenidas, incluyendo fondo marino vacio, medido por FishingROV. No se dispone de MMLU, HumanEval, GSM8K ni de metricas de deteccion (mAP, precision, recall) desglosadas por clase en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un YOLO26x con entrada a 1280 px, la demanda de memoria es moderada, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; por la familia del modelo, cabria esperar ejecucion en GPU de consumo, pero el autor no publica requisitos.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: la libreria declarada es Ultralytics; el autor menciona que las versiones nuevas son safetensors y ONNX, lo que habilita despliegue con ONNX Runtime, pero no se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Modelo provisional de investigacion: el autor lo describe como salida temprana, no como pipeline actual ni herramienta validada de sondeo o evaluacion de stock.
- Rendimiento limitado: F1 de aproximadamente el 50% sobre test retenido incluyendo fondo vacio; toda salida debe tratarse como propuesta sujeta a verificacion humana.
- Metricas retiradas: las cifras anteriores se midieron en conjuntos con pocos fotogramas de fondo vacio o en recortes y teselas no representativos de fotogramas completos de sondeo.
- Riesgo de falsos positivos y falsos negativos en un dominio visual dificil (iluminacion variable, turbidez, oclusion, fondo marino heterogeneo); no se documentan analisis de sesgo por clase ni por condiciones de captura.
- Formato `.pt` y TorchScript basados en pickle de Python: pueden ejecutar codigo al cargarse; el autor recomienda cargarlos solo desde el repositorio oficial.
- Licencia AGPL-3.0 en pesos y codigo: el uso en productos de codigo cerrado o propietarios requiere una licencia Enterprise de Ultralytics; los datos de entrenamiento estan bajo CC BY 4.0 y exigen mantener la atribucion indicada en la model card.
- El modelo no es una colaboracion ni cuenta con el respaldo de los autores del dataset, sus instituciones, NatureScot o Marine Scotland; la atribucion no implica endorsement.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a un detector de imagenes, pero tampoco se documenta el rendimiento por clase ni por tipo de sustrato marino.
- Uso en produccion: no recomendado como sistema autonomo de decision; cualquier aplicacion requiere supervision humana y validacion sobre el dominio concreto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FishingROV/scallop_yolo26x_lr_1280_v2
- Sitio del proyecto FishingROV: https://fishingrov.com
- Dataset de origen (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Paper asociado (PLOS ONE): https://doi.org/10.1371/journal.pone.0327824
- Proyecto EMFF y datos de sondeo (Pasco et al. 2021): https://doi.org/10.7489/12365-1
- Licencia de Ultralytics: https://www.ultralytics.com/license
