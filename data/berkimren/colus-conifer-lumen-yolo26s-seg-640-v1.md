# berkimren/colus-conifer-lumen-yolo26s-seg-640-v1

## Resumen

colus-conifer-lumen-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics, desarrollado por el usuario berkimren. Su tarea concreta es segmentar el lumen (la cavidad celular) en imágenes de microscopía de madera de coníferas, una tarea de anatomía de la madera relevante para dendrocronología, análisis forestal y control de calidad de materiales. Es un modelo de una sola clase ("lumen"), entrenado a partir de pesos preentrenados en COCO y ajustado durante hasta 100 épocas a resolución de 640 píxeles sobre una única GPU.

El modelo se publica como baseline reproducible sobre el dataset CoLuS (Conifer Lumen Segmentation), compuesto por 300 imágenes de microscopía de 1024x1024 píxeles y 141.690 polígonos anotados. Su relevancia radica en que proporciona un punto de partida entrenado y evaluado para una tarea de nicho con datos anotados disponibles, y porque la librería Ultralytics permite integrarlo en pipelines de inferencia con muy pocas líneas de código. El modelo no está verificado por terceros (los resultados del model-index figuran como `verified: false`) y la licencia AGPL-3.0 impone restricciones importantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (visión por computador) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura YOLO26S-SEG de Ultralytics, una red de detección y segmentación de instancias de una sola etapa. Se inicializó desde pesos preentrenados en COCO y se entrenó como baseline a resolución de 640 píxeles durante hasta 100 épocas sobre una sola GPU. No se han publicado detalles sobre la composición de las capas, el número de parámetros ni el uso de técnicas como RLHF o DPO, que no aplican a este tipo de modelo.

Los datos de entrenamiento provienen del dataset CoLuS (berkimren/colus-conifer-lumen-yoloseg, CC BY 4.0, DOI 10.5281/zenodo.15096567): 300 imágenes de microscopía de 1024x1024 píxeles con 141.690 polígonos. El formato original COCO se convirtió a YOLO; se descartaron 399 polígonos de menos de 6 píxeles cuadrados y se conservó la parte más grande en 55 etiquetas multiparte. El reparto empleado fue 170 imágenes de entrenamiento, 30 de validación y 100 de test, manteniendo el test original de 100 imágenes. El autor advierte de que la fuente no indica qué imágenes proceden de la misma sección, por lo que la validación podría parecerse al entrenamiento. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades

- Segmentación de instancias de lumen en imágenes de microscopía de madera de coníferas (clase única "lumen").
- Predicción de máscaras y cajas delimitadoras por instancia mediante la API de Ultralytics.
- Inferencia a resolución configurable (entrenado a 640 píxeles).
- Integración directa con la librería Ultralytics y descarga mediante `huggingface_hub`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.
- No dispone de modo "thinking", visión general fuera del dominio ni audio.

## Casos de uso

- Cuantificación automatizada de poros y lumen en muestras de madera: el modelo segmenta cada lumen de forma individual, lo que permite calcular área, densidad, distribución de tamaños y porosidad a partir de microscopía óptica.
- Dendrocronología y análisis de anillos de crecimiento: la segmentación por instancia permite medir células por anillo y detectar variaciones estructurales entre muestras de coníferas.
- Control de calidad en la industria maderera: integración en un pipeline de inspección donde las imágenes de cortes histológicos se analizan para detectar defectos o densidades anómalas.
- Investigación en anatomía de la madera: el modelo actúa como anotador automático para acelerar el etiquetado de nuevos datasets o la validación de anotaciones manuales.
- Educación y divulgación científica: generación de máscaras superpuestas sobre micrografías para ilustrar la estructura celular de coníferas.
- Punto de partida para fine-tuning: al ser un baseline preentrenado desde COCO, sirve como inicialización para tareas de segmentación de otras especies, otras resoluciones o clases adicionales.
- Clasificación aguas abajo: las máscaras producidas pueden alimentar análisis posteriores (cálculo de anchuras de pared celular, ratios lumen/pared) en pipelines de visión científica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validación del dataset CoLuS (1 clase, "lumen"):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 89,2 % (0,89232) | 88,1 % |
| mAP@50-95 | 76,8 % (0,76764) | 62,5 % |
| Precision | 96,2 % | 95,0 % |
| Recall | 80,6 % | 78,8 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| lumen | 89,2 % | 96,2 % | 80,6 % |

Los dos valores del model-index (box mAP@50 = 0,89232 y box mAP@50-95 = 0,76764) figuran como `verified: false`. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- No se han publicado requisitos de VRAM en la información disponible; para un modelo YOLO26S-SEG de resolución 640 los requisitos son modestos, pero el dato concreto no está documentado.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una sola GPU en la plataforma EVREN.
- Compatibilidad con GPU de consumo: no documentada explícitamente; por el tamaño de la variante "S" es probable que sea compatible con tarjetas de consumo, pero no hay datos confirmados.
- Opciones de despliegue: librería Ultralytics (inferencia en PyTorch); no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo de visión de esta librería.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| colus-conifer-lumen-yolo26s-seg-640-v1 | Segmentacion de lumen en coniferas | no disponible | no aplica | box mAP@50 89,2 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (segmentación de lumen en coníferas con YOLO26S-SEG).

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: cualquier uso comercial requiere una licencia Enterprise de Ultralytics.
- Los resultados del model-index están marcados como `verified: false`; no han sido verificados por terceros.
- El autor advierte de que la fuente no indica qué imágenes provienen de la misma sección histológica, por lo que la validación podría solaparse con el entrenamiento y sobreestimar el rendimiento.
- Modelo de una sola clase ("lumen") y de dominio muy restringido: no generaliza a otras anatomías, especies o tipos de imagen fuera de la microscopía de madera de coníferas.
- Recall relativamente bajo (80,6 % en cajas, 78,8 % en máscaras) frente a precision (96,2 %), lo que implica falsos negativos en lúmenes pequeños o de bajo contraste.
- No se documenta la cuantización ni el formato de exportación a otros runtimes (ONNX, TensorRT, etc.).
- Al ser un modelo de visión, no aplica ningún sesgo lingüístico ni riesgo de alucinación de texto, pero sí puede heredar sesgos del dataset CoLuS (especies, condiciones de captura y preparación de muestras concretas).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; comunidad y soporte muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/colus-conifer-lumen-yolo26s-seg-640-v1
- Dataset CoLuS: https://huggingface.co/datasets/berkimren/colus-conifer-lumen-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.15096567
- Cita: Katzenmaier, M., Garnot, V. S. F., Björklund, J., Schneider, L., Wegner, J. D., & von Arx, G. (2023). Conifer Lumen Segmentation (CoLuS) Dataset. Zenodo (CC BY 4.0).
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/igne-yaprakli-agac-odununda-hucre-boslugu-bol-yolo26s-seg
