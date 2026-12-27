# HTMHRQ/agrisense-yolo11m

## Resumen
AgriSense-yolo11m es un detector de objetos basado en YOLO11m (Ultralytics), orientado a la deteccion de sintomas de enfermedades en fotografias de plantas de fresa, tomate y judia. Identifica las lesiones con cajas delimitadoras y clasifica cada una en una de 12 clases (enfermedades) especificas por cultivo. El modelo actua como modulo de diagnostico fotografico del prototipo AgriSense AI, desarrollado por el autor HTMHRQ (HAYTHAMEL-HARRAQ) para agricultores de la region de Souss-Massa (Marruecos).

Se trata de un modelo pequeno (20 M parametros, 67,8 GFLOPs) que se apoya en la libreria `ultralytics` y en la arquitectura de detector YOLO11 en variante media. Su relevancia actual es practica: es un ejemplo real de finetuning de un detector generico a un dominio agrario muy especifico, con metricas de validacion publicadas y un uso demostrado en un prototipo de precision agriculture. El conjunto de datos y la mayor parte de la documentacion tecnica aun no estan completos, por lo que debe considerarse un artefacto experimental o de prototipo y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, familia YOLO11) |
| Parametros totales | 20,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no tiene entrada de texto; etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | pesos `.pt` de Ultralytics (torch/ultralytics checkpoint); no se menciona GGUF ni ONNX |

## Arquitectura y entrenamiento
YOLO11m es un detector de objetos de una etapa (single-stage) con backbone y neck convolucionales y cabeza de prediccion densa. La cabeza predice simultaneamente la caja (regresion de coordenadas) y la clase (12 clases), por lo que el modelo resuelve deteccion y clasificacion en una sola pasada. El modelo base esta construido sobre Ultralytics 8.4.262 y tiene 20,0 M parametros con 67,8 GFLOPs, lo que se corresponde con la variante "m" (media) de la familia YOLO11.

El entrenamiento se realizo durante 100 epocas sobre una GPU Tesla T4 en Kaggle, con un tiempo total de 1,47 h, partiendo de los pesos preentrenados de YOLO11m. No se proporciona informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, la fuente, la licencia del conjunto de datos ni si hubo aumento de datos o ajustes especificos. Tampoco se especifica si se aplico decodificacion especulativa o alguna innovacion tecnica mas alla del propio YOLO11.

## Capacidades
- Deteccion de objetos en imagenes: devuelve cajas (`xyxy`), etiqueta de clase y puntuacion de confianza por cada objeto.
- Clasificacion en 12 enfermedades especificas para tres cultivos: fresa (8 clases), tomate (3 clases) y judia (2 clases). Las clases de fresa cubren angular leaf spot, anthracnose fruit rot, blossom blight, gray mold, leaf spot, powdery mildew en fruto y en hoja y leaf spot.
- Localizacion espacial de las lesiones, no solo la etiqueta global de la imagen: util para marcar regiones concretas en la foto.
- Inferencia rapida: 4,6 ms por imagen en una Tesla T4, adecuada para procesamiento por lotes o aplicaciones casi en tiempo real.
- Soporte de tool calling / function calling: no aplica (no es un LLM).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica; las etiquetas de clase estan en ingles.
- Capacidad especial: umbral de confianza configurable (`conf=0.25` en el ejemplo de la model card); no dispone de modo "thinking".

## Casos de uso
- Diagnostico asistido en campo para agricultores: el usuario fotografia una hoja o fruto y el modelo devuelve las cajas de las lesiones con la enfermedad detectada, lo que permite una primera orientacion antes de consultar a un agronomo.
- Aplicacion movil de codigo abierto para asesoramiento agricola: dado el bajo peso (20 M parametros) y la inferencia rapida (4,6 ms en T4), puede empaquetarse en una app Android/iOS o un cuaderno de campo digital.
- Seguimiento de plagas en invernadero: el modelo se puede ejecutar periodicamente sobre imagenes de camaras fijas para monitorizar la evolucion de una enfermedad (por ejemplo, mildiu polvoso en hoja de fresa) mediante conteo de detecciones a lo largo del tiempo.
- Clasificacion previa en pipelines de vision agricola: usar el modelo como primer filtro para marcar imagenes con sintomas y enviar solo las positivas a un humano o a un modelo mas grande para revision.
- Prototipos de investigacion en agricultura de precision: integrado en el prototipo AgriSense AI para validar la viabilidad de la deteccion de enfermedades en cultivos locales (region de Souss-Massa).
- Generacion de inventarios anotados: el modelo puede generar automaticamente cajas y etiquetas como punto de partida para anotar un nuevo conjunto de datos (pre-etiquetado) y luego revisar manualmente.
- Educacion y demostraciones tecnicas: ejemplo didactico de finetuning de YOLO11 en un dominio especifico, con metricas de validacion por clase publicadas.

## Benchmarks y rendimiento
Datos de validacion publicados en la model card: 1.416 imagenes, 3.193 objetos; precision global 0,917; recall 0,886; mAP50 0,917; mAP50-95 0,753; 4,6 ms por imagen en Tesla T4.

| Clase | Imagenes | Instancias | Precision | Recall | mAP50 | mAP50-95 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Beans_Angular_LeafSpot | 83 | 277 | 0,720 | 0,711 | 0,693 | 0,438 |
| Beans_Rust | 97 | 463 | 0,823 | 0,825 | 0,873 | 0,614 |
| Strawberry_Angular_LeafSpot | 166 | 193 | 0,936 | 0,902 | 0,958 | 0,762 |
| Strawberry_Anthracnose_Fruit_Rot | 47 | 85 | 0,937 | 0,881 | 0,919 | 0,713 |
| Strawberry_Blossom_Blight | 104 | 161 | 0,988 | 0,981 | 0,999 | 0,895 |
| Strawberry_Gray_Mold | 192 | 200 | 0,937 | 0,920 | 0,939 | 0,673 |
| Strawberry_Leaf_Spot | 199 | 779 | 0,930 | 0,861 | 0,927 | 0,831 |
| Strawberry_Powdery_Mildew_Fruit | 77 | 151 | 0,902 | 0,793 | 0,848 | 0,687 |
| Strawberry_Powdery_Mildew_Leaf | 155 | 584 | 0,853 | 0,763 | 0,862 | 0,735 |
| Tomato_Blight | 100 | 100 | 0,986 | 0,990 | 0,988 | 0,863 |
| Tomato_Leaf_Mold | 101 | 101 | 0,994 | 1,000 | 1,000 | 0,882 |
| Tomato_Spider_Mites | 99 | 99 | 0,995 | 1,000 | 1,000 | 0,946 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion; por tamano (20 M parametros en FP32, aproximadamente 80 MB de pesos) es esperable un consumo muy bajo, del orden de cientos de MB a un par de GB incluyendo buffers de activacion, pero no hay medicion oficial.
- GPU recomendadas: la model card solo reporta entrenamiento e inferencia en Tesla T4. No se mencionan A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, por tamano y naturaleza del modelo (20 M parametros) es compatible con GPUs de consumo y tambien con CPU, aunque no hay datos publicados de latencia en esos entornos.
- Opciones de despliegue: el modelo se distribuye como `.pt` de Ultralytics y la model card muestra uso con `ultralytics.YOLO` y `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision); no se menciona exportacion a ONNX, TensorRT o CoreML.
- Latencia y throughput: 4,6 ms por imagen en Tesla T4 (inferencia). No hay datos de throughput por lote.

## Comparativa con modelos similares
No se han publicado comparativas con modelos equivalentes en la informacion disponible. Como referencia de la propia familia, el modelo se basa en YOLO11m de Ultralytics, pero no se ofrecen resultados frente a otras variantes de YOLO11 ni frente a otros detectores de enfermedades de plantas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| AgriSense-yolo11m | 20,0 M | no aplica | mAP50 0,917 / mAP50-95 0,753 | AGPL-3.0 | Hugging Face |
| Otros detectores de enfermedades | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: el entrenamiento se realizo con un dataset del que no se detalla fuente, licencia ni composicion; el modelo puede verse sesgado hacia las condiciones de captura de ese dataset.
- Riesgo de sobreajuste a fotos de laboratorio: las tres clases de tomate obtienen metricas casi perfectas (mAP50 0,988-1,000) con una sola instancia por imagen, y la model card advierte que las fotos parecen de laboratorio (una hoja sobre fondo plano). En fotos de campo es esperable una precision menor.
- Clases mas debiles: las dos clases de judia son las peores, especialmente `Beans_Angular_LeafSpot` (mAP50 0,693, mAP50-95 0,438). `Strawberry_Powdery_Mildew_Fruit` tambien tiene recall bajo (0,793).
- Dominio no validado: el modelo no se ha probado en fotos reales de granjas marroquies y no cubre citricos.
- Riesgo de alucinacion / falsos positivos: como todo detector, puede producir cajas con confianza aceptable en regiones sin sintomas; la confianza por defecto en el ejemplo es 0,25 y conviene ajustar el umbral segun el caso.
- No es una herramienta de decision clinica: la propia model card indica que es una ayuda a la decision y que el diagnostico debe confirmarse por un agronomo antes de cualquier tratamiento.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que afecta a los pesos y a los trabajos derivados; el uso comercial es posible pero con obligaciones de compartir el codigo bajo la misma licencia y de ofrecer el fuente a los usuarios del servicio. Conviene revisar el cumplimiento legal antes de integrarlo en un producto propietario.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el dataset esta descrito como "pendiente de describir por el autor", por lo que la reproducibilidad no esta garantizada.
- Idiomas: las etiquetas de clase estan en ingles; no hay interfaz multilingue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/HTMHRQ/agrisense-yolo11m
- Repositorio del proyecto AgriSense AI: https://github.com/HAYTHAMEL-HARRAQ/agrisense-ai
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
