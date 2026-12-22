# berkimren/coyl1-wheat-midge-larvae-yolo26s-640-v1

## Resumen

`coyl1-wheat-midge-larvae-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, entrenado para localizar y contar larvas de mosquito del trigo (mosca de la flor del trigo) en imágenes de smartphone. El modelo distingue dos clases: `orange_midge` (*Sitodiplosis mosellana*) y `yellow_midge` (*Contarinia tritici*). Lo publica el usuario `berkimren` en Hugging Face y está pensado para monitorización de plagas en agricultura.

Se entrenó a partir de pesos preentrenados en COCO durante hasta 100 épocas, con resolución de entrada de 640 px, sobre el dataset COYL-1 (409 imágenes de smartphone con 69.063 cajas anotadas). Es relevante porque automatiza un recuento manual que normalmente se hace inspeccionando trampas o muestras en agua, y porque publica métricas por clase y por umbral de IoU junto con el dataset de origen, lo que facilita la reproducibilidad.

El modelo es pequeño y ligero (repo de 0,0 GB, pesos `best.pt`), por lo que es desplegable en hardware modesto, aunque su licencia AGPL-3.0 impone restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` de Ultralytics; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa de la familia YOLO26S de Ultralytics, inicializado con pesos preentrenados en COCO y ajustado fino hasta 100 épocas en una sola GPU sobre la plataforma EVREN. La resolución de entrenamiento e inferencia es de 640 px. No se documentan innovaciones técnicas adicionales, funciones de pérdida ni detalles del optimizador en la información disponible.

Los datos de entrenamiento son el dataset COYL-1 (CC BY 4.0, DOI 10.5281/zenodo.24393006): 409 imágenes de smartphone de larvas flotando en un recipiente de vidrio con agua, con 69.063 cajas anotadas (48.634 de `orange_midge` y 20.429 de `yellow_midge`), entre 3 y 1.010 larvas por imagen. Las imágenes se redimensionaron a lado largo de 3000 px con JPEG calidad 92. La partición usada fue 292 imágenes de entrenamiento, 51 de validación y 66 de test (fusionando test y test2), más 115 imágenes no listadas en el fichero de partición (mayoritariamente solo `yellow_midge`) añadidas al entrenamiento.

## Capacidades

- Detección de objetos en imágenes con dos clases: `orange_midge` y `yellow_midge`.
- Recuento de instancias por imagen (hasta más de 1.000 larvas por imagen en el dataset).
- Inferencia sobre imágenes de smartphone a 640 px mediante la API de Ultralytics.
- Salida de cajas delimitadoras con clase y puntuación de confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto.
- No tiene capacidades multilingües ni de visión general fuera del dominio de larvas de mosquito del trigo.

## Casos de uso

- Monitorización de plagas en campo: el modelo detecta y cuenta larvas en fotografías tomadas con smartphone de muestras de agua, sustituyendo el recuento manual y permitiendo estimar la presión de plaga por parcela.
- Seguimiento temporal de poblaciones: al procesar series de imágenes de la misma trampa o muestra a lo largo de la campaña, se obtienen curvas de abundancia de `orange_midge` y `yellow_midge` para decidir umbrales de tratamiento.
- Alertas tempranas en agricultura de precisión: integrado en una app móvil o pipeline de servidor, el modelo puede marcar imágenes con recuentos anómalos para revisión agronómica.
- Validación de muestreos manuales: como segunda opinión sobre conteos humanos en laboratorio, aprovechando la precisión del 84,2 % y el recall del 64,0 % declarados.
- Investigación entomológica: generación de conteos estandarizados y reproducibles en estudios comparativos entre localidades o variedades de trigo.
- Automatización de pipelines de imagen en campo: el modelo es lo bastante ligero para ejecutarse en GPU de consumo o en dispositivos edge junto a la captura de imagen, reduciendo el envío de datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,75672 (75,7 %) |
| box mAP@50-95 | 0,41823 (41,8 %) |
| Precision | 84,2 % |
| Recall | 64,0 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| orange_midge | 83,3 % | 88,7 % | 72,1 % |
| yellow_midge | 68,0 % | 79,6 % | 55,9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (YOLO26S, repo de 0,0 GB) es esperable que quepa en GPU de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una sola GPU en la plataforma EVREN, sin especificar el modelo.
- Cabe en GPU de consumo: previsiblemente sí (YOLO26S a 640 px), aunque no se documenta.
- Opciones de despliegue: librería Ultralytics (`ultralytics.YOLO`), con carga de `best.pt` vía `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, podría compararse con otros detectores YOLO de Ultralytics (YOLOv8, YOLO11) o con modelos de detección de insectos, pero no hay cifras en la información para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Rendimiento desigual entre clases: `yellow_midge` obtiene AP@50 de 68,0 % y recall de 55,9 %, claramente por debajo de `orange_midge` (83,3 % y 72,1 %), lo que puede infracontar larvas amarillas.
- Recall global del 64,0 %: en escenarios de conteo, esto implica perder aproximadamente un tercio de las larvas, sesgando los recuentos a la baja.
- Dominio muy específico: entrenado con imágenes de larvas flotando en un recipiente de vidrio con agua; el rendimiento fuera de esa condición (otro fondo, iluminación o medio) no está validado.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0: si se usa el modelo, debe citarse a los autores del dataset COYL-1.
- Las métricas están declaradas por el autor y marcadas como no verificadas (`verified: false`).
- No hay información sobre sesgos, robustez frente a cambios de iluminación o calibración de umbrales de confianza para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/coyl1-wheat-midge-larvae-yolo26s-640-v1
- Dataset COYL-1 en Hugging Face: https://huggingface.co/datasets/berkimren/coyl1-wheat-midge-larvae-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24393006
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bugday-cicek-sinegi-larvasi-tespiti-ve-sayimi-yolo26s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
