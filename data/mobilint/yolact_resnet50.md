# mobilint/yolact_resnet50

## Resumen

`mobilint/yolact_resnet50` es una implementación de YOLACT (You Only Look At Coefficients) con backbone ResNet-50, orientada a segmentación de instancias, publicada por Mobilint en formato ONNX y empaquetada además en su formato propietario MXQv7 para su toolchain de compilación. El modelo parte del repositorio original de referencia `dbolya/yolact` y se distribuye como artefacto compilado y verificado mediante un "release check" de Mobilint, no como una checkpoint de entrenamiento estándar.

Su relevancia es acotada y muy específica: no es un modelo generativo ni de propósito general, sino un detector-segmentador de instancias clásico que Mobilint valida contra COCO val2017 (5000 muestras) con un mAP@50-95 de 0,27974 y una retención del 99,8 % respecto al modelo de referencia. Resulta útil para desarrolladores que trabajen con el ecosistema de compilación de Mobilint (modos `single`, `multi`, `global4`, `global8` sobre la arquitectura `aries-rb`) y necesiten una línea base reproducible de segmentación de instancias.

El repositorio de Hugging Face tiene un tamaño de 0,0 GB y 0 descargas en el momento de la consulta, lo que indica que es un artefacto de publicación interna o reciente más que un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLACT con backbone ResNet-50 (segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX y MXQv7 (artefacto de 41 746 461 bytes, SHA-256 `c29cf82a...ced3519a0`) |

## Arquitectura y entrenamiento

YOLACT es una arquitectura de segmentación de instancias en una sola etapa. Produce máscaras de instancia como combinación lineal de un conjunto de prototipos de máscara y coeficientes predichos por cabeza, evitando la etapa de refinamiento por ROI típica de métodos de dos etapas. En esta variante el backbone es ResNet-50. La model card no documenta el proceso de entrenamiento (número de épocas, composición del dataset, aumentos de datos ni si se partió de pesos preentrenados en ImageNet): esos datos no están disponibles en la información proporcionada.

Lo que sí documenta el autor es el procedimiento de validación: un release check de la versión 1.5.1 (run `20261205T091501Z-82a87d19`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras, protocolo `coco/coco-mask-map@1`. El resultado es un mAP@50-95 de 0,27974 y una retención del 99,8002 % frente al modelo de referencia, lo que sugiere que la compilación a MXQv7 introduce una degradación mínima de precisión. El artefacto se compila con `inference_scheme: all` y admite los modos de ejecución `single`, `multi`, `global4` y `global8`.

## Capacidades

- Segmentación de instancias sobre imágenes, con salida de máscaras por objeto y sus etiquetas de clase COCO.
- Detección de objetos implícita en el pipeline de YOLACT (cajas y puntuaciones por instancia).
- Inferencia en formato ONNX, ejecutable con runtimes ONNX estándar.
- Ejecución compilada en el toolchain de Mobilint (MXQv7) con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente visual.
- No se documentan capacidades de visión-lenguaje, audio ni modo "thinking".

## Casos de uso

- Segmentación de instancias en pipelines de visión por computador: integración directa como nodo ONNX en un servicio de inferencia para obtener máscaras por objeto en imágenes COCO-like, aprovechando que el artefacto está validado contra COCO val2017.
- Conteo y localización de objetos en imágenes de inventario o retail: YOLACT devuelve máscaras individuales por instancia, lo que permite contar y medir áreas de productos sin post-procesado adicional de segmentación semántica.
- Preprocesado para modelos posteriores: usar las máscaras de instancia como recorte o máscara de atención antes de pasar cada objeto a un clasificador o a un modelo de visión-lenguaje.
- Validación de toolchains de compilación: el release check con retención del 99,8 % convierte a este modelo en una referencia útil para comprobar que una versión del compilador de Mobilint no degrada la precisión de segmentación.
- Prototipado en robótica o automatización industrial: segmentación de piezas o componentes en imágenes de cámara para tareas de manipulación, donde la licencia MIT facilita la integración en productos.
- Análisis de imágenes médicas o científicas como línea base: al ser un modelo COCO genérico, sirve como referencia inicial antes de hacer fine-tuning con datos de dominio.
- Evaluación comparativa de backbones: al estar basado en ResNet-50, permite comparar frente a variantes con otros backbones dentro del mismo framework YOLACT.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP@50-95 (máscara) | 0,27974 | COCO val2017 (5000 muestras) | `coco/coco-mask-map@1` |
| Retención de mAP@50-95 | 99,8002 % | COCO val2017 | Respecto al modelo de referencia |
| Release check | 1.5.1 | run `20261205T091501Z-82a87d19` | toolchain `2ce0bc8a4676` |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 41,7 MB, lo que sugiere un modelo compacto, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está asociado a la arquitectura `aries-rb` de Mobilint, pero no se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime (formato ONNX) y el toolchain de Mobilint para MXQv7. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, YOLACT con ResNet-50 es contemporáneo de Mask R-CNN (dos etapas, mayor precisión y mayor coste) y de SOLOv2 o Mask2Former (segmentación de instancias más modernas). Sin embargo, no hay cifras de estos modelos en la información disponible para establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Modelo de visión puro: no procesa texto ni mantiene contexto conversacional; no debe evaluarse con criterios de LLM.
- Riesgo de alucinación en el sentido de falsos positivos de detección y máscaras imprecisas en objetos pequeños, ocluidos o con clases poco representadas en COCO.
- El mAP@50-95 de 0,27974 es moderado y corresponde a una línea base de 2020; modelos más recientes de segmentación de instancias superan ampliamente esta cifra.
- Limitación de clases: entrenado sobre las 80 clases de COCO; no cubre dominios específicos sin fine-tuning.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del repositorio original `dbolya/yolact` y del toolchain de Mobilint para el formato MXQv7.
- El artefacto MXQv7 está ligado a la arquitectura `aries-rb` y a una versión concreta del toolchain (`2ce0bc8a4676`); la portabilidad a otras plataformas no está garantizada.
- No se documentan sesgos, idiomas ni restricciones adicionales más allá de las inherentes al dataset COCO.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/yolact_resnet50
- Repositorio original de YOLACT: https://github.com/dbolya/yolact
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/yolact_resnet50
