# infra-intelligence/ppe-rfdetr-small

## Resumen

PPE RF-DETR Small es un sistema de detección de equipos de protección individual (EPI) orientado a entornos de construcción, publicado por infra-intelligence bajo licencia Apache-2.0. No se trata de un único modelo, sino de un pipeline de dos etapas: un detector RF-DETR Small (con backbone DINOv2, preentrenado en COCO) afinado para localizar tres clases —persona, cabeza y chaleco reflectante—, y un clasificador de cabeza basado en DINOv2-small con una SVM de kernel RBF que decide si la cabeza lleva casco de obra. La lógica de asociación entre personas y EPI está implementada en Python puro con numpy dentro del directorio `postprocess/`.

El modelo resuelve un problema acotado y bien definido: a partir de una imagen o fotograma de cámara fija, devolver por cada trabajador detectado un estado de casco y chaleco en tres valores posibles (puesto, no puesto, desconocido). Es relevante porque combina un detector de objetos moderno (RF-DETR, sin NMS) con un clasificador ligero de recortes, y porque el autor publica de forma explícita los resultados de evaluación, incluido el hecho de que no alcanza el objetivo autoimpuesto de recall para cascos (0,857 frente a 0,90).

El repositorio ocupa 0,3 GB e incluye pesos en ONNX (opset 17, entrada fija de 512×512 para el detector y 224×224 para el clasificador) y en PyTorch (`.pth` cargable con rfdetr 1.11.2). Los idiomas declarados en la model card son japonés e inglés, aunque el modelo en sí no procesa texto: se refiere al idioma de la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector RF-DETR Small (transformer con backbone DINOv2) + clasificador de cabeza DINOv2-small con SVM RBF y sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se publican pesos ONNX en float32 y `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | ja, en (referido a la documentación; el modelo no procesa lenguaje) |
| Licencia | Apache-2.0 (pesos y código); atribución de datos de entrenamiento en `NOTICE` y `ATTRIBUTION.csv` |
| Formato de pesos | ONNX (opset 17) y PyTorch `.pth` (cargable con `torch.load(weights_only=True)`) |

## Arquitectura y entrenamiento

El detector es un RF-DETR Small preentrenado en COCO y afinado para tres clases (`person`, `head`, `vest`). RF-DETR es un detector transformer que prescinde de NMS: la salida `dets6` tiene forma `[1, 300, 6]` con filas `[x1, y1, x2, y2, score, class_id]` en coordenadas normalizadas 0-1. La entrada es una imagen RGB de 512×512 en float32 con rango 0-255, redimensionada a cuadrado con `cv2.INTER_LINEAR`; la normalización (`/255` más media y desviación estándar de ImageNet) se aplica internamente. El clasificador de cabeza es una DINOv2-small cuyas características alimentan una SVM de kernel RBF, con salida sigmoide `p_helmet` por recorte de 224×224.

Los datos de entrenamiento provienen de dos conjuntos de Roboflow Universe, Open Images V7 y fotografías de Wikimedia Commons. No se documenta el número de tokens ni de imágenes de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables a un detector). La innovación destacable está en el diseño del pipeline: el detector no distingue casco de no casco, sino que localiza cabezas como una única clase y delega la decisión a un clasificador de recortes, precisamente para evitar que el contexto (ropa de trabajo, chaleco reflectante) sesgue la predicción hacia "casco puesto" en cabezas con gorra o capucha. La asociación persona-EPI se resuelve con reglas geométricas deterministas: umbrales de score (persona 0,4; cabeza y chaleco 0,3; casco 0,5), supresión de cabezas por IoU 0,5, relleno de cabezas faltantes en la franja superior del 35 % de la caja de persona, y bandas verticales (15 %-75 % para chaleco) ampliadas un 10 % a los lados y arriba.

## Capacidades

- Detección de objetos en tres clases: `person`, `head` y `vest`.
- Clasificación binaria de casco de obra por cabeza recortada, con probabilidad `p_helmet` calibrada a umbral 0,5.
- Salida por trabajador con estado de casco y chaleco en tres valores: `on`, `off`, `unknown`.
- Asociación geométrica determinista entre personas y EPI, implementada en numpy puro.
- Procesamiento de imágenes individuales o fotogramas de cámara fija; no se documenta soporte de vídeo en streaming.
- Inferencia en CPU mediante ONNX Runtime, sin requisito de GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No procesa texto ni audio; las capacidades multilingües no aplican al modelo.
- No distingue trabajadores de transeúntes: toda persona detectada se trata como trabajador.
- No evalúa arnés completo, cinturón o enganche de línea de vida.

## Casos de uso

- Monitorización de obra con cámara fija: el pipeline procesa fotogramas de una cámara IP y devuelve por trabajador el estado de casco y chaleco, adecuado para paneles de seguridad en tiempo casi real sobre CPU.
- Auditoría de cumplimiento en imágenes históricas: dado un archivo de fotografías de obra, se ejecuta `examples/predict_onnx.py` para generar un informe por imagen con las cajas y estados, útil para revisiones de seguridad posteriores.
- Alerta temprana en accesos: integrado en un script que consume la salida de una cámara en el punto de entrada, permite marcar trabajadores sin casco antes de que accedan a la zona de riesgo, con la salvedad del recall de 0,857.
- Etiquetado asistido de datasets de EPI: las detecciones y clasificaciones sirven como preanotación para revisión humana, reduciendo el coste de construir nuevos conjuntos de datos de seguridad laboral.
- Investigación en detección de EPI: el diseño en dos etapas (detector de cabezas + clasificador de recortes) es un punto de partida reproducible para comparar estrategias frente a detectores de clase única.
- Despliegue en dispositivos de borde: al ejecutarse con ONNX Runtime en CPU y ocupar 0,3 GB, puede correr en mini-PC o Raspberry Pi en obra sin GPU dedicada.
- Formación y simulación: generar escenarios sintéticos etiquetados para entrenar a supervisores, usando las salidas del modelo como base de discusión sobre falsos positivos en gorras y capuchas.

## Benchmarks y rendimiento

Datos de evaluación publicados por el autor sobre tres conjuntos de validación (eval1, eval2, eval3), con imágenes de Wikimedia Commons no usadas en entrenamiento y separadas por fotógrafo. eval3 es el conjunto decisorio, usado por primera vez con este modelo; los umbrales se fijaron en validación de entrenamiento, no sobre eval3. Los resultados se dan para trabajadores de altura ≥ 64 píxeles. La columna "registro" corresponde a PyTorch y "ONNX" a la reproducción con los pesos publicados en CPU.

| Conjunto | Trabajadores | Métrica | Registro (PyTorch) | ONNX | Objetivo | Veredicto |
|---|---:|---|---:|---:|---:|---|
| eval3 | 128 | Recall casco no puesto | 0,857 | 0,857 | ≥ 0,90 | No alcanza |
| eval3 | 128 | Precisión casco no puesto | 0,941 | 0,906 | ≥ 0,85 | Cumple |
| eval3 | 128 | Recall chaleco no puesto | 0,857 | 0,876 | ≥ 0,85 | Cumple |
| eval3 | 128 | Precisión chaleco no puesto | 0,957 | 0,958 | ≥ 0,80 | Cumple |
| eval3 | 128 | Tasa de personas no detectadas | 8,6 % | 8,6 % | ≤ 10 % | Cumple |

Composición de los conjuntos: eval3 con 58 imágenes y 128 trabajadores (casco: 56 sin / 65 con / 7 desconocido; chaleco: 105 sin / 20 con / 3 desconocido); eval2 con 102 imágenes y 327 trabajadores; eval1 con 203 imágenes y 649 trabajadores. El autor advierte que eval2 puede estar ligeramente optimista por haberse usado repetidamente para comparar configuraciones, y que eval1 solo se incluye como referencia. Las anotaciones de verdad fundamental fueron generadas por un asistente de IA y revisadas por otro, sin verificación humana individual. No se publican resultados de benchmarks estándar como COCO mAP, MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el pipeline completo en ONNX (detector 512×512 + clasificador 224×224 por cabeza) cabe holgadamente en menos de 2 GB en float32, y el autor lo ejecuta en CPU.
- GPU recomendadas: no se documentan; cualquier GPU con soporte ONNX Runtime (CUDAExecutionProvider) o PyTorch aceleraría la inferencia, pero no es requisito.
- Compatibilidad con GPU de consumo: sí, el modelo está pensado para ejecutarse incluso sin GPU; una RTX 4090 o similar no es necesaria.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), PyTorch con `rfdetr` 1.11.2 para el detector, y el código de `postprocess/` en numpy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: no disponibles. El autor no publica tiempos de inferencia; solo indica que la reproducción ONNX se ejecutó en CPU.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks comparables con otros detectores de EPI, ni de métricas estándar (COCO mAP) que permitan una comparación rigurosa. Se indica a continuación una comparación estructural con alternativas de la misma categoría, marcando como "no disponible" los datos que no se han publicado.

| Modelo | Tipo | Clases | Contexto de evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PPE RF-DETR Small (este) | Detector RF-DETR + clasificador DINOv2-SVM | person, head, vest | Conjuntos propios eval1-3 (recall casco 0,857 en eval3) | Apache-2.0 | Hugging Face, ONNX + PyTorch |
| YOLOv8/v11 orientado a EPI | Detector CNN de una etapa | variable (casco, chaleco, persona) | No disponible en esta información | AGPL-3.0 (Ultralytics) | Repositorios públicos y pesos comunitarios |
| Grounding DINO + clasificador | Detector abierto por texto + clasificador | abierto por prompt | No disponible en esta información | Apache-2.0 (Grounding DINO) | Hugging Face |
| RF-DETR Small base (COCO) | Detector transformer sin NMS | 80 clases COCO | Benchmarks COCO publicados por Roboflow | Apache-2.0 | GitHub roboflow/rf-detr |

La comparación cuantitativa con alternativas de detección de EPI no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El recall de casco no puesto en el conjunto decisorio (eval3) es 0,857, por debajo del objetivo de 0,90; el autor lo señala explícitamente y desaconseja su uso para labores de vigilancia sancionadora o para sustituir la verificación humana.
- Principal modo de fallo documentado: confundir gorras, capuchas y pañuelos en la cabeza con cascos de obra (falsos positivos de "casco puesto").
- No distingue trabajadores de transeúntes ni visitantes: toda persona detectada se contabiliza como trabajador.
- El estado "chaleco no puesto" significa que no se encontró chaleco; la ropa de trabajo con bandas reflectantes se cuenta como "puesto" en la verdad fundamental, lo que puede generar discrepancias.
- No evalúa arnés completo, cinturón de sujeción ni enganche de línea de vida.
- La verdad fundamental de los conjuntos de evaluación fue anotada por asistentes de IA y revisada por otro, sin verificación humana individual; los números deben interpretarse con esa cautela.
- Los conjuntos de evaluación no son públicos, lo que limita la reproducibilidad externa de las métricas.
- Los umbrales están fijados para las condiciones de los datos de entrenamiento; cambios de iluminación, resolución o ángulo de cámara pueden degradar el rendimiento.
- No se documentan sesgos demográficos, de género ni de tono de piel; no hay análisis de equidad publicado.
- Licencia Apache-2.0 permite uso comercial, pero la atribución de los datos de entrenamiento (Roboflow Universe, Open Images V7, Wikimedia Commons) debe respetarse según `NOTICE` y `ATTRIBUTION.csv`; conviene revisar las licencias de cada conjunto de origen antes de un despliegue comercial.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo generativo), pero sí de falsos positivos y falsos negativos en la clasificación de EPI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infra-intelligence/ppe-rfdetr-small
- Repositorio RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- DINOv2-small en Hugging Face: https://huggingface.co/facebook/dinov2-small
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
