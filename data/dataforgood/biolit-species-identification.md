# DataForGood/biolit-species-identification

## Resumen

Biolit-species-identification es un sistema de visión por computador en dos etapas desarrollado por DataForGood (saison 14) para el proyecto ciudadano Biolit, en el que observadores fotografían fauna y flora del litoral francés. El modelo resuelve la identificación taxonómica automática de especies costeras a partir de fotografías: primero localiza el espécimen principal y determina si es planta o animal, y después clasifica el recorte resultante dentro de la taxonomía TAXREF hasta nivel de especie, familia, orden, clase, filo o reino.

La primera etapa es un YOLOv8s fine-tuneado sobre aproximadamente 1.400 fotos anotadas manualmente, exportado a ONNX (opset 18) para inferencia sin PyTorch ni Ultralytics. La segunda etapa combina el encoder visual congelado de BioCLIP-2 (imagen 224×224 a vector de 768 dimensiones) con dos clasificadores complementarios: una regresión logística multinomial y un esquema de prototipos por especie que fusiona embeddings visuales y textuales de BioCLIP-2.

El interés del modelo reside en su enfoque híbrido entre detección genérica y clasificación foundation-model, con un pipeline completamente ONNX que solo requiere onnxruntime, numpy y Pillow. Cubre 461 especies, 273 familias, 134 órdenes, 34 clases, 18 filos y 5 reinos, con una precisión global de 0,729 en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline en dos etapas: YOLOv8s (deteccion) + BioCLIP-2 ViT congelado con cabezas de clasificacion (regresion logistica + prototipos) |
| Parametros totales | no disponible (repo de 1,5 GB; encoder visual ONNX de 1,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 en los artefactos ONNX publicados; no se documentan otras precisiones |
| Idiomas soportados | no disponible (clasificacion taxonomica, sin entrada de texto en inferencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18) para deteccion y clasificacion; `.pt` PyTorch (Ultralytics 8.0.81) como referencia de deteccion; `.npz` y `.pkl` para prototipos, features y lookup taxonomico |

## Arquitectura y entrenamiento

La etapa de deteccion es un YOLOv8s fine-tuneado sobre unas 1.400 fotos Biolit anotadas a mano, con dos clases (`plant` y `animal`). La entrada es una imagen RGB letterboxeada de `(1, 3, 640, 640)` con valores en `[0, 1]`, y la salida es un tensor `(1, 6, 8400)` con cuatro coordenadas de caja y dos puntuaciones por cada una de las 8.400 cajas candidatas. Se conserva unicamente la deteccion de mayor confianza y, si su confianza es inferior a 0,4, no se genera recorte. El export ONNX fue verificado frente al modelo PyTorch original: las diferencias son de 0,001 px en las cajas y 0,000004 en las puntuaciones.

La etapa de clasificacion congela el encoder visual de BioCLIP-2 en FP32 y lo usa para proyectar cada recorte a un vector de 768 dimensiones. Sobre ese vector se combinan dos clasificadores con pesos 0,5/0,5: una regresion logistica multinomial sobre vectores estandarizados y un esquema de prototipos en el que cada especie con al menos tres fotos tiene un vector que mezcla la media de sus imagenes con el embedding textual de BioCLIP-2. La probabilidad de niveles superiores se obtiene sumando las probabilidades de las especies contenidas, y la decision final escoge el nivel taxonomico mas fino cuya probabilidad supera su umbral especifico (especie 0,40; familia 0,20; orden 0,20; clase 0,10; filo 0,10; reino 0,10). Los umbrales y el peso de fusion se ajustaron sobre el conjunto de validacion. El modelo final se reentreno sobre entrenamiento mas validacion.

Los datos son fotos Biolit con un decoupage por salida (todas las fotos de una misma excursion quedan en el mismo split): 8.696 imagenes de entrenamiento (679 especies, 2.468 salidas), 1.537 de validacion (341 especies, 483 salidas) y 1.582 de test (347 especies, 486 salidas). El codigo de entrenamiento esta en la rama `feat/ml-classification-training`.

## Capacidades

- Deteccion de especimenes en fotografias de campo con dos clases semanticas: planta o animal.
- Clasificacion taxonomica jerarquica hasta nivel de especie sobre 461 clases, con agregacion a familia (273), orden (134), clase (34), filo (18) y reino (5).
- Fusion de senal visual y textual mediante embeddings de BioCLIP-2, lo que permite clasificar especies con pocas imagenes de referencia (minimo tres).
- Decision con abandono controlado: si ningun nivel supera su umbral, el modelo no fuerza una prediccion de especie.
- Inferencia sin PyTorch: el pipeline completo funciona con onnxruntime, numpy y Pillow.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No es un modelo multilingue ni procesa lenguaje natural; la salida es una etiqueta taxonomica y una probabilidad.

## Casos de uso

- Ciencia ciudadana en el litoral: integrar el pipeline en la aplicacion de Biolit para que los observadores reciban una sugerencia taxonomica inmediata al subir una foto, con la posibilidad de confirmar o corregir la identificacion.
- Triaje de grandes volumenes de fotos: procesar lotes de imagenes de una salida de campo y preclasificarlas por especie o familia para que los expertos revisen solo los casos de baja confianza.
- Monitorizacion de biodiversidad costera: agregar las predicciones por transecto o playa para detectar cambios en la composicion de especies a lo largo del tiempo.
- Herramientas educativas de identificacion: desplegar el modelo en una web o aplicacion movil que muestre la jerarquia taxonomica probable de un especimen, con umbrales que permiten abstenerse cuando la evidencia es debil.
- Curado de datasets biologicos: usar las predicciones de alta confianza para preetiquetar nuevas fotos y reducir el coste de anotacion manual antes de la revision humana.
- Investigacion en vision aplicada a biodiversidad: servir como baseline reproducible en ONNX para comparar estrategias de clasificacion taxonomica jerarquica con foundation models como BioCLIP-2.
- Despliegue en entornos con recursos limitados: al no requerir PyTorch y usar ONNX Runtime, puede ejecutarse en servidores modestos o en el borde sin dependencias pesadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1.582 imagenes):

| Modelo | Precision global | Predicciones a especie | Precision a especie | Precision a familia |
|---|---|---|---|---|
| v3 (actual) | 0,729 | 960 (60,7 %) | 0,795 | 0,771 |
| v2 (reentrenada) | 0,685 | 892 (56,4 %) | 0,745 | 0,763 |

Sobre los 1.216 recortes generados por el detector, la version actual obtiene una precision global de 0,706, desciende hasta especie en el 76 % de los casos y acierta el 78 % de las veces en ese nivel.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el encoder visual ONNX ocupa 1,2 GB en FP32 y las cabezas de clasificacion 3,5 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el pipeline completo en FP32; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, practicamente cualquier modelo moderno (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JavaScript, movil), con dependencias minimas de numpy y Pillow; el `.pt` de deteccion permite usar Ultralytics 8.0.81 si se prefiere PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto de uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biolit-species-identification | YOLOv8s + BioCLIP-2 + cabezas | 461 especies, jerarquia hasta reino | Fauna y flora costera francesa | Apache 2.0 | Hugging Face (DataForGood) |
| BioCLIP-2 (imageomics) | ViT contrastivo imagen-texto | Zero-shot sobre amplio rango taxonomico | Clasificacion biologica general | no disponible en la informacion | Hugging Face (imageomics) |
| YOLOv8 (Ultralytics) | Detector generico | 80 clases COCO | Deteccion de objetos general | AGPL-3.0 / comercial | Ultralytics |

La comparativa directa con otros sistemas de identificacion de especies costeras no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con fotos de Biolit del litoral frances; su rendimiento fuera de ese dominio (otras geografias, otras condiciones de captura) no esta documentado.
- La deteccion solo distingue dos clases (planta, animal); no localiza multiples especimenes ni proporciona cajas por especie.
- Si la confianza del detector baja de 0,4, no se genera recorte y el pipeline no produce clasificacion.
- La clasificacion a especie alcanza una precision de 0,795 sobre las predicciones que llegan a ese nivel, lo que implica un porcentaje relevante de errores que requiere validacion humana en contextos cientificos.
- No se documentan sesgos especificos, pero al depender de fotos de ciencia ciudadana puede heredar sesgos de muestreo (especies mas fotografiadas, condiciones de luz, regiones costeras concretas).
- Riesgo de alucinacion taxonomica: el esquema de agregacion por suma puede asignar probabilidad a niveles superiores aunque la especie sea incorrecta; los umbrales mitigan pero no eliminan este riesgo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base BioCLIP-2 y YOLOv8 tienen sus propias condiciones que conviene revisar antes de un despliegue productivo.
- No hay soporte de texto ni de idiomas; la salida es una etiqueta taxonomica y una probabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DataForGood/biolit-species-identification
- Proyecto Biolit: https://www.biolit.fr
- BioCLIP-2 (encoder visual base): https://huggingface.co/imageomics/bioclip-2
- Modelo base de deteccion: https://huggingface.co/Ultralytics/YOLOv8
- Descarga de la etapa de deteccion: https://huggingface.co/DataForGood/yolov8_biolit_crop
- DataForGood: https://dataforgood.fr
