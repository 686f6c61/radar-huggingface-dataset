# LibreYOLO/LibreDFINEs-pose

## Resumen

LibreDFINEs-pose es un modelo de estimación de pose (detección de puntos clave) derivado de D-FINE-seg, empaquetado por el proyecto LibreYOLO para su uso dentro de su propia librería. Detecta personas y predice 17 puntos clave con sus coordenadas y un valor de presencia, siguiendo el esquema de keypoints de COCO. El modelo original lo desarrollan los autores de D-FINE-seg, que extienden D-FINE con una cabeza y un decodificador específicos de keypoints.

La relevancia de este paquete es de integración: LibreYOLO normaliza los pesos al esquema de metadatos de su librería (familia `dfine`, tamaño `s`, tarea `pose`, una clase `person`, 17 keypoints y sus sigmas OKS de COCO) sin modificar los parámetros aprendidos. Así, un modelo que de otro modo requeriría el código de D-FINE-seg se puede cargar con la API unificada de LibreYOLO.

Se distribuye únicamente la variante S (small) del modelo, con 13,5M de parámetros y entrenamiento a 640 píxeles durante 40 épocas sobre COCO. Es un modelo pequeño, pensado para inferencia en tiempo real, no un modelo de lenguaje: no genera texto ni razona, sino que produce detecciones y keypoints a partir de imágenes. El soporte de pose en LibreYOLO llega en la versión 1.8.0 (rama `dev`); las versiones anteriores de PyPI no pueden cargar este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (detector D-FINE con cabeza y decodificador de keypoints) |
| Parametros totales | 13,5M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen a 640x640 |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; exportación a ONNX documentada vía LibreYOLO) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) con metadatos de esquema LibreYOLO v1.0; exportable a ONNX |

## Arquitectura y entrenamiento

El modelo es un detector D-FINE (familia de detectores basados en transformers con decodificación refinada) al que D-FINE-seg añade una cabeza de keypoints y un decodificador específico. La salida de keypoints tiene forma `(N, 17, 3)`, es decir, coordenadas x, y y un valor de presencia por cada uno de los 17 puntos clave del esqueleto de persona de COCO. El paquete de LibreYOLO conserva el diccionario de estado original y solo añade metadatos: `model_family="dfine"`, `size="s"`, `task="pose"`, `nc=1`, `names={0: "person"}` y las sigmas OKS de COCO. Los buffers de anclas del decodificador (`decoder.anchors`, `decoder.valid_mask`) no se almacenan, ya que D-FINE-seg los reconstruye a partir del tamaño de entrada en inferencia.

El entrenamiento se realizó sobre COCO a resolución 640 durante 40 épocas, según el release de origen. No se documentan en la información disponible el número de tokens (no aplica), la composición exacta del dataset ni si hubo etapas de refinamiento posteriores al entrenamiento supervisado. La conversión de pesos está validada en CPU contra el código original de D-FINE-seg en la revisión `87169a0`: las salidas crudas de la red (logits, cajas, keypoints) tienen una diferencia absoluta máxima de 0.0 a 640x640, y de extremo a extremo las detecciones y puntuaciones son idénticas, con cajas y keypoints dentro de 2e-4 px. La paridad en CUDA, la latencia en GPU y el AP de keypoints en COCO no se han vuelto a medir por parte de LibreYOLO.

## Capacidades

- Detección de personas con cajas delimitadoras (una única clase: `person`).
- Estimación de pose con 17 keypoints por persona, cada uno con coordenadas x, y y valor de presencia.
- Salida estructurada compatible con la API de LibreYOLO (`result.keypoints.data` con forma `(N, 17, 3)`).
- Inferencia sobre imágenes individuales con guardado opcional del resultado (`model.predict("people.jpg", save=True)`).
- Exportación a ONNX para su despliegue en runtimes externos, incluido NVIDIA DeepStream mediante un grafo ONNX y una configuración `nvinfer` generada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Análisis de vídeo en tiempo real para control de aforo y detección de personas: el modelo procesa fotogramas a 640x640 y devuelve cajas y poses, adecuado para cámaras de vigilancia o conteo en espacios públicos.
- Monitorización ergonómica en puestos de trabajo: a partir de los 17 keypoints se pueden calcular ángulos de hombros, codos y rodillas para detectar posturas de riesgo en vídeo industrial.
- Aplicaciones de fitness y rehabilitación: el esqueleto estimado permite comparar la pose del usuario con una referencia y dar retroalimentación sobre la ejecución de ejercicios.
- Animación y captura de movimiento de bajo coste: los keypoints sirven como entrada para rigs 2D o para retargeting básico en herramientas de creación de contenido, sin necesidad de trajes de captura.
- Analítica deportiva: seguimiento de la postura de atletas en secuencias de vídeo para métricas como zancada, inclinación del torso o posición de brazos.
- Sistemas de interacción persona-ordenador: detección de gestos corporales o de presencia de personas para activar interfaces, señalización digital o robots de servicio.
- Despliegue en el edge con DeepStream: la exportación a ONNX y la configuración `nvinfer` permiten integrar el modelo en pipelines de vídeo sobre GPU NVIDIA en dispositivos empotrados.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del release de origen y no han sido re-medidos por LibreYOLO.

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| COCO val2017 (640) | Keypoint AP | 65,4 | Citado del release de origen |
| COCO val2017 (640) | Person box AP | 64,2 | Citado del release de origen |
| Paridad CPU vs. upstream | Diferencia max. abs. en salidas crudas | 0,0 | A 640x640, revisión `87169a0` |
| Paridad CPU vs. upstream | Diferencia en cajas y keypoints | ≤ 2e-4 px | Extremo a extremo |

No se han publicado resultados de latencia en GPU, throughput ni paridad en CUDA en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 13,5M de parámetros el peso de los pesos en FP32 ronda los 54 MB, por lo que la VRAM vendrá dominada por las activaciones y el tamaño del lote más que por el modelo.
- GPU recomendadas: no hay datos medidos; por tamaño, cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de centro de datos (A100, H100) para lotes grandes.
- Cabe en GPU consumer: sí, con margen amplio; también es viable en CPU para imágenes sueltas, como demuestra la validación de paridad realizada en CPU.
- Opciones de despliegue: librería LibreYOLO (versión 1.8.0 o superior, rama `dev`), exportación a ONNX y despliegue en NVIDIA DeepStream mediante `nvinfer`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Keypoint AP (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDFINEs-pose | 13,5M | Imagen 640x640 | 65,4 (citado) | Apache 2.0 | Hugging Face (LibreYOLO) |
| D-FINE-seg S (origen) | 13,5M | Imagen 640x640 | 65,4 (reportado por el autor) | Apache 2.0 | Repositorio de pesos de ArgoSA |
| Otros modelos de pose de la familia YOLO | no disponible | Imagen | no disponible | varía según modelo | no disponible |

La única comparación con datos verificables es contra el modelo de origen, del que este paquete es una conversión con parámetros idénticos. No se dispone de cifras de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta la clase `person`: no reconoce otras categorías de objetos ni poses de animales.
- Solo se publica la variante S; D-FINE-seg no liberó pesos de keypoints para otros tamaños.
- Requiere LibreYOLO 1.8.0 o la rama `dev`; las versiones anteriores de PyPI no pueden cargar el fichero.
- El AP de keypoints y el AP de cajas son cifras citadas del release de origen y no han sido re-medidos por LibreYOLO; tampoco se ha verificado la paridad en CUDA ni la latencia en GPU.
- Los buffers de anclas del decodificador no se almacenan y se reconstruyen en inferencia a partir del tamaño de entrada; cualquier uso fuera de la API de LibreYOLO debe respetar ese comportamiento.
- Riesgo de sesgos y de alucinación: no hay información sobre sesgos demográficos ni sobre el rendimiento en condiciones de oclusión, poca luz o poses atípicas; como todo estimador de pose, puede producir keypoints con baja confianza en personas parcialmente visibles.
- Licencia Apache 2.0, que permite uso comercial con atribución y conservación de avisos; el repositorio incluye los ficheros `LICENSE` y `NOTICE` que deben mantenerse.
- El modelo se publicó con fecha de creación 2026-12-11 y cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción y soporte comunitario son aún inexistentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEs-pose
- Repositorio fuente de D-FINE-seg (revisión `87169a0`): https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint publicado original: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_kpts_s_coco.pt
- D-FINE original: https://github.com/Peterande/D-FINE
- Repositorio de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Documentación de exportación a NVIDIA DeepStream: https://www.libreyolo.com/docs/export/deepstream
