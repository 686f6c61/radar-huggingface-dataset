# berkimren/lambari-fish-counting-yolo11s-640-v1

## Resumen

lambari-fish-counting-yolo11s-640-v1 es un detector de objetos basado en Ultralytics YOLO11S, en su variante pequeña (s), entrenado a una resolución de 640 px para la detección y el conteo de ejemplares de *Astyanax lacustris* (lambari) en un canal de paso. Lo publica el usuario berkimren en Hugging Face bajo el pipeline de detección de objetos y con la librería ultralytics.

El modelo resuelve una tarea muy concreta de acuicultura e investigación pesquera: localizar cada pez en fotogramas de vídeo y contabilizarlo. Se parte de pesos preentrenados en COCO y se ajusta durante hasta 100 épocas en una sola GPU sobre un dataset anotado de 776 fotogramas con 5.649 cajas y una sola clase ("fish").

Es relevante por su carácter de línea base reproducible y de licencia abierta (AGPL-3.0 para los pesos, CC BY 4.0 para los datos): ofrece métricas de validación publicadas (mAP@50 del 99,4 %) y un flujo de uso directo con `ultralytics`. No es un modelo de lenguaje ni multimodal: no maneja contexto textual, idiomas ni tool calling; su única salida son cajas delimitadoras de la clase pez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (detector de objetos de una etapa, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en .pt de PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, fichero best.pt) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 de escala "s" (small) de Ultralytics, con una única clase de salida ("fish"). El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a resolución de 640 px durante hasta 100 épocas en una sola GPU, sobre la plataforma EVREN. No se documenta el uso de RLHF/DPO, ni técnicas de decodificación especulativa o atención lineal, por tratarse de un modelo de visión y no de un transformer generativo de texto.

Los datos provienen del dataset berkimren/lambari-fish-counting-yolo (CC BY 4.0, DOI 10.5281/zenodo.22044046). Contiene 776 fotogramas de vídeo con 5.649 cajas anotadas, de los cuales 191 imágenes no contienen peces. Se mantiene la partición original por vídeo (519 / 104 / 153). Un caveat importante es que los ocho vídeos se grabaron en un mismo día, con el mismo montaje y el mismo lote de peces, lo que limita la generalización a otras condiciones. La clase original del dataset se denomina "peixe".

## Capacidades

- Detección de objetos de una clase: localiza cada pez en una imagen o fotograma y devuelve cajas delimitadoras con su puntuación de confianza.
- Conteo de peces: al ser una única clase, el número de cajas detectadas por fotograma sirve directamente como recuento.
- Procesamiento de vídeo fotograma a fotograma mediante la API de Ultralytics (por ejemplo, `model.predict` y `results[0].show()`).
- Entrada de imagen a 640 px (`imgsz=640`), coherente con la resolución de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo "thinking"; no dispone de visión genérica ni de audio más allá de la detección de la clase entrenada.

## Casos de uso

- Conteo automatizado de peces en canales de paso: el modelo detecta cada ejemplar en fotogramas de vídeo y el número de cajas por fotograma da el recuento, adecuado porque la tarea es de una sola clase y la precisión de validación es alta (precisión 98,9 %, recall 97,6 %).
- Monitorización de pasos migratorios o de conteo en piscifactorías: integrado en un pipeline que procese vídeo continuo, permite estimar el flujo de peces a lo largo de un canal.
- Investigación en acuicultura y ecología pesquera: sirve como línea base reproducible (YOLO11S + 640 px + hasta 100 épocas) para comparar futuros modelos o datasets.
- Automatización de anotación asistida: usar las detecciones como preanotaciones para acelerar el etiquetado de nuevos fotogramas.
- Sistemas de alerta o control de calidad en plantas de cultivo: detectar la presencia o ausencia de peces por fotograma (el dataset incluye 191 imágenes sin peces, útil para calibrar falsos positivos).
- Despliegue en dispositivos de borde con ultralytics: el tamaño "s" y la resolución de 640 px facilitan la inferencia en GPU de consumo o en hardware embebido compatible con PyTorch/ONNX.
- Análisis retrospectivo de grabaciones: procesar vídeos ya almacenados para obtener recuentos por intervalo de tiempo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el dataset "Fish detection and counting in a passage channel (Astyanax lacustris, 1 clase)":

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,99381 |
| box mAP@50-95 | 0,90345 |
| Precision (validación) | 98,9 % |
| Recall (validación) | 97,6 % |
| AP@50 clase "fish" | 99,4 % |

## Requisitos de hardware

- El tamaño del repositorio es de 0,0 GB (pesos no incluidos en la información disponible); al tratarse de YOLO11S en formato .pt, se espera un consumo de VRAM bajo para inferencia a 640 px, aunque no se documenta una cifra exacta.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo (YOLO11S) cabe previsiblemente en GPU de consumo, pero no hay datos que lo confirmen.
- No se documenta si cabe en GPU de consumo ni en qué modelos concretos.
- Opciones de despliegue: inferencia con `ultralytics` en Python (cargando `best.pt` desde Hugging Face con `hf_hub_download`). No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector YOLO).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de otros modelos comparables (mismo tamaño o misma tarea de detección/conteo de peces). No disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lambari-fish-counting-yolo11s-640-v1 | no disponible (YOLO11S) | no aplica (imagen 640 px) | mAP@50 0,99381; mAP@50-95 0,90345 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos explícitos; el dominio es muy estrecho (una sola especie y un único montaje de grabación).
- Riesgo de alucinación: en detección de objetos se traduce en falsos positivos; el dataset incluye 191 imágenes sin peces, pero no se documenta la tasa de falsos positivos en dominios distintos.
- Limitación de contexto/dominio: todos los vídeos se grabaron en un mismo día, con el mismo montaje y el mismo lote de peces, por lo que la generalización a otras condiciones (iluminación, cámara, especies, tamaños) puede ser limitada.
- Resolución fija de entrenamiento a 640 px; no se documenta comportamiento a otras resoluciones.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 porque se generaron con Ultralytics YOLO; el uso comercial requiere una licencia Ultralytics Enterprise. Los datos de entrenamiento son CC BY 4.0 y deben citarse correctamente.
- Caveat para producción: el modelo solo detecta la clase "fish" (clase original "peixe"); no es un detector de propósito general ni un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/lambari-fish-counting-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/lambari-fish-counting-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22044046
- Entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gecis-kanalinda-balik-tespiti-ve-sayimi-astya-yolo11s
