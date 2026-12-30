# bola23/trafficvision-vehicle-rfdetr-medium

## Resumen

TrafficVision Vehicle RF-DETR Medium es un modelo de detección de objetos especializado en vehículos de carretera, desarrollado por el autor de Hugging Face bola23 (Bola Maged) como ajuste fino del modelo base Roboflow RF-DETR Medium. Detecta cinco clases concretas —bicycle, car, motorcycle, bus y truck, con IDs 0 a 4— sobre imágenes de tráfico de 960 píxeles de lado.

El modelo parte de RF-DETR Medium preentrenado en COCO (34,27 millones de parámetros) y se reentrena sobre una combinación balanceada por clases de BDD100K, COCO, MIO-TCD, nuImages, Objects365 y Open Images, con 74.480 imágenes de entrenamiento por época. El ajuste fino mejora el mAP50-95 de cinco clases en 7,4 puntos porcentuales (de 55,3 % a 62,7 %) respecto al modelo COCO y eleva el recall de vehículos en 13 puntos a confianza 0,25.

Es relevante ahora porque ofrece una alternativa lista para usar en tareas de conteo de tráfico, análisis de flujo vehicular y monitorización de carreteras con un transformer de detección (RF-DETR), sin necesidad de reentrenar desde cero. No obstante, la licencia de las contribuciones es CC BY 4.0 y el entrenamiento empleó fuentes con términos no comerciales, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer encoder-decoder con object queries) |
| Parámetros totales | 34,27 M |
| Parámetros activos | no procede (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada de 960 px) |
| Tipos de cuantización | no disponible (checkpoint PyTorch `.pth` sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | CC BY 4.0 (contribuciones del autor); código base Apache-2.0 |
| Formato de pesos | PyTorch (`.pth`, 137.399.259 bytes) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RF-DETR: un encoder extrae características visuales de la imagen de 960 px, el decoder refina consultas de objeto y finalmente predice puntuaciones de clase y cajas delimitadoras. La salida son cinco clases fijas en el orden bicycle (0), car (1), motorcycle (2), bus (3) y truck (4). El pesado final es `best_vehicle_rfdetr_medium.pth` con SHA-256 `432807dbb09ee2f161017fec56e7b67f00079b9b81125c71418e3ec334645df7`.

El entrenamiento usó una combinación balanceada por clases de BDD100K, COCO, MIO-TCD, nuImages, Objects365 y Open Images: 74.480 imágenes de entrenamiento por época, 3.876 de validación y 7.114 de test. Se entrenó el conjunto completo durante 4 épocas en dos GPU Tesla T4 en 8 horas y 29 minutos; el checkpoint guardado es el mejor por puntuación de validación (pesos EMA).

## Capacidades

- Detección de objetos en cinco clases: bicicleta, coche, motocicleta, autobús y camión.
- Localización con cajas delimitadoras (coordenadas `xyxy`), identificador de clase y puntuación de confianza.
- Inferencia sobre imágenes RGB de tráfico a resolución de 960 píxeles.
- Ajuste del umbral de confianza en inferencia para equilibrar recall y falsas alarmas.
- Sin soporte de texto, tool calling, agentes, visión generativa ni capacidades multilingües: es un detector puro de visión.

## Casos de uso

- Conteo de vehículos en carretera: procesar fotogramas con `RFDETR.from_checkpoint` y agregar las detecciones por clase obteniendo conteos de coches, camiones y autobuses para aforos.
- Monitorización de flujo en ciudad: analizar secuencias de cámaras de tráfico y, combinando detecciones entre fotogramas, estimar densidad y proporción de cada tipo de vehículo.
- Análisis de ocupación de carriles: las cajas `xyxy` permiten asociar cada vehículo a un carril mediante regiones de interés definidas con antelación.
- Investigación de movilidad: el conjunto balanceado de las cinco clases facilita estudios comparativos de mezcla vehicular en distintas vías o regiones.
- Detección de vehículos pesados: con los AP de bus (74,9 %) y camión (60,2 %) es adecuado para señalar tráfico pesado en vías con restricciones.
- Control de falsos positivos en producción: usando un umbral cercano a 0,60 se reduce las falsas alarmas a 533 con un recall del 56,4 %, útil cuando las alertas erróneas son costosas.
- Extracción automatizada de inventario vial a partir de imágenes aéreas o de archivo con soluciones CC BY 4.0.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 7.114 imágenes de test:

| RF-DETR Medium | mAP50-95 (5 clases) | Car AP | Bus AP | Truck AP |
|---|---:|---:|---:|---:|
| COCO preentrenado | 55,3 % | 43,9 % | 67,0 % | 53,9 % |
| Fine-tuned | 62,7 % | 53,6 % | 74,9 % | 60,2 % |

El autor indica que la métrica de vehículos fusionó coches, autobuses y camiones: a confianza 0,25 el recall de vehículos subió 13 puntos y las falsas alarmas pasaron de 15.552 a 18.197. La latencia en T4 con lote 1 pasó de 52,7 ms a 118,4 ms.

Puntos de funcionamiento sobre una evaluación independiente de 2.000 imágenes de BDD100K:

| Confianza | Recall | Falsas alarmas |
|---|---:|---:|
| 0,25 | 81,9 % | 10.909 |
| 0,4 | 72,0 % | 2.921 |
| 0,5 | 64,5 % | 1.295 |
| 0,6 (ejemplo) | 56,4 % | 533 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 34,27 M de parámetros y entrada de 960 px, el checkpoint `.pth` ocupa unos 137 MB y entra holgadamente en una GPU con 8-12 GB de VRAM.
- GPU recomendadas: los datos de latencia están medidos en Tesla T4 (118,4 ms por imagen, lote 1). No hay medidas publicadas en RTX 4090, A100 ni H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, aunque el autor no publica pruebas en tarjetas consumer.
- Opciones de despliegue: paquete `rfdetr==1.13.0` con `RFDETR.from_checkpoint`; descarga del checkpoint con `huggingface_hub` fijando la revisión `18776c6a2a73db4404f4c4efb70bb1169bdf1d35`. No se documentan exportaciones a ONNX, TensorRT ni GGUF.
- Latencia y throughput estimados: 118,4 ms por imagen en T4 a lote 1 según el autor; no hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrafficVision Vehicle RF-DETR Medium | 34,27 M | 960 px | mAP50-95 62,7 % (5 clases) | CC BY 4.0 (contribuciones) | Hugging Face |
| RF-DETR Medium (COCO, base) | 34,27 M | 960 px | mAP50-95 55,3 % (5 clases) | Apache-2.0 (código) | Roboflow / Hugging Face |
| Alternativas de detección de vehículos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: las contribuciones del autor son CC BY 4.0, con obligación de atribución y descripción de cambios; el código base de RF-DETR es Apache-2.0.
- Restricción comercial: el autor advierte de que el entrenamiento usó fuentes con términos no comerciales (nuImages, MIO-TCD). Es necesario verificar permisos antes de un uso comercial; las licencias grant solo cubren los derechos del autor y los datos de terceros mantienen sus propios términos.
- Falsos positivos: con umbral 0,25 las falsas alarmas aumentaron de 15.552 a 18.197 tras el ajuste fino; a 0,6 quedan en 533 pero el recall baja al 56,4 %.
- Solo cinco clases de vehículos: no detecta peatones, señales ni otros objetos viales, lo que limita su uso en escenarios de monitorización completos.
- Evaluación limitada: el rendimiento se comprobó sobre BDD100K y el test propio; no hay garantías de generalización a otras cámaras o climas sin validación previa.
- Sin cuantizaciones ni formatos ligeros publicados: requiere PyTorch y el paquete `rfdetr`, lo que puede dificultar despliegues en dispositivos de borde.
- Riesgo de detecciones condicionadas al umbral y al dominio: el autor recomienda validar sobre imágenes propias antes de producción.
- No disponible: sesgos conocidos no documentados, rendimiento multilingüe (sin texto) y benchmarks comparativos con otros detectores.

## Enlaces

- Hugging Face: https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium
- Archivos y versiones: https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium/tree/main
- Licencia (LICENSE.md): https://huggingface.co/bola23/trafficvision-vehicle-rfdetr-medium/blob/main/LICENSE.md
- Repositorio RF-DETR: https://github.com/roboflow/rf-detr
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- nuImages: https://www.nuscenes.org/nuimages
