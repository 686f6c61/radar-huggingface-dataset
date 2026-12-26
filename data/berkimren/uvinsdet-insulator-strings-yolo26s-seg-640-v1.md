# berkimren/uvinsdet-insulator-strings-yolo26s-seg-640-v1

## Resumen

`uvinsdet-insulator-strings-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario de Hugging Face berkimren, para detectar y segmentar cadenas de aisladores en subestaciones eléctricas de 220 kV. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 épocas con imágenes de 640 px, empleando el conjunto de datos UVInsDet (imágenes RGB de una cámara ultravioleta de ángulo estrecho).

Resuelve un problema concreto de mantenimiento e inspección de red eléctrica: localizar con precisión píxel a píxel las cadenas de aisladores (de vidrio y de porcelana) para automatizar tareas de inspección y seguimiento. El modelo segmenta dos clases, si bien la clase de porcelana apenas está representada en los datos de entrenamiento, lo que explica su rendimiento nulo en esa categoría.

Es relevante porque demuestra la aplicación práctica de YOLO26 en el segmento de detección con instancias para entornos industriales, con métricas publicadas y un peso de modelo ligero y desplegable localmente. La longitud de contexto y los parámetros no aplican en el sentido de un modelo de lenguaje; los datos son de un modelo de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible en la información proporcionada (carga con `best.pt` vía Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector-segmentador YOLO26S-SEG de Ultralytics, ajustado desde pesos preentrenados en COCO. La entrada de entrenamiento fue de 640 px y se realizaron hasta 100 épocas en una única GPU, según indica la model card. El modelo produce máscaras de instancia además de cajas delimitadoras.

El entrenamiento usó el conjunto `berkimren/uvinsdet-insulator-strings-yoloseg` (licencia CC BY 4.0, DOI 10.5281/zenodo.18197601): 591 imágenes de 1280x720 px del canal visible de una cámara ultravioleta de ángulo estrecho, con 1.415 polígonos anotados, de los cuales 1.392 son de aislador de vidrio y solo 23 de aislador de porcelana. El reparto es 339 de entrenamiento, 59 de validación y 193 de test; se conservó el test original y la validación se tomó como el último 15 % de las imágenes de entrenamiento por número de fichero. Solo se etiquetan cadenas de aisladores, no aisladores de poste ni pasatapas. El entrenamiento se realizó en la plataforma EVREN. No se informa de composición de datos adicional ni de etapas de RLHF/DPO (no aplicables a una tarea de segmentación supervisada).

## Capacidades

- Segmentación de instancias de cadenas de aisladores en imágenes de subestaciones eléctricas de 220 kV.
- Detección y segmentación de dos clases: aislador de vidrio y aislador de porcelana.
- Salida de máscaras de instancia junto a cajas delimitadoras, útil para cuantificación y análisis de área.
- Procesamiento de imágenes de 640 px, adecuado para despliegue en tiempo casi real.
- No dispone de tool calling, razonamiento multi paso, multipropósito lingüístico ni capacidades de agentes; es un modelo de visión especializado.
- Capacidades multilingües no aplicables.

## Casos de uso

- Inspección automatizada de subestaciones: el modelo segmenta cadenas de aisladores sobre imágenes RGB y permite generar informes de presencia y estado de las cadenas en subestaciones de 220 kV.
- Detección de aisladores de vidrio en inventariado de activos: con un 83,6 % de AP@50 en la clase de vidrio, sirve para cuantificar y localizar cadenas en grandes volúmenes de capturas.
- Integración en pipelines de inspección con drones o cámaras UV: el modelo puede procesar las capturas del canal visible de una cámara ultravioleta de ángulo estrecho para identificar y segmentar las cadenas.
- Control de calidad de anotaciones: las máscaras predichas pueden cruzarse con anotaciones humanas para detectar errores u omisiones.
- Monitorización de cambios en el tiempo: comparar las máscaras segmentadas entre campañas para detectar cadenas ausentes o dañadas (advertencia: la clase de porcelana no es fiable con este modelo).
- Preetiquetado semiautomático de nuevos datos: el modelo puede servir como base para generar etiquetas iniciales que luego se revisan manualmente, acelerando la construcción de nuevos conjuntos.
- Prototipado y validación de modelos de visión para el sector energético: útil como línea base reproducible para comparar con otros detectores y segmentadores.

## Benchmarks y rendimiento

Métricas declaradas por el autor en la model card (como box y mask, no verificadas externamente):

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 84,1 % | 84,3 % |
| mAP@50-95 | 58,6 % | 57,0 % |
| Precision | 81,4 % | 81,3 % |
| Recall | 77,0 % | 76,4 % |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| glass insulator | 83,6 % | 79,3 % | 78,2 % |
| porcelain insulator | 0,0 % | 0,0 % | 0,0 % |

Los valores del model-index son box mAP@50 = 0,84098 y box mAP@50-95 = 0,58577. El rendimiento de la clase de porcelana es nulo, coherente con las apenas 23 anotaciones disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del modelo (S-SEG) es reducido y permite inferencia con cuantizaciones habituales para modelos YOLO, pero no se dan cifras concretas.
- GPU recomendadas: no disponible en la información proporcionada; el entrenamiento se hizo en una sola GPU (modelo no especificado).
- ¿Cabe en GPU de consumo? No confirmado por la información, aunque el nombre S-SEG y la resolución de 640 px sugieren que es apto para GPU de consumo; no se afirman valores concretos.
- Opciones de despliegue: Ultralytics (YOLO); no se citan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector YOLO).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se proporcionan modelos comparables en la información disponible. La licencia AGPL-3.0 y la arquitectura YOLO26S-SEG la sitúan dentro de la familia Ultralytics, pero no hay datos de rendimiento de alternativas en el material aportado.

## Limitaciones y advertencias

- La clase "porcelain insulator" tiene rendimiento nulo (AP@50 = 0,0 %); no usar el modelo para detectar aisladores de porcelana.
- Solo se etiquetan cadenas de aisladores; no aisladores de poste ni pasatapas.
- El conjunto de datos es pequeño (591 imágenes) y con desbalance extremo de clases.
- Riesgo de alucinación o falsos positivos en imágenes fuera de la distribución de entrenamiento (luz, ángulo, tipo de subestación, resolución distinta de 640 px).
- Sesgos desconocidos por no haber análisis de sesgo publicado.
- La licencia de los pesos es AGPL-3.0: el uso comercial exige una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0; es necesario citar a los autores del dataset (Khalyasmaa, Matrenin & Iumanova, 2026, DOI 10.5281/zenodo.18197601).
- No se ha verificado externamente el rendimiento; las métricas son declaradas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/uvinsdet-insulator-strings-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uvinsdet-insulator-strings-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.18197601
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/trafo-merkezinde-izolator-zinciri-bolutleme-u-yolo26s-seg
- Referencia de citación: Khalyasmaa, A., Matrenin, P., & Iumanova, I. (2026). UVInsDet: Visible-Spectrum RGB Images from a Narrow-Angle Ultraviolet Camera for Insulator Detection and Segmentation. Zenodo (CC BY 4.0)
