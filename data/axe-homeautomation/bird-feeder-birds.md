# axe-homeautomation/bird-feeder-birds

## Resumen

Bird Feeder Detector es un modelo de detección de objetos basado en YOLO11m, afinado por axe-homeautomation para identificar especies de aves (y la ardilla gris oriental) en una cámara doméstica de comedero. El modelo parte de los pesos COCO de Ultralytics y se entrena sobre un conjunto de 17.303 imágenes exportadas de 3.855 clips de vídeo grabados entre julio y octubre de 2026, con 24 clases específicas de especie y sin clase genérica de reserva.

El interés del modelo es doble: por un lado, ejemplifica un flujo de trabajo de etiquetado automático (Grounding DINO + BioCLIP 2 + seguimiento temporal) con corrección humana mínima; por otro, documenta con transparencia sus métricas por clase y sus limitaciones, algo poco habitual en fine-tunes de detección. Está pensado para integraciones de domótica y análisis de biodiversidad en jardines, no como detector genérico de aves.

Con 20,1 M de parámetros y 68,4 GFLOPs, es un modelo compacto que cabe en GPU de consumo y se ejecuta en tiempo real sobre vídeo 640x640. Su principal restricción es la calidad del etiquetado: solo 7 de los 3.855 vídeos fueron revisados manualmente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, CNN) |
| Parámetros totales | 20,1 M (231 capas, fusión aplicada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640) |
| Tipos de cuantización | no disponible (formato PyTorch; exportable a ONNX/TensorRT vía Ultralytics) |
| Idiomas soportados | inglés (etiquetas de clase y documentación) |
| Licencia | AGPL-3.0 (heredada de los pesos base YOLO11) |
| Formato de pesos | PyTorch (.pt), 40,5 MB; repo de 0,3 GB |
| Entrada | imagen RGB redimensionada a 640x640 |
| Salida | cajas delimitadoras con clase y confianza |
| Clases | 24 (23 especies o agrupaciones taxonómicas + ardilla gris oriental) |
| Cómputo | 68,4 GFLOPs |

## Arquitectura y entrenamiento

Se trata de un fine-tune completo (sin congelar capas) de yolo11m.pt preentrenado en COCO, con la receta estándar de Ultralytics: 150 épocas, imgsz=640, batch=16, sobre una NVIDIA GeForce RTX 4090 Laptop con Ultralytics 8.4.157. El entrenamiento completo duró 7,77 horas y el mejor checkpoint corresponde a la época 50, lo que sugiere sobreajuste o meseta temprana en el resto del presupuesto.

El dataset consta de 17.303 imágenes (14.739 de entrenamiento y 2.564 de validación) con 17.238 cajas tras correcciones. El etiquetado es mayoritariamente automático, generado con Grounding DINO para localización, BioCLIP 2 para asignación taxonómica y seguimiento temporal para consolidar identidades entre fotogramas. Solo 7 vídeos fueron revisados y corregidos manualmente (renombrado de clases y eliminación de falsos positivos). El diseño prioriza precisión de etiqueta sobre exhaustividad: una detección que no resuelve a especie concreta se descarta en lugar de etiquetarse como `bird_sp`, de ahí que esa clase tenga cero cajas en todo el dataset.

## Capacidades

- Detección de objetos con caja delimitadora, clase y puntuación de confianza en una sola pasada.
- Identificación de 23 clases de ave (especie concreta o agrupación de género/familia) más la ardilla gris oriental.
- Inferencia sobre imágenes sueltas y sobre directorios de clips vía CLI de Ultralytics.
- Ejecución en tiempo real en GPU de consumo gracias a su tamaño (20,1 M de parámetros).
- Exportación a otros runtimes (ONNX, TensorRT, OpenVINO) mediante las herramientas de Ultralytics; no confirmado en la model card pero soportado por la librería.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un detector visual.
- Capacidad multilingüe: no aplica; las etiquetas están en inglés.

## Casos de uso

- Monitorización de comedero doméstico: el modelo procesa el flujo de una cámara fija a 640x640 y registra qué especie visita el comedero y cuándo, con la confianza asociada, para alimentar un registro de biodiversidad del jardín.
- Domótica reactiva: integrado en Home Assistant o similar, puede disparar automatizaciones (encender una luz, activar una grabación o enviar una notificación) cuando detecta una especie concreta con confianza alta, como el cardenal norteño (mAP50 0,921).
- Ciencia ciudadana y seguimiento fenológico: al acumular detecciones por fecha se pueden estudiar patrones de visita estacionales; el modelo es adecuado porque las clases más frecuentes (cardenal, ardilla, pájaro carpintero de vientre rojo) tienen métricas sólidas.
- Filtrado y curación de archivos de vídeo: procesar por lotes horas de grabación y descartar segmentos sin aves o etiquetar automáticamente los clips relevantes antes de una revisión humana.
- Distinción ave/ardilla en comederos: la clase `eastern_gray_squirrel` (mAP50 0,908) permite separar visitantes no deseados y, por ejemplo, activar un mecanismo disuasorio o contabilizar la competencia por el alimento.
- Generación de datasets etiquetados: usar el modelo como preetiquetador en un pipeline de anotación asistida para nuevas grabaciones, revisando después las clases con peor rendimiento.
- Prototipado de visión en el borde: su tamaño reducido permite desplegarlo en dispositivos con GPU modesta o en un mini-PC con aceleración, sin depender de la nube.

## Benchmarks y rendimiento

Validación sobre 2.564 imágenes y 2.546 instancias. Métricas globales: precisión 0,666, recall 0,519, mAP50 0,516, mAP50-95 0,427.

| Clase | P | R | mAP50 | mAP50-95 | Instancias val |
|---|---|---|---|---|---|
| red_bellied_woodpecker | 0,894 | 0,924 | 0,954 | 0,804 | 119 |
| northern_cardinal | 0,893 | 0,878 | 0,921 | 0,785 | 390 |
| eastern_gray_squirrel | 0,907 | 0,875 | 0,908 | 0,789 | 334 |
| blue_jay | 0,795 | 0,706 | 0,785 | 0,713 | 262 |
| finch_sp | 0,643 | 0,801 | 0,733 | 0,581 | 783 |
| carolina_chickadee | 0,556 | 0,660 | 0,636 | 0,473 | 127 |
| downy_hairy_woodpecker | 0,503 | 0,630 | 0,539 | 0,454 | 46 |
| tufted_titmouse | 0,479 | 0,545 | 0,518 | 0,413 | 244 |
| white_breasted_nuthatch | 0,468 | 0,525 | 0,491 | 0,381 | 80 |
| sparrow_sp | 0,256 | 0,394 | 0,245 | 0,181 | 94 |
| nuthatch_sp | 1,000 | 0,000 | 0,195 | 0,172 | 6 |
| chickadee_sp | 0,622 | 0,108 | 0,161 | 0,124 | 16 |
| mourning_dove | 0,314 | 0,220 | 0,126 | 0,104 | 41 |
| woodpecker_sp | 1,000 | 0,000 | 0,004 | 0,004 | 4 |

No se han publicado resultados comparativos con otros detectores en la información disponible; las cifras anteriores son las del propio autor sobre su conjunto de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de 1-2 GB en FP32 a 640x640; no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; el entrenamiento se realizó en una RTX 4090 Laptop, pero la inferencia no la requiere.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU con latencias mayores.
- Opciones de despliegue: Ultralytics (Python y CLI), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante `yolo export`; también es viable servir con FastAPI o integrarlo en Home Assistant.
- Latencia y throughput: no disponibles en la información proporcionada; con 68,4 GFLOPs se espera tiempo real en GPU de consumo, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bird-feeder-birds (este) | 20,1 M | 640x640 | mAP50 0,516 global; hasta 0,954 en clases frecuentes | AGPL-3.0 | Hugging Face, 12 descargas |
| YOLO11m COCO (base) | 20,1 M | 640x640 | COCO mAP50-95 ~0,51 (referencia de la librería) | AGPL-3.0 | Ultralytics |
| YOLO11n COCO | ~2,6 M | 640x640 | Menor precisión, mayor velocidad | AGPL-3.0 | Ultralytics |
| Detectores genéricos de aves (p. ej. modelos COCO con clase `bird`) | variable | variable | Detectan "ave" sin especie | variable | variable |

La comparación directa con otros fine-tunes de especies de ave no está disponible en la información proporcionada. Frente a un detector COCO genérico, la ventaja es la granularidad de especie; la desventaja, un dominio de aplicación muy restringido a una cámara y un comedero concretos.

## Limitaciones y advertencias

- Etiquetado mayoritariamente automático: solo 7 de 3.855 vídeos fueron revisados por humanos; el resto son etiquetas generadas por modelo y no verificadas, lo que introduce ruido sistemático.
- Sesgo hacia precisión sobre recall por diseño: es más probable que un animal real pase sin detectar a que se le asigne una especie errónea.
- La clase `bird_sp` no tiene ninguna caja etiquetada en el dataset; el modelo nunca la detectará.
- Nueve clases (`house_sparrow`, `american_robin`, `american_goldfinch`, `brown_headed_cowbird`, `carolina_wren`, `chipping_sparrow`, `northern_flicker`, `red_breasted_nuthatch`, `dark_eyed_junco`) se entrenaron pero no aparecen en la partición de validación, por lo que su precisión no está medida.
- Clases con datos escasos y predicciones poco fiables: `mourning_dove`, `downy_hairy_woodpecker`, `chickadee_sp`, `nuthatch_sp` y `woodpecker_sp` (menos de 50 instancias de validación); `nuthatch_sp` y `woodpecker_sp` tienen recall 0,00.
- Dominio muy limitado: cámara fija, iluminación y fondo de un comedero concreto; el rendimiento caerá en otros emplazamientos, ángulos o condiciones meteorológicas.
- Riesgo de falsos negativos en especies poco representadas y de confusión entre especies similares (por ejemplo, los pájaros carpinteros o los gorriones).
- Licencia AGPL-3.0: el uso comercial o la distribución como servicio en red obliga a liberar el código derivado bajo la misma licencia; conviene revisarlo antes de integrarlo en un producto.
- El mejor checkpoint es de la época 50 de 150, señal de que el entrenamiento adicional no aportó mejoras; no se documentan técnicas de regularización o aumento de datos específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axe-homeautomation/bird-feeder-birds
- Dataset: https://huggingface.co/datasets/axe-homeautomation/bird-feeder-birds
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Documentación de Ultralytics: https://docs.ultralytics.com
- Grounding DINO: https://github.com/IDEA-Research/GroundingDINO
- BioCLIP 2: https://github.com/Imageomics/bioclip-2
