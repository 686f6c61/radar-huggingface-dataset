# berkimren/hagdavs-orthomosaic-vehicles-yolo26s-seg-640-v1

## Resumen
hagdavs-orthomosaic-vehicles-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado a una resolución de 640 píxeles para detectar y segmentar vehículos en ortomosaicos aéreos capturados con UAV. Lo publica el usuario berkimren en Hugging Face y deriva del flujo estándar de Ultralytics, partiendo de pesos preentrenados en COCO y entrenando hasta 100 épocas sobre una única GPU. Su propósito es resolver la identificación de tres clases específicas: coches, motocicletas y vehículos fantasma (artefactos semitransparentes o recortados que deja el proceso de stitching de ortomosaicos). La arquitectura es YOLO26S-SEG, un modelo compacto de la familia YOLO26 orientado a segmentación de instancias, con ventana de inferencia de 640×640 y salida de cajas y máscaras. Los resultados publicados muestran un rendimiento muy desigual por clase, con coches bien resueltos (92,4 % AP@50) y motocicletas muy deficientes (16,4 % AP@50), lo que condiciona su uso en producción. El modelo se distribuye bajo licencia AGPL-3.0 y está vinculado al dataset HAGDAVS, que contiene ortomosaicos de cuatro zonas de Colombia.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (segmentación de instancias) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, Ultralytics) |

## Arquitectura y entrenamiento
Se trata de un modelo YOLO26S-SEG de Ultralytics, una arquitectura de segmentación de instancias de la familia YOLO que produce simultáneamente cajas delimitadoras y máscaras por objeto. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta a 640 píxeles durante hasta 100 épocas sobre una sola GPU, sin que la model card detalle composición de batches, aumento de datos ni hiperparámetros de optimización.

El dataset empleado lo aloja el propio autor en Hugging Face (berkimren/hagdavs-orthomosaic-vehicles-yoloseg) y corresponde al dataset original HAGDAVS (DOI 10.5281/zenodo.6323712, licencia CC BY 4.0). Consta de 288 teselas de 1.024×1.024 píxeles procedentes de ortomosaicos UAV de cuatro zonas de Colombia, con un total de 2.794 polígonos: coche (1.786), motocicleta (493) y ghost_vehicle (515). De ellas, 32 teselas no contienen vehículos. Las teselas originales de 2.048 píxeles se dividieron en cuatro y las máscaras se convirtieron a polígonos. El reparto train/val/test es 200 / 43 / 45. Como limitación añadida, las partes de una misma tesela original permanecen juntas en un split, pero teselas vecinas pueden quedar en splits distintos, y algunos vehículos en contacto se fusionan en un único polígono. El entrenamiento se realizó en la plataforma EVREN.

## Capacidades
- Detección y segmentación de instancias de vehículos en los tres clases definidas: `car`, `ghost_vehicle` y `motorcycle`.
- Salida conjunta de cajas y máscaras por objeto en imágenes de ortomosaico aéreo de 640×640.
- Inferencia sobre imágenes aéreas o de UAV (ortomosaicos) mediante Ultralytics.
- Extracción de métricas por clase y por máscara/caja a partir del pipeline estándar de Ultralytics.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento ni capacidades multilingues o de audio.
- No hay evidencia de soporte más allá de lo que ofrece la librería `ultralytics` para tareas de segmentación.

## Casos de uso
- Inventario y conteo de vehículos en ortomosaicos UAV: el modelo detecta e identifica coches con buena precisión (92,4 % AP@50), lo que permite estimar ocupación de estacionamientos o calles en mosaicos aéreos siempre que la escena no contenga principalmente motocicletas.
- Cartografía de infraestructura vial y planificación urbana: puede usarse para extraer polígonos de vehículos sobre ortomosaicos y volcarlos a un SIG, facilitando análisis de densidad de tráfico en zonas fotografiadas.
- Monitorización en defensa y seguridad con drones: el modelo encaja en flujos de vigilancia de zona en los que se analizan ortomosaicos aéreos para localizar vehículos en superficie, dado que el autor etiqueta el modelo en el dominio `defense`.
- Detección de artefactos de stitching (vehículos fantasma): el modelo incorpora la clase `ghost_vehicle` específicamente para detectar siluetas semitransparentes que dejan los algoritmos de construcción de ortomosaicos, útil para control de calidad de mosaicos.
- Automatización de procesado de ortomosaicos en pipelines con Ultralytics: puede integrarse en scripts o servicios Python que descargan webhooks o tiles aéreos y generan máscaras y cajas por lotes.
- Análisis de presencia de motocicletas en zonas rurales: la clase `motorcycle` está soportada, aunque su rendimiento es muy bajo (16,4 % AP@50), lo que limita su uso a escenarios donde la captura sea limpia y el objetivo aislado.

## Benchmarks y rendimiento
Métricas declaradas por el autor en la model card, sobre el dataset HAGDAVS (3 clases):

| Métrica | Caja | Máscara |
|---|---|---|
| mAP@50 | 53,6 % | 55,3 % |
| mAP@50-95 | 35,7 % | 28,8 % |
| Precision | 52,7 % | 52,6 % |
| Recall | 56,3 % | 57,5 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| car | 92,4 % | 78,2 % | 93,9 % |
| ghost_vehicle | 49,1 % | 46,6 % | 52,6 % |
| motorcycle | 16,4 % | 32,3 % | 20,7 % |

El model-index oficial solo registra dos métricas, ambas no verificadas: box mAP@50 = 0,53632 y box mAP@50-95 = 0,35712. El resto de cifras provienen de la tabla de la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra en la documentación; por ser un modelo YOLO26S, es esperable que se ejecute en GPUs consumer con pocos GB de VRAM, pero no se ofrece cifra oficial en la información disponible.
- GPU recomendadas: no especificadas; el entrenamiento se realizó en 1 GPU. Para inferencia se puede ejecutar en GPUs de rango consumer (por modelo compacto YOLO-S) o en GPUs de datacenter si se requiere procesado masivo de ortomosaicos, aunque el autor no publica benchmarks de latencia.
- Ajuste en GPU consumer: previsiblemente sí dado el tamaño del modelo S de YOLO26, pero no hay dato confirmado por el autor.
- Despliegue: la model card indica uso directo con la librería `ultralytics` cargando `best.pt` mediante `hf_hub_download`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (habituales en LLM, no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han publicado comparativas directas en la información disponible entre este modelo y otros de segmentación de instancias en ortomosaicos aéreos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hagdavs-orthomosaic-vehicles-yolo26s-seg-640-v1 | no disponible | no aplica | box mAP@50 53,6 % / mAP@50-95 35,7 % | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG base (COCO) | no disponible | no aplica | no disponible en la información | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otras alternativas de segmentación de vehículos en UAV | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Rendimiento muy pobre en la clase `motorcycle` (AP@50 = 16,4 %), lo que impide considerarla fiable en producción.
- La clase `ghost_vehicle` depende fuertemente del proceso de stitching del ortomosaico: su rendimiento es intermedio (49,1 % AP@50) y puede degradarse con otros pipelines de ortomosaico.
- El dataset contiene solo ortomosaicos de cuatro zonas de Colombia; la generalización a otras regiones, sensores o resoluciones está por demostrar.
- 32 de las 288 teselas no contienen vehículos, y algunos vehículos contiguos pueden estar fusionados en un mismo polígono, lo que impacta las métricas y la calidad del etiquetado.
- Teselas vecinas pueden aparecer en splits distintos, lo que introduce fuga de información entre train/val/test y puede inflar ligeramente las métricas.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere licencia Enterprise de Ultralytics. Es necesario citar el dataset HAGDAVS (Ballesteros et al., 2022, CC BY 4.0).
- Sesgos conocidos: no disponibles en la documentación; no hay análisis de sesgo por hora del día, sensor ni condiciones meteorológicas.
- Riesgo de falsos positivos en objetos alargados o manchas que el modelo confunda con vehículos, no cuantificado.
- Repo con 0 descargas y 0 likes en el momento de la ficha: modelo recién publicado, sin validación comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/hagdavs-orthomosaic-vehicles-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/hagdavs-orthomosaic-vehicles-yoloseg
- Dataset original (Zenodo, DOI): https://doi.org/10.5281/zenodo.6323712
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/iha-ortomozaiginde-arac-bolutleme-hagdavs-yolo26s-seg
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
