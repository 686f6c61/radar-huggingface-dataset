# iky1e/LibreYOLO26n-seg

## Resumen

LibreYOLO26n-seg es un modelo de segmentación de instancias en tiempo real de la familia LibreYOLO26, en su variante "nano", entrenado sobre el conjunto de datos COCO (80 clases). La entrada de Hugging Face analizada (`iky1e/LibreYOLO26n-seg`) no es el modelo original, sino una conversión a Core ML en FP16 realizada por Kyle Howells a partir de los pesos PyTorch publicados por Xuban Ceccon en `LibreYOLO/LibreYOLO26n-seg`. El modelo identifica objetos de 80 categorías y predice una máscara binaria independiente por cada instancia, incluso cuando varios objetos comparten etiqueta.

La relevancia de esta publicación radica en su despliegue en el ecosistema Apple: el paquete Core ML está pensado para ejecutarse en iOS 17 o macOS 14 y superiores mediante la librería Swift `LibreYOLO26 for Swift`, que gestiona el preprocesado y devuelve caja, clase y máscara recortada por objeto. Con 7,52 MB de paquetes Core ML y una latencia media de 3,33 ms en un Apple M4 (16 GB de memoria unificada), es adecuado para inferencia en dispositivo en flujos de vídeo o fotografía.

El modelo base es un segmentador YOLO de tipo one-stage ligero orientado a entornos con restricciones de cómputo, y su conversión a Core ML con dimensiones fijas (640 × 640) y metadatos Swift lo convierte en una pieza lista para producción en aplicaciones nativas de Apple, aunque los pesos convertidos están destinados únicamente a inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de detección y segmentación de instancias tipo YOLO (variante nano), convertida a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 640 × 640 píxeles) |
| Tipos de cuantizacion | FP16 (conversión Core ML); el modelo base dispone de versión cuantizada en el repositorio original |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas COCO en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`, compilable a `.mlmodelc`); el modelo base se distribuye en PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es una conversión a Core ML de `LibreYOLO26n-seg.pt`, un modelo PyTorch de segmentación de instancias de la familia LibreYOLO26 en tamaño nano. La conversión se realizó con precisión FP16, dimensiones de imagen fijas (640 × 640) y metadatos de modelo para Swift. Los pesos convertidos están pensados únicamente para inferencia; para entrenamiento o ajuste fino debe utilizarse el proyecto upstream LibreYOLO26.

No se detallan en la documentación disponible el número de parámetros, los datos exactos de entrenamiento (composición del dataset, número de tokens o imágenes, técnicas de alineación como RLHF o DPO), ni innovaciones arquitectónicas internas más allá de la propia familia YOLO de detección y segmentación en una sola etapa. El modelo está entrenado sobre COCO con 80 clases y produce una máscara binaria por instancia además de la caja delimitadora y la etiqueta.

## Capacidades

- Segmentación de instancias sobre imágenes de 640 × 640 píxeles con 80 clases COCO.
- Predicción de caja delimitadora, etiqueta de clase y máscara binaria recortada por objeto (píxel de primer plano = 1, fondo = 0).
- Separación de instancias individuales aunque varios objetos compartan la misma clase.
- Inferencia en dispositivo en iOS 17+ y macOS 14+ mediante Core ML y la librería Swift `LibreYOLO26 for Swift` (versión 0.1.0).
- API Swift que gestiona el preprocesado y devuelve resultados mapeados a píxeles de la imagen original medidas desde la esquina superior izquierda.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, audio ni multilingüismo.

## Casos de uso

- Segmentación en tiempo real en aplicaciones iOS: integración del `.mlpackage` en Xcode y uso de la API Swift para procesar fotogramas de cámara con latencias de milisegundos, adecuada para flujos de vídeo en directo en iPhone y iPad.
- Edición fotográfica en macOS: generación de máscaras por objeto para recortes, borrado o retoque selectivo dentro de aplicaciones nativas, aprovechando que se devuelve una máscara binaria por instancia.
- Realidad aumentada: localización y seguimiento de objetos con máscara precisa para superponer elementos virtuales sobre alimentos, mobiliario, personas o vehículos reconocidos entre las 80 clases COCO.
- Análisis de inventario o estanterías: detección y conteo de objetos de clase COCO en imágenes capturadas desde dispositivos Apple sin enviar datos a la nube, relevante por la ejecución totalmente local.
- Aplicaciones de accesibilidad: descripción y resaltado de objetos en escenas para usuarios con discapacidad visual, con recorte de máscara por objeto y tiempos de inferencia inferiores a 5 ms en Apple M4.
- Prototipado rápido en Swift: uso de las aplicaciones de ejemplo del repositorio `LibreYOLO26-Swift-Examples` para validar pipelines de segmentación antes de integrarlos en una app propia.

## Benchmarks y rendimiento

Los resultados publicados en la model card proceden de 100 imágenes etiquetadas de validación de COCO, con latencia medida como mediana de 30 llamadas en caliente sobre una sola imagen en un Apple M4 con 16 GB de memoria unificada, incluyendo preprocesado y postprocesado (sin decodificación de ficheros ni carga del modelo).

| Pipeline | Latencia | mask AP |
|---|---:|---:|
| Swift · Core ML FP16 | 3,33 ms | 43,33 |
| Python · PyTorch FP32 en MPS | 21,33 ms | 43,22 |

El autor advierte de que estas puntuaciones parciales y los tiempos específicos de hardware pueden diferir de la validación completa y del rendimiento en otros dispositivos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. El paquete Core ML ocupa 7,52 MB en disco con pesos FP16, lo que implica una huella de memoria muy reducida.
- Hardware recomendado: Apple Silicon (el rendimiento medido corresponde a un Apple M4 con 16 GB de memoria unificada); el modelo está destinado a dispositivos con iOS 17+ o macOS 14+.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPU NVIDIA o AMD en esta conversión; el formato Core ML está orientado al ecosistema Apple.
- Despliegue: Core ML en Xcode (`.mlpackage` compilado a `.mlmodelc`) con la librería Swift `LibreYOLO26 for Swift` 0.1.0. Para el modelo base PyTorch puede usarse el proyecto upstream LibreYOLO26.
- Latencia estimada: 3,33 ms por imagen en Apple M4 (Core ML FP16, incluyendo preprocesado y postprocesado) frente a 21,33 ms en PyTorch FP32 sobre backend MPS.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| LibreYOLO26n-seg (esta conversion) | Segmentacion de instancias | no disponible | 640 × 640 | Apache 2.0 | Core ML FP16 | mask AP 43,33 (100 imagenes COCO val) |
| LibreYOLO/LibreYOLO26n-seg (base) | Segmentacion de instancias | no disponible | 640 × 640 | Apache 2.0 | PyTorch `.pt` | mask AP 43,22 en MPS FP32 segun la medicion del conversor |
| Otros modelos YOLO-seg | Segmentacion de instancias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros segmentadores comparables en la información proporcionada, por lo que la comparativa con alternativas externas se limita a la pareja modelo base y conversión Core ML.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado sobre COCO con 80 clases, hereda las limitaciones de cobertura y representación de dicho conjunto.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir detecciones o máscaras espurias en escenas fuera de distribución.
- Limitaciones de contexto: la entrada está fijada a 640 × 640 píxeles en la conversión Core ML, lo que limita la detección de objetos muy pequeños en imágenes de alta resolución.
- Licencia: Apache 2.0 permite uso comercial con atribución; consultar los ficheros `LICENSE` y `NOTICE` del repositorio para créditos.
- Uso en producción: los pesos convertidos están destinados solo a inferencia; para entrenamiento o ajuste fino debe utilizarse el proyecto upstream LibreYOLO26.
- Las métricas publicadas proceden de una submuestra de 100 imágenes COCO val, por lo que no deben tomarse como resultados oficiales de validación completa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su tamaño reportado es 0,0 GB, lo que sugiere una publicación reciente o sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/iky1e/LibreYOLO26n-seg
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg
- Colección con los 30 modelos: https://huggingface.co/collections/iky1e/libreyolo26-6b351f58cccaaff2a3aeb7e7
- Librería Swift: https://github.com/kylehowells/LibreYOLO26-Swift
- Aplicaciones de ejemplo: https://github.com/kylehowells/LibreYOLO26-Swift-Examples
- Protocolo y resultados completos de benchmark: https://github.com/kylehowells/LibreYOLO26-Swift-Examples/blob/0.1.0/Benchmarks/Results/Comparison.md
- Repositorio upstream LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Pesos originales PyTorch: https://huggingface.co/LibreYOLO/LibreYOLO26n-seg/blob/c504eff4305be9b75d1416d32e26fbab34e6f3e3/LibreYOLO26n-seg.pt
