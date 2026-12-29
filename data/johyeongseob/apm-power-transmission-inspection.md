# johyeongseob/apm-power-transmission-inspection

## Resumen

`johyeongseob/apm-power-transmission-inspection` es un modelo de deteccion de objetos derivado de YOLOX-L, entrenado con Intel Geti 3.3.1 y exportado a formato OpenVINO IR en FP16. Su tarea es identificar tres defectos candidatos en aisladores de disco de porcelana de lineas de transmision electrica: `broken` (0), `dirty-flashed` (1) y `missing-disc` (2). Lo publica el usuario johyeongseob en Hugging Face con licencia Apache-2.0 y el repositorio ocupa unos 0,1 GB.

El modelo soluciona un caso concreto de inspeccion aerea de lineas de alta tension: la deteccion automatica de danos visibles en aisladores a partir de fotografias aereas. Es relevante como ejemplo reproducible de un flujo completo de extremo a extremo con herramientas de Intel (Geti para el fine-tuning, OpenVINO para el despliegue), aunque el propio autor lo etiqueta como demostracion y no como herramienta validada para decisiones operativas, de ingenieria o de seguridad.

La informacion disponible sobre arquitectura, parametros y contexto es limitada: se trata de un detector de objetos, no de un modelo de lenguaje, por lo que varios campos de las especificaciones no aplican o no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOX-L (detector de objetos de una etapa, familia YOLOX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (pesos OpenVINO IR); no se documentan otras |
| Idiomas soportados | no aplica (vision); no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`model.xml` + binarios); tamano de repo 0,1 GB |

Datos operativos adicionales publicados en la model card:

| Item | Valor |
|---|---|
| Entrada | 640x640, manteniendo relacion de aspecto, padding a 114 |
| Umbral de confianza sugerido | 0,45 |
| NMS | Fuera del grafo; la aplicacion debe ejecutarlo (IoU 0,5) |
| Preprocesado y etiquetas | Embebidos en `model.xml` |

## Arquitectura y entrenamiento

YOLOX-L es un detector de objetos de una etapa basado en la familia YOLOX de Megvii. En este caso los pesos de partida son YOLOX-L preentrenados en COCO desde OpenMMLab MMDetection (Apache-2.0), y se han afinado con Intel Geti 3.3.1 (aplicacion de escritorio en Windows) sobre un dataset especifico de aisladores. El resultado se ha convertido a OpenVINO IR en FP16 para inferencia sobre hardware Intel.

Los detalles de entrenamiento documentados son: 205 imagenes de entrenamiento, 27 de validacion y 22 de test; entrada de 640x640; batch size 4; maximo de 100 epocas con parada temprana en la 71 (mejor epoca 41), paciencia 30; learning rate 0,001 con reduccion a 0,1 del valor al estabilizarse (paciencia 4); weight decay 0,0001; aumento de datos con Mosaic, mixup, affine aleatorio, flip horizontal y color jitter. El entrenamiento se realizo sobre GPU integrada Intel (XPU) en unos 38 minutos. El dataset de origen es "Porcelain Disk type insulators (Classification and Detection task)" de Shafi Jiskani (Mendeley Data, 2026, doi:10.17632/5pwrd7gmw2.1, CC BY 4.0), con poligonos convertidos a bounding boxes, la clase `Insulator` eliminada y `Shaded` renombrada a `missing-disc`.

## Capacidades

- Deteccion de objetos en imagenes aereas de lineas de transmision electrica.
- Clasificacion de tres defectos candidatos: `broken`, `dirty-flashed` y `missing-disc`.
- Inferencia con pesos FP16 en OpenVINO IR, pensada para ejecucion optimizada en CPU/GPU Intel.
- Flujo reproducible de fine-tuning con Intel Geti y exportacion a OpenVINO.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni capacidad multilingue; es un detector discriminativo.

## Casos de uso

- Inspeccion aerea de lineas de 500 kV: como primer filtro automatico sobre fotografias de dron para marcar regiones con aisladores danados que luego revisa un inspector cualificado.
- Triage en plataformas de gestion de activos electricos: integrar la salida (cajas y confianza) en un backlog de mantenimiento para priorizar revisiones por defecto detectado y nivel de confianza.
- Prototipado de pipelines de vision industrial con OpenVINO: base para medir latencias y costes de inferencia en CPU/GPU Intel antes de escalar a modelos mayores.
- Educacion y demostracion tecnica: caso practico de un flujo Geti + OpenVINO para ensenar fine-tuning de deteccion y despliegue optimizado.
- Benchmark interno de umbrales de confianza: el autor sugiere 0,45; sirve para calibraciones y analisis de compromiso entre precisión y recall en un dominio concreto.
- Integracion en herramientas de anotacion asistida: sugerir cajas de candidatos para acelerar la etiquetacion de nuevos lotes de imagenes de aisladores.

## Benchmarks y rendimiento

Resultados publicados en la model card (metrica mAP de deteccion):

| Modelo | Entrada | mAP@0.5 validacion | mAP@0.5 test |
|---|---|---|---|
| YOLOX-S | 640x640 | 43% | 47% |
| YOLOX-S | 800x800 | 39% | 52% |
| YOLOX-L (este modelo) | 640x640 | 47% | 68% |

La model card tambien indica para el modelo final YOLOX-L un `mAP@0.5` de 68% y `mAP@0.5:0.95` de 24% en test segun Geti. El autor advierte que las ejecuciones no constituyen una comparacion estricta: las de YOLOX-S partieron de un checkpoint previo de YOLOX-S de 10 epocas y variaron batch size y paciencia de parada temprana.

No se han publicado resultados de benchmarks adicionales (no hay datos de MMLU, HumanEval, GSM8K ni equivalentes, por ser un modelo de vision) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El repositorio ocupa 0,1 GB en FP16, lo que sugiere huella reducida, pero no se publican cifras exactas.
- GPU recomendadas: no se documentan; el entrenamiento se hizo en GPU integrada Intel (XPU). Para despliegue se espera compatibilidad con CPU, GPU integrada y aceleradores Intel mediante OpenVINO.
- Cabe en GPU de consumo: no hay datos especificos, aunque el tamano del repo (0,1 GB) sugiere que si en la mayoria de GPUs modernas; no confirmado.
- Opciones de despliegue: OpenVINO (libreria declarada del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | mAP@0.5 test (segun este repo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOX-L afinado (este modelo) | Detector | 640x640 | 68% | Apache-2.0 | Hugging Face (repo actual) |
| YOLOX-S 640 | Detector | 640x640 | 47% | Apache-2.0 (YOLOX) | Referencia interna del repo |
| YOLOX-S 800 | Detector | 800x800 | 52% | Apache-2.0 (YOLOX) | Referencia interna del repo |

No se dispone de comparativas con otros modelos de deteccion de defectos en aisladores en la informacion proporcionada; los tres modelos comparados son variantes evaluadas por el propio autor en el mismo dominio, con las salvedades ya indicadas sobre la no estrictez de la comparacion.

## Limitaciones y advertencias

- El conjunto de test tiene solo 22 imagenes, por lo que las metricas son inciertas.
- Con umbral 0,45, mas de la mitad de las marcas `dirty-flashed` del test se pierden.
- Todas las imagenes son fotografias aereas de lineas de 500 kV de una sola region (Sindh, Pakistan); la generalizacion a otras geografias, condiciones de iluminacion o tipos de aislador no esta validada.
- El autor la declara explicitamente como demostracion: no validada para decisiones operativas, de ingenieria o de seguridad, y requiere revision humana cualificada.
- NMS no forma parte del grafo: la aplicacion debe ejecutarlo con IoU 0,5, so pena de resultados incorrectos.
- El dataset de origen no se incluye en el repositorio y su autor no respalda este modelo.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las atribuciones de YOLOX (Megvii), OpenMMLab y el dataset CC BY 4.0.

## Enlaces

- Hugging Face: https://huggingface.co/johyeongseob/apm-power-transmission-inspection
- Intel Geti: https://github.com/open-edge-platform/geti
- YOLOX: https://github.com/Megvii-BaseDetection/YOLOX
- OpenMMLab MMDetection: https://github.com/open-mmlab/mmdetection
- Dataset: https://doi.org/10.17632/5pwrd7gmw2.1 (Shafi Jiskani, Mendeley Data, V1, 2026)
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
