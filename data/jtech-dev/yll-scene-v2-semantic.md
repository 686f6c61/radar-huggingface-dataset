# JTech-Dev/yll-scene-v2-semantic

## Resumen

YLL Scene v2 Semantic es un modelo de segmentación semántica de imágenes desarrollado por JTech-Dev dentro del proyecto YLL (YOLO–LiDAR–Lightweight AI). Su función es clasificar cada píxel de una imagen RGB en una de cinco clases de escena: `other`, `wall`, `floor`, `road` y `sidewalk`. Está pensado para despliegue en Raspberry Pi 4B como parte de un sistema de percepción que combina visión y LiDAR para estimar distancias.

El modelo parte de YOLO26n-sem (`yolo26n-sem-ade20k.pt`) y se ajusta con 50 000 imágenes de entrenamiento y 2 000 de validación procedentes de ADE20K y de un subconjunto de anotaciones de píxel de COCO-Stuff. El artefacto publicado es una conversión a NCNN en FP32 con entrada de 320 × 320, orientada a inferencia en CPU en dispositivos de borde.

Es relevante porque muestra un flujo completo de ajuste fino y despliegue en hardware muy limitado (Raspberry Pi 4B) con métricas publicadas sobre el checkpoint PyTorch original (mIoU de 0,6630 a 512 px y 0,6300 a 320 px). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26n-sem (Ultralytics), segmentación semántica densa por píxel |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 320 × 320 en el artefacto NCNN, 512 px en entrenamiento) |
| Tipos de cuantización | FP32 (artefacto NCNN publicado); no se documentan otras |
| Idiomas soportados | no disponible (tarea de visión, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | NCNN (`model.ncnn.bin`, `model.ncnn.param`, `metadata.yaml`, `model_ncnn.py`); el checkpoint original `best.pt` no forma parte del repo publicado |

## Arquitectura y entrenamiento

El modelo es un segmentador semántico basado en YOLO26n-sem de Ultralytics. Se inicializa desde `yolo26n-sem-ade20k.pt` y se somete a 20 épocas de ajuste fino supervisado con anotaciones de píxel de ADE20K y de un subconjunto de COCO-Stuff, con 50 000 imágenes de entrenamiento y 2 000 de validación pública. El entrenamiento se realizó en Google Colab sobre una Tesla T4, con Ultralytics 8.4.218, PyTorch 2.14.1+cu130, entrada RGB con letterbox a 512 px y semilla 42. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

La innovación práctica del repositorio no está en la arquitectura, sino en el pipeline de exportación y despliegue: conversión del checkpoint `best.pt` a NCNN FP32 con entrada de 320 × 320, acompañada de un `export_manifest.json` con los hashes SHA-256 del checkpoint original y de los ficheros convertidos. El modelo se integra en el proyecto YLL, donde la máscara semántica aporta la localización de superficies en la imagen y la distancia real se obtiene por separado a partir de las observaciones LiDAR y de la correspondencia entre sensores.

## Capacidades

- Segmentación semántica densa por píxel de imágenes RGB en cinco clases: `other` (0), `wall` (1), `floor` (2), `road` (3) y `sidewalk` (4).
- Inferencia en CPU mediante NCNN, con `device="cpu"` en el ejemplo de la model card.
- Salida como máscara de clases por píxel (`result.semantic_mask.data`), con dimensiones ajustadas a la altura y anchura de la imagen original.
- Integración con la API de Ultralytics (`YOLO(..., task="semantic")`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No se documentan capacidades multilingües, de audio, de visión-lenguaje ni modo de razonamiento.

## Casos de uso

- Navegación asistida en interiores sobre Raspberry Pi 4B: el modelo clasifica paredes, suelo y otras superficies en la imagen y, combinado con las lecturas LiDAR del proyecto YLL, permite localizar obstáculos y superficies transitables en un robot de bajo coste.
- Detección de superficies transitables en exteriores: las clases `road` y `sidewalk` permiten segmentar calzada y acera en imágenes de una cámara montada en un vehículo o robot, con inferencia en CPU a 320 × 320.
- Segmentación de paredes para robótica de interior: la model card documenta una prueba en Raspberry Pi 4B donde el 100 % de una muestra de 15 imágenes de una escena de pared fija produjo la clase `wall`, lo que sirve como validación cualitativa de la máscara de pared.
- Prototipado de percepción en borde: al ser un artefacto NCNN pequeño y ejecutable en CPU, es adecuado para prototipos donde no hay GPU y se necesita un pipeline de segmentación reproducible con hashes verificables.
- Preprocesado para mapeo y reconstrucción: la máscara de clases puede usarse para filtrar regiones de interés (por ejemplo, aislar el suelo antes de estimar planos o proyectar puntos LiDAR) en pipelines de percepción con cámara y LiDAR.
- Docencia y experimentación con Ultralytics: el flujo completo (ajuste fino desde `yolo26n-sem-ade20k.pt`, exportación a NCNN y despliegue en Pi) está documentado con notebook de Colab y registro de resultados, lo que lo hace útil como ejemplo reproducible de extremo a extremo.

## Benchmarks y rendimiento

Las métricas publicadas corresponden al checkpoint PyTorch `best.pt` evaluado sobre 2 000 imágenes de validación pública, no al artefacto NCNN de 320 px:

| Entrada de evaluación | mIoU | Exactitud por píxel |
|---|---:|---:|
| 512 px | 0,6630 | 0,8908 |
| 320 px | 0,6300 | 0,8784 |

No se han publicado resultados de benchmarks comparativos con otros modelos de segmentación semántica en la información disponible. La exactitud del artefacto NCNN en Raspberry Pi 4B frente a anotaciones de píxel de campo figura explícitamente como no medida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto publicado es NCNN FP32 para CPU, por lo que no requiere GPU.
- GPU recomendadas: no aplica para el artefacto NCNN; el entrenamiento se realizó en una Tesla T4 (Google Colab).
- Cabe en hardware de borde: validado en Raspberry Pi 4B con el modelo NCNN a 320 × 320.
- Opciones de despliegue: NCNN mediante Ultralytics 8.4.218 (`YOLO("semantic_best_320_ncnn_model", task="semantic")`), con dependencia del paquete `ncnn`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia en Raspberry Pi 4B.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo parte de `yolo26n-sem-ade20k.pt` (Ultralytics), pero no se han publicado métricas de ese checkpoint base en este repositorio para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YLL Scene v2 Semantic | no disponible | 320 × 320 (NCNN), 512 px en entrenamiento | mIoU 0,6630 a 512 px; 0,6300 a 320 px (PyTorch) | AGPL-3.0 | Hugging Face (0 descargas) |
| yolo26n-sem-ade20k.pt (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de segmentación semántica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto publicado es únicamente NCNN FP32 a 320 × 320; no se distribuye el checkpoint PyTorch `best.pt` en el repositorio, por lo que no se puede reproducir la evaluación a 512 px sin el fichero original.
- La evaluación en Raspberry Pi 4B es cualitativa (presencia de la clase `wall` en 15 de 15 imágenes de una escena fija); la exactitud frente a anotaciones de píxel de campo no se ha medido.
- El modelo solo cubre cinco clases de escena; objetos, personas, vehículos u otras categorías quedan fuera de su vocabulario y se asignarían presumiblemente a `other`.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso en red y distribución; conviene revisar su compatibilidad con el producto antes de un despliegue comercial. La model card enlaza además la licencia de Ultralytics, que puede añadir restricciones propias.
- No se han publicado análisis de sesgos, robustez ante condiciones de iluminación adversas, oclusión o dominios distintos de ADE20K y COCO-Stuff.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentación errónea en escenas fuera de la distribución de entrenamiento.
- El repositorio figura con 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o que la metadata no refleja el contenido real; conviene verificar los ficheros antes de usarlo en producción.
- La model card está redactada en coreano; la documentación en inglés o castellano es limitada.

## Enlaces

- [Hugging Face: JTech-Dev/yll-scene-v2-semantic](https://huggingface.co/JTech-Dev/yll-scene-v2-semantic)
- [Repositorio YLL en GitHub](https://github.com/Protocol314/YLL)
- [YLL-Python-Code en GitHub](https://github.com/Protocol314/YLL-Python-Code)
- [Archivo público en Cloudflare](https://yll-code.jtech-co.workers.dev/)
- [Registro de entrenamiento y evaluación (Colab handoff)](https://github.com/Protocol314/YLL/blob/main/docs/11_COLAB_HANDOFF.md)
- [Resultados de campo en Raspberry Pi](https://github.com/Protocol314/YLL/blob/main/docs/23_PI_FIELD_RESULTS.md)
- [Notebook de ajuste fino en Colab](https://github.com/Protocol314/YLL/blob/main/notebooks/YLL_colab_yolo26n_scene_finetune.ipynb)
- [Licencia de Ultralytics](https://www.ultralytics.com/license)
