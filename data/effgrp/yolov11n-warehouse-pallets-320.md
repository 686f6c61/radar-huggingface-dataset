# EFFGRP/yolov11n-warehouse-pallets-320

## Resumen

yolov11n-warehouse-pallets-320 es un detector de objetos YOLO11n afinado por EFFGRP para localizar palés en imágenes de cámara de almacén. Parte de los pesos COCO de YOLO11 y se especializa en una única clase, `pallet`, dibujando una caja por cada nivel de palé (la base y la carga apilada sobre ella), de modo que una pila de dos palés produce dos cajas. Solo detecta palés en primer plano completamente dentro del encuadre, no los lejanos ni los cortados por el borde.

El modelo es deliberadamente pequeño: la variante nano de YOLO11 con 2,6 millones de parámetros y un fichero PyTorch de 5,4 MB, pensado para inferencia a `imgsz=320` y `conf=0.25` sobre fotogramas de cámara en posición vertical. Su relevancia práctica es la de un componente ligero de visión para inventario y control de muelles, aunque el propio autor lo marca como **superseded** (sustituido) por `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que encuadra pilas completas y cada palé de una fila.

La ficha es relevante ahora como ejemplo de modelo de nicho con métricas declaradas pero no verificadas, entrenado con datos de un único almacén y una partición de validación aleatoria que el autor admite optimista. La licencia es AGPL-3.0, heredada de Ultralytics YOLO11, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos PyTorch `.pt`; no se documentan exportaciones ONNX, TensorRT ni cuantizaciones INT8/FP16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`); fichero `whole_pallet_n_320.pt` de 5,4 MB, SHA-256 `ae88e50f1911feb75926e44df5906ce0bea84df8f1866d2a70f73700f45d9837` |
| Resolucion de entrada | `imgsz=320`, `conf=0.25` (valores recomendados por el autor) |
| Clases | 1 (`pallet`) |
| Modelo base | Ultralytics/YOLO11 (pesos COCO) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de una etapa con backbone convolucional y cuello de agregación multi-escala, optimizado para latencia baja en resoluciones pequeñas. El modelo se obtiene por ajuste fino (*fine-tuning*) desde los pesos preentrenados en COCO, no desde cero, y se ejecuta a 320 píxeles de lado, lo que reduce coste computacional a cambio de menor resolución espacial para objetos pequeños o lejanos.

El conjunto de entrenamiento es privado y se denomina "Warehouse pallets v1"; todos los datos provienen de un único almacén. La partición de validación es aleatoria y se usó también para seleccionar el checkpoint, de modo que el autor advierte que las métricas son optimistas y que fotogramas tomados con segundos de diferencia pueden caer a ambos lados de la partición (fuga de información entre train y validación). No se documentan número de tokens, composición del dataset, ni uso de RLHF/DPO, por tratarse de un modelo de visión supervisado. Tampoco se detallan técnicas de aumento de datos ni la innovación de decodificación especulativa, que no aplica aquí.

## Capacidades

- Detección de objetos de una sola clase (`pallet`) en imágenes de cámara de almacén.
- Dibujo de una caja por nivel de palé: una pila de dos palés genera dos cajas independientes.
- Detección restringida a palés en primer plano completamente dentro del encuadre; ignora palés lejanos o cortados por el borde.
- Entrada esperada en orientación vertical; los fotogramas invertidos no están soportados.
- Salida con coordenadas de caja (`xyxy`) y puntuación de confianza por detección.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo *thinking*, visión aumentada, audio ni generación de texto.

## Casos de uso

- **Control de inventario en muelles de carga:** ejecutar el modelo sobre fotogramas de cámara fija a 320 píxeles para contar palés en primer plano y detectar apilamientos de dos niveles, con la salvedad de que solo cubre palés completos en el encuadre.
- **Verificación de carga en recepción de mercancía:** comparar el número de cajas detectadas con la orden de entrega esperada, usando `conf=0.25` como umbral y revisando manualmente las detecciones de baja confianza.
- **Prototipado rápido en borde:** al pesar 5,4 MB y tener 2,6 M de parámetros, puede correr en dispositivos de baja potencia (Raspberry Pi con acelerador, Jetson Nano) para pruebas de concepto de visión en almacén.
- **Etiquetado asistido de nuevos datasets:** usar las detecciones como preanotación de palés en imágenes nuevas antes de la revisión humana, aprovechando su bajo coste de inferencia.
- **Monitorización de ocupación de zonas:** integrar la salida de cajas en un pipeline que calcule el área ocupada por palés en una región delimitada del fotograma para alertar de saturación de muelles.
- **Base para ajuste fino específico:** servir como punto de partida (pesos ya adaptados a palés) para reentrenar sobre un almacén concreto con más datos y una partición de validación separada por día, corrigiendo la fuga detectada por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre la partición de validación aleatoria del dataset privado "Warehouse pallets v1". El autor indica explícitamente que la partición se usó también para seleccionar el checkpoint y que no está separada por día, por lo que las cifras son optimistas. Ninguna métrica está verificada (`verified: false`).

| Metrica | Valor | Nota |
|---|---|---|
| mAP@0.5 | 0,6584 | validación aleatoria, no separada por día |
| mAP@0.5:0.95 | 0,5426 | validación aleatoria, no separada por día |
| Precision | 0,6477 | validación aleatoria, no separada por día |
| Recall | 0,6023 | validación aleatoria, no separada por día |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- **VRAM estimada para inferencia:** muy baja; con 2,6 M de parámetros y entrada de 320×320, el modelo cabe holgadamente en menos de 1 GB de VRAM en FP32 y en torno a unos cientos de MB en FP16. No se publican cifras oficiales de consumo.
- **GPU recomendadas:** cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4060 o RTX 4090 ejecutan la inferencia con margen amplio. Para despliegue en servidor, A100 o H100 no son necesarias por el tamaño del modelo, aunque pueden usarse para procesar muchos flujos en paralelo.
- **Cabe en GPU consumer:** sí, en cualquier GPU consumer con al menos 1 GB de VRAM; también es viable en CPU y en dispositivos embebidos.
- **Opciones de despliegue:** el autor documenta uso con la librería `ultralytics` y `huggingface_hub` en Python. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas dos últimas no aplican a un detector visual). La exportación a formatos ligeros es posible con Ultralytics, pero no está verificada en la model card.
- **Latencia y throughput estimados:** no disponibles en la información proporcionada. Por el tamaño (2,6 M de parámetros, 320 px), se espera latencia de milisegundos por fotograma en GPU consumer, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolov11n-warehouse-pallets-320 (este) | 2,6 M | 320×320 | 0,658 (validación no separada) | AGPL-3.0 | Hugging Face, 31 descargas |
| EFFGRP/yolo11s-warehouse-pallets-v3-960 | no disponible | 960×960 | no disponible | no disponible | Hugging Face (sucesor declarado por el autor) |
| Ultralytics YOLO11n (COCO) | 2,6 M | configurable | no disponible en esta ficha | AGPL-3.0 | Hugging Face / Ultralytics |

El único comparable directo documentado es el sucesor indicado por el propio autor, `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que según la model card encuadra pilas completas y cada palé de una fila. No se dispone de sus métricas ni de su licencia en la información proporcionada. Frente a YOLO11n genérico de COCO, este modelo está especializado en palés, pero no se publican comparaciones de rendimiento entre ambos.

## Limitaciones y advertencias

- **Modelo sustituido:** el autor marca explícitamente este modelo como *superseded* por `EFFGRP/yolo11s-warehouse-pallets-v3-960`; para nuevos proyectos conviene evaluar el sucesor.
- **Métricas optimistas:** la partición de validación es aleatoria y se usó para seleccionar el checkpoint; fotogramas tomados con segundos de diferencia pueden caer en train y validación, por lo que las cifras declaradas no reflejan generalización real.
- **Un solo almacén:** todos los datos provienen de un único almacén, lo que limita la generalización a otras instalaciones, iluminaciones, ángulos de cámara y tipos de palé.
- **Alcance de detección restringido:** solo detecta palés en primer plano completamente dentro del encuadre; no detecta palés lejanos, cortados por el borde ni pilas de más de dos niveles de forma fiable.
- **Orientación de entrada:** no soporta fotogramas invertidos; requiere cámara en posición vertical.
- **Licencia AGPL-3.0:** heredada de Ultralytics YOLO11; el uso en productos o servicios propietarios exige cumplir las obligaciones de la AGPL (publicación del código fuente de la obra derivada y de las modificaciones en red). La model card corrige que hasta diciembre de 2026 figuraba Apache-2.0 por error.
- **Riesgo de alucinación:** en detección de objetos se traduce en falsos positivos y falsos negativos; con precision 0,648 y recall 0,602 en validación, se esperan errores no triviales en producción, por lo que se recomienda umbral de confianza ajustado y revisión humana.
- **Sin datos de sesgo:** no se documentan sesgos conocidos ni evaluación por subgrupos (tipo de palé, iluminación, oclusión).
- **Formato único:** solo se publican pesos PyTorch; no hay artefactos ONNX, TensorRT ni cuantizados verificados para despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11n-warehouse-pallets-320
- Sucesor declarado: https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics (librería `ultralytics`): https://github.com/ultralytics/ultralytics
- Documentación Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
