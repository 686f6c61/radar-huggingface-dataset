# mobilint/YOLOv9e_seg

## Resumen

YOLOv9e_seg es una variante de segmentación de instancias del modelo YOLOv9e, publicada por Mobilint en su espacio de Hugging Face. El modelo original procede del repositorio Ultralytics y se distribuye aquí en formato compilado MXQv7 (extensión MXQ), pensado para su despliegue en el hardware y toolchain de Mobilint (plataforma Aries-RB). Resuelve la tarea de detección y segmentación de instancias sobre imágenes, devolviendo máscaras por objeto además de las cajas delimitadoras.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de despliegue concreto con una única métrica publicada (mAP 50-95 de 0,43289 sobre COCO val2017 con 5000 muestras). El repositorio ocupa 0,1 GB y el fichero MXQ pesa 67 440 024 bytes, con hash SHA-256 verificado en el release check 1.5.1. No se publican datos de arquitectura interna, número de parámetros ni contexto, más allá de la referencia al linaje YOLOv9e.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9e (familia Ultralytics), variante de segmentación de instancias; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible; se distribuye en formato compilado MXQv7 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (MXQ), 67 440 024 bytes, SHA-256 f002069bc19aa5457159ae866959d9a3a914c40cd545bcbb9e06c9c133cec031 |

## Arquitectura y entrenamiento

El modelo es una variante de segmentación de instancias de YOLOv9e, la versión de mayor tamaño de la familia YOLOv9 publicada por Ultralytics. La arquitectura subyacente es una red convolucional de detección en una sola etapa con una rama de predicción de máscaras, que produce simultáneamente cajas delimitadoras y máscaras por instancia. No se proporcionan en la información disponible detalles sobre el número de capas, parámetros, función de pérdida, esquema de aumento de datos ni proceso de entrenamiento del modelo original.

El artefacto publicado no contiene los pesos en formato PyTorch ni safetensors, sino un fichero compilado MXQv7 generado por el toolchain de Mobilint (hash 2ce0bc8a4676) en el release check 1.5.1, ejecución 20261205T091501Z-2e23b47f. El modelo soporta cuatro modos de ejecución declarados: `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de compilación/despliegue del toolchain. El campo `inference_scheme` es `all`. No se documenta si hubo destilación, cuantización posterior al entrenamiento ni técnicas de decodificación especulativa (no aplicables a este tipo de modelo).

## Capacidades

- Segmentación de instancias sobre imágenes: genera máscaras por objeto y cajas delimitadoras.
- Detección de objetos integrada en el mismo pase de inferencia.
- Evaluación reportada sobre COCO val2017 (5000 muestras) con protocolo coco-mask-map@1.
- Soporte de modos de despliegue `single`, `multi`, `global4` y `global8` en la plataforma Aries-RB de Mobilint.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de visión adicionales (VQA, OCR, descripción de imágenes).

## Casos de uso

- Segmentación de instancias en pipelines de visión por computador: el modelo devuelve máscaras por objeto sobre imágenes COCO-like, adecuado para tareas de conteo, medición de área y separación de objetos solapados.
- Automatización industrial con hardware Mobilint: al estar compilado en MXQv7 para Aries-RB, se integra directamente en el runtime de Mobilint sin conversión adicional, lo que simplifica el despliegue en dispositivos edge de esa plataforma.
- Análisis de imágenes en producción con requisitos de licencia copyleft: la licencia AGPL-3.0 permite uso comercial siempre que se cumplan las obligaciones de apertura de código derivado, lo que encaja en proyectos que ya adoptan AGPL.
- Prototipado de aplicaciones de segmentación sobre COCO: al reportar mAP 50-95 de 0,43289 sobre val2017, sirve como referencia reproducible para comparar variantes de YOLOv9e_seg en el mismo protocolo.
- Investigación en compresión y despliegue: el fichero MXQ y el JSON de release check permiten reproducir la evaluación y medir la retención de precisión (99,68 % en mAP 50-95) frente al modelo original.
- Segmentación en escenarios de videovigilancia o análisis de escenas: la naturaleza de un solo pase de YOLOv9e facilita el procesamiento por fotograma, aunque no se publican latencias ni throughput.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset | Muestras | Protocolo |
|---|---|---|---|---|
| mAP 50-95 (máscaras) | 0,43289 | COCO val2017 | 5000 | coco-mask-map@1 |
| Retención de mAP 50-95 | 99,6822 % | COCO val2017 | 5000 | respecto al modelo de referencia |

No se han publicado resultados de benchmarks adicionales (mAP 50, mAP 75, precisión/recall, latencia) en la información disponible. Tampoco se incluyen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del fichero MXQ es de 67 440 024 bytes (aproximadamente 64 MiB), lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El artefacto está orientado a la plataforma Aries-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 requiere el runtime de Mobilint y no es directamente cargable en llama.cpp, vLLM, Ollama ni TGI.
- Opciones de despliegue: runtime de Mobilint con soporte para los modos `single`, `multi`, `global4` y `global8`. No se documentan exportaciones a ONNX, TensorRT ni otros formatos en esta ficha, aunque la etiqueta `onnx` aparece en los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9e_seg (Mobilint, MXQv7) | no disponible | no aplica | mAP 50-95 0,43289 en COCO val2017 | AGPL-3.0 | Hugging Face (mobilint/YOLOv9e_seg) |
| YOLOv9e_seg original (Ultralytics) | no disponible en esta ficha | no aplica | no disponible en esta ficha | AGPL-3.0 | Repositorio Ultralytics |
| Otras variantes YOLOv9_seg | no disponible en esta ficha | no aplica | no disponible en esta ficha | AGPL-3.0 | Repositorio Ultralytics |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas (por ejemplo, Mask R-CNN o YOLOv8-seg). La única comparación posible es con el modelo original de Ultralytics, del que no se incluyen métricas en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo entrenado sobre COCO, es previsible un sesgo hacia las 80 categorías de COCO y hacia escenas comunes en ese dataset, pero no se documenta explícitamente.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación, el riesgo es de falsos positivos y máscaras imprecisas en objetos pequeños u ocluidos, no cuantificado en la información disponible.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo no procesa lenguaje.
- Restricciones de licencia: AGPL-3.0 es una licencia copyleft fuerte. El uso comercial es posible, pero cualquier obra derivada o servicio en red que incorpore el modelo debe liberar su código fuente bajo la misma licencia. Esto puede ser incompatible con productos propietarios.
- Caveat para producción: el formato MXQv7 está atado al toolchain y al hardware de Mobilint (Aries-RB). No es portable a otros runtimes sin reconversión, y no se documenta el procedimiento de exportación desde los pesos originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.
- No se publican métricas de latencia, throughput ni consumo energético, imprescindibles para evaluar su idoneidad en producción.
- La fecha de creación del repositorio (2026-12-16) y la del release check (20261205) son posteriores a la fecha habitual de referencia; conviene verificar la vigencia de los artefactos antes de adoptarlos.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv9e_seg
- Repositorio Ultralytics (origen del modelo): https://github.com/ultralytics/ultralytics
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv9e_seg
