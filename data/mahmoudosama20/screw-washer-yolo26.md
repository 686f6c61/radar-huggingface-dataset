# MahmoudOsama20/screw-washer-yolo26

## Resumen

Screw-washer-yolo26 es un detector de objetos especializado en el conteo de tornillos y arandelas sobre superficies de trabajo, desarrollado por MahmoudOsama20. Se trata de un modelo derivado de la arquitectura YOLO26 de Ultralytics, afinado específicamente para detección de objetos pequeños (hasta unos 10 px) en imágenes cenitales de 1920×1080 capturadas con una cámara situada entre 0,7 y 1,2 metros sobre la superficie. El modelo resuelve el problema del conteo preciso de piezas pequeñas en entornos de ensamblaje y empaquetado, donde los detectores genéricos pierden recall al reducir la resolución de entrada.

El repositorio incluye dos variantes principales (F2 y F3) entrenadas con YOLO26s, más versiones reducidas con YOLO26n para despliegue en dispositivos de borde. La variante recomendada, F2, opera sobre un recorte del área de trabajo a resolución nativa, mientras que F3 emplea un pipeline de teselado en parches de 640 px pensado para NPUs con entrada fija. Ambas alcanzan un mAP@.5:.95 en validación cruzada de aproximadamente 0,698-0,699 y un recall de arandelas diminutas superior al 94%.

El modelo es relevante por su enfoque en un caso de uso industrial muy concreto y por documentar de forma rigurosa sus límites: el conteo exacto solo es correcto en el 62-70% de las imágenes, lo que obliga a revisión humana. La licencia es "other", lo que restringe el uso comercial sin consultar los términos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible (variantes YOLO26s y YOLO26n) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1920×1080) |
| Tipos de cuantizacion | FP32, INT8 (NCNN); INT8 evaluado con pérdida de recall en arandelas diminutas |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | other |
| Formato de pesos | .pt (PyTorch/Ultralytics), exportable a NCNN y otros formatos de Ultralytics |

## Arquitectura y entrenamiento

El modelo se basa en YOLO26, la versión más reciente de la familia YOLO de Ultralytics, un detector de objetos de una etapa con backbone y cuello de características optimizados para detección de objetos pequeños. Se distribuyen dos configuraciones de tamaño: YOLO26s (variantes F2 y F3, recomendadas) y YOLO26n (versiones reducidas para el estudio de borde). La entrada es una imagen RGB de 1920×1080 capturada en vista cenital; la variante F2 ejecuta una pasada sobre el recorte del área de trabajo a resolución nativa, mientras que F3 aplica teselado en parches de 640 px más una pasada adicional de 640, lo que la hace apta para NPUs con entrada fija.

El entrenamiento se realizó sobre 100 imágenes de 1920×1080 procedentes del dataset público Screw-Washer Dataset for Small Object Detection (Kaggle), reanotadas por el autor en formato YOLO. El conjunto contiene 3.014 cajas: 1.132 tornillos y 1.882 arandelas, con un 46% de cajas por debajo de 32 px (√área) y 259 cajas diminutas (< 16 px), todas ellas arandelas. El diseño de captura combina 8 colores de fondo por 6 alturas de cámara (0,7-1,2 m), con varias tomas por configuración; cada color de fondo corresponde a una disposición física re-fotografiada, por lo que las imágenes del mismo color son casi duplicados en contenido. Los splits retienen colores de fondo completos, de modo que ninguna disposición de piezas aparece simultáneamente en entrenamiento y prueba. La evaluación final empleó validación cruzada de 4 folds sobre colores de fondo, con métricas AP estilo COCO por tamaño e intervalos de confianza bootstrap al 95%. No se documenta uso de RLHF ni de datos sintéticos.

## Capacidades

- Detección de objetos en dos clases: tornillo (clase 0) y arandela (clase 1).
- Detección de objetos pequeños, con recall superior al 94% en arandelas diminutas (< 16 px) en validación cruzada.
- Conteo de piezas por imagen, con precisión de ±1 en el 90-93% de las imágenes y conteo exacto en el 62-70%.
- Procesamiento de imágenes de 1920×1080 en vista cenital con cámara a 0,7-1,2 m.
- Dos pipelines de inferencia: recorte a resolución nativa (F2) y teselado con parches de 640 (F3, apto para NPUs).
- Exportación a formatos Ultralytics (incluido NCNN) para despliegue en CPU y dispositivos de borde.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: es exclusivamente un detector visual.

## Casos de uso

- Conteo de tornillos y arandelas antes de ensamblaje: el operario fotografía la bandeja y el modelo devuelve el recuento por clase; con un tiempo de inferencia de aproximadamente 1 s por fotograma en Raspberry Pi 5, encaja en una inspección por bandeja.
- Verificación de kits de montaje: comparar el conteo detectado con la lista de materiales esperada para detectar piezas faltantes o sobrantes antes del empaquetado, con revisión humana cuando el conteo difiere.
- Control de inventario de piezas pequeñas: fotografiar cajas o contenedores desde arriba para estimar cantidades de forma rápida, aceptando el margen de error de ±1 pieza documentado.
- Investigación en detección de objetos pequeños: servir de base reproducible para estudiar teselado, resolución de entrada y evaluación por tamaño de objeto, dado que el autor publica código, experimentos y evaluación completa.
- Despliegue en dispositivos de borde: las variantes YOLO26n y el pipeline F3 con entrada fija de 640 permiten integrar el detector en NPUs o CPUs de bajo consumo en líneas de producción sin GPU.
- Docencia en visión por computador: ejemplo completo de model card, partición por disposición física y métricas por tamaño para cursos de detección de objetos.
- Precribado en estaciones de inspección manual: el modelo prioriza qué bandejas revisar primero según el conteo estimado, reduciendo el tiempo de inspección visual.

## Benchmarks y rendimiento

| Metrica | F2 (recomendado) | F3 | Baseline ingenuo (640 fotograma completo, solo val) |
|---|---|---|---|
| mAP@.5:.95, validación cruzada agrupada | 0,698 (0,684-0,713) | 0,699 (0,687-0,713) | no disponible |
| mAP@.5:.95, test bloqueado | 0,732 | 0,727 | no disponible |
| Recall arandelas diminutas, VC | 0,946 (0,916-0,975) | 0,958 (0,935-0,979) | 0,69 (val) |
| Recall arandelas pequeñas, VC | 0,955 | 0,966 | no disponible |
| Conteo dentro de ±1, tornillo / arandela, VC | 91% / 90% | 92% / 93% | no disponible |
| Conteo exacto, tornillo / arandela, VC | 64% / 63% | 62% / 70% | no disponible |

F2 y F3 están estadísticamente empatados en todas las métricas según bootstrap pareado. Ambos superan a un modelo de 1280 sobre fotograma completo en unos 0,02 mAP y 4-5 puntos de recall de arandelas diminutas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la arquitectura YOLO26s, la inferencia en GPU requiere previsiblemente menos de 2 GB en FP32, aunque el autor no publica mediciones.
- GPU recomendadas: no disponibles; el autor no documenta pruebas en GPU (A100, H100, RTX 4090 u otras).
- CPU y borde: el autor estima en Raspberry Pi 5 (CPU, NCNN FP32, solo inferencia) 0,29-0,66 s por fotograma con cámara a 0,8-1,2 m y 0,89 s a 0,7 m (aproximadamente 0,98 s con pre y postprocesado). Son estimaciones, no mediciones reales (no había Raspberry Pi disponible).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del modelo, aunque no se aportan cifras concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a NCNN para CPU y dispositivos de borde; el pipeline F3 con entrada fija de 640 está pensado para NPUs. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput: aproximadamente 1 s por fotograma en Raspberry Pi 5 CPU, suficiente para inspección por bandeja según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Screw-washer-yolo26 (F2/F3) | no disponible (YOLO26s/n) | Imagen 1920×1080 | mAP@.5:.95 0,698-0,732; recall arandelas diminutas 0,946-0,958 | other | Hugging Face, 0 descargas |
| Baseline 1280 fotograma completo (mismo autor) | no disponible | Imagen 1280 | Aproximadamente 0,02 mAP y 4-5 puntos de recall menos que F2/F3 | no disponible | Referencia interna del autor |
| Baseline 640 fotograma completo (mismo autor) | no disponible | Imagen 640 | Recall arandelas diminutas 0,69 en validación | no disponible | Referencia interna del autor |
| YOLO26 genérico (Ultralytics) | no disponible | Imagen variable | No comparable directamente (sin ajuste a este dominio) | otra (Ultralytics) | Público en Ultralytics |

No se dispone de comparación con detectores de objetos pequeños de terceros en la información proporcionada.

## Limitaciones y advertencias

- El conteo exacto solo es correcto en el 62-70% de las imágenes; no es apto para aceptación o rechazo totalmente automáticos sin revisión humana.
- Recall de 0,81 (F2) en arandelas pequeñas con más del 30% de oclusión por otra pieza, frente a aproximadamente 0,96 en el resto.
- El principal tipo de fallo es la baja confianza en cajas correctas (58 de 102 fallos de F3 en validación cruzada): la caja es correcta pero la puntuación cae por debajo del umbral; bajarlo intercambia fallos por falsos positivos.
- Entrenado con solo 100 imágenes y 8 disposiciones físicas de piezas; la generalización a otras disposiciones, tipos de pieza, cámaras o ángulos no está garantizada.
- No apto para cintas transportadoras en movimiento ni para inspección crítica de seguridad.
- La cuantización INT8 mantiene el mAP dentro de 0,01 pero pierde 3-8 puntos de recall en arandelas diminutas en el umbral.
- Licencia "other": es necesario consultar los términos del autor antes de cualquier uso comercial; los pesos se comparten para investigación y demostración.
- Las imágenes del dataset original pertenecen a sus autores y no se incluyen en el repositorio.
- Las cifras de latencia en Raspberry Pi son estimaciones, no mediciones en hardware real.
- Riesgo de sesgo por el diseño de captura: los fondos de color y las disposiciones físicas limitadas pueden inducir sobreajuste a condiciones concretas de iluminación y superficie.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MahmoudOsama20/screw-washer-yolo26
- Código, experimentos y evaluación completa: https://github.com/MahmoudOsama20/screw-washer-detection
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/wjybuqi/screwwasher-dataset-for-small-object-detection
- Ultralytics (framework y YOLO26): https://github.com/ultralytics/ultralytics
- Referencia de model cards (Mitchell et al., FAT* 2019): https://arxiv.org/abs/1810.03993
