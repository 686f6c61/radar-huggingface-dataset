# dronefreak/gc10det-yolo26s

## Resumen

gc10det-yolo26s es un detector de objetos YOLO26s afinado por dronefreak sobre el conjunto de datos GC10-DET para inspección industrial de superficies metálicas. El modelo parte del checkpoint base Ultralytics/YOLO26 y se ha entrenado con el recetario de DetectionBench para localizar diez tipos de defectos en imágenes de acero laminado en escala de grises.

El modelo resuelve la detección automática de defectos superficiales en líneas de producción, una tarea crítica para control de calidad en manufactura. Con aproximadamente 10 millones de parámetros y una latencia de 0,85 ms por imagen en TensorRT bf16 (RTX 4070 SUPER), está orientado a inspección en tiempo real sobre hardware de gama media alta.

Es relevante porque ofrece una referencia reproducible y abierta (licencia AGPL-3.0) para detección de defectos industriales, con métricas publicadas en el split de test (mAP@50 de 75,77 y mAP@50-95 de 38,15) y comparativa directa frente a RF-DETR y otras variantes de YOLO en el mismo recetario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de un solo estadio |
| Parametros totales | 9.993.588 (~10,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (visión por computador); resolución de entrenamiento 640 px |
| Tipos de cuantizacion | No disponible (se menciona exportación a TensorRT bf16 para la medición de latencia) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, PyTorch (best.pt) |

## Arquitectura y entrenamiento

YOLO26s es un detector de objetos de un solo estadio de la familia Ultralytics YOLO26, con 10,0 M de parámetros y 22,8 GFLOPs a 640 px. El checkpoint se ha afinado sobre GC10-DET, un conjunto de 2.300 imágenes (1.840 de entrenamiento) en escala de grises de superficies de acero laminado con 10 clases de defecto. El entrenamiento se realizó con el recetario DetectionBench: 180 épocas planificadas (parada temprana en la 117), paciencia 25, tamaño automático de lote, resolución 640 px, optimizador AdamW con lr 0,001 y semilla 0.

No se especifica en la model card el uso de RLHF/DPO ni datos adicionales fuera de GC10-DET. El autor advierte que GC10-DET no define un split oficial, por lo que el adaptador genera una partición determinista 80/10/10 sobre la lista de imágenes ordenada y mezclada, lo que afecta la comparabilidad con trabajos que usen otras particiones.

## Capacidades

- Detección de objetos sobre imágenes industriales en escala de grises, con 10 clases de defecto: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Localización mediante cajas delimitadoras con confianza por instancia.
- Inferencia en tiempo real (0,85 ms por imagen en TensorRT bf16, sin NMS).
- Integración con la librería Ultralytics (predict, val, export) y carga vía huggingface_hub.
- No es un modelo multimodal: no tiene generación de texto, tool calling, agentes ni capacidades lingüísticas.

## Casos de uso

- Control de calidad en línea de producción de acero: el modelo detecta defectos superficiales en imágenes de escáner lineal a 640 px; su latencia de 0,85 ms por imagen permite inspeccionar miles de imágenes por segundo en una línea de alta cadencia.
- Clasificación y recuento de defectos por clase en lotes: aprovecha las 10 clases del dataset para generar informes de defectos por tipo (p. ej., rolled_pit con mAP@50 de 99,5) y priorizar alertas según gravedad.
- Inspector embarcado en cabina o PLC industrial: al ser un modelo de ~10 M de parámetros, puede desplegarse en equipos con GPU de gama media (RTX 4070 SUPER o inferior) junto a la cámara de línea sin infraestructura de servidor dedicada.
- Integración en pipeline de visión industrial con Ultralytics: carga directa con `YOLO(hf_hub_download(...))`, exportación a TensorRT/ONNX y despliegue sobre OpenCV o servicios de inferencia propios.
- Generación de datasets y etiquetado asistido: usar el modelo para preetiquetar nuevos lotes de imágenes de acero y reducir el coste de anotación manual antes de reentrenar.
- Benchmark de referencia para inspección de superficies metálicas: sirve como línea base reproducible (recetario DetectionBench) frente a RF-DETR, YOLOv8 y YOLO11 en tareas de defectos industriales.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test, 640 px, Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall en el mejor F1; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS):

| Metrica | Valor |
|---|---:|
| mAP@50 (test split) | 75,77 % |
| mAP@50-95 (test split) | 38,15 % |
| Precision (test split) | 77,16 % |
| Recall (test split) | 74,07 % |

Comparativa del mismo recetario DetectionBench en GC10-DET (test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 41,14 | 14,24 |
| crescent_gap | 97,88 | 58,77 |
| inclusion | 41,84 | 11,40 |
| oil_spot | 47,35 | 18,75 |
| punching_hole | 90,24 | 48,10 |
| rolled_pit | 99,50 | 49,75 |
| silk_spot | 54,86 | 23,05 |
| waist_folding | 98,59 | 56,29 |
| water_spot | 89,58 | 50,16 |
| welding_line | 96,75 | 51,01 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (~10 M de parámetros) es holgadamente ejecutable en GPU consumer.
- GPU de referencia en las mediciones: RTX 4070 SUPER, con 0,85 ms por imagen en TensorRT bf16 (batch 1, sin NMS).
- Cabe en GPU consumer: sí, cualquier GPU moderna con soporte TensorRT o PyTorch (RTX 30/40/50, GTX 16xx o superiores; no se indica mínimo explícito).
- Opciones de despliegue: Ultralytics con PyTorch, exportación a TensorRT (formato usado en las mediciones) y a otros formatos estándar que soporte Ultralytics; no se documenta explícitamente llama.cpp, vLLM, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 0,85 ms/imagen (~1.172 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, solo red y sin NMS. La precisión se midió en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gc10det-yolo26s | 10,0 M | 640 px | 38,15 | AGPL-3.0 | Hugging Face (dronefreak) |
| RF-DETR Small (GC10-DET) | no disponible | 512 px | 42,51 | no disponible | misma receta DetectionBench |
| YOLO11s (GC10-DET) | no disponible | 640 px | 35,07 | no disponible | misma receta DetectionBench |
| YOLOv8s (GC10-DET) | no disponible | 640 px | 37,79 | no disponible | misma receta DetectionBench |

Respecto a RF-DETR Small, gc10det-yolo26s obtiene un mAP@50-95 menor (38,15 frente a 42,51) pero es aproximadamente el doble de rápido (0,85 ms frente a 1,64 ms) y tiene mejor recall (74,07 frente a 65,03). Frente a YOLO11s y YOLOv8s del mismo recetario, mejora mAP@50 y recall con latencia similar.

## Limitaciones y advertencias

- Split no oficial: GC10-DET no define partición train/valid/test; el adaptador crea un 80/10/10 determinista, por lo que los resultados no son directamente comparables con papers que usen otra división.
- Dataset pequeño: 2.300 imágenes totales (1.840 de entrenamiento) en 10 clases; la varianza entre particiones es alta y las clases raras tienen métricas ruidosas.
- Desequilibrio severo de clases: silk_spot representa el 24,8 % de las cajas, mientras que crease tiene solo 74 instancias (2,1 %); mAP@50 de crease (41,14) e inclusion (41,84) se miden sobre muy pocos ejemplos.
- Imágenes dispersas: 1,55 instancias por imagen de media (mediana 1, máximo 11), con cajas grandes (mediana del 3,48 % del área); no es un detector optimizado para objetos pequeños o escenas densas.
- Dominio visual específico: imágenes industriales en escala de grises de escáner lineal, no escenas naturales; no hay evidencia de rendimiento en detección outdoor o natural.
- Licencia AGPL-3.0: obliga a distribuir el código fuente de las obras derivadas bajo la misma licencia en caso de ofrecer el modelo como servicio; revisar implicaciones antes de uso comercial cerrado.
- Riesgo de alucinación/falsos positivos: no se documenta evaluación de falsos positivos en producción; precision 77,16 % en test indica que conviene ajustar umbrales y validar en línea antes de automatizar paradas de producción.
- Latencia medida sin NMS ni preprocesado; el coste real en producción será mayor.
- Precisión medida en PyTorch, no en el motor TensorRT bf16 usado para latencia; puede haber pequeñas diferencias numéricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLO26 (https://huggingface.co/Ultralytics/YOLO26)
- Paper YOLO26: arXiv:2606.03748 (Ultralytics YOLO26: Unified Real-Time End-to-End Vision Models)
- Paper GC10-DET: Lv et al., Sensors 2020, 20(6), 1562, doi:10.3390/s20061562
