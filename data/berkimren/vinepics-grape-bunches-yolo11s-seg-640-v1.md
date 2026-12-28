# berkimren/vinepics-grape-bunches-yolo11s-seg-640-v1

## Resumen

`vinepics-grape-bunches-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en YOLO11S-SEG de Ultralytics, entrenado para detectar y segmentar racimos de uva en imágenes de viñedo adquiridas por robot. Lo publica el usuario de Hugging Face `berkimren` como línea base (baseline) de referencia para el dataset VINEPICs, con una única clase (`grape bunch`).

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 píxeles durante hasta 100 épocas sobre 238 imágenes y 2.403 polígonos anotados de variedades Red Globe, Cabernet Sauvignon y Ortrugo, recogidas en 2021 y 2022 con distintos niveles de defoliación y dos ángulos de cámara. Es relevante para robótica agrícola y viticultura de precisión porque ofrece una referencia reproducible y ligera (variante S) para estimar carga de fruta, planificar cosecha o guiar manipuladores en campo.

Su interés práctico es doble: por un lado, sirve como punto de partida para fine-tuning en tareas de segmentación de racimos; por otro, documenta de forma explícita sus métricas y las limitaciones del particionado del dataset, algo poco habitual en modelos de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), red de detección y segmentación de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `best.pt` en precisión de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics), fichero `best.pt` |

## Arquitectura y entrenamiento

YOLO11S-SEG es un detector-segmentador de una etapa con backbone y neck convolucionales y cabezas acopladas de cajas y máscaras, que predicen polígonos de instancia por objeto. La variante S es la segunda más pequeña de la familia YOLO11, pensada para inferencia en tiempo real en GPU de gama media y en hardware embebido. El modelo se inicializa desde pesos COCO y se ajusta a resolución 640 durante un máximo de 100 épocas en una sola GPU.

Los datos provienen del dataset VINEPICs (DOI 10.5281/zenodo.7866442, CC BY 4.0), con 238 imágenes y 2.403 polígonos de racimo. En 680 racimos parcialmente ocultos por hojas solo se conserva la parte más grande. El reparto 171/39/28 se hizo por bloques contiguos dentro de cada sesión, sin separación estricta por planta o fecha, por lo que una misma cepa puede aparecer en varios splits y las métricas pueden ser optimistas. No se documenta uso de RLHF, DPO ni otras técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de instancias de racimos de uva con máscara poligonal por objeto, en una única clase (`grape bunch`).
- Detección de cajas delimitadoras asociadas a cada máscara.
- Inferencia sobre imágenes individuales o lotes a 640 px mediante la API de Ultralytics.
- Funcionamiento con imágenes de cámara en dos ángulos y con distintos niveles de defoliación, según la distribución del dataset de entrenamiento.
- Integración con el ecosistema Ultralytics (predicción, validación, exportación a otros formatos de despliegue).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Estimación de carga de fruta en parcela: contar y segmentar racimos por imagen para aproximar el rendimiento por cepa antes de la vendimia, usando las máscaras para estimar área visible del racimo.
- Guiado de robots de cosecha: proporcionar máscaras de racimo a un manipulador para calcular el punto de agarre y la trayectoria de aproximación en tiempo real.
- Planificación de vendimia selectiva: agregar detecciones por sesión y fecha para priorizar parcelas o hileras con mayor madurez o carga.
- Fenotipado y seguimiento de parcelas: comparar el número de racimos detectados entre fechas para monitorizar el efecto de la defoliación o de tratamientos agronómicos.
- Punto de partida para fine-tuning: reentrenar con nuevas variedades, cámaras o condiciones de iluminación partiendo de un baseline ya validado en viñedo.
- Control de calidad de anotaciones: usar las máscaras predichas para revisar y corregir etiquetas existentes en un conjunto propio.
- Prototipado en robótica de bajo coste: la variante S a 640 px es desplegable en GPU de consumo o en dispositivos embebidos con TensorRT/ONNX para pruebas de campo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). El `model-index` solo incluye las métricas de caja; las de máscara y precisión/recall provienen de la tabla de validación de la model card.

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 60,7 % (0,60745 en model-index) | 61,7 % |
| mAP@50-95 | 31,8 % (0,31765 en model-index) | 29,6 % |
| Precision | 61,1 % | 65,2 % |
| Recall | 56,4 % | 56,9 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| grape bunch | 61,8 % | 66,5 % | 55,2 % |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante S a 640 px, el orden de magnitud típico es de 1 a 2 GB en FP16, aunque no hay medición publicada para este modelo concreto.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en 1 GPU sin detallar el modelo.
- GPU de consumo: la variante S a 640 px es apta para GPUs de consumo actuales (por ejemplo, series RTX 30/40) y para aceleradores embebidos tipo Jetson, siempre que se exporte a TensorRT u ONNX.
- Opciones de despliegue: la API de Ultralytics (PyTorch), con exportación a ONNX, TensorRT, OpenVINO u otros formatos soportados por la librería. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Familia | Tarea | Clase(s) | mAP@50 (caja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vinepics-grape-bunches-yolo11s-seg-640-v1 | YOLO11S-SEG | Segmentación de instancias | 1 (grape bunch) | 60,7 % | AGPL-3.0 | Hugging Face |
| YOLO11S-SEG preentrenado en COCO | YOLO11S-SEG | Segmentación de instancias | 80 | no comparable (dominio distinto) | AGPL-3.0 | Ultralytics |
| Otras variantes YOLO (n/s/m/l/x) ajustadas a VINEPICs | YOLO | Segmentación / detección | 1 | no disponible | AGPL-3.0 | no disponible |

No se dispone de resultados publicados de otros modelos de segmentación de racimos de uva en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Las métricas pueden ser optimistas: el reparto 171/39/28 se hizo por bloques contiguos dentro de cada sesión, sin separar estrictamente por planta o fecha, por lo que la misma cepa puede aparecer en entrenamiento y validación.
- El dataset es pequeño (238 imágenes) y cubre solo tres variedades (Red Globe, Cabernet Sauvignon, Ortrugo) y dos ángulos de cámara; la generalización a otras variedades, cámaras, condiciones de luz o densidades de follaje no está garantizada.
- En 680 racimos parcialmente ocultos por hojas solo se etiquetó la parte mayor, de modo que las máscaras pueden subestimar el tamaño real del racimo.
- Tres imágenes del conjunto no tienen ningún racimo etiquetado, lo que puede inducir falsos positivos en escenas similares.
- El recall de caja es del 56,4 % y el de máscara del 56,9 %, valores bajos para aplicaciones de cosecha automática que requieran no dejar racimos sin detectar.
- Riesgo de alucinación entendido como falsos positivos en imágenes fuera de dominio (otras plantas, fondos urbanos, iluminación artificial); no hay evaluación fuera de dominio publicada.
- Licencia AGPL-3.0 en los pesos: el uso comercial exige una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset (Bertoglio, Gatti, Poni y Matteucci, 2023) si se usa el modelo.
- No se documentan cuantizaciones, tolerancias de latencia ni pruebas en hardware embebido, por lo que los requisitos de despliegue en producción deben validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/vinepics-grape-bunches-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/vinepics-grape-bunches-yoloseg
- DOI del dataset VINEPICs: https://doi.org/10.5281/zenodo.7866442
- Ficha de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/robotla-cekilmis-bag-goruntulerinde-uzum-salk-yolo11s-seg
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
