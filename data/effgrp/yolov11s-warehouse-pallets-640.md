# EFFGRP/yolov11s-warehouse-pallets-640

## Resumen

El modelo `EFFGRP/yolov11s-warehouse-pallets-640` es un detector de objetos YOLO11s ajustado (fine-tuned) para localizar palés en imágenes de cámaras de almacén. Lo desarrolla el usuario EFFGRP y parte de los pesos COCO de Ultralytics/YOLO11. Su tarea es concreta: dibujar una caja por cada nivel de palé (la base y la carga sobre ella), de modo que una pila de dos palés produce dos cajas. Solo detecta palés en primer plano completamente dentro del encuadre, no los lejanos ni los cortados.

Técnicamente es un detector de una sola etapa de la familia YOLO11 en su variante "s" (small), con 9,4 millones de parámetros y resolución de entrada fija de 640x640. Se distribuye en formato PyTorch (`.pt`) y ONNX, con una única clase de salida (`pallet`). El repositorio ocupa 0,2 GB y la licencia es AGPL-3.0, heredada de los pesos y el código de Ultralytics.

Es relevante ahora porque la propia model card lo marca como **superado** por `EFFGRP/yolo11s-warehouse-pallets-v3-960`, que detecta pilas completas y todos los palés de una fila. Además, sus métricas de validación son optimistas (split aleatorio usado también para elegir el checkpoint) y su rendimiento en un test independiente es muy bajo, lo que lo convierte en un caso de estudio sobre la importancia de validar por días y no por imágenes aleatorias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de una etapa, CNN) |
| Parámetros totales | 9,4 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (se distribuyen pesos PyTorch y ONNX en precisión original) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch) y `.onnx` (entrada fija 1x3x640x640, salida cruda sin NMS) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s, un detector de objetos de una etapa con backbone convolucional, cuello de agregación de características y cabeza de predicción densa. El modelo se inicializa desde los pesos COCO de Ultralytics/YOLO11 y se ajusta sobre un conjunto privado de imágenes de un único almacén, etiquetadas con una caja por nivel de palé. La resolución de entrenamiento e inferencia es 640x640 y la confianza de referencia es 0,25.

No se dispone de información sobre el número de tokens (no aplica), el volumen de imágenes, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o regularización específicas. La model card indica explícitamente que el split de validación es aleatorio y se usó también para seleccionar el checkpoint, lo que introduce fuga de información: fotogramas tomados con segundos de diferencia pueden caer en ambos lados del split. No se menciona decodificación especulativa, atención lineal ni innovaciones técnicas más allá del ajuste fino estándar de Ultralytics.

## Capacidades

- Detección de objetos de una sola clase (`pallet`) en imágenes de cámara de almacén.
- Dibuja una caja por nivel de palé: una pila de dos palés genera dos cajas.
- Detecta únicamente palés en primer plano y completamente dentro del encuadre; ignora los lejanos o cortados.
- Entrada pensada para fotogramas en orientación vertical correcta; no soporta imágenes invertidas.
- Salida en coordenadas de caja y puntuación de confianza por detección.
- Exportación a ONNX con entrada fija 1x3x640x640 y salida cruda sin NMS (requiere post-procesado externo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- **Conteo de palés en muelles de carga:** procesar fotogramas de cámara fija para estimar cuántos niveles de palé hay en primer plano, integrando el `.pt` en un script de Ultralytics con `conf=0.25`.
- **Verificación de inventario visual:** cruzar las cajas detectadas con el número esperado de palés en una ubicación concreta para detectar discrepancias en tiempo casi real.
- **Prototipado rápido de pipelines de visión:** al ser un YOLO11s de 9,4 M de parámetros y 19,2 MB en `.pt`, sirve para validar la integración de Ultralytics, el preprocesado de imágenes y el post-procesado de cajas antes de pasar a un modelo superior.
- **Despliegue en dispositivos de borde:** el ONNX de 37,9 MB con entrada fija 640x640 se puede ejecutar con ONNX Runtime en hardware modesto, útil para cámaras inteligentes o mini-PC en el propio almacén.
- **Generación de datasets etiquetados de forma asistida:** usar las detecciones como pre-etiquetado para que un operario revise y corrija, acelerando la anotación de nuevas imágenes.
- **Docencia y experimentación:** como ejemplo de ajuste fino de YOLO11 y de los riesgos de un split de validación aleatorio, útil en cursos o talleres sobre evaluación rigurosa de modelos de visión.
- **Análisis de ocupación de estanterías:** combinar las cajas con la posición en la imagen para estimar qué zonas del encuadre están ocupadas por palés en primer plano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Métrica | Valor | Conjunto |
|---|---|---|
| mAP@0.5 | 0,6787 | Validación (split aleatorio, no separado por día) |
| mAP@0.5:0.95 | 0,5773 | Validación (split aleatorio, no separado por día) |
| Precision | 0,6629 | Validación (split aleatorio, no separado por día) |
| Recall | 0,6189 | Validación (split aleatorio, no separado por día) |

Evaluación adicional del autor sobre el test set de v3 (65 fotos, 457 posiciones de palé etiquetadas, 5 días separados por día, `conf=0.25`, IoU ≥ 0,5; corchetes = intervalo de confianza al 95 %):

| Precision | Recall | F1 | Filas totalmente detectadas |
|---|---|---|---|
| 0,394 [0,29–0,53] | 0,151 [0,11–0,20] | 0,218 | 1 de 63 |

El propio autor advierte que ese test set usa una definición de caja distinta (una por posición de suelo) de la que el modelo aprendió, por lo que esas cifras miden otra tarea y no su rendimiento nativo. Todos los datos provienen de un único almacén.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el modelo tiene 9,4 M de parámetros; en FP32 el `.pt` ocupa 19,2 MB y en ONNX 37,9 MB. La inferencia a 640x640 requiere típicamente menos de 1 GB de VRAM, aunque no se dispone de una cifra oficial medida.
- **GPU recomendadas:** cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura.
- **¿Cabe en GPU consumer?** Sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue:** Ultralytics (Python), ONNX Runtime (con el `.onnx` de entrada fija), TensorRT previa conversión desde ONNX, y exportaciones adicionales que soporte Ultralytics (CoreML, OpenVINO, etc., no confirmadas en la información disponible).
- **Latencia y throughput:** no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Clases | Licencia | Estado |
|---|---|---|---|---|---|
| `EFFGRP/yolov11s-warehouse-pallets-640` | 9,4 M | 640 | 1 (`pallet`) | AGPL-3.0 | Superado por v3-960 |
| `EFFGRP/yolo11s-warehouse-pallets-v3-960` | no disponible | 960 | no disponible | no disponible | Versión recomendada por el autor |
| `Ultralytics/YOLO11` (COCO) | ~2,6 M–56,9 M según variante (s: 9,4 M) | 640 | 80 | AGPL-3.0 | Modelo base genérico |

La comparación con el modelo base COCO es directa en arquitectura y tamaño (la variante s comparte los 9,4 M de parámetros), pero no es comparable en tarea: COCO no incluye la clase `pallet` ni la definición de caja por nivel. No se dispone de datos de benchmarks de la v3-960 en la información proporcionada, por lo que no se puede cuantificar la mejora.

## Limitaciones y advertencias

- **Modelo superado:** la propia model card indica que debe usarse `EFFGRP/yolo11s-warehouse-pallets-v3-960` en su lugar.
- **Métricas de validación optimistas:** el split es aleatorio y se usó para elegir el checkpoint; fotogramas próximos en el tiempo pueden estar en train y validación, inflando los resultados.
- **Rendimiento real bajo en test independiente:** precision 0,394 y recall 0,151 con F1 0,218; solo 1 de 63 filas completamente detectadas. Aunque la definición de caja difiere, es una señal clara de fragilidad.
- **Sesgo de dominio:** todos los datos provienen de un único almacén; la generalización a otras cámaras, iluminaciones, alturas o tipos de palé no está validada.
- **Restricciones de encuadre:** no soporta imágenes invertidas, ni palés lejanos o parcialmente fuera del encuadre.
- **Riesgo de alucinación:** como todo detector, puede producir falsos positivos con confianza moderada; con `conf=0.25` y precision 0,66 en validación, conviene revisar umbrales en producción.
- **Licencia AGPL-3.0:** uso comercial permitido, pero con obligaciones de copyleft fuerte; la model card corrige un error previo que indicaba Apache-2.0. Revisar implicaciones antes de integrar en productos propietarios.
- **Falta de información:** no hay datos sobre composición del dataset, cuantizaciones soportadas, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EFFGRP/yolov11s-warehouse-pallets-640
- Versión recomendada (v3-960): https://huggingface.co/EFFGRP/yolo11s-warehouse-pallets-v3-960
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Documentación Ultralytics: https://docs.ultralytics.com
