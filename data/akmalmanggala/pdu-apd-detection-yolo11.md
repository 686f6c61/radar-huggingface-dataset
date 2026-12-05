# akmalmanggala/pdu-apd-detection-yolo11

## Resumen

PDU APD Detection — YOLO11s v4 es un modelo de detección de objetos entrenado con Ultralytics YOLO11s para identificar equipos de protección individual (EPI/APD) y trabajadores en grabaciones de CCTV de una plataforma de perforación petrolífera (PDU, Parama Data Unit). Lo desarrolla el usuario akmalmanggala en el marco del proyecto PMLD Kelompok 6, TRPL SV UGM (Universidad Gadjah Mada). Resuelve un problema concreto de seguridad industrial: verificar de forma automatizada el uso de guantes, casco, gafas y calzado, además de detectar manos sin guante, en imágenes de vigilancia.

El modelo es una red convolucional de detección de una sola etapa basada en la arquitectura YOLO11s (variante small) preentrenada en COCO y ajustada fina sobre un dataset propio de 6 clases. Detecta 6 clases: `glove`, `helm`, `kacamata`, `sepatu`, `pekerja` y `tangan_tanpa_glove`. El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato `.pt` (PyTorch/Ultralytics).

Su relevancia es acotada y muy específica: se trata de un modelo de nicho para un dominio industrial concreto, con un dataset pequeño (1.606 imágenes de una única cámara y un único día) y métricas publicadas por el autor. Es útil como referencia de pipeline de detección de EPI con YOLO11, pero no es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (CNN de detección de una etapa, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos `.pt`; exportación a ONNX/TensorRT/OpenVINO posible vía Ultralytics, no documentada por el autor) |
| Idiomas soportados | no aplica (visión); la model card está en indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |
| Resolución de entrada | 800x800 |
| Clases | 6 (`glove`, `helm`, `kacamata`, `sepatu`, `pekerja`, `tangan_tanpa_glove`) |
| Versión de Ultralytics | 8.4.174 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de YOLO11s preentrenado en COCO y se ajusta finamente para detección de EPI. YOLO11 es una arquitectura CNN de detección de una sola etapa con un backbone y una cabeza de detección que predicen cajas y clases directamente en una pasada, optimizada para latencia baja. La variante "s" (small) es la segunda más pequeña de la familia, lo que la hace adecuada para despliegue en tiempo real sobre vídeo de vigilancia.

El entrenamiento se realizó a resolución 800x800 durante 120 épocas (mejor resultado en la época 102, con paciencia de 30), con optimizador AdamW, learning rate 0,001 y scheduler coseno. El dataset procede de una única cámara CCTV y un único día (17-08-2026), con un total de 1.606 imágenes divididas por bloques temporales de 4 minutos con pausas de 30 segundos: 1.119 para entrenamiento, 263 para validación y 224 para test. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos más allá del pipeline estándar de Ultralytics. El autor publica umbrales de confianza calibrados por clase para maximizar precisión en validación.

## Capacidades

- Detección de objetos en imágenes y vídeo de CCTV industrial.
- Detección de 6 clases de EPI y personas: guantes, casco, gafas, calzado, trabajador y mano sin guante.
- Detección de incumplimientos de seguridad (mano sin guante) como clase propia.
- Inferencia en tiempo real apta para flujos de vídeo (arquitectura YOLO de una etapa).
- Exportación a otros formatos (ONNX, TensorRT, OpenVINO) mediante la librería Ultralytics, aunque no documentada por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje: es un modelo puramente visual.
- Capacidades multilingües: no aplica.

## Casos de uso

- Monitorización de seguridad en plataformas de perforación: el modelo analiza el flujo de CCTV y emite alertas cuando detecta un trabajador sin casco, guantes o calzado, usando los umbrales por clase calibrados por el autor.
- Auditoría de cumplimiento de EPI: procesar grabaciones históricas para generar informes de cumplimiento por turno o por zona, aprovechando la detección de la clase `pekerja` como referencia de presencia humana.
- Detección específica de manos sin guante: la clase `tangan_tanpa_glove` permite alertar de manipulación de materiales sin protección en zonas de riesgo.
- Integración en sistemas de videovigilancia existentes: al ser un modelo YOLO11s ligero (repo de 0,1 GB), puede desplegarse en el borde o en servidores modestos y conectarse a flujos RTSP.
- Prototipado y transferencia de aprendizaje: sirve como base para reentrenar en otras plantas o con otras cámaras, dado que la licencia MIT permite uso comercial y modificación.
- Investigación académica en detección de EPI: referencia reproducible de pipeline Ultralytics con métricas por clase y umbrales calibrados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (dataset propio, no comparable directamente con benchmarks estándar):

| Metrica | Valid | Test |
|---|---:|---:|
| mAP50 | 0,8838 | 0,8903 |
| mAP50-95 | 0,6158 | 0,6189 |
| Precision | 0,895 | 0,885 |
| Recall | 0,836 | 0,842 |

AP50 por clase (test): `glove` 0,876; `helm` 0,983; `kacamata` 0,751; `sepatu` 0,876; `pekerja` 0,931; `tangan_tanpa_glove` 0,924. AP50-95 por clase (test): 0,544; 0,882; 0,363; 0,553; 0,797; 0,575 respectivamente.

No se han publicado resultados en benchmarks estándar (COCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un YOLO11s a 800x800 requiere del orden de pocos GB, pero el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de la variante "s", es viable en GPU de consumo (RTX 3060/4060 en adelante) y en GPU de datacenter (A100, H100) para alto throughput.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del modelo (0,1 GB de repo), aunque no hay confirmación oficial.
- Opciones de despliegue: Ultralytics (Python), y exportación potencial a ONNX Runtime, TensorRT, OpenVINO o TFLite mediante la librería; no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | mAP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PDU APD Detection YOLO11s v4 | YOLO11s | 6 (EPI) | 0,8903 | MIT | Hugging Face |
| YOLO11s (COCO) | YOLO11s | 80 | no disponible aquí | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLOv8s (COCO) | YOLOv8s | 80 | no disponible aquí | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone de datos de benchmarks de modelos comparables de detección de EPI en la información proporcionada; la comparación con YOLO11s/YOLOv8s COCO es estructural, no de rendimiento en este dominio.

## Limitaciones y advertencias

- Dataset muy limitado: una sola cámara y un solo día (1.606 imágenes), lo que reduce la generalización a otras cámaras, iluminaciones, ángulos o plantas.
- Riesgo de sobreajuste al dominio: las métricas altas en test pueden no trasladarse a entornos distintos al de entrenamiento.
- Clase `kacamata` con rendimiento bajo: AP50-95 de 0,363 en test, la más débil del conjunto.
- Riesgo de alucinación/falsos positivos y negativos propio de detectores en condiciones de oclusión, mala iluminación o movimiento.
- Sesgos: no evaluados por el autor; posibles sesgos de representación según los trabajadores y condiciones del único día grabado.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las condiciones de Ultralytics si se usan sus utilidades (algunas versiones de la librería se distribuyen bajo AGPL-3.0).
- No es un modelo de lenguaje: no admite prompts de texto ni razonamiento; cualquier uso conversacional requeriría un sistema externo.
- No se documentan requisitos de hardware, cuantizaciones ni latencias, lo que dificulta planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/akmalmanggala/pdu-apd-detection-yolo11
- Ultralytics (librería y documentación): https://github.com/ultralytics/ultralytics
- Documentación YOLO11: https://docs.ultralytics.com/models/yolo11/
