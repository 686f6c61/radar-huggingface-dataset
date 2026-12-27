# LibreYOLO/LibreYOLO26n-pose

## Resumen

LibreYOLO26n-pose es la variante nano del modelo LibreYOLO26 de LibreYOLO, especializada en estimación de pose (detección de puntos clave) sobre personas. Dado un fotograma de 640 x 640 píxeles, detecta cada persona presente y localiza sus 17 puntos clave del esqueleto definidos en el conjunto COCO. El modelo pertenece a una familia completa de la misma arquitectura disponible en tareas de detección, segmentación, orientación y clasificación, y en cinco escalas (n, s, m, l y xl).

Con 4,39 millones de parámetros y 9,7 GFLOPs, LibreYOLO26n-pose está pensado para inferencia en tiempo real en hardware modesto: declara 2,05 ms por imagen en una GPU NVIDIA T4. Su relevancia actual radica en que se publica con licencia Apache 2.0, a diferencia de otros detectores YOLO de uso extendido cuyas licencias son más restrictivas, y en que se distribuye a través de la librería `libreyolo` a partir de la versión 1.10.0.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: su contexto de entrada es la resolución de imagen (640 x 640) y no tiene capacidades lingüísticas ni de generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector YOLO de una etapa con backbone HGNetv2 y cabeza de puntos clave (pipeline `keypoint-detection`) |
| Parámetros totales | 4,39 M |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (inferencia sobre imágenes de 640 x 640 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de visión; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (18,3 MB, SHA-256 `dcce...`); empaquetado en la librería PyTorch |
| Configuración de cómputo | 9,7 GFLOPs |
| Puntos clave por persona | 17 (esquema COCO) |
| Resolución de entrada | 640 x 640 |
| Librería | `libreyolo` (v1.10.0 o posterior) |
| Modelo base | LibreYOLO/LibreYOLO26n (fine-tuning para pose) |

## Arquitectura y entrenamiento

LibreYOLO26n-pose sigue la arquitectura YOLO de una etapa con backbone HGNetv2, la misma estructura que LibreYOLO26, adaptada con una cabeza de regresión de puntos clave que devuelve 17 coordenadas por cada persona detectada. El modelo no emplea mezcla de expertos ni otros mecanismos dispersos: todos los parámetros (4,39 M) participan en cada inferencia.

El entrenamiento se documenta en cuatro fases encadenadas: (1) el backbone HGNetv2 parte del punto de control de D-FINE entrenado sobre Objects365, `dfine_s_obj365.pth`, que a su vez arranca de pesos de PaddleClas sobre ImageNet, con las primeras capas propias de LibreYOLO; (2) el detector completo se entrena sobre Objects365 v2, dando lugar a LibreYOLO26n-obj365; (3) se hace fine-tuning sobre COCO train2017, obteniendo LibreYOLO26n; y (4) ese detector se reentrena para estimación de pose sobre COCO train2017, produciendo este modelo. Todo el material procede del conjunto `detection-datasets/coco`. No se detalla en la información disponible el número de tokens o de épocas, la composición exacta de la pérdida ni si hubo etapas de ajuste por refuerzo.

## Capacidades

- Detección de personas en imagen con asociación de sus 17 puntos clave COCO por individuo.
- Estimación de pose 2D a partir de imágenes fijas o fotogramas de vídeo a 640 x 640 píxeles.
- Inferencia en tiempo real con 9,7 GFLOPs por imagen, adecuada para flujos de vídeo de alta tasa de fotogramas.
- Salida lista para análisis de postura, ángulos articulares y seguimiento de esqueleto.
- Integración mediante API de Python: `LibreYOLO("LibreYOLO26n-pose.pt")` con descarga automática de pesos.
- Guardado de visualizaciones con el parámetro `save=True`.
- No dispone de tool calling, razonamiento multietapa, capacidades de agentes ni de generación de texto.

## Casos de uso

- **Análisis de vídeo vigilancia en tiempo real**: procesar flujos de cámara IP o CCTV con baja latencia y detectar la presencia de personas y su postura; el modelo está optimizado para escenas con múltiples sujetos.
- **Sistemas de vigilancia de caídas en residencias de mayores**: los 17 puntos clave permiten calcular ángulos del torso y las extremidades y disparar alertas cuando se identifica una caída.
- **Análisis de rendimiento deportivo**: medir ángulos articulares en entrenamientos de atletismo o ciclismo, con detección por fotograma; los 4,39 M de parámetros permiten despliegue en dispositivos embebidos junto a la cámara.
- **Retroalimentación en aplicaciones de fitness y yoga**: verificar la postura del usuario en tiempo real a partir de una webcam doméstica y corregir posiciones incorrectas.
- **Interacción humano-computadora y control por gestos**: seguir el esqueleto de los brazos y manos para comandos por gestos, dentro de un pipeline más amplio que use las coordenadas devueltas.
- **Robótica y drones**: estimar la orientación y postura de operarios en entornos industriales para seguridad laboral, aprovechando la inferencia en menos de 3 ms por milisegundo en T4.
- **Etiquetado semi-automático de datos**: usar el modelo en fase de pre-etiquetado para acelerar la producción de datasets propios de pose y revisar las predicciones manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados por terceros):

| Modelo | Keypoint mAP 50:95 | Parámetros (M) | FLOPs (G) | T4 (ms) |
|:--|--:|--:|--:|--:|
| **LibreYOLO26n-pose** | **56,9** | **4,39** | **9,7** | **2,05** |
| LibreYOLO26s-pose | 66,3 | 11,72 | 30,0 | 4,03 |
| LibreYOLO26m-pose | 69,0 | 16,69 | 43,4 | 4,98 |
| LibreYOLO26l-pose | 71,1 | 36,28 | 99,2 | 8,82 |
| LibreYOLO26xl-pose | 72,4 | 59,99 | 175,3 | 14,09 |

El dataset de evaluación es COCO val2017. La métrica declarada oficialmente es un keypoint mAP 50:95 de 56,94.

## Requisitos de hardware

- **VRAM estimada**: no disponible; con 4,39 M parámetros y 9,7 GFLOPs el modelo cabe con holgura en tarjetas de gama baja, aunque los requisitos exactos dependen del batch y de la resolución de inferencia.
- **GPU recomendadas para producción**: NVIDIA T4 (referencia declarada por el autor con 2,05 ms por imagen), A10, A100 y H100 con alto throughput.
- **Compatibilidad consumer**: al tratarse de un modelo de 4,39 M parámetros es apto para GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y para aceleradores embebidos tipo Jetson, siempre que el framework de PyTorch esté instalado.
- **Opciones de despliegue**: `libreyolo` (API de Python y CLI), con empaquetado estándar de PyTorch. La información disponible no menciona exportación a ONNX, TensorRT, OpenVINO ni integración con vLLM o llama.cpp, dado que no es un modelo de lenguaje.
- **Latencia**: 2,05 ms por imagen 640 x 640 en T4 según el autor; no se proporcionan cifras de throughput agregado ni de latencia en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Keypoint mAP 50:95 | T4 (ms) | Licencia | Disponibilidad |
|:--|--:|--:|--:|:--|:--|
| **LibreYOLO26n-pose** | 4,39 | 56,9 | 2,05 | Apache 2.0 | Hugging Face y `libreyolo` |
| LibreYOLO26s-pose | 11,72 | 66,3 | 4,03 | Apache 2.0 | Hugging Face y `libreyolo` |
| LibreYOLO26m-pose | 16,69 | 69,0 | 4,98 | Apache 2.0 | Hugging Face y `libreyolo` |
| LibreYOLO26l-pose | 36,28 | 71,1 | 8,82 | Apache 2.0 | Hugging Face y `libreyolo` |
| LibreYOLO26xl-pose | 59,99 | 72,4 | 14,09 | Apache 2.0 | Hugging Face y `libreyolo` |

No se dispone de datos en la información proporcionada sobre otros detectores de pose comparables (por ejemplo, variantes de la familia YOLO oficial o MediaPipe), por lo que la comparación se limita a las escalas de la propia familia LibreYOLO26.

## Limitaciones y advertencias

- Los resultados de benchmark son los declarados por el autor en el model-index (`verified: false`), por lo que no cuentan con verificación independiente.
- La información disponible no documenta sesgos conocidos del conjunto COCO, pero este tipo de modelos suele degradarse en condiciones de oclusión severa, cuerpos fragmentados por el encuadre o escenas con iluminación extrema.
- El esquema de 17 puntos clave COCO deja fuera puntos de la cara, los dedos y los pies en detalle; no cabe esperar precisión fina en manos.
- La resolución de entrada fija de 640 x 640 implica pérdida de detalle en personas pequeñas o lejanas.
- No se especifica ningún tipo de cuantización soportada oficialmente, lo que limita el despliegue en aceleradores que la requieran sin conversión adicional.
- La licencia Apache 2.0 permite uso comercial sin restricciones del tipo AGPL; conviene revisar el archivo NOTICE del repositorio para las atribuciones de los pesos base (D-FINE, PaddleClas).
- El repositorio aún no registra descargas ni valoraciones en Hugging Face (0 descargas, 0 likes) en el momento de la consulta, dato relevante para evaluar la madurez del ecosistema comunitario.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/LibreYOLO/LibreYOLO26n-pose)
- [Repositorio GitHub de LibreYOLO](https://github.com/LibreYOLO/libreyolo)
- [Repositorio GitHub con la metodología (paper repo)](https://github.com/LibreYOLO/libreyolo26)
- [Documentación de LibreYOLO26](https://www.libreyolo.com/docs/models/libreyolo26)
- [Notebook de inicio rápido en Colab](https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb)
- [Colección de todos los modelos LibreYOLO26 en Hugging Face](https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80)
- [Modelo base LibreYOLO/LibreYOLO26n](https://huggingface.co/LibreYOLO/LibreYOLO26n)
- [Punto de control D-FINE de origen](https://huggingface.co/Peterande/D-FINE/blob/main/dfine_s_obj365.pth)
