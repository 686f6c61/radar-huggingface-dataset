# bola23/trafficvision-plate-v5

## Resumen

TrafficVision V5 es un paquete de detección y verificación de matrículas de vehículos publicado por el autor bola23 (Bola Maged) en Hugging Face. El sistema sigue una estrategia de dos etapas: un detector YOLO26n localiza candidatos a matrícula dentro de recortes de vehículos y un clasificador MobileNetV3-Small puntúa cada recorte para descartar objetos visualmente parecidos, como parrillas o soportes vacíos. La OCR y el recuperador temporal se ejecutan fuera de este paquete, en la aplicación TrafficVision.

El repositorio incluye dos checkpoints (plate-detector-v4.pt y plate-verifier-v5.pt) más un fichero SHA256SUMS para verificar integridad. La relevancia del modelo radica en la combinación de detección ligera con un verificador de muy bajo coste computacional, lo que permite procesar vídeo de tráfico en entornos con recursos limitados. La licencia es mixta: AGPL-3.0 para el detector (sujeto a términos de Ultralytics) y CC BY 4.0 para las contribuciones del autor en el verificador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Two-stage: YOLO26n (detector) + MobileNetV3-Small (verificador) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (modelo de visión, sin idioma) |
| Licencia | Mixta: AGPL-3.0 (detector, términos Ultralytics) + CC BY 4.0 (verificador) |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

El pipeline consta de dos modelos independientes. El detector plate-detector-v4.pt es un YOLO26n con una única clase (matrícula), inferencia a 640 píxeles y un umbral de detección de 0.20. Propone cajas de matrícula dentro de vehículos previamente rastreados. El verificador plate-verifier-v5.pt es una MobileNetV3-Small con entrada RGB de 96×160 píxeles, normalización ImageNet y una cabeza lineal de dos clases que puntúa cada recorte para filtrar falsos positivos. La OCR se ejecuta por separado sobre los recortes aceptados de al menos 25 píxeles de ancho.

El detector reporta un mAP50–95 de 76.81% en un conjunto de 3,573 imágenes de prueba (frente a 74.26% en la ronda 1). El verificador retuvo 125 de 152 recortes positivos con umbral 0.50 (frente a 96/152 del piloto); bajando el umbral a 0.1380 retuvo 142 de 152. La card también cita resultados de los modelos auxiliares del pipeline completo: RF-DETR Medium (62.7% mAP50–95 sobre 7,114 imágenes, +7.4 pp sobre línea base COCO) y CCT-S (80.1% exact match, 4.0 pp más). No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens ni el uso de técnicas de refuerzo como RLHF o DPO.

## Capacidades

- Detección de matrículas en recortes de vehículos con YOLO26n a 640 px y umbral 0.20.
- Verificación binaria (matrícula / no matrícula) de recortes con MobileNetV3-Small a 96×160 RGB.
- Filtrado de falsos positivos visualmente parecidos: parrillas, soportes vacíos.
- Puntuación de confianza por recorte para decidir qué pasa a OCR (≥25 px de ancho).
- Integración con recall temporal: el pipeline completo recupera detecciones inciertas usando fotogramas adyacentes e IDs de track.
- Verificación de integridad de pesos mediante SHA256SUMS.
- Modo de inferencia con GPU (`--device cuda:0`) o CPU.
- Sin capacidades de texto, tool calling, agentes ni multilingües (es un modelo puramente visual).

## Casos de uso

- Control de acceso en aparcamientos: el detector localiza matrículas en fotogramas de entrada y el verificador descarta falsos positivos antes de pasar el recorte a OCR, con umbral ajustable según la tasa de falsos positivos tolerada.
- Analítica de tráfico urbano: procesar vídeo de cámaras fijas para contar vehículos y extraer matrículas combinando este paquete con OCR y el tracker de TrafficVision.
- Sistemas de peaje o telepeaje: detectar y verificar matrículas en flujo continuo con hardware modesto gracias a la ligereza de YOLO26n y MobileNetV3-Small.
- Auditoría de infracciones en vía pública: combinar detección de matrícula con el detector de vehículos (RF-DETR) del proyecto principal para registrar eventos.
- Prototipado en borde (edge): desplegar el par detección + verificación en dispositivos con GPU consumer o incluso CPU para demos y pruebas de concepto.
- Canalización de OCR selectivo: usar el verificador con umbral calibrado (0.50 o 0.1380) para reducir el número de recortes enviados a OCR y abaratar el coste de inferencia.
- Recuperación temporal en vídeo: aprovechar los IDs de track y los fotogramas adyacentes del pipeline TrafficVision para reducir cambios de decisión (el autor reporta reducción de 54 a 44 en replay de un minuto).

## Benchmarks y rendimiento

| Modelo y métrica | Línea base | Adaptado | Cambio | Conjunto de prueba |
|---|---:|---:|---:|---|
| RF-DETR Medium · mAP50–95 (5 clases) | 55.3% (COCO) | 62.7% | +7.4 pp | 7,114 imágenes |
| YOLO26n · mAP50–95 (matrícula) | 74.26% (ronda 1) | 76.81% (V4) | +2.55 pp | 3,573 imágenes |
| MobileNetV3-Small · positivos retenidos @0.50 | 96/152 (piloto) | 125/152 (V5) | +29 recortes | 152 recortes positivos |
| CCT-S · exact match | 76.1% (v2 original) | 80.1% (blend) | +4.0 pp | 841 recortes de 270 matrículas |

Replay temporal de un minuto: el filtro temporal aceptó 3,310 de 5,178 propuestas; la recuperación subió a 3,393 y redujo los cambios de decisión de 54 a 44. No hay etiquetas exhaustivas para estimar precisión en ese replay.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; por el tamaño de los modelos (YOLO26n y MobileNetV3-Small) se trata de un paquete muy ligero, apto para GPU consumer e incluso CPU.
- GPU recomendadas: no especificadas en la información; el único ejemplo de uso emplea `cuda:0`, es decir, una GPU discreta.
- Compatibilidad con consumer GPU: muy alta por el tamaño de los modelos (no requiere A100/H100).
- Opciones de despliegue: el autor distribuye código de inferencia desde el repositorio TrafficVision-AI (`scripts/annotate_traffic_v5.py`) y una imagen Docker (`bmaged23/trafficvision`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión de este tipo).
- Latencia y throughput: no disponibles. Sí se reporta el conteo de propuestas procesadas en el replay temporal (5,178 propuestas en un minuto de vídeo).

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficVision V5 (detector + verificador) | YOLO26n + MobileNetV3-Small | 640 px (detector), 96×160 (verificador) | 76.81% mAP50–95 (detector) | Mixta: AGPL-3.0 + CC BY 4.0 | Hugging Face (bola23/trafficvision-plate-v5) |
| RF-DETR Medium (usado en el pipeline completo) | Transformer de detección | No disponible | 62.7% mAP50–95 (5 clases) | No disponible | Proyecto TrafficVision-AI |
| CCT-S (lector OCR del pipeline) | No disponible | Recortes de matrícula | 80.1% exact match | No disponible | Proyecto TrafficVision-AI |

Nota: RF-DETR y CCT-S se mencionan en la card como componentes auxiliares del pipeline completo, no como sustitutos directos del detector+verificador publicado aquí.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la información disponible; el rendimiento puede degradarse con matrículas mal iluminadas, parcialmente ocluidas o muy pequeñas (el OCR exige recortes de ≥25 px de ancho).
- Riesgo de alucinación/falso positivo: el verificador tiene una tasa explícitamente no cuantificada; la card advierte que los conteos de positivos retenidos no miden falsos positivos ni precisión end-to-end.
- Licencia: mixta (AGPL-3.0 para el detector bajo términos de Ultralytics; CC BY 4.0 para el verificador). Revisar cada permiso antes de redistribuir; el uso comercial del detector está condicionado a la AGPL-3.0 y a los términos de Ultralytics.
- Restricciones de redistribución: las imágenes de entrenamiento y los componentes de terceros conservan sus propios términos y no están cubiertos por la licencia del autor.
- Dependencia del pipeline completo: el paquete publicado solo cubre detección y verificación; la OCR, el recuperador temporal y el detector de vehículos (RF-DETR) son descargas separadas del proyecto TrafficVision.
- Seguridad: la card recomienda verificar los checkpoints con `sha256sum -c SHA256SUMS` antes de cargarlos, dado que son ficheros PyTorch.
- Revisión: el repositorio se creó el 29 de diciembre de 2026 y tiene 62 descargas y 1 like; no hay evidencia de adopción amplia.

## Enlaces

- Hugging Face: https://huggingface.co/bola23/trafficvision-plate-v5
- Repositorio GitHub: https://github.com/bmaged23/TrafficVision-AI
- Imagen Docker: https://hub.docker.com/r/bmaged23/trafficvision
- Tablas de evaluación: https://github.com/bmaged23/TrafficVision-AI/blob/master/docs/evaluation/README.md
- Peso del detector: https://huggingface.co/bola23/yolo26n-plate-detection
- Peso del verificador: https://huggingface.co/bola23/mobilenetv3-small-plate-verification
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Términos de Ultralytics: https://www.ultralytics.com/license
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Fichero de licencia del repo: https://huggingface.co/bola23/trafficvision-plate-v5/blob/main/LICENSE.md
- Árbol de ficheros: https://huggingface.co/bola23/trafficvision-plate-v5/tree/main
