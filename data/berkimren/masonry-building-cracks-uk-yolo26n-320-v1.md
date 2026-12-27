# berkimren/masonry-building-cracks-uk-yolo26n-320-v1

## Resumen

`masonry-building-cracks-uk-yolo26n-320-v1` es un modelo de detección de objetos basado en Ultralytics YOLO26N, publicado por el usuario `berkimren`, orientado a la detección de fisuras en muros de fábrica a partir de inspecciones de vivienda del Reino Unido. Se entrenó como línea base desde pesos preentrenados en COCO, con resolución de entrada de 320 px, sobre una única clase (`crack`).

El modelo es un artefacto de transparencia más que una herramienta operativa: según la propia model card, el entrenamiento duró hasta 1 época en 1 GPU y no llegó a aprender un detector utilizable, con métricas de validación prácticamente nulas (mAP@50 del 0,163 %). El autor advierte explícitamente de que no debe usarse para predicciones.

Su relevancia es limitada fuera del contexto del experimento: sirve como referencia de trazabilidad de un pipeline de entrenamiento YOLO26 sobre el conjunto de datos `berkimren/masonry-building-cracks-uk-yoloseg` (100 fotos, 1.122 polígonos, licencia CC BY 4.0) y como punto de partida documentado para réplicas con más épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics YOLO, deteccion de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 320 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26N de Ultralytics, un detector de objetos de una etapa pensado para inferencia en tiempo real. Se inicializó desde pesos preentrenados en COCO y se ajustó sobre una única clase (`crack`) con imágenes de 320 px de lado. El entrenamiento se ejecutó en la plataforma EVREN, con 1 GPU y hasta 1 época, lo que explica el resultado prácticamente nulo.

Los datos proceden del conjunto `berkimren/masonry-building-cracks-uk-yoloseg` (DOI 10.5281/zenodo.18458458, CC BY 4.0): 100 fotografías y 1.122 polígonos obtenidos a partir de máscaras binarias dibujadas a mano, divididas en regiones conectadas y convertidas a polígonos; se descartaron 368 fragmentos de menos de 40 px² y las fisuras finas pueden quedar partidas en varios polígonos. La partición es aleatoria 70/15/15 con semilla 42. Los polígonos representan regiones de fisura, no fisuras individuales. No se reporta información sobre aumentos de datos, función de pérdida concreta ni técnicas de regularización.

## Capacidades

- Detección de objetos de una sola clase (`crack`) sobre imágenes de muros de fábrica.
- Inferencia con la API de Ultralytics (`YOLO(...).predict(..., imgsz=320)`).
- Salida de cajas delimitadoras con puntuaciones de confianza por clase.
- No incluye capacidades de segmentación, aunque el conjunto de datos de origen sea de segmentación convertida a polígonos.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni procesamiento de lenguaje.
- No hay soporte multilingüe ni modalidades adicionales (audio, vídeo, texto).
- En la práctica, las métricas indican que no detecta fisuras de forma fiable.

## Casos de uso

- Referencia de trazabilidad en experimentos: sirve para documentar el punto de partida de una línea base YOLO26N antes de escalar épocas, resolución o aumentos de datos.
- Reproducción de pipelines: permite validar el flujo de descarga, carga con Ultralytics y evaluación sobre el conjunto `masonry-building-cracks-uk-yoloseg` antes de entrenar variantes mayores.
- Comparación de hiperparámetros: al ser un entrenamiento de 1 época a 320 px, actúa como cota inferior frente a modelos con más presupuesto de cómputo.
- Auditoría de resultados: útil para ilustrar cómo se registran métricas en el `model-index` de Hugging Face y detectar configuraciones fallidas.
- Docencia y formación: ejemplo didáctico de un entrenamiento insuficiente y de la importancia de revisar mAP antes de desplegar.
- No es adecuado para inspección estructural real, mantenimiento predictivo ni producción, dado que el propio autor desaconseja su uso para predicciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Metrica | Valor | Ambito |
|---|---|---|
| box mAP@50 | 0,00163 (0,2 %) | split de validacion, clase `crack` |
| box mAP@50-95 | 0,00062 (0,1 %) | split de validacion, clase `crack` |
| Precision | 0,3 % | clase `crack` |
| Recall | 2,4 % | clase `crack` |
| AP@50 por clase | 0,2 % | clase `crack` |

Conjunto de evaluacion: `Masonry wall crack segmentation from UK housing inspections (1 class)` (`berkimren/masonry-building-cracks-uk-yoloseg`). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamaño de la variante nan (N) de YOLO y la resolucion de 320 px, es esperable que quepa en cualquier GPU consumer, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el entrenamiento se ejecuto en 1 GPU sin especificar modelo.
- GPU consumer: previsiblemente compatible con tarjetas de gama media y baja por el tamaño de la variante N y la entrada a 320 px, sin datos confirmados.
- Opciones de despliegue: Ultralytics (`YOLO` en Python); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `berkimren/masonry-building-cracks-uk-yolo26n-320-v1` | no disponible (variante N) | imagen 320 px | AGPL-3.0 | Hugging Face |
| YOLO26N preentrenado en COCO (Ultralytics) | no disponible | imagen configurable | AGPL-3.0 / enterprise | Repositorio Ultralytics |
| Otros detectores de fisuras YOLO publicados en Hugging Face | no disponible | no disponible | variable | no disponible |

No se han identificado en la informacion disponible modelos comparables específicos de detección de fisuras en muros de fábrica con datos suficientes para una comparativa cuantitativa.

## Limitaciones y advertencias

- Rendimiento inutilizable: mAP@50 del 0,163 % y recall del 2,4 %; el autor indica explicitamente que no debe usarse para predicciones.
- Entrenamiento de solo 1 época a 320 px, insuficiente para converger.
- Sesgos desconocidos: el conjunto de datos son 100 fotos de inspecciones de vivienda del Reino Unido, con condiciones de captura no documentadas; la generalizacion a otros materiales, paises o iluminaciones no es verificable.
- Anotacion ruidosa: los polígonos provienen de máscaras binarias fragmentadas, con fisuras finas partidas y 368 fragmentos descartados, lo que introduce ambigüedad en las etiquetas.
- Sin particion oficial: la division 70/15/15 es aleatoria (semilla 42), por lo que pueden existir fugas entre conjuntos si las fotos provienen de la misma pared.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Obligacion de atribucion: los datos de entrenamiento son CC BY 4.0 y requieren citar a Storey, K. A., & Snowball, A. L. (2026), DOI 10.5281/zenodo.18458458.
- No hay cuantizaciones ni formatos de exportacion documentados, lo que complica el despliegue en entornos sin Python o sin PyTorch.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/masonry-building-cracks-uk-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/masonry-building-cracks-uk-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.18458458
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/yigma-duvar-catlaklari-bolutleme-birlesik-krallik-konut-denetimleri-1-sinif-cc-by-40-yolo26n
