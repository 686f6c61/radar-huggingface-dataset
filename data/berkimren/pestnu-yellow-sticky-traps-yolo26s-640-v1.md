# berkimren/pestnu-yellow-sticky-traps-yolo26s-640-v1

## Resumen

`pestnu-yellow-sticky-traps-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S entrenado por el usuario `berkimren` para identificar pulgones (aphid) y moscas blancas (whitefly) sobre trampas cromáticas amarillas adhesivas. El modelo forma parte del proyecto PestNu y se distribuye como línea base (`baseline`) entrenada desde pesos preentrenados en COCO a resolución de 640 px durante un máximo de 100 épocas en 1 GPU.

El problema que aborda es el monitoreo automatizado de plagas en agricultura: la cuantificación manual de insectos en trampas adhesivas es lenta y propensa a errores, y este detector permite estimar la densidad de población mediante inferencia sobre fotografías de las trampas. El modelo se publica con métricas modestas (mAP@50 de 0,337 y mAP@50-95 de 0,108) y el propio autor advierte de que debe tratarse como punto de partida, no como un detector finalizado.

La relevancia actual reside en que ofrece un pipeline reproducible (dataset en Hugging Face, código de inferencia con Ultralytics y trazabilidad del entrenamiento en la plataforma EVREN) para experimentar con detección de insectos muy pequeños en imágenes de alta resolución (3840x2160 px), un escenario en el que la resolución de entrenamiento condiciona fuertemente el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de la familia YOLO (Ultralytics YOLO26S) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos) |
| Tipos de cuantizacion | no disponible (pesos en formato `.pt` de PyTorch/Ultralytics) |
| Idiomas soportados | no aplica (salida por clases: `aphid`, `whitefly`) |
| Licencia | AGPL-3.0 (pesos); el uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | `.pt` (Ultralytics/PyTorch), archivo `best.pt` |
| Pipeline | object-detection |
| Resolucion de entrenamiento | 640 px |
| Clases | 2 (`aphid`, `whitefly`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO26S (variante `s` de la familia YOLO26 de Ultralytics) entrenado desde pesos preentrenados en COCO. Se entrenó a resolución de 640 px durante un máximo de 100 épocas sobre 1 GPU en la plataforma EVREN. No se detallan en la información disponible los hiperparámetros de entrenamiento, el régimen de aumentación de datos ni si se aplicaron fases adicionales de ajuste.

Los datos de entrenamiento proceden del dataset `berkimren/pestnu-yellow-sticky-traps-yolo` (licencia CC BY 4.0, DOI 10.5281/zenodo.7139220), compuesto por 225 fotografías de 3840x2160 px con 5.850 cajas etiquetadas por un entomólogo experimentado: 3.449 de pulgón y 2.401 de mosca blanca. El split original train/val se sustituyó por un split sobre bloques de fotos consecutivas (160 / 33 / 32). El autor advierte de que no se proporcionan identificadores de trampa, por lo que una misma trampa puede aparecer en varios splits, y de que la fuente textual indica 5.904 instancias frente a las 5.850 presentes en los ficheros de etiquetas. Los insectos son muy pequeños, por lo que se recomienda entrenar a mayor resolución para mejorar la detección.

## Capacidades

- Detección de objetos en imágenes de trampas cromáticas amarillas con dos clases: `aphid` y `whitefly`.
- Inferencia sobre imágenes mediante la librería Ultralytics con `model.predict(..., imgsz=640)`.
- Salida estándar de Ultralytics: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza por objeto detectado.
- Descarga sencilla de los pesos desde Hugging Face con `hf_hub_download`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad textual.
- No se documenta soporte de idiomas naturales: la salida se limita a las dos etiquetas de clase.

## Casos de uso

- Monitorización de plagas en invernadero: el detector se aplicaría sobre fotografías periódicas de trampas adhesivas amarillas para contar automáticamente pulgones y moscas blancas, reduciendo el recuento manual y permitiendo umbrales de alerta temprana.
- Estudio de poblaciones de insectos en campo: el modelo permitiría procesar series temporales de imágenes de trampas para analizar la evolución de la plaga por parcela o campaña.
- Sistema de apoyo a la decisión agronómica: las detecciones por clase y su distribución espacial en la imagen pueden alimentar un panel que recomiende tratamientos o muestreos adicionales.
- Investigación y educación entomológica: útil para agilizar el etiquetado asistido de nuevas imágenes y la comparación de resultados entre modelos en el dataset PestNu.
- Punto de partida para fine-tuning: al partir de pesos COCO y publicar el dataset, sirve como base para entrenar detectores a mayor resolución (por ejemplo, 1280 px) o con más clases de plagas.
- Integración en pipelines de cámaras en campo: la inferencia con Ultralytics permite ejecutar el modelo en el borde (edge) o en servidor sobre imágenes capturadas por cámaras de trampas, siempre que los requisitos de licencia se cumplan.
- Evaluación de técnicas de detección en dominios difíciles: su caso de insectos muy pequeños sobre fondo amarillo lo convierte en un banco de pruebas para métodos de detección de objetos pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`), evaluados sobre el split de validación del dataset `berkimren/pestnu-yellow-sticky-traps-yolo`:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,33733 (33,7 %) |
| box mAP@50-95 | 0,10753 (10,8 %) |
| Precision (box) | 49,8 % |
| Recall (box) | 40,3 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| whitefly | 39,6 % | 55,8 % | 42,8 % |
| aphid | 27,5 % | 43,0 % | 37,3 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (por ejemplo, YOLOv8, YOLO11 o Faster R-CNN) sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño de la variante `s` de YOLO y el formato `.pt`, es esperable que quepa en GPUs de consumo, aunque el dato no está confirmado por el autor.
- GPUs recomendadas: el entrenamiento se realizó en 1 GPU, pero no se especifica el modelo concreto (A100, H100, RTX 4090, etc.); no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; la variante `s` y la resolución de 640 px sugieren viabilidad en GPUs de gama media, pero no hay confirmación en la documentación.
- Opciones de despliegue: inferencia mediante la librería `ultralytics` (Python) y `hf_hub_download` de `huggingface_hub`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un detector YOLO y no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pestnu-yellow-sticky-traps-yolo26s-640-v1 | no disponible | no aplica | mAP@50: 0,337; mAP@50-95: 0,108 | AGPL-3.0 | Hugging Face (`berkimren/...`) |
| Alternativas (YOLOv8/YOLO11, otros detectores) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo: el propio autor califica el modelo como línea base y no como detector finalizado; mAP@50 de 0,337 y mAP@50-95 de 0,108 lo hacen poco adecuado para producción sin mejora previa (más épocas, mayor resolución, más datos).
- Clase `aphid` con rendimiento particularmente bajo (AP@50 del 27,5 %); el modelo confunde o pierde insectos muy pequeños.
- Sesgos conocidos: no se reportan análisis de sesgos; el dataset es reducido (225 imágenes) y proviene de un contexto agrícola concreto, lo que puede limitar la generalización a otras condiciones de iluminación, cámara, trampa o especie.
- Riesgo de alucinación/falsos positivos: con precision del 49,8 % y recall del 40,3 %, una fracción considerable de detecciones son falsos positivos y hay falsos negativos; conviene aplicar umbrales de confianza conservadores.
- Fuga potencial de datos: los identificadores de trampa no se facilitan y una misma trampa puede aparecer en varios splits, por lo que las métricas podrían ser optimistas respecto a una evaluación en campo estricta.
- Inconsistencia en el número de instancias: la fuente textual indica 5.904 frente a las 5.850 de los ficheros de etiquetas.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribución a los autores del dataset.
- Resolución de entrenamiento de 640 px: los insectos son muy pequeños sobre imágenes de 3840x2160 px, por lo que el modelo puede fallar en detecciones a pequeña escala; se recomienda entrenar y evaluar a mayor resolución.
- Ámbito limitado: solo dos clases y sin capacidades textuales ni multimodales; no debe usarse como sistema de diagnóstico agronómico autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/pestnu-yellow-sticky-traps-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/pestnu-yellow-sticky-traps-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.7139220
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sari-yapiskan-tuzakta-yaprak-biti-ve-beyazsin-yolo26s
- Librería Ultralytics: https://github.com/ultralytics/ultralytics (referencia de la librería utilizada)
