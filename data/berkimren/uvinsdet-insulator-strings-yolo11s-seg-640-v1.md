# berkimren/uvinsdet-insulator-strings-yolo11s-seg-640-v1

## Resumen

`uvinsdet-insulator-strings-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario `berkimren` para detectar y segmentar cadenas de aisladores en imagenes RGB del espectro visible captadas por una camara ultravioleta de angulo estrecho en una subestacion de 220 kV. El modelo forma parte del conjunto de datos UVInsDet y resuelve la tarea de identificar cadenas de aisladores dentro de imagenes de inspeccion de infraestructura electrica, una tarea clave para el mantenimiento predictivo de redes de alta tension.

Se trata de un modelo YOLO11 "small" de segmentacion, con pesos preentrenados en COCO y ajustados a 640 px durante hasta 100 epocas sobre una unica GPU. El dataset de entrenamiento contiene 591 imagenes de 1280x720 px con 1.415 poligonos anotados en dos clases (aislador de vidrio y aislador de porcelana), aunque la clase de porcelana esta practicamente ausente (23 anotaciones). El resultado es un modelo especializado en la clase de aislador de vidrio, con un rendimiento declarado de 84.5% de mAP@50 en caja y 85.0% en mascara.

Es relevante porque demuestra un flujo de trabajo reproducible de ajuste fino de YOLO11 para segmentacion de instancias en un dominio industrial muy especifico (inspeccion de subestaciones), con pesos y dataset publicados bajo licencias explicitas. Su utilidad practica esta limitada por la escasez de la segunda clase y por la licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), deteccion y segmentacion de instancias |
| Parametros totales | no disponible (variante "small" de YOLO11; cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo es una variante YOLO11S-SEG de Ultralytics, una arquitectura de red neuronal convolucional de una sola etapa para deteccion y segmentacion de instancias. Se inicializo desde pesos preentrenados en COCO y se ajusto a una resolucion de entrada de 640 px durante hasta 100 epocas sobre una unica GPU. La model card no detalla hiperparametros adicionales (tamano de lote, optimizador, aumentos de datos ni estrategia de early stopping).

El entrenamiento se realizo sobre el dataset `berkimren/uvinsdet-insulator-strings-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.18197601), compuesto por 591 imagenes de 1280x720 px del canal visible de una camara UV de angulo estrecho, con 1.415 poligonos anotados: 1.392 de aislador de vidrio y 23 de aislador de porcelana. 53 imagenes no contienen ningun objeto etiquetado. El reparto fue 339 imagenes de entrenamiento, 59 de validacion (ultimo 15% de las imagenes de entrenamiento por numero de fichero) y 193 de test (se mantuvo el conjunto de test original). Solo se etiquetan cadenas de aisladores, no postes aisladores ni pasatapas de equipos. El autor no menciona tecnicas de regularizacion, RLHF/DPO (no aplica) ni innovaciones tecnicas destacables mas alla del ajuste fino estandar.

## Capacidades

- Segmentacion de instancias de cadenas de aisladores en imagenes RGB de inspeccion de subestaciones.
- Deteccion de caja delimitadora y mascara por instancia para las clases `glass insulator` y `porcelain insulator`.
- Inferencia sobre imagenes individuales a 640 px mediante la API de Ultralytics (`YOLO.predict`).
- Capacidad de integracion en pipelines de vision por computador basados en Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- Capacidad especial: ninguna documentada en la model card (no hay modo "thinking", vision adicional ni audio).

## Casos de uso

- Inspeccion automatica de subestaciones de 220 kV: el modelo segmenta cadenas de aisladores de vidrio en imagenes captadas por camara UV de angulo estrecho, permitiendo inventariar y localizar estos elementos en imagenes de campo sin revision manual.
- Mantenimiento predictivo de activos electricos: segmentar las cadenas permite medir su posicion y area en la imagen para detectar desplazamientos, inclinaciones o ausencias en comparacion con capturas de referencia.
- Preprocesado para analisis de descargas parciales: las mascaras de aisladores pueden usarse para recortar regiones de interes antes de aplicar modelos de deteccion de puntos calientes o descargas en el canal UV.
- Integracion en drones de inspeccion: el modelo se puede ejecutar sobre imagenes o fotogramas de video capturados por drones con camaras de angulo estrecho para etiquetar automaticamente cadenas de aisladores durante rutas de inspeccion.
- Etiquetado asistido y control de calidad de datasets: el modelo sirve como preetiquetador para acelerar la anotacion de nuevos conjuntos de imagenes de subestaciones con la misma camara y condiciones de captura.
- Linea base de investigacion en segmentacion industrial: al estar publicados los pesos, el dataset y las metricas, es util como referencia reproducible para comparar arquitecturas YOLO en un dominio concreto de inspeccion de redes electricas.
- Prototipado rapido en entornos con recursos limitados: al ser una variante "small" de YOLO11, puede ejecutarse en GPU consumer para validar el enfoque antes de escalar a modelos mayores o a datos propios.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 84.5% | 85.0% |
| mAP@50-95 | 64.4% | 59.8% |
| Precision | 79.6% | 79.6% |
| Recall | 79.8% | 79.8% |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| glass insulator | 84.5% | 79.6% | 79.7% |
| porcelain insulator | 0.0% | 0.0% | 0.0% |

Nota: la metrica declarada en el `model-index` como `mAP50` es 0.84489 (box mAP@50) y como `mAP50-95` es 0.64418 (box mAP@50-95), coherentes con la tabla de la model card. No hay comparativa con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para una variante YOLO11S-SEG a 640 px, el consumo tipico de inferencia en FP32/FP16 es de aproximadamente 1-2 GB de VRAM, pero este dato no esta confirmado por el autor.
- GPU recomendadas: el autor indica que el entrenamiento se realizo en 1 GPU sin especificar el modelo. No hay recomendacion de GPU para inferencia.
- GPU consumer: por el tamano "small" de la variante, es esperable que quepa en GPU consumer (por ejemplo, RTX 3060, RTX 4060 o superiores), pero el dato no esta publicado.
- Opciones de despliegue: Ultralytics (via `ultralytics` y `best.pt`), exportacion a formatos de Ultralytics (ONNX, TensorRT, OpenVINO, etc.) no documentada en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de comparativa en la informacion proporcionada. Como alternativas de la misma categoria (segmentacion de instancias con YOLO), podrian considerarse otras variantes de YOLO11-SEG (nano, medium) o versiones anteriores (YOLOv8-SEG) sobre el mismo dataset, pero no se dispone de metricas propias ni de referencias publicadas para comparar.

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uvinsdet-insulator-strings-yolo11s-seg-640-v1 | YOLO11S-SEG | no aplica | mAP@50 84.5% (box), 85.0% (mask) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La clase `porcelain insulator` tiene AP@50 de 0.0%, precision y recall de 0.0%: el modelo no detecta aisladores de porcelana de forma fiable, probablemente por la escasez extrema de ejemplos (23 anotaciones).
- Solo se etiquetan cadenas de aisladores; no se incluyen postes aisladores ni pasatapas de equipos, por lo que el modelo no debe usarse para detectar esos elementos.
- El dataset de entrenamiento es pequeno (339 imagenes de entrenamiento) y proviene de una unica camara (UV de angulo estrecho, canal visible) y una unica subestacion de 220 kV; la generalizacion a otras camaras, condiciones de iluminacion, angulos o subestaciones no esta validada.
- 53 imagenes del dataset no contienen objetos etiquetados, lo que puede sesgar el entrenamiento hacia imagenes con aisladores presentes.
- Riesgo de alucinacion/falsos positivos en imagenes fuera de dominio; no se han publicado curvas de confusion ni evaluaciones en conjuntos externos.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, segun indica la propia model card.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Khalyasmaa, Matrenin y Iumanova, 2026, DOI 10.5281/zenodo.18197601).
- Las metricas declaradas en el `model-index` tienen `verified: false`; no han sido verificadas de forma independiente.
- No se proporcionan datos de latencia, throughput ni requisitos de hardware, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/uvinsdet-insulator-strings-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/uvinsdet-insulator-strings-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.18197601
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/trafo-merkezinde-izolator-zinciri-bolutleme-u-yolo11s-seg
- Documentacion de Ultralytics YOLO11 (referencia de la libreria): no enlazada en la model card
