# AdithyaSNair/sar-flood-mapper

## Resumen

SAR Flood Mapper es un conjunto de dos modelos de segmentación de agua (uno para radar Sentinel-1 y otro para imagen óptica Sentinel-2) que marcan píxeles de agua en imágenes satelitales. Lo desarrolla Adithya S Nair y se publica en Hugging Face bajo licencia MIT. Cada red es una U-Net de 6,7 M de parámetros con encoder MobileNetV3-Large, destilada a partir de un modelo profesor de 300 M de parámetros (Prithvi-EO-2.0 ajustado en Sen1Floods11), de modo que la inferencia cabe en un procesador convencional.

El problema que resuelve es la cartografía rápida de inundaciones con recursos limitados: el modelo de radar funciona a través de nubes y de noche, mientras que el modelo óptico aporta mayor precisión cuando el cielo está despejado. La combinación de ambos usa la imagen óptica donde la cobertura nubosa es baja y el radar en el resto. Los artefactos publicados son ONNX en INT8/FP16, con pesos completos en safetensors para reentrenamiento.

Se trata de un prototipo de investigación (el propio autor lo advierte) con el repositorio ocupando 0,1 GB. Su interés actual radica en demostrar que la destilación de conocimiento permite llevar un modelo geoespacial de 300 M a menos de 7 M de parámetros manteniendo, e incluso superando en varios escenarios, la precisión del profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder MobileNetV3-Large (segmentation-models-pytorch); dos redes independientes, radar y óptica |
| Parametros totales | 6,7 M por modelo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de segmentación por píxel; imágenes mayores de 512x512 se dividen en teselas automáticamente) |
| Tipos de cuantizacion | ONNX INT8 (radar), ONNX FP16 (óptica); pesos completos en safetensors |
| Idiomas soportados | No aplica al contenido; documentación en inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`student_int8.onnx`, `optical.onnx`, `student_features_int8.onnx` + `head.npz`) y safetensors en `pytorch/radar` y `pytorch/photo` |

Entradas y salidas relevantes:

| Aspecto | Radar (Sentinel-1) | Óptica (Sentinel-2) |
|---|---|---|
| Bandas de entrada | VV, VH en decibelios (float32); red interna recibe VV, VH, VV-VH | B02, B03, B04, B8A, B11, B12 y clase SCL (clases 0-11) |
| Tamaño de píxel | Aproximadamente 10 m | Misma rejilla que la imagen radar |
| Salida | Máscara de agua, probabilidad y mapa de incertidumbre (GeoTIFF) más CSV con superficie de agua en km² | Igual |
| Calibración | Convertir potencia lineal a dB: `dB = 10 * log10(valor)` | Reflectancia x 10000 sin desplazamiento de procesamiento |

## Arquitectura y entrenamiento

Ambos modelos emplean una U-Net compacta con encoder MobileNetV3-Large implementada sobre `segmentation-models-pytorch` (versión 0.6.0). La red radar recibe tres canales (VV, VH y la diferencia VV-VH) y la óptica seis canales de reflectancia y la banda de clasificación de escena SCL se usa para decidir la combinación. Cada red devuelve un logit por píxel; la probabilidad de agua se obtiene como `sigmoid(logit / T)` con temperatura T = 1,0347 (radar) o T = 0,8429 (óptica). El mapa de incertidumbre se calcula ejecutando la red radar sin su última capa (`student_features_int8.onnx` + `head.npz`).

El modelo radar se entrenó con 252 imágenes etiquetadas a mano de Sen1Floods11 más 1.000 imágenes etiquetadas por el profesor. El modelo óptico usa las mismas más imágenes de 16 inundaciones de 2021 a 2026, ninguna de ellas entre las 18 inundaciones de test. Bolivia se excluyó de las imágenes de entrenamiento de Sen1Floods11. La función de pérdida combina Dice y focal loss sobre las etiquetas manuales con destilación desde el profesor Prithvi-EO-2.0-300M-TL-Sen1Floods11. La normalización es por `(clip(x, p1, p99) - mean) / std` con estadísticos en `model/stats.json` (radar) y `model/stats_s2.json` (óptica).

Los pesos en `model/` difieren ligeramente de los de precisión completa: el radar INT8 obtiene 0,701 en test y 0,712 en Bolivia frente a 0,692 y 0,698 con los pesos FP, con desacuerdos del 12 % de píxeles en la imagen de Rufiji y de menos del 2 % en la mayoría del resto.

## Capacidades

- Segmentación binaria de agua por píxel en imágenes de teledetección (Sentinel-1 GRD/RTC y Sentinel-2 L2A).
- Fusión automática radar-óptica: el modelo óptico decide dónde está despejado el cielo y el radar cubre el resto.
- Funcionamiento a través de nubes y de noche con la rama radar.
- Procesamiento automático por teselas de imágenes mayores de 512x512 píxeles.
- Salida geoespacial: GeoTIFF con máscara, probabilidad y mapa de incertidumbre, más CSV con la superficie inundada en km².
- Inferencia sin PyTorch en el flujo de producción (solo ONNX y NumPy) y reentrenamiento en PyTorch con `smp.from_pretrained`.
- Ejemplos incluidos de un par radar-óptico (Rufiji, Tanzania, mayo de 2024).
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales más allá de la segmentación de imagen.

## Casos de uso

- Monitorización de inundaciones con cobertura nubosa: la rama radar segmenta agua a través de nubes y de noche, lo que permite actualizaciones en regiones tropicales donde la imagen óptica queda inservible durante días.
- Despliegue en hardware modesto: al ser ONNX INT8 de 6,9 MB y no requerir PyTorch, puede ejecutarse en servidores sin GPU o en entornos de borde, útil para organismos con infraestructura limitada.
- Análisis retrospectivo de eventos históricos: la salida CSV con área en km² permite construir series temporales de extensión de agua a partir de archivos Sentinel-1/2 ya descargados.
- Filtrado previo en pipelines de datos EO: usar el modelo óptico (13,4 MB, FP16) para etiquetar rápido grandes volúmenes de escenas y priorizar qué imágenes revisar manualmente.
- Evaluación de incertidumbre en cartografía: el mapa de incertidumbre derivado de la red sin su capa final señala píxeles dudosos (probabilidades entre 10 % y 90 %) para revisión humana.
- Investigación en destilación de modelos geoespaciales: los pesos safetensors y el código permiten reproducir el experimento profesor-alumno y adaptar el método a otras clases (por ejemplo, cultivos o deforestación).
- Punto de partida para ajuste fino local: `pytorch/radar` y `pytorch/photo` se cargan directamente en `segmentation-models-pytorch` para reentrenar con etiquetas propias de una región.

## Benchmarks y rendimiento

Métrica: Water IoU (más alto es mejor). El profesor ve solo la imagen óptica.

| Test | Radar solo | Radar + óptica | Profesor Prithvi (300 M) |
|---|---|---|---|
| Sen1Floods11 test, 90 imágenes, etiquetas expertas | 0,701 | 0,828 | 0,813 |
| Bolivia, 15 imágenes, inundación no usada en entrenamiento, etiquetas expertas | 0,712 | 0,768 | 0,677 |
| 18 inundaciones nuevas, 2022-2025, evaluadas una vez | 0,467 | 0,788 | 0,725 |

Notas del autor sobre la lectura de la tabla: los píxeles etiquetados de las dos primeras filas son casi todos libres de nubes, por lo que "radar + óptica" equivale en la práctica al modelo óptico; la referencia de las 18 inundaciones nuevas es un índice de agua calculado sobre la misma imagen óptica, no etiquetas expertas, lo que favorece al modelo óptico; y el radar solo es débil en inundaciones nuevas (0,467), de modo que con nube total cabe esperar agua no detectada.

## Requisitos de hardware

- VRAM estimada: no se publica un dato explícito; con 6,7 M de parámetros y modelos de 6,9 MB (radar INT8) y 13,4 MB (óptica FP16), el uso de memoria es muy inferior a los 100 MB de pesos, más la memoria de activaciones de las teselas de 512x512. No requiere GPU: el autor indica que funciona en un procesador convencional.
- GPU recomendadas: cualquiera con soporte de ejecución ONNX; no hay datos publicados de rendimiento por GPU específica (no disponible para A100, H100 o RTX 4090).
- GPU de consumo: cabe con holgura en cualquier GPU de consumo, e incluso en CPU.
- Opciones de despliegue: ejecución ONNX con el script `cli.py` o la librería `floodmap.py` incluida (sin PyTorch); PyTorch solo para ajuste fino con `segmentation-models-pytorch==0.6.0`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación de imagen).
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura de teselado automático sugiere que la latencia escala con el número de teselas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Water IoU (test Sen1Floods11) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAR Flood Mapper (radar) | 6,7 M | Segmentación de agua radar | 0,701 | MIT | Hugging Face, ONNX y safetensors |
| SAR Flood Mapper (radar + óptica) | 6,7 M x2 | Segmentación de agua fusionada | 0,828 | MIT | Hugging Face, ONNX y safetensors |
| Prithvi-EO-2.0-300M-TL-Sen1Floods11 | 300 M | Segmentación de agua (profesor) | 0,813 | No indicada en la información disponible | Hugging Face (ibm-nasa-geospatial) |

No se dispone en la fuente de otros modelos comparables de segmentación de inundaciones con el mismo formato de datos; la única alternativa documentada es el propio profesor Prithvi-EO-2.0, que necesita aproximadamente 45 veces más parámetros y solo ve imagen óptica.

## Limitaciones y advertencias

- El autor lo declara explícitamente como prototipo de investigación y prohíbe su uso para decisiones operativas de inundación, emergencias o seguros (el texto de la model card se corta en esta advertencia).
- Dunas de arena: el radar las confunde con agua; todas las escenas de dunas probadas (dos) quedaron casi enteras como agua. La imagen óptica clara corrige este error.
- Nieve y hielo: generan falsos positivos de agua con o sin imagen óptica (en dos escenas de montaña, 10 % y 21 % del terreno etiquetado como agua con foto).
- Calles inundadas y vegetación inundada: el radar las omite con frecuencia.
- Probabilidades entre 10 % y 90 % sobreconfiadas: deben interpretarse como "dudoso" y no como una probabilidad calibrada.
- Los mapas muestran toda el agua, ríos y lagos incluidos; para detectar inundación nueva es necesario comparar con un mapa de un día normal.
- El radar solo obtiene 0,467 de IoU en las 18 inundaciones nuevas: en condiciones de nubosidad total se esperan omisiones.
- Precisión distinta entre artefactos: los pesos INT8 en `model/` no coinciden exactamente con los FP (hasta un 12 % de píxeles discrepantes en una imagen concreta).
- La evaluación de las 18 inundaciones nuevas se hizo con un índice de agua derivado de la propia imagen óptica, no con etiquetas expertas, lo que introduce sesgo favorable al modelo óptico.
- Requiere preprocesado estricto: radar en decibelios (no potencia lineal), óptica con desplazamiento de procesamiento eliminado y normalización con los estadísticos incluidos.
- No se han documentado sesgos geográficos más allá de la exclusión de Bolivia del entrenamiento y del predominio de escenas de Sen1Floods11.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdithyaSNair/sar-flood-mapper
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/AdithyaSNair/sar-flood-mapper
- Código, paper y resultados: https://github.com/ADITHYASNAIR2021/sar-flood-mapper
- Modelo profesor: https://huggingface.co/ibm-nasa-geospatial/Prithvi-EO-2.0-300M-TL-Sen1Floods11
- Librería segmentation-models-pytorch: https://github.com/qubvel-org/segmentation_models.pytorch
- Referencia arXiv indicada en las etiquetas: arxiv:2412.02732
