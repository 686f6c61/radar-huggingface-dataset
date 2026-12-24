# MohamedAbdallah/MS-Yolo26-Sem

## Resumen
MS-YOLO26-Sem es una adaptacion de YOLO26 a cinco canales espectrales (`[R, G, B, RE, NIR]`) para segmentacion semantica de cultivos y malas hierbas en imagenes de drones (UAV). Lo desarrollan Mohamed Abdallah Salem y Ahmed Harb Rabia, y acompana al articulo publicado en MDPI *AI* (2026, vol. 7, num. 12, articulo 537). El objetivo es resolver la separacion pixel a pixel entre suelo, cultivo y mala hierba en agricultura de precision, un problema donde el RGB de tres canales pierde informacion discriminativa que si aportan las bandas red-edge (RE) y near-infrared (NIR).

El modelo es un segmentador denso de 6,50 M de parametros con backbone y cabeza YOLO26, y una latencia extremo a extremo de 3,60 ms (RGB) y 3,74 ms (MS5) segun la tabla del autor. Sobre el conjunto oficial WeedsGalore con cinco semillas emparejadas obtiene un mIoU de 0,6918 ± 0,0132 en configuracion de cinco bandas, ligeramente por encima de la variante RGB (0,6718 ± 0,0104). Su interes practico radica en la combinacion de coste computacional muy bajo (apto para volar a bordo de UAV) y un paquete reproducible con 25 checkpoints, manifiesto de hashes SHA-256 y scripts de evaluacion de codigo abierto bajo licencia MIT.

La relevancia es limitada a su nicho: no es un modelo generalista, sino un componente especializado en teledeteccion agricola, con etiquetas de tres clases (`0` = fondo, `1` = cultivo, `2` = mala hierba) y resolucion de trabajo de 600 x 600 rellenada a 608 x 608.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 adaptado a segmentacion semantica (variante `yolo26s-sem`) con 5 canales de entrada |
| Parametros totales | 6,50 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); entrada 600 x 600 rellenada a 608 x 608 |
| Tipos de cuantizacion | No disponible (se distribuyen checkpoints en PyTorch `.pt`) |
| Idiomas soportados | No aplica; etiquetas semanticas: 0 = fondo, 1 = cultivo, 2 = mala hierba |
| Licencia | MIT (codigo y pesos); el dataset WeedsGalore tiene licencia propia |
| Formato de pesos | PyTorch `.pt` dentro de `MS_YOLO26_Sem_Drive_Checkpoints_Package.zip` (1,3 GB) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint base Ultralytics `yolo26s-sem.pt` (preentrenado en Cityscapes con 19 clases, SHA-256 `bc3e2152329831303de83e1af91d4b57d547e8794de8bb6edb1f2a622d1d5435`) y lo adapta a un primer nivel de entrada de cinco canales, con orden de bandas `[R, G, B, RE, NIR]` frente a `[R, G, B]` en la variante RGB. La tarea se reformula como segmentacion semantica densa sobre tres clases en vez de las 19 de Cityscapes. El trabajo incluye comparaciones espectrales controladas y evaluacion con cinco semillas emparejadas en cinco configuraciones oficiales: `Official-RGB-Sem`, `Official-MS5-Sem`, `Official-MS5-Instance`, `Official-MS5-SegFormer` y `Official-MS5-DeepLab`.

El entrenamiento se desarrolla sobre WeedsGalore y se valida de forma externa con evaluacion zero-shot sobre el conjunto Maize2024 (Zenodo 22275502). La model card no detalla el numero de tokens ni de imagenes de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de ajuste preferencial tipo RLHF/DPO (no aplicables a un segmentador de este tipo). Tampoco se documentan innovaciones tecnicas adicionales aparte de la extension a cinco bandas y el protocolo de replicacion reproducible con manifiesto de hashes y scripts.

## Capacidades
- Segmentacion semantica densa pixel a pixel con tres clases: fondo, cultivo y mala hierba.
- Procesamiento de imagenes multiespectrales de cinco bandas (`[R, G, B, RE, NIR]`) y de tres bandas (RGB).
- Mapeo cultivo-mala hierba (crop-weed mapping) en imagenes aereas de UAV.
- Generalizacion zero-shot a un dominio externo (Maize2024) en evaluacion documentada.
- Inferencia rapida de extremo a extremo (3,60-3,74 ms), adecuada para procesamiento a bordo.
- No dispone de tool calling, modo razonamiento, capacidades de agente, audio ni generacion de texto.
- El paquete incluye 25 checkpoints entrenados en los splits oficiales para reproducir la comparativa completa.

## Casos de uso
- Deteccion y cuantificacion de malas hierbas en parcelas de maiz: la salida de segmentacion a tres clases permite calcular la superficie ocupada por mala hierba por parcela y priorizar intervenciones, aprovechando la discriminacion espectral de las bandas RE y NIR frente a RGB.
- Agricultura de precision con drones: con 3,74 ms de latencia (MS5) y 6,50 M de parametros, el modelo puede incorporarse a pipelines de vuelo o procesarse en lotes posteriores para generar mapas de prescripcion de herbicida.
- Monitorizacion multitemporal de cultivos: la evaluacion temporal date-held-out documentada en el material permite estimar la evolucion de la cobertura de cultivo y mala hierba entre fechas de vuelo.
- Investigacion metodologica en teledeteccion: los 25 checkpoints y el manifiesto `checkpoint_manifest.csv` con mIoU de validacion/test y hashes SHA-256 sirven de linea base reproducible para comparar nuevos segmentadores.
- Validacion de modelos mediante evaluacion zero-shot: el protocolo con Maize2024 permite comprobar la transferibilidad del modelo a un campo distinto sin reentrenamiento antes de evaluar su despliegue.
- Generacion de mascaras de referencia para etiquetado asistido: la salida a tres clases y la velocidad de inferencia hacen viable preetiquetar imagenes nuevas antes de una revision humana.
- Integracion en sistemas de gestion de explotaciones: la salida de mascaras `600 x 600` puede agregarse por escena (via `scene-id` en `scripts/infer.py`) para informes de estado de parcela.

## Benchmarks y rendimiento
Resultados sobre el split oficial de WeedsGalore con `N = 5` semillas emparejadas, segun la tabla publicada por el autor:

| Configuracion | Entrada | Parametros | mIoU (media ± SD) | Crop IoU | Weed IoU | Latencia E2E (ms) |
|---|---|---|---:|---:|---:|---:|
| `YOLO26s-Sem` | RGB (3 ch) | 6,50 M | 0,6718 ± 0,0104 | 0,6719 ± 0,0101 | 0,6717 ± 0,0122 | 3,60 |
| `YOLO26s-Sem` | MS5 (5 ch) | 6,50 M | 0,6918 ± 0,0132 | 0,6895 ± 0,0188 | 0,6942 ± 0,0082 | 3,74 |
| `SegFormer-B0` | MS5 (5 ch) | 3,72 M | 0,7088 ± 0,0054 | 0,6896 ± 0,0135 | 0,7280 ± 0,0038 | 5,25 |
| `DeepLabV3+` | MS5 (5 ch) | 40,35 M | 0,7546 ± 0,0041 | 0,7561 ± 0,0063 | 0,7531 ± 0,0029 | 8,29 |

Datos adicionales: el modelo tambien se evalua en zero-shot sobre Maize2024, aunque la model card no publica cifras de esa validacion. Los resultados completos por semilla y por checkpoint estan en `checkpoint_manifest.csv` dentro del repositorio.

## Requisitos de hardware
- VRAM estimada para inferencia: no se publica cifra; con 6,50 M de parametros en precision completa el peso de los pesos ronda los 26 MB en fp32, por lo que el consumo dominante sera el de las activaciones de la imagen de 608 x 608, muy bajo.
- GPU recomendadas: no se especifican; la latencia de 3,60-3,74 ms sugiri a una GPU de consumo o una GPU NVIDIA de datacenter/T4/RTX serie 40, pero el entorno exacto de medicion no se documenta.
- Cabe en GPU de consumo: si, con probabilidad muy alta dado el tamano de 6,50 M de parametros y la latencia reportada, aunque no se indica el hardware concreto usado para medirla.
- Opciones de despliegue: PyTorch con los scripts `scripts/evaluate.py` e `scripts/infer.py`, entorno conda definido en `environment.yml`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO, llama.cpp ni Ollama (no aplicable a un segmentador).
- Latencia y throughput: latencia extremo a extremo de 3,60 ms (RGB) y 3,74 ms (MS5); throughput no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Entrada | mIoU (MS5) | Latencia E2E | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| `MS-YOLO26-Sem` (este) | 6,50 M | RGB / MS5 | 0,6918 ± 0,0132 | 3,74 ms | MIT | Pesos y codigo abiertos |
| `SegFormer-B0` (MS5) | 3,72 M | MS5 | 0,7088 ± 0,0054 | 5,25 ms | Su propia licencia (NVIDIA) | Pesos base publicos; checkpoints MS5 en el paquete |
| `DeepLabV3+` (MS5) | 40,35 M | MS5 | 0,7546 ± 0,0041 | 8,29 ms | Su propia licencia | Checkpoints en el paquete |
| `YOLO26s-Sem` RGB | 6,50 M | RGB | 0,6718 ± 0,0104 | 3,60 ms | MIT | Pesos en el paquete |

En precision, DeepLabV3+ supera a MS-YOLO26-Sem en 6,3 puntos de mIoU a costa de 6,2 veces mas parametros y 2,2 veces mas latencia. SegFormer-B0 obtiene 1,7 puntos mas de mIoU con menos parametros, pero con un 40 % mas de latencia. La ventaja de MS-YOLO26-Sem es la latencia minima con un presupuesto de parametros moderado.

## Limitaciones y advertencias
- Dominio muy restringido: solo tres clases semanticas (fondo, cultivo, mala hierba) y un tipo de escena (imagery aerea de UAV en parcelas de maiz); no es transferible a vision general sin reentrenamiento.
- Entrada a 608 x 608 tras relleno desde 600 x 600; imagenes de otra resolucion exigen redimensionado y los objetos pequenos pueden perder detalle.
- Precisión inferior a alternativas mas pesadas: mIoU 0,6918 frente a 0,7546 de DeepLabV3+ en el mismo dato de entrada.
- Dependencia del paquete de referencia: requiere clonar el repositorio GitHub y descargar el zip de 1,3 GB; no hay instrucciones para exportar a formatos de despliegue ligeros como ONNX u OpenVINO.
- Licencia MIT clara para pesos y codigo, pero el dataset WeedsGalore tiene su propia licencia; conviene revisarla antes de uso comercial sobre datos derivados.
- Sin informacion sobre sesgos: se desconoce el rendimiento por region geografica, variedad de cultivo, tipo de sensor o condiciones de iluminacion fuera del conjunto de evaluacion.
- Riesgo de alucinacion en el sentido clasico no aplica, pero si la confusion entre cultivo y mala hierba, con SD de 0,0188 en Crop IoU y 0,0082 en Weed IoU: la varianza entre semillas es baja, aunque la IoU absoluta (~0,69) deja un margen de error considerable para aplicaciones agronomicas.
- La validacion zero-shot en Maize2024 no publica cifras en la model card, por lo que no hay evidencia cuantitativa de generalizacion fuera de WeedsGalore.
- Sin datos de cuantizacion, exportaciones ni hardware de referencia, no se puede garantizar reproduccion de las latencias fuera de un entorno similar.

## Enlaces
- Hugging Face: https://huggingface.co/MohamedAbdallah/MS-Yolo26-Sem
- Articulo MDPI: https://www.mdpi.com/2673-2688/7/12/537
- DOI: https://doi.org/10.3390/ai7120537
- Repositorio GitHub: https://github.com/rabia-lab/MS-YOLO26-Sem
- Paquete de checkpoints: https://huggingface.co/MohamedAbdallah/MS-Yolo26-Sem/blob/main/MS_YOLO26_Sem_Drive_Checkpoints_Package.zip
- Dataset de validacion externa Maize2024: https://zenodo.org/records/22275502
- Manifiesto de checkpoints: https://huggingface.co/MohamedAbdallah/MS-Yolo26-Sem/blob/main/checkpoint_manifest.csv
