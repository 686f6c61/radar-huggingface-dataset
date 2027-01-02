# momererkoc/FabricVision

## Resumen
FabricVision es un modelo de segmentación de instancias YOLO26n-seg especializado en la detección de defectos en fotografías de tejidos. Fue desarrollado por el usuario de Hugging Face momererkoc mediante fine-tuning del modelo base Ultralytics/YOLO26, y cubre cinco clases concretas de defecto textil: `needle_mark`, `yarn_missing`, `dirty_spot`, `oil_mark` y `hole`.

El modelo es relevante para el ámbito del control de calidad automatizado en la inspección de ropa y textil, un sector donde la inspección visual manual consume recursos humanos. Al usar un modelo YOLO26n-seg, ofrece inferencia rápida en hardware modesto, con pesos `best.pt` y una licencia AGPL-3.0 que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-seg (YOLO26 nano, variante de segmentación de instancias) |
| Parametros totales | no disponible (variante "n" de la familia YOLO26, sin cifra explícita en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se proporcionan en formato nativo Ultralytics (`best.pt`) |
| Idiomas soportados | no disponible (no aplica; imagen) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento
FabricVision es un detector-segmentador de instancias basado en YOLO26n-seg, la variante nano del modelo YOLO26 de Ultralytics aplicada a segmentación de instancias. El modelo produce máscaras por instancia y cajas delimitadoras por clase de defecto textil, y se ejecuta sobre imágenes con tamaño de entrada 512.

El entrenamiento se realizó durante 100 épocas con tamaño de imagen 512 y batch 16, sobre 929 imágenes del conjunto de datos FDSD (Fabric Defect Segmentation Dataset), con 197 imágenes para validación y 204 para test. El autor no documenta el número de tokens ni datos de entrenamiento adicionales, ni indica uso de RLHF/DPO (no aplicable a un modelo de visión). La métrica declarada por el autor es el rendimiento de segmentación y detección sobre el conjunto de test.

## Capacidades
- Segmentación de instancias sobre imágenes de tejidos con cinco clases: `needle_mark`, `yarn_missing`, `dirty_spot`, `oil_mark` y `hole`.
- Detección de defectos con salida por caja delimitadora y máscara de segmentación.
- Inferencia en tamaño de imagen 512, mediante el paquete `ultralytics` estándar.
- No soporta tool calling, agentes, ni capacidades multilingües; es un modelo de visión puro.
- Uso offline local; no se declara API alojada ni endpoint de inferencia.

## Casos de uso
- Inspección de calidad en planta textil: integración del modelo en un sistema de captura de imágenes por cámara para detectar perforaciones (`hole`) y manchas de aceite (`oil_mark`) en piezas de tejido antes del corte o la confección.
- Clasificación de lotes defectuosos: filtrar fotografías de rollos o piezas ensayadas y generar un informe con la clase de defecto y la máscara para el operario de calidad.
- Sistema de alertas en tiempo real: dado que YOLO26n-seg es un modelo nano, permite ejecutar inferencia a baja latencia en GPU de gama media o incluso CPU en una línea de producción, alertando de defectos recurrentes.
- Dataset y auditoría de calidad: usar las máscaras generadas para cuantificar la superficie afectada por defecto y priorizar la revisión de lotes.
- Preentrenamiento y transferencia: servir como base para fine-tuning sobre nuevos tipos de defecto textil o sobre otras telas no contempladas en el FDSD.
- Investigación en segmentación textil: usar el modelo y su pipeline como referencia reproducible (código y demo publicados en GitHub) para experimentos de segmentación de instancias en defectos de tejido.

## Benchmarks y rendimiento
Resultados sobre el conjunto de test declarados por el autor (no se indica el detalle de protocolo, por lo que se toman tal cual):

| Metrica | Precision | Recall | F1 | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| Mask | 0.881 | 0.873 | 0.875 | 0.901 | 0.520 |
| Box | 0.828 | 0.837 | 0.831 | 0.849 | 0.546 |

Métricas adicionales: Pixel IoU 0.703 y Dice 0.796. La clase con peor rendimiento es `needle_mark` (mask mAP50 0.662, IoU 0.394), según el propio autor.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de segmentación de imágenes, y la ficha no incluye comparativas con otros detectores textiles.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente. Al tratarse de la variante nano de YOLO26-seg, la inferencia cabe con holgura en GPUs consumer; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles. Por tamaño del modelo, sería esperable ejecutarlo en GPUs como RTX 3060/4060/4090, aunque el autor no lo confirma.
- Cabe en GPU consumer: muy probablemente, al ser un modelo YOLO26 nano, pero no hay datos en la ficha para confirmarlo.
- Opciones de despliegue: `ultralytics` (paquete Python oficial, tal como se muestra en el ejemplo de uso) y exportación estándar de Ultralytics (no se detalla en la ficha; no disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos comparativos en la información proporcionada sobre otros modelos de segmentación de defectos textiles ni sobre otras variantes YOLO26.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FabricVision | no disponible | no aplica | mask mAP50 0.901; box mAP50 0.849 | AGPL-3.0 | Hugging Face |
| YOLO26n-seg (base) | no disponible | no aplica | no disponible en esta ficha | licencia de Ultralytics/YOLO26 no indicada aquí | Ultralytics |
| Alternativas textiles | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El conjunto de entrenamiento es reducido (929 imágenes) y procede de un único dataset (FDSD), por lo que la generalización a otros tejidos, condiciones de iluminación o tipos de defecto es incierta.
- La clase `needle_mark` presenta un rendimiento claramente inferior (mask mAP50 0.662, IoU 0.394), según reconoce el autor; puede producir falsos positivos/negativos en ese defecto.
- mAP50-95 de segmentación (0.520) es considerablemente menor que mAP50 (0.901), lo que indica que la localización precisa de la máscara es menos fiable que la detección aproximada.
- Riesgo de alucinación/confusión en defectos visualmente similares (p. ej., manchas de aceite y suciedad) no está cuantificado en la ficha.
- Licencia AGPL-3.0: obliga a liberar el código fuente de los desarrollos derivados que se distribuyan, lo que supone una restricción relevante para uso comercial propietario.
- No hay declaración de sesgos, limitaciones por idioma (no aplica) ni condiciones de producción; el autor no publica guía de calibración de umbrales.
- Los pesos se ofrecen solo en `.pt`; no se documentan cuantizaciones INT8/FP16 ni formatos ONNX/TensorRT para despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/momererkoc/FabricVision
- Código y demo: https://github.com/momererkoc/FabricVision
- Dataset FDSD: https://doi.org/10.21227/bfz8-ks22
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
