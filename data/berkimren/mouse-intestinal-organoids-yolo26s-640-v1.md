# berkimren/mouse-intestinal-organoids-yolo26s-640-v1

## Resumen

`mouse-intestinal-organoids-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante small, entrenado a 640 px para localizar y clasificar organoides intestinales de ratón en imágenes de microscopía de campo claro. Lo publica el usuario `berkimren` como baseline de referencia sobre el conjunto de datos `berkimren/mouse-intestinal-organoids-yolo`, derivado del dataset anotado de Domenech-Moreno y Mäkelä (Zenodo, 2023).

El modelo resuelve un problema concreto de biología de organoides: la detección y el recuento automatizado de estructuras en cuatro clases (`organoid0`, `organoid1`, `organoid3` y `spheroid`), que corresponden a códigos de estadio de la fuente original. Se entrenó hasta 100 épocas en una sola GPU partiendo de pesos preentrenados en COCO, y declara 0,80868 de mAP@50 y 0,56417 de mAP@50-95 en validación.

Su relevancia es acotada pero clara: es un punto de partida reproducible y ligero para pipelines de análisis de imágenes de cultivo, con pesos de pocos megabytes y una API estándar de Ultralytics. La licencia AGPL-3.0 de los pesos, impuesta por la cadena de herramientas de Ultralytics, condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, variante small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada a 640 px) |
| Tipos de cuantizacion | no disponible (pesos publicados como `best.pt`; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | PyTorch `.pt` (Ultralytics), archivo `best.pt` |

## Arquitectura y entrenamiento

YOLO26S es un detector denso de una etapa con backbone y cuello convolucionales y cabecera de predicción de cajas y clases, diseñado para inferencia de baja latencia sobre imágenes de tamaño fijo. En esta publicación se usa como modelo de detección de objetos con la librería `ultralytics` y entrada de 640 px, sin modificaciones de arquitectura documentadas.

El entrenamiento partió de pesos preentrenados en COCO y se ejecutó durante un máximo de 100 épocas en una única GPU sobre la plataforma EVREN. El conjunto de datos contiene 828 imágenes a 4X con 22.936 cajas: `organoid0` (11.873), `organoid1` (5.454), `organoid3` (3.348) y `spheroid` (2.261). Se eliminaron 12 imágenes idénticas byte a byte y se mantuvo el split aleatorio de la fuente (744 de entrenamiento / 84 de validación), con la advertencia de que imágenes de un mismo pocillo pueden aparecer en ambos subconjuntos. No se documenta uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un detector.

## Capacidades

- Detección de objetos y localización con cajas delimitadoras en imágenes de microscopía de campo claro.
- Clasificación en cuatro clases: `organoid0`, `organoid1`, `organoid3` y `spheroid`.
- Recuento de instancias por imagen (la etiqueta `counting` figura en los tags del repositorio).
- Inferencia sobre imágenes a 640 px mediante `model.predict(..., imgsz=640)`.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingües ni de procesamiento de texto, audio o vídeo documentadas.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Recuento automatizado de organoides en placas de cultivo: el modelo localiza cada instancia y permite agregar conteos por pocillo a partir de las cajas detectadas, sustituyendo el recuento manual en experimentos de crecimiento.
- Seguimiento de estadios de desarrollo: la separación en clases `organoid0`, `organoid1` y `organoid3` permite estimar la distribución de estadios de un cultivo a lo largo del tiempo.
- Clasificación de esferoides frente a organoides: la clase `spheroid` con 78,1 % de AP@50 y 69,3 % de recall permite discriminar agregados no diferenciados en cribados de diferenciación.
- Precribado en experimentos de alta densidad: al ser un modelo small con entrada de 640 px, puede procesarse un lote completo de imágenes de microscopía en una GPU de consumo, filtrando pocillos anómalos antes de la revisión manual.
- Control de calidad de imagen en laboratorio: detecciones con confianza baja o recuentos atípicos pueden señalar imágenes desenfocadas, con burbujas o con iluminación incorrecta.
- Etiquetado asistido para ampliar el dataset: las predicciones pueden servir como preanotaciones que un biólogo revisa y corrige, reduciendo el coste de anotar nuevas imágenes de campo claro.
- Integración en cuadernos de análisis reproducibles: el flujo de descarga con `hf_hub_download` y `ultralytics` permite incorporar la detección a un pipeline de análisis en Python sin infraestructura adicional.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,80868 (80,9 %) |
| box mAP@50-95 | 0,56417 (56,4 %) |
| Precision | 76,9 % |
| Recall | 75,6 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| organoid3 | 86,4 % | 80,8 % | 83,0 % |
| organoid0 | 85,7 % | 82,2 % | 82,0 % |
| spheroid | 78,1 % | 74,5 % | 69,3 % |
| organoid1 | 73,1 % | 70,9 % | 67,5 % |

No se han publicado resultados de benchmarks comparativos con otros detectores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un detector YOLO en variante small a 640 px el rango habitual es de 1 a 2 GB en FP16, pero el autor no publica mediciones.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una sola GPU sin especificar el modelo.
- GPU de consumo: por tamaño de la variante small y resolución de 640 px, es razonable esperar que quepa en GPU de consumo con 4 GB o más de VRAM, aunque no hay confirmación en la documentación.
- Opciones de despliegue: la librería `ultralytics` con pesos `.pt`; no se documentan exportaciones a ONNX, TensorRT ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparaciones con otros detectores en la información disponible. Como referencia estructural, el propio modelo se describe como baseline YOLO26S preentrenado en COCO y ajustado al dataset de organoides, pero no se ofrecen métricas de alternativas como versiones nano, medium o large de la misma familia.

| Modelo | Parametros | Contexto/entrada | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mouse-intestinal-organoids-yolo26s-640-v1 | no disponible | 640 px | 0,80868 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de fuga de datos en la validación: el split aleatorio de la fuente puede colocar imágenes del mismo pocillo en entrenamiento y validación, por lo que las métricas reportadas pueden estar sobreestimadas respecto a un escenario real de generalización.
- Sesgo de dominio: el modelo se entrenó exclusivamente con imágenes de campo claro a 4X de organoides intestinales de ratón; no hay garantía de comportamiento en otras modalidades (fluorescencia, confocal), otros aumentos ni otras especies.
- La clase con peor rendimiento es `organoid1`, con 73,1 % de AP@50 y 67,5 % de recall, lo que implica falsos negativos relevantes si esa clase es crítica en el estudio.
- No se documentan sesgos demográficos ni de otro tipo, pero tampoco se ha realizado una auditoría de errores por condición experimental.
- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere una licencia Enterprise de Ultralytics; en entornos de investigación o código abierto implica obligaciones de copyleft.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a Domenech-Moreno y Mäkelä (2023) en cualquier uso derivado.
- La model card indica explícitamente «research use only».
- El repositorio tiene 0 descargas y 0 likes y el tamaño reportado es de 0,0 GB, lo que sugiere pesos ligeros pero también ausencia de validación por la comunidad.
- No hay información sobre calibración de confianza, umbrales recomendados ni comportamiento con imágenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/mouse-intestinal-organoids-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/mouse-intestinal-organoids-yolo
- Dataset original (Zenodo): https://doi.org/10.5281/zenodo.6768583
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/fare-bagirsak-organoidi-tespiti-isik-mikrosko-yolo26s
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
