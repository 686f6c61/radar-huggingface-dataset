# carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge

## Resumen

VeriClaim es un checkpoint de segmentación de instancias basado en YOLO11n-seg (Ultralytics) especializado en la detección y segmentación de daños en vehículos. Lo desarrollan HANFAOUI Karim y KAFIF Imane (equipo `teamctb`) en el marco del HackShield Graduate Hackathon 2026, dentro del Data & AI Challenge. El modelo resuelve un problema concreto: identificar y delimitar siete tipos de daño sobre fotografías de vehículos (faros rotos, piezas faltantes, abolladuras, desgarros, perforaciones, arañazos de pintura y cristales rotos), devolviendo predicciones trazables a una región visible de la imagen para que un revisor humano pueda inspeccionarlas.

Se trata de un modelo de visión por computador, no de un modelo de lenguaje: no procesa texto ni mantiene conversaciones. Su relevancia práctica está en el contexto de peritaje automatizado de siniestros: un sistema como VeriClaim puede prefiltrar evidencias fotográficas y derivar los casos dudosos a revisión humana, reduciendo el trabajo manual en la tramitación de partes. El checkpoint es compacto (el repositorio ocupa 0,0 GB y se entrenó en una RTX 4070 Laptop con 8.188 MiB de VRAM), lo que lo hace desplegable en hardware de consumo.

La arquitectura es YOLO11n-seg, un detector-segmentador de una etapa con cabeza de instancia; el entrenamiento se hizo sobre el dataset VehiDE y se evaluó también con transferencia al dataset CarDD. La licencia es AGPL-3.0, un punto crítico para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-seg (Ultralytics), deteccion y segmentacion de instancias en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 416 x 416 en TorchScript y 608 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (export TorchScript verificado; no se documentan cuantizaciones INT8/FP16) |
| Idiomas soportados | no aplica (modelo de vision; las etiquetas de clase estan en vietnamita e ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `deployed.pt` (PyTorch/Ultralytics) y `deployed.torchscript` (TorchScript a 416 x 416) |

## Arquitectura y entrenamiento

El modelo es un YOLO11n-seg de Ultralytics, es decir, una red convolucional de deteccion en una sola etapa con rama de segmentacion de instancias que produce simultaneamente cajas y mascaras por objeto. La variante `n` (nano) es la mas pequena de la familia, lo que explica su reducido coste computacional y su capacidad de ejecutarse en GPU de portatil. El entrenamiento partio de una ejecucion previa de transferencia YOLO11n-seg y se reanudo con una pasada final de seis epocas cronometradas sobre 1.250 imagenes a 608 px, con AMP, batch 8, optimizador AdamW a 0,00045, paciencia 2 y ratio de mascara 2. La mitad del subconjunto de entrenamiento se reservo para imagenes con abolladuras o arañazos pequenos, una decision de muestreo dirigida a las clases mas dificiles.

Todos los datos de ajuste fino provienen de VehiDE (siete clases). La evaluacion de transferencia se hizo sobre CarDD, con cuatro clases mapeadas (arañazo, abolladura, cristal roto y faro roto). El autor documenta un audit de duplicados exactos y excluye una imagen de smoke-test de CarDD previamente inspeccionada de la comparacion held-out. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por tratarse de un modelo discriminativo de vision.

## Capacidades

- Deteccion de objetos (cajas) y segmentacion de instancias (mascaras) sobre imagenes de vehiculos.
- Clasificacion en siete clases de daño: faro roto (`be_den`), pieza faltante (`mat_bo_phan`), abolladura (`mop_lom`), desgarro (`rach`), perforacion (`thung`), arañazo de pintura (`tray_son`) y cristal roto (`vo_kinh`).
- Predicciones trazables a una region concreta de la imagen, aptas para inspeccion por un revisor.
- Export a TorchScript verificado a 416 x 416 para despliegue sin dependencia del runtime de Ultralytics.
- Inferencia por lotes mediante la API de Ultralytics (`predict`), con umbral de confianza configurable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking: es exclusivamente un modelo de vision.

## Casos de uso

- Preperitaje de siniestros de automocion: el modelo segmenta los daños visibles en la foto subida por el asegurado y devuelve mascaras y cajas que un gestor puede revisar; VeriClaim exige coincidencia visual con el tipo de daño declarado a 0,70 o superior antes de que la evidencia apoye una aprobacion automatica.
- Triaje de partes con revision humana como respaldo: las predicciones por debajo del umbral de visualizacion de 0,45 o sin acuerdo con el tipo declarado se derivan a revision manual, reduciendo la carga de casos claros.
- Verificacion de coherencia entre declaracion y evidencia fotografica: el sistema compara la clase detectada con la dañada declarada en el contrato y marca inconsistencias para inspeccion.
- Procesamiento por lotes de imagenes de flotas o talleres: al ser un checkpoint nano, permite clasificar y segmentar grandes volumenes de fotos en GPU de consumo (RTX 4070 Laptop, 8.188 MiB).
- Integracion en pipelines de tramitacion documental: el modelo se combina con OCR (Tesseract con sus paquetes de idioma) y busqueda contractual local, sin pesos adicionales, para automatizar la revision de expedientes.
- Despliegue en aplicaciones web o moviles de captura de daños: el export TorchScript a 416 x 416 permite inferencia ligera en entornos con recursos limitados.
- Investigacion y prototipado en segmentacion de daños: el checkpoint sirve como punto de partida para ajuste fino sobre otros datasets de daños vehiculares.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Box AP50 | Mask AP50 | Mask AP50-95 |
|---|---:|---:|---:|
| VehiDE validacion (2.322 imagenes limpias, siete clases) | 0,242 | 0,206 | 0,100 |
| CarDD test held-out (373 imagenes, cuatro clases mapeadas) | 0,429 | 0,410 | 0,244 |

Notas del autor: la superposicion con CarDD cubre arañazo, abolladura, cristal roto y faro roto; VehiDE aporto todas las imagenes de ajuste fino; la evaluacion de VehiDE incluye el slice de seleccion de checkpoint; se excluyo una imagen de smoke-test de CarDD previamente inspeccionada; las dos filas miden tareas distintas por usar taxonomias diferentes.

## Requisitos de hardware

- Entrenamiento realizado en una GeForce RTX 4070 Laptop GPU con 8.188 MiB de VRAM (batch 8, AMP, 608 px), lo que da una referencia directa del consumo en entrenamiento.
- Inferencia muy ligera por tratarse de la variante nano: cabe con holgura en cualquier GPU de consumo moderna (RTX 3060 en adelante) e incluso en CPU para volumenes moderados.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del checkpoint y la resolucion de entrada (416-608 px), el consumo es bajo y apto para GPUs de 4-8 GB.
- Opciones de despliegue: Ultralytics (`ultralytics==8.4.233`), TorchScript (`deployed.torchscript`), y exportaciones adicionales soportadas por Ultralytics (ONNX, TensorRT, OpenVINO) no verificadas en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriClaim (este modelo) | YOLO11n-seg especializado en daños | no disponible (nano) | imagen 416-608 px | AGPL-3.0 | Hugging Face |
| YOLO11n-seg generico (Ultralytics) | Segmentacion de instancias COCO | no disponible (nano) | imagen configurable | AGPL-3.0 | Ultralytics |
| YOLOv8n-seg (Ultralytics) | Segmentacion de instancias COCO | no disponible (nano) | imagen configurable | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en daños vehiculares en la informacion proporcionada.

## Limitaciones y advertencias

- Los arañazos finos y las abolladuras sutiles se pierden con frecuencia; el autor lo declara explicitamente como limitacion conocida.
- Los reflejos, el recorte, la iluminacion y los nuevos puntos de vista de camara pueden alterar las predicciones.
- El modelo se entreno solo con imagenes de VehiDE; la generalizacion a otros dominios (otras camaras, otros paises, otros tipos de vehiculo) no esta validada.
- Las metricas absolutas son modestas (Mask AP50 de 0,206 en VehiDE y 0,410 en CarDD), por lo que no es apto para aprobacion automatica sin revision humana.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red requiere liberar el codigo derivado o adquirir una licencia comercial de Ultralytics; revisar antes de produccion.
- Las etiquetas de clase estan en vietnamita, lo que exige un mapeo a la taxonomia propia en cada integracion.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos en la segmentacion; el sistema VeriClaim mitiga con umbral 0,45 de visualizacion y 0,70 de acuerdo con el tipo declarado, mas revision humana como respaldo.
- El repositorio no documenta sesgos demograficos ni de otro tipo; al ser un modelo de vision de daños, el sesgo relevante es de dominio (tipos de vehiculo y condiciones de captura del dataset de entrenamiento).

## Enlaces

- Hugging Face: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge
- Codigo fuente y evaluacion (rama `teamctb`): https://github.com/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/tree/teamctb
- Licencia de Ultralytics: https://www.ultralytics.com/license
- Dataset VehiDE (Kaggle): https://www.kaggle.com/datasets/hendrichscullen/vehide-dataset-automatic-vehicle-damage-detection
- Dataset CarDD: https://cardd-ustc.github.io/
- Pesos `deployed.pt`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.pt
- Export TorchScript `deployed.torchscript`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/deployed.torchscript
- Seleccion de checkpoint `model-selection.json`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/model-selection.json
- Evaluacion de vision `vision-evaluation.json`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/vision-evaluation.json
- Sumas de verificacion `SHA256SUMS.txt`: https://huggingface.co/carteeeltheboss/HackShield-Graduate-Hackathon-2026-Data-AI-Challenge/resolve/main/SHA256SUMS.txt
