# lilypadlm/pad-3m

## Resumen

Pad 3M es un detector de objetos de visión por computador entrenado desde inicialización aleatoria (from-scratch) con PyTorch, publicado por el usuario lilypadlm. El checkpoint contiene 3.050.855 parámetros y predice cajas delimitadoras, puntuaciones de confianza y 80 categorías de objetos COCO a partir de imágenes redimensionadas y rellenadas a 512 × 512 píxeles. Emplea una pirámide de características con tres rejillas de detección a strides 8, 16 y 32.

El modelo se entrenó durante una única época sobre 73.491 imágenes de entrenamiento derivadas de COCO 2017, usando una NVIDIA GeForce RTX 5060 Ti. Los resultados publicados son muy preliminares: mAP50–95 de 2,60 % en validación y de 3,03 % en un split de test retenido de 469 imágenes, con un recall de objetos pequeños del 10,37 % a IoU 0,50 y confianza 0,25. El propio autor indica que el modelo necesita más entrenamiento antes de detectar objetos cotidianos de forma fiable.

Su relevancia es, por tanto, la de un experimento reproducible de entrenamiento desde cero y de tamaño muy reducido (3 M de parámetros), útil como línea base didáctica o como punto de partida para estudiar arquitecturas de detección ligeras, más que como detector listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos PyTorch con feature pyramid y tres rejillas de detección (strides 8, 16 y 32) |
| Parametros totales | 3.050.855 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 512 × 512 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión; clases COCO en inglés) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Pad 3M es un detector de objetos denso de tipo single-stage con una pirámide de características que produce tres rejillas de detección a strides 8, 16 y 32, lo que le permite cubrir objetos de distintos tamaños sobre entradas fijas de 512 × 512 píxeles. La salida por celda incluye cajas delimitadoras, puntuaciones de confianza y clasificación sobre 80 categorías COCO. El checkpoint incluye la lista ordenada de nombres de clase.

El entrenamiento se realizó desde inicialización aleatoria (from-scratch), sin pesos preentrenados, durante una sola época sobre 73.491 imágenes de entrenamiento derivadas de COCO 2017, en una NVIDIA GeForce RTX 5060 Ti. No se documenta en la información disponible el número total de tokens ni detalles de aumentos de datos, función de pérdida, optimizador, tasa de aprendizaje ni si hubo etapas de ajuste fino. Tampoco se menciona ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Detección de objetos en imágenes: devuelve cajas delimitadoras, puntuaciones de confianza y clase predicha entre 80 categorías COCO.
- Detección multi-escala mediante tres rejillas a strides 8, 16 y 32 sobre entradas de 512 × 512 píxeles.
- Salida estructurada: el script de inferencia genera una imagen anotada y un `detections.json` con nombres de clase, confianzas y cajas en coordenadas de píxel de la imagen original.
- Ejecución en CPU o GPU CUDA mediante el script `detector.py` incluido en el repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo, al ser un modelo exclusivamente de visión.
- No se documentan capacidades de segmentación, poses, OCR ni visión multimodal.

## Casos de uso

- Línea base de investigación en detección: sirve para comparar arquitecturas ligeras entrenadas desde cero con 3 M de parámetros frente a detectores preentrenados, midiendo mAP50–95 y recall de objetos pequeños en COCO.
- Docencia y formación: permite reproducir un pipeline completo de detección (carga de datos COCO, entrenamiento, inferencia y evaluación) en una GPU de consumo como la RTX 5060 Ti en una sola época.
- Prototipado de scripts de inferencia: el comando `python detector.py predict best.pt imagen.jpg --device cpu --output predictions` genera imagen anotada y JSON de detecciones, útil para validar el formato de salida antes de integrar un detector más capaz.
- Pruebas de integración de pipelines de visión: el JSON de detecciones en coordenadas de píxel de la imagen original facilita conectar la salida con sistemas de conteo, anotación o registro sin adaptar el modelo.
- Experimentos de ablación: al ser un checkpoint pequeño y de entrenamiento corto, es adecuado para estudiar el efecto de más épocas, cambios en la pirámide de características o umbrales de confianza (el ejemplo de la model card usa 0,45).
- Evaluación de robustez en objetos pequeños: con un recall de 10,37 % a IoU 0,50 y confianza 0,25, puede usarse como caso de estudio de las dificultades de detección de objetos pequeños en resoluciones de 512 × 512.
- No se recomienda su uso en producción para detección fiable de objetos cotidianos, dado su mAP50–95 del 3,03 % en test.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP50–95 | 2,60 % | Validación COCO-derived |
| mAP50–95 | 3,03 % | Test retenido (469 imágenes) |
| Recall de objetos pequeños (IoU 0,50, confianza 0,25) | 10,37 % | Test retenido (469 imágenes) |

Notas: el split de test no contiene ejemplos de las clases parking-meter ni zebra. No se han publicado en la información disponible resultados comparativos con otros detectores (YOLO, Faster R-CNN, DETR, etc.) ni métricas desglosadas por clase o por tamaño de objeto más allá del recall de objetos pequeños.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB, dado que el checkpoint tiene 3.050.855 parámetros (aproximadamente 12 MB en FP32) y procesa imágenes de 512 × 512 píxeles; no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el autor entrenó con una NVIDIA GeForce RTX 5060 Ti. También funciona en CPU con `--device cpu`.
- Cabe en cualquier GPU de consumo, incluidas integradas o modelos de gama baja, y en CPU.
- Opciones de despliegue: el repositorio incluye `detector.py` y `requirements.txt` para Python 3.12; se ejecuta con PyTorch en CPU o CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros detectores. Como referencia cualitativa de la categoría, el modelo se sitúa en el rango de detectores muy pequeños (3 M de parámetros) entrenados desde cero, frente a detectores preentrenados de mayor tamaño y muchas más épocas; no obstante, no se dispone de datos verificados de mAP ni de licencia de esos alternativas dentro de la información proporcionada, por lo que no se incluye tabla comparativa.

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP50–95 de 2,60 % en validación y 3,03 % en test; el autor reconoce que necesita más entrenamiento para detectar objetos cotidianos de forma fiable.
- Entrenado solo una época sobre 73.491 imágenes, desde inicialización aleatoria y sin pesos preentrenados, lo que explica en parte los resultados preliminares.
- Recall de objetos pequeños limitado (10,37 % a IoU 0,50 y confianza 0,25).
- El split de test carece de ejemplos de parking-meter y zebra, por lo que el rendimiento en esas clases no está evaluado.
- Licencia no disponible: no se especifican términos de uso comercial del checkpoint; las anotaciones de COCO 2017 están bajo CC BY 4.0, pero las imágenes individuales tienen sus propias condiciones (la imagen de ejemplo es CC BY-NC 2.0).
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: el ejemplo de la model card muestra que detecta una persona y una mesa pero omite otros objetos anotados en la escena.
- El checkpoint es un archivo PyTorch (`best.pt`) que requiere cargar código del proyecto; el autor advierte de cargar checkpoints solo de fuentes de confianza.
- No apto para producción sin un reentrenamiento sustancial ni para tareas distintas de la detección de objetos COCO.

## Enlaces

- Hugging Face: https://huggingface.co/lilypadlm/pad-3m
- Términos de uso del dataset COCO: https://cocodataset.org/dataset/termsofuse.htm
- Imagen de ejemplo (Flickr, CC BY-NC 2.0): http://farm8.staticflickr.com/7446/9250781694_534141fd4b_z.jpg
- Licencia de la imagen de ejemplo: https://creativecommons.org/licenses/by-nc/2.0/
