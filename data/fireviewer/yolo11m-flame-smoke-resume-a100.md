# fireviewer/yolo11m-flame-smoke-resume-a100

## Resumen

YOLO11M Flame/Smoke es un detector de objetos de dos clases (llama y humo) desarrollado por fireviewer, construido sobre la arquitectura YOLO11M de Ultralytics. El modelo se distribuye como un checkpoint `best.pt` entrenado para detectar regiones de fuego y humo en imágenes RGB, devolviendo cajas delimitadoras en coordenadas de la imagen de origen. Es relevante para aplicaciones de vigilancia ambiental, detección temprana de incendios y monitorización de infraestructuras críticas, donde la detección visual automática complementa a los sensores tradicionales.

El modelo se entrenó sobre el dataset `fireviewer_fire_smoke_flame_v3_native` con 89.832 imágenes de entrenamiento, 11.266 de validación y 13.523 de test, a una resolución de 928 píxeles. El checkpoint publicado corresponde a la época 46, con un AP50-95 global de 39,18% sobre el conjunto de validación. El entrenamiento se realizó en una NVIDIA A100-SXM4-80GB con optimizador AdamW y precisión mixta (AMP).

La ficha del autor documenta de forma explícita el linaje del checkpoint, incluyendo una ejecución interrumpida, una continuación archivada y una verificación con pesos idénticos byte a byte. Esta trazabilidad es poco habitual en modelos de detección y resulta útil para evaluar la reproducibilidad del resultado. La licencia AGPL-3.0 condiciona su uso en productos de código cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11M (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la información proporcionada (formato nativo PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de visión sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch de Ultralytics) |
| Resolución de entrada | 928 px (letterboxing de Ultralytics) |
| Clases | 2 (0=flame, 1=smoke) |
| Tamaño del repo | 3,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11M de Ultralytics, un detector de objetos de una etapa basado en una red troncal convolucional con cuello de agregación de características y cabezal de predicción densa. La resolución de inferencia y entrenamiento es de 928 píxeles, superior a la resolución estándar de YOLO11 (640 px), lo que favorece la detección de objetos pequeños como columnas de humo incipiente o llamas de reducidas dimensiones.

El entrenamiento se realizó sobre el dataset `fireviewer_fire_smoke_flame_v3_native` (revisión `f75e49bf...`), con 89.832 imágenes de entrenamiento, 11.266 de validación y 13.523 de test. Se usó AdamW con una tasa de aprendizaje base de 0,0001 y factor de reducción de 0,2, batch físico de 55 con acumulación 1, batch nominal de 64 y precisión mixta (AMP) en una NVIDIA A100-SXM4-80GB. La paciencia configurada fue de 7 épocas y el límite de 300. El checkpoint `best.pt` corresponde a la época 46, y la model card documenta que una ejecución posterior de siete lotes manuales no mejoró el checkpoint ni alteró los pesos (idénticos byte a byte). No se especifica en la información disponible si hubo aumento de datos más allá de las transformaciones estándar de Ultralytics ni detalles sobre la composición del dataset.

## Capacidades

- Detección de objetos en imágenes RGB con dos clases: llama (`flame`) y humo (`smoke`).
- Salida de cajas delimitadoras en coordenadas de la imagen de origen `[x1, y1, x2, y2]` en píxeles.
- Puntuación de confianza por caja, ajustable mediante umbral (`conf`).
- Inferencia por lotes e individual mediante la API de Ultralytics (`model.predict`).
- Guardado de imágenes anotadas con las predicciones (`result.save`).
- Compatible con el ecosistema Ultralytics (exportación a otros formatos sujeta a la versión instalada, no documentada en la información disponible).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector visual puro.

## Casos de uso

- Vigilancia forestal automatizada: el modelo puede procesarse sobre fotogramas de cámaras fijas en torres de vigilancia para detectar columnas de humo incipiente con umbrales de confianza ajustables, permitiendo alertas tempranas antes de que el fuego se propague.
- Monitorización de infraestructuras críticas: integrado en cámaras de subestaciones eléctricas, plantas industriales o almacenes, detecta conatos de incendio y humo en tiempo real sobre imágenes de 928 px.
- Análisis posterior de grabaciones: procesamiento por lotes de secuencias de vídeo para localizar segmentos con presencia de llama o humo y generar índices temporales de eventos.
- Sistemas de extinción automática: activación de rociadores o supresores al detectar llama o humo con confianza superior a un umbral calibrado por el operador.
- Drones de inspección: despliegue en plataformas aéreas para sobrevolar zonas de riesgo y detectar focos en imágenes de alta resolución, aprovechando la resolución de 928 px del modelo.
- Investigación en visión artificial: base de comparación para estudios de detección de fuego y humo, con métricas de validación documentadas (AP50-95 global de 39,18%) y dataset de referencia público.
- Alertas en estaciones de bomberos: integración en paneles de control que reciben las cajas detectadas y las superponen en el flujo de vídeo para priorizar la respuesta.

## Benchmarks y rendimiento

Resultados de validación registrados (época 46, checkpoint `best.pt`), sobre 11.266 imágenes y 10.925 cajas de referencia:

| Clase | Precision | Recall | F1 | AP50 | AP75 | AP50-95 | Cajas de referencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global | 67,42% | 64,11% | 65,72% | 66,29% | 39,21% | 39,18% | 10.925 |
| flame | 65,85% | 62,58% | 64,17% | 64,29% | 38,22% | 37,68% | 5.727 |
| smoke | 69,00% | 65,64% | 67,28% | 68,28% | 40,20% | 40,68% | 5.198 |

La model card indica que el mejor AP50-95 registrado es 39,1811% en la época 46, y que la tabla anterior corresponde a la última medición registrada, que puede corresponder a otra época. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de visión. Los tests externos sobre el conjunto "Common FireAndSmoke" se documentan en el repositorio de GitHub del autor, pero sus cifras no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Un YOLO11M a 928 px requiere típicamente entre 2 y 4 GB de VRAM en FP16, pero este dato no está confirmado por el autor.
- GPU de entrenamiento documentada: NVIDIA A100-SXM4-80GB.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). El modelo cabe en GPU de consumo, aunque la cifra exacta no está documentada.
- Opciones de despliegue: Ultralytics (`model.predict`), exportación a TensorRT, ONNX u otros formatos sujeta a la versión de Ultralytics instalada (no documentada). No se mencionan vLLM, llama.cpp ni Ollama por tratarse de un modelo de visión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Resolución | AP50-95 (validación) | Licencia |
|---|---|---|---:|---:|---|
| fireviewer/yolo11m-flame-smoke-resume-a100 | YOLO11M | 2 (flame, smoke) | 928 px | 39,18% (global) | AGPL-3.0 |
| YOLO11M base (Ultralytics, COCO) | YOLO11M | 80 (COCO) | 640 px | no comparable (otro dataset) | AGPL-3.0 |
| Detectores de fuego/humo alternativos en Hugging Face | variable | variable | variable | no disponible | variable |

No se dispone en la información proporcionada de comparativas numéricas con otros detectores específicos de fuego y humo. La comparación con YOLO11M base no es directa porque el conjunto de evaluación y las clases difieren.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en un servicio en red obliga a liberar el código fuente bajo la misma licencia, lo que puede ser incompatible con productos comerciales de código cerrado.
- El checkpoint corresponde a una ejecución interrumpida y una continuación que no mejoró el resultado; la model card documenta esta circunstancia y no garantiza que el modelo haya convergido plenamente.
- AP50-95 global de 39,18%: el rendimiento es moderado; en escenarios con humo tenue, fondos complejos o condiciones de baja iluminación la precisión puede degradarse.
- Riesgo de falsos positivos en elementos visualmente similares al humo (niebla, vapor, polvo) y de falsos negativos en llamas pequeñas o parcialmente ocluidas.
- El umbral de confianza (`conf=0.25`) es un ejemplo de la model card y debe recalibrarse para cada dominio de despliegue.
- No se documenta la composición del dataset ni la distribución geográfica o de condiciones de captura, lo que limita la evaluación de sesgos.
- La versión exacta de Ultralytics usada en el entrenamiento no está registrada; pueden aparecer incompatibilidades al cargar el checkpoint en versiones futuras.
- El modelo no incluye componente lingüístico ni capacidades de razonamiento; su uso está restringido a detección visual.
- El tamaño del repositorio (3,2 GB) incluye el checkpoint y artefactos; la descarga de `best.pt` debe hacerse fijando la revisión indicada para garantizar reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Rama de archivo con el historial de continuación: https://huggingface.co/fireviewer/yolo11m-flame-smoke-resume-a100/tree/archive-augmented-a100
- Documentación y protocolos de resultados: https://github.com/fireviewer/Fireviewer_doc/blob/main/docs/public/HUGGINGFACE.md
- Repositorio de documentación (raíz): https://github.com/fireviewer/Fireviewer_doc
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
