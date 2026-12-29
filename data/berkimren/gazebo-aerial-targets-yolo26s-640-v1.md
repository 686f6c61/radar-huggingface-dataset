# berkimren/gazebo-aerial-targets-yolo26s-640-v1

## Resumen

`gazebo-aerial-targets-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren y publicado en Hugging Face, especializado en la detección aérea de objetivos simulados. El modelo distingue tres clases de aeronaves no tripuladas: `x4_uav` (cuadricóptero), `x3_uav` (tricóptero) y `fixed_wing` (ala fija). Se entrena desde pesos preentrenados en COCO, con imagen de entrada de 640 píxeles y hasta 100 épocas sobre una GPU, según indica el autor.

El modelo resuelve un problema concreto: la detección aire-aire de blancos aéreos en entornos simulados de Gazebo, un caso de uso habitual en investigación de UAV y en el ámbito de defensa. Su relevancia radica en que sirve como línea base reproducible para pipelines de visión artificial a bordo de drones y para pruebas de percepción en simulación antes de trasladar el modelo a escenarios reales.

Los pesos están publicados en formato Ultralytics (`best.pt`) y la información disponible no incluye datos sobre arquitectura de red detallada ni número de parámetros. El rendimiento reportado por el autor es alto en el conjunto de validación (mAP@50 de 98,375 %), pero se trata de métricas no verificadas y sobre datos sintéticos con un fondo de cielo plano común a todos los splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red detectora de objetos de la familia Ultralytics YOLO26 (variante S, tamaño de entrada 640 px) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de secuencia de texto) |
| Tipos de cuantizacion | no disponible (el autor solo distribuye pesos `best.pt` sin cuantizaciones anunciadas) |
| Idiomas soportados | no aplica (modelo de visión; las etiquetas de clase son en inglés) |
| Licencia | AGPL-3.0 (los pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (formato Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en variante S (small), cuyas capas y bloques concretos no se detallan en la información proporcionada. El entrenamiento parte de pesos preentrenados en COCO, usa imágenes de entrada de 640 × 640 píxeles y se ejecuta durante un máximo de 100 épocas en una única GPU, según la model card.

Los datos de entrenamiento proceden del conjunto `berkimren/gazebo-aerial-targets-yolo`, publicado con licencia CC BY 4.0 y DOI 10.5281/zenodo.23298933. Contiene 1 344 imágenes simuladas de 1440 × 1080 px con 2 199 cajas etiquetadas: 760 de `x4_uav`, 742 de `x3_uav` y 697 de `fixed_wing`. El split se construyó manteniendo bloques de 40 fotogramas consecutivos juntos para evitar fuga de información entre particiones, quedando 942 imágenes de entrenamiento, 206 de validación y 196 de test. Los PNG originales se convirtieron a JPEG de alta calidad. El autor indica que el cielo es un color plano compartido por todos los splits, por lo que la transferencia a imágenes reales debe evaluarse aparte. No se documentan fases de RLHF, DPO ni otras técnicas de ajuste posteriores; tampoco innovaciones técnicas específicas más allá de la propia arquitectura YOLO26.

## Capacidades

- Detección de objetos en imágenes aéreas simuladas con tres clases: `x4_uav`, `x3_uav` y `fixed_wing`.
- Inferencia sobre imagen única con la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Salida de cajas delimitadoras con puntuación de confianza por detección.
- Funciona como línea base descargable y reproducible para investigación en detección aérea de UAV.
- No se documentan capacidades de segmentación, estimación de pose ni clasificación multi-etiqueta.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no procede para un detector de objetos).
- Capacidad multilingüe no aplica: es un modelo de visión.
- No se documenta un modo de pensamiento ni capacidades de visión multimodal generativa.

## Casos de uso

- Detección de UAV en simulación Gazebo: integrado en el bucle de simulación para probar la cadena de percepción de un dron antes de desplegar en hardware real, aprovechando las tres clases definidas y la ventana de entrada de 640 px.
- Generación automática de anotaciones en herramientas de evaluación: usar las detecciones como referencia inicial sobre imágenes simuladas para verificar algoritmos de seguimiento o estimación de trayectorias.
- Investigación académica en detección aire-aire: punto de partida reproducible con métricas declaradas por el autor (mAP@50 98,375 %) para comparar nuevas arquitecturas o técnicas de aumento de datos sobre el mismo dataset.
- Prototipado de defensa anti-UAV en entornos sintéticos: entrenar pipelines de seguimiento y clasificación de blancos a partir de las cajas generadas, sin necesidad de imágenes reales clasificadas.
- Validación de transferencia sim-to-real: usar el modelo como baseline antes de aplicar ajustes finos con imágenes reales, midiendo cuánto cae el rendimiento al cambiar el dominio.
- Integración en sistemas de registro y auditoría de vídeo simulado: procesar lotes de fotogramas de Gazebo para contabilizar aeronaves presentes en una escena y extraer estadísticas.
- Educación y demostraciones: ejecutar inferencia en un portátil con GPU de consumo para mostrar el funcionamiento de un detector YOLO sobre imágenes aéreas, gracias al tamaño reducido de la variante S y al tamaño de entrada de 640 px.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (métricas no verificadas):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98375 |
| box mAP@50-95 | 0,78458 |

Métricas adicionales de la model card:

| Metrica | Valor |
|---|---|
| Precision | 99,8 % |
| Recall | 93,2 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| x4_uav | 99,5 % | 99,4 % | 100,0 % |
| x3_uav | 99,5 % | 100,0 % | 93,1 % |
| fixed_wing | 96,2 % | 100,0 % | 86,6 % |

No se han publicado resultados de benchmarks frente a modelos externos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño de entrada (640 px) y ser una variante S, es previsible que quepa en GPU de consumo, pero el autor no publica cifras.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU sin especificar el modelo.
- Cabe en GPU de consumo: no documentado explícitamente; la variante S con entrada 640 px suele ser viable en GPU de consumo, pero se debe verificar en el entorno propio.
- Opciones de despliegue: el autor muestra un ejemplo con la librería `ultralytics` y `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no procede para un detector de objetos).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos YOLO u otros detectores aéreos de UAV en la información proporcionada. Las alternativas habituales (por ejemplo, otras variantes de la familia YOLO o detectores específicos de drones) no aparecen citadas en la model card.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gazebo-aerial-targets-yolo26s-640-v1 | no disponible | 640 px | mAP@50 0,98375; mAP@50-95 0,78458 (no verificados) | AGPL-3.0 (pesos) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: todas las imágenes provienen de simulación Gazebo con un cielo de color plano compartido por todos los splits; el rendimiento en imágenes reales no está evaluado y el propio autor advierte de que debe probarse por separado.
- Conjunto pequeño: 1 344 imágenes y 2 199 cajas; la variabilidad de escenas, ángulos y condiciones de iluminación es limitada.
- Clase `fixed_wing` con menor recall (86,6 %): es la clase más sensible a falsos negativos.
- Las métricas declaradas están marcadas en el model-index como `verified: false`; proceden del autor y no de una evaluación independiente.
- Riesgo de alucinación en el sentido de detecciones espurias: los casos de falsos positivos se traducirían en detecciones de aeronaves inexistentes, especialmente en escenas reales fuera del dominio de entrenamiento.
- Restricción de licencia: los pesos se distribuyen bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial puede requerir licencia enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que cualquier uso del modelo debe citar a los autores del dataset: Akbulut, S. (2026), Zenodo, DOI 10.5281/zenodo.23298933.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta; el modelo está recién publicado y carece todavía de validación comunitaria.
- No hay información sobre cuantizaciones, ONNX, TensorRT ni otros formatos optimizados para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/gazebo-aerial-targets-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/gazebo-aerial-targets-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23298933
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gazebo-benzetiminde-hava-hedefi-tespiti-doner-yolo26s
