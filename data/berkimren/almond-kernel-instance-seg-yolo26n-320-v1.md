# berkimren/almond-kernel-instance-seg-yolo26n-320-v1

## Resumen

`almond-kernel-instance-seg-yolo26n-320-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26N, publicado por el usuario `berkimren` para la detección y segmentación de granos de almendra (kernel) y marcadores ArUco en imágenes de caja de luz. Se entrenó desde pesos preentrenados en COCO a una resolución de 320 px durante 1 época sobre un único GPU, utilizando el conjunto de datos `berkimren/almond-kernel-instance-seg-yoloseg` (138 imágenes, 4.695 polígonos de almendra y 552 polígonos de marcador ArUco, 7 cultivares fusionados en la clase `almond`).

El propio autor advierte de forma explícita en la model card de que este entrenamiento no ha aprendido un detector utilizable: todas las métricas de validación (mAP@50, mAP@50-95, precisión y recall) son 0,0 %. El modelo se publica únicamente por transparencia y no debe emplearse para realizar predicciones. Su relevancia es, por tanto, documental: sirve como línea base fallida (baseline de 1 época) dentro de una serie experimental de segmentación de almendras, no como herramienta de producción.

Al ser un modelo de visión por computador de tipo detector-segmentador, no es un modelo de lenguaje: no procesa texto ni mantiene contexto conversacional. La "longitud de contexto" no aplica; en su lugar, la resolución de entrada es de 320×320 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics), detector-segmentador de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 320 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en PyTorch; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con Ultralytics YOLO |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26N de Ultralytics, una red de una sola etapa que produce simultáneamente cajas delimitadoras y máscaras de instancia (cabecera de segmentación) a partir de pesos preentrenados en COCO. La entrada se redimensiona a 320×320 px. El tamaño exacto de parámetros y la configuración detallada de la arquitectura no están disponibles en la información proporcionada.

El entrenamiento se realizó durante un máximo de 1 época sobre 1 GPU en la plataforma EVREN. El conjunto de datos contiene 138 imágenes de caja de luz (iPhone 15 Pro Max, 4032×3024, fondo blanco) con 4.695 polígonos de almendra y 552 polígonos de marcador ArUco (4 por imagen, para escala en milímetros). Los 7 cultivares (Lauranne, Belona, Guara, Soleta, Makako, Penta y Marinada) se fusionaron en una única clase `almond`. Se mantuvo la partición a nivel de espécimen (76 / 38 / 24), de modo que cada kernel físico aparece en una sola partición. No se documentan técnicas de RLHF, DPO ni innovaciones adicionales; el resultado del entrenamiento de 1 época no convergió a un detector utilizable.

## Capacidades

- Detección de objetos y segmentación de instancias en imágenes (tarea `object-detection` con cabecera de segmentación).
- Clases entrenadas: `almond` y `marker` (marcadores ArUco para escalado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de procesamiento de texto.
- Capacidad especial: ninguna documentada; las predicciones actuales son inválidas (métricas 0,0 %).

## Casos de uso

Advertencia previa: el autor indica explícitamente que este modelo no debe usarse para predicciones. Los casos siguientes describen escenarios en los que este artefacto tendría sentido únicamente como referencia documental o experimental, no como solución operativa.

- Documentación de línea base fallida: registrar en un repositorio experimental el resultado de un entrenamiento de 1 época a 320 px para comparar futuros entrenamientos de YOLO26N sobre el mismo dataset.
- Auditoría de reproducibilidad: verificar la reproducibilidad de la partición a nivel de espécimen (76/38/24) y del pipeline de entrenamiento en la plataforma EVREN.
- Prueba de integración del pipeline: validar que la carga del archivo `best.pt` con `ultralytics.YOLO` y la llamada a `predict(..., imgsz=320)` funcionan extremo a extremo en un entorno de pruebas, sin usar las salidas para decisiones.
- Control negativo en experimentos de calidad alimentaria: comparar métricas de futuros modelos de segmentación de almendras frente a este resultado nulo para cuantificar la mejora.
- Referencia de formato de anotaciones: reutilizar el formato de máscaras YOLO-seg (polígonos de almendra y ArUco) derivado del dataset para construir nuevos entrenamientos.
- Estudio de escalado de resolución: como punto de partida para evaluar el efecto de aumentar resolución (por encima de 320 px) y épocas en el rendimiento de segmentación de granos de almendra.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Métrica | Caja |
|---|---|
| mAP@50 | 0,0 % |
| mAP@50-95 | 0,0 % |
| Precisión | 0,0 % |
| Recall | 0,0 % |

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| almond | no disponible | 0,0 % | 0,0 % |
| marker | no disponible | 0,0 % | 0,0 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por ser un modelo `n` (nano) a 320 px, la inferencia es de baja demanda, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponibles. El entrenamiento se ejecutó en 1 GPU, sin especificar el modelo en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí (modelo nano a 320 px), aunque no se confirma con datos concretos.
- Opciones de despliegue: Ultralytics (carga directa de `best.pt`); no se documentan exportaciones a ONNX, TensorRT, GGUF ni despliegue con vLLM/TGI/Ollama (no aplicables a visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| almond-kernel-instance-seg-yolo26n-320-v1 | no disponible | 320 px | AGPL-3.0 | mAP@50 = 0,0 % | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha aprendido un detector utilizable: todas las métricas de validación son 0,0 %. El autor desaconseja explícitamente su uso para predicciones.
- Entrenado con solo 1 época, lo que es insuficiente para converger en segmentación de instancias.
- Riesgo de alucinación en sentido figurado: puede producir detecciones y máscaras sin significado real (o no producir ninguna). No debe usarse en decisiones automatizadas.
- Licencia AGPL-3.0 en los pesos por derivar de Ultralytics YOLO; el uso comercial requiere licencia enterprise de Ultralytics.
- El dataset de entrenamiento tiene limitaciones de partición: cada kernel físico aparece en una sola partición y las imágenes de test muestran los mismos 152 kernels repetidamente, lo que afecta a la evaluación.
- Sesgos potenciales: iluminación controlada de caja de luz, fondo blanco y una única cámara (iPhone 15 Pro Max), lo que limita la generalización a otras condiciones de captura.
- No admite idioma ni texto; no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/almond-kernel-instance-seg-yolo26n-320-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/almond-kernel-instance-seg-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24681350
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/badem-tanesi-ornek-bolutleme-tane-duzeyinde-bolme-7-cesit-2-sinif-cc-by-40-yolo26n
