# dronefreak/pklot-yolo26m

## Resumen

pklot-yolo26m es un detector de objetos YOLO26m afinado por el usuario dronefreak sobre el conjunto de datos PKLot para la clasificación de ocupación de plazas de aparcamiento. El modelo parte de los pesos preentrenados de Ultralytics YOLO26 y se ha entrenado con el pipeline DetectionBench, tratando cada plaza marcada como una caja que debe detectarse y clasificarse como `vacant` u `occupied`. Cuenta con 21,83 millones de parámetros y un coste de 169,7 GFLOPs a 960 píxeles, con un tamaño de repositorio de 0,1 GB.

El modelo resuelve una tarea de visión por computador muy concreta: monitorizar la ocupación de aparcamientos a partir de imágenes de cámara fija. Es relevante para proyectos de infraestructura, smart parking y vigilancia porque ofrece métricas muy altas (mAP@50 de 99,41 % y mAP@50-95 de 94,92 % en el split de test) con un coste computacional moderado, aunque sus resultados están condicionados por la naturaleza del dataset, con cámaras fijas y plazas en posiciones casi idénticas.

La arquitectura subyacente es YOLO26, una familia de detectores en tiempo real de Ultralytics. El modelo se distribuye con licencia AGPL-3.0 y en formato safetensors y PyTorch, con soporte directo de la librería ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos en tiempo real, familia Ultralytics) |
| Parametros totales | 21.832.164 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), librería `ultralytics` |
| Coste computacional | 169,7 GFLOPs a 960 px |
| Tarea | Detección de objetos (`object-detection`) |
| Clases | `vacant`, `occupied` |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26m, un detector de objetos de la familia YOLO26 de Ultralytics (referencia arXiv:2606.03748), afinado mediante el pipeline DetectionBench. La tarea se formula como detección de cajas con clasificación binaria por plaza: cada plaza marcada en la imagen se detecta como una caja y se etiqueta como `vacant` u `occupied`. El entrenamiento se realizó durante 60 épocas con paciencia de 15, batch automático, resolución de 960 píxeles, optimizador AdamW con learning rate 0,001 y semilla 0.

El conjunto de datos PKLot procede de tres cámaras fijas (PUCPR, UFPR04 y UFPR05) con 12.417 fotogramas en total. Los splits están agrupados por (aparcamiento, día de captura), de modo que validación y test miden la generalización a días no vistos en cámaras ya vistas, no a aparcamientos nuevos. La densidad es alta: una media de unas 56 cajas por imagen (mediana de 40, hasta 100). Una pequeña parte de las plazas etiquetadas (7.671 espacios, el 1,1 %, todos en UFPR04) carece de polígono de contorno y usa un rectángulo rotado, lo que produce cajas algo más holgadas (IoU medio de aproximadamente 0,85 frente a las derivadas de contorno).

## Capacidades

- Detección de plazas de aparcamiento con clasificación binaria (`vacant` / `occupied`) en imágenes de cámara fija.
- Detección densa: maneja escenas con decenas de cajas por imagen (media de 56, hasta 100).
- Inferencia en tiempo real gracias al diseño YOLO26 y a un coste de 169,7 GFLOPs a 960 px.
- Integración directa con la librería `ultralytics` y con `huggingface_hub` para descarga y predicción.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No incluye modo de razonamiento ni capacidades de audio o vídeo nativas más allá del procesamiento fotograma a fotograma.

## Casos de uso

- Monitorización de ocupación de aparcamientos en tiempo real: el modelo detecta cada plaza y la clasifica como libre u ocupada, lo que permite calcular la tasa de ocupación de un aparcamiento a partir del flujo de una cámara fija.
- Gestión de smart parking: integrado en un sistema de información de plazas libres, el detector actualiza el estado de cada plaza y alimenta paneles o aplicaciones móviles de disponibilidad.
- Análisis histórico de ocupación: procesando grabaciones de cámaras fijas, el modelo permite construir series temporales de ocupación por franja horaria y día para estudios de demanda.
- Control de accesos y aforo en aparcamientos: combinado con lógica de negocio, el modelo puede señalar cuándo un aparcamiento alcanza un umbral de ocupación y activar avisos.
- Vigilancia de infraestructura: al detectar plazas ocupadas de forma anómala o vehículos en zonas no habilitadas, el modelo sirve como primera capa de alerta en sistemas de supervisión.
- Validación de modelos de detección: al estar entrenado con el pipeline DetectionBench y publicar métricas comparativas con otras familias (YOLO11, YOLOv8, RF-DETR), sirve como referencia para evaluar detectores en tareas de detección densa.
- Prototipado rápido con Ultralytics: la API de `ultralytics` permite cargar `best.pt` y ejecutar predicciones con unas pocas líneas de código, lo que facilita pruebas de concepto en entornos de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (960 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precisión y recall al mejor F1):

| Metrica | Valor |
|---|---|
| mAP@50 | 99,41 % |
| mAP@50-95 | 94,92 % |
| Precision | 99,6 % |
| Recall | 99,64 % |
| Parametros | 21,9 M |
| FLOPs | 169,7 B a 960 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| vacant | 99,48 | 96,51 |
| occupied | 99,34 | 93,34 |

Comparativa del zoo PKLot (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO11n | 99,42 | 94,99 | 99,78 | 99,92 |
| YOLO26n | 99,42 | 94,6 | 99,66 | 99,37 |
| YOLOv8n | 99,42 | 94,85 | 99,49 | 98,68 |
| **YOLO26m** | **99,41** | **94,92** | **99,6** | **99,64** |
| YOLOv8s | 99,33 | 95,33 | 99,5 | 96,18 |
| YOLO26s | 99,31 | 94,32 | 99,52 | 92,31 |
| RF-DETR Nano | 98,93 | 91,63 | 99,66 | 99,81 |
| YOLOv8m | 98,41 | 95,4 | 99,55 | 97,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 21,9 M de parámetros y 169,7 GFLOPs a 960 px, el modelo es ligero y cabe con holgura en GPU de consumo.
- GPU recomendadas: no se especifican en la información; por tamaño, debería ejecutarse sin problemas en RTX 4090, RTX 3090 o superiores, así como en A100/H100 para despliegues de mayor volumen.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se aporta una cifra concreta.
- Opciones de despliegue: librería `ultralytics` (carga de `best.pt`), `huggingface_hub` para descarga; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector YOLO.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m (este modelo) | 21,9 M | 99,41 | 94,92 | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | 99,42 | 94,99 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO26n | no disponible | 99,42 | 94,6 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8n | no disponible | 99,42 | 94,85 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLOv8s | no disponible | 99,33 | 95,33 | AGPL-3.0 (Ultralytics) | Hugging Face |
| YOLO26s | no disponible | 99,31 | 94,32 | AGPL-3.0 (Ultralytics) | Hugging Face |
| RF-DETR Nano | no disponible | 98,93 | 91,63 | no disponible | Hugging Face |
| YOLOv8m | no disponible | 98,41 | 95,4 | AGPL-3.0 (Ultralytics) | Hugging Face |

## Limitaciones y advertencias

- No es un detector genérico de coches: la tarea de PKLot es clasificación por plaza en ubicaciones fijas de cámara. El adaptador trata cada plaza marcada como una caja a detectar y clasificar, por lo que las métricas reflejan esa tarea más sencilla y consciente de la ubicación, no la detección general de vehículos.
- Memorización de cámara fija: todos los fotogramas provienen de tres cámaras estacionarias (PUCPR, UFPR04, UFPR05), de modo que cada plaza ocupa una posición de píxel casi idéntica en los 12.417 fotogramas. Los splits se agrupan por (aparcamiento, día), así que validación y test miden generalización a días no vistos en cámaras ya vistas, no a aparcamientos o colocaciones nuevas. Es esperable un mAP@50 muy alto y que satura rápido; conviene usar mAP@50-95 para discriminar entre modelos.
- Densidad muy alta: unas 56 cajas por imagen de media (mediana 40, hasta 100), lo que puede afectar al rendimiento en escenas con muchas plazas.
- Cajas más holgadas en un subconjunto: 7.671 plazas etiquetadas (1,1 %, todas en UFPR04) no tienen polígono de contorno y usan un rectángulo rotado, con IoU medio de aproximadamente 0,85 frente a las cajas derivadas de contorno.
- Condiciones meteorológicas poco representadas: predominan días soleados y nublados; los fotogramas de lluvia son comparativamente escasos, por lo que el rendimiento bajo lluvia se mide con menos ejemplos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; debe revisarse antes de integrarlo en productos propietarios.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o negativos en la clasificación de plazas, especialmente en condiciones no vistas.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/pklot-yolo26m
- Dataset PKLot: https://huggingface.co/datasets/dronefreak/PKLot
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper PKLot (de Almeida et al., 2015): https://doi.org/10.1016/j.eswa.2015.02.009
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
