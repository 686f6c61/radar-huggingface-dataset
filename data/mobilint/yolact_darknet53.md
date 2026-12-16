# mobilint/yolact_darknet53

## Resumen

`mobilint/yolact_darknet53` es un paquete de despliegue del modelo YOLACT con backbone Darknet-53, publicado por Mobilint para su plataforma de aceleración NPU (familia Aries). YOLACT (You Only Look At Coefficients) es un modelo de segmentación de instancias en tiempo real que genera máscaras por prototipos y coeficientes, en lugar de procesar cada región candidata por separado. El repositorio no contiene los pesos originales de PyTorch, sino el artefacto compilado en formato propietario MXQv7 junto con los metadatos de la comprobación de release.

El modelo está pensado para ejecutar segmentación de instancias sobre el runtime de Mobilint, con cuatro modos de núcleo soportados (`single`, `multi`, `global4`, `global8`). La relevancia práctica es acotada: sirve como referencia de portabilidad y evaluación de YOLACT en el toolchain de Mobilint, no como un checkpoint generalista para usar en cualquier framework. La licencia es MIT, pero el formato de pesos y la librería (`mobilint`) condicionan fuertemente su uso real.

El repositorio ocupa aproximadamente 0,1 GB, con un artefacto MXQ de 58.292.200 bytes y hash SHA-256 `0a8877ce29a0c5f337cac5fcc0d9d076e64c99da15b07c321a80bb051e6a8c79`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT con backbone Darknet-53 (segmentación de instancias basada en prototipos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; no disponible el tamaño de entrada) |
| Tipos de cuantizacion | no disponible (artefacto compilado MXQv7; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto compilado para runtime Mobilint); el origen es el repositorio de YOLACT en PyTorch |

Datos adicionales del artefacto: `schema_version` 3, variante `vision-preset-reeval-a2`, modos de núcleo `single`, `multi`, `global4` y `global8`, y `inference_scheme: all`.

## Arquitectura y entrenamiento

YOLACT es un detector de instancias en una sola etapa. Predice un conjunto de coeficientes por instancia y los combina linealmente con un conjunto fijo de prototipos de máscara generados por la red, lo que evita el recorte y reprocesamiento por región típico de enfoques de dos etapas como Mask R-CNN. El backbone indicado en el nombre del modelo es Darknet-53, el mismo empleado en la familia YOLOv3.

El repositorio de Mobilint no documenta el entrenamiento: no se indica el número de tokens o imágenes, la composición del dataset de entrenamiento, ni si hubo ajuste posterior. La única referencia de evaluación es la comprobación de release 1.5.1, ejecutada con el toolchain `2ce0bc8a4676` sobre COCO val2017 (5000 muestras), con una métrica primaria `coco/coco-mask-map@1`. El campo `retention_percent` indica una retención del 99,73 % de `map50_95` respecto al modelo de referencia, lo que sugiere que la compilación a MXQ apenas degrada la precisión del modelo original.

## Capacidades

- Segmentación de instancias en imágenes: genera máscaras por objeto y las asocia a detecciones con clase.
- Detección de objetos implícita en el pipeline de YOLACT (cajas y puntuaciones por instancia).
- Inferencia en tiempo real por el diseño de una sola etapa con prototipos.
- Ejecución en los modos de núcleo `single`, `multi`, `global4` y `global8` del runtime Mobilint.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión-lenguaje, tool calling ni capacidades de agente.
- No dispone de soporte multilingüe ni de modo de razonamiento.

## Casos de uso

- Segmentación de instancias en producción sobre NPU Mobilint: el artefacto MXQv7 está compilado para el runtime de la plataforma Aries, por lo que se usaría directamente en dispositivos con esa aceleración, evitando recompilar desde PyTorch.
- Conteo de objetos en cámara: al separar instancias mediante máscaras, permite contar personas, vehículos o productos en una escena, algo que la detección por cajas no resuelve bien con solapamientos.
- Análisis de escena en vídeo embebido: el diseño de una sola etapa de YOLACT reduce la latencia frente a enfoques de dos etapas, adecuado para flujos de vídeo en dispositivos con presupuesto de cómputo limitado.
- Automatización industrial y control de calidad: segmentar piezas o defectos en imágenes de inspección para medir áreas y contornos, aprovechando la salida de máscaras por instancia.
- Robótica y percepción móvil: obtener máscaras de obstáculos o de objetos manipulables como entrada a planificación de movimiento, siempre que el hardware objetivo sea compatible con el runtime Mobilint.
- Evaluación comparativa de portabilidad: usar la métrica de retención (99,73 % de `map50_95` sobre COCO val2017) como referencia para medir cuánta precisión pierde la compilación de modelos de segmentación en el toolchain de Mobilint.
- Investigación en destilación o adaptación: emplear el modelo compilado como línea base de segmentación de instancias en experimentos que requieran un detector rápido y de una sola etapa.

## Benchmarks y rendimiento

| Metrica | Valor | Protocolo | Conjunto |
|---|---|---|---|
| COCO mask mAP@[0.50:0.95] | 0,28798 | `coco/coco-mask-map@1` | COCO val2017, 5000 muestras |
| Retención de `map50_95` | 99,73 % | respecto al modelo de referencia | COCO val2017 |

Los datos provienen de la comprobación de release 1.5.1, run `20261205T091501Z-7333b3a0`, toolchain `2ce0bc8a4676`. No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, mAP de cajas, latencia o throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 58.292.200 bytes (unos 58 MB), pero no se especifica el consumo de memoria en ejecución ni el tamaño de entrada.
- GPU recomendadas: no disponible. El modelo está orientado a la NPU Aries de Mobilint (etiqueta `aries-rb`), no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es ejecutable en CUDA sin conversión previa.
- Opciones de despliegue: runtime y librería `mobilint` sobre la plataforma Aries. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/yolact_darknet53 | no disponible | no disponible | mask mAP 0,28798 en COCO val2017 | MIT | Artefacto MXQ para runtime Mobilint |
| YOLACT original (dbolya/yolact) | no disponible | no disponible | no disponible en esta ficha | MIT | Pesos PyTorch en el repositorio de origen |
| Mask R-CNN (referencia de dos etapas) | no disponible | no disponible | no disponible en esta ficha | no disponible | Múltiples implementaciones |
| YOLOv8-seg | no disponible | no disponible | no disponible en esta ficha | no disponible | Pesos PyTorch/ONNX |

La comparación se limita a categorías y licencias porque la información proporcionada no incluye cifras de los modelos alternativos. El dato diferencial de este repositorio es el artefacto compilado y la métrica de retención del toolchain, no una mejora de precisión frente a YOLACT original.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formato estándar (safetensors, ONNX, PyTorch): solo el artefacto MXQv7, por lo que no es utilizable fuera del runtime Mobilint sin conversión.
- No se documentan parámetros totales, tamaño de entrada, esquema de cuantización ni consumo de memoria, lo que impide estimar requisitos de despliegue con precisión.
- El rendimiento de segmentación es moderado (mask mAP 0,28798 en COCO val2017), inferior al de detectores de instancias más recientes; conviene validarlo en el dominio objetivo antes de producción.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos pequeños, ocluidos o con clases poco representadas en COCO.
- Sesgos conocidos: los heredados de COCO (predominio de clases cotidianas, sesgo geográfico y de contexto de las imágenes de entrenamiento); no se documenta ningún análisis de sesgo en el repositorio.
- Licencia MIT: permite uso comercial y modificación, pero la licencia del modelo original de YOLACT y las condiciones de uso del runtime Mobilint deben verificarse por separado.
- El campo `publication.reason` es `release-check`: el artefacto se publica como resultado de una comprobación de release, no como un modelo validado para producción general.
- No hay información sobre idiomas ni capacidades multimodales porque el modelo es exclusivamente de visión.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/yolact_darknet53
- Repositorio de origen de YOLACT: https://github.com/dbolya/yolact
- Archivo de modelos de Mobilint (artefacto y metadatos): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/yolact_darknet53
