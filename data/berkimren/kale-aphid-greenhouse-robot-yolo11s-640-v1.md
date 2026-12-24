# berkimren/kale-aphid-greenhouse-robot-yolo11s-640-v1

## Resumen
`kale-aphid-greenhouse-robot-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, entrenado a 640 px para localizar zonas de infestacion de pulgon en plantas de col rizada (kale) capturadas con la camara de un robot en un invernadero. Lo publica el autor de Hugging Face `berkimren` como linea base reproducible sobre el conjunto de datos `berkimren/kale-aphid-greenhouse-robot-yolo`, con una unica clase (`aphid_infestation`).

El modelo resuelve una tarea de vision por computador muy acotada: detectar areas de colonia visible de pulgon en imagenes de alta resolucion (4056x3040 px) tomadas por un robot agricola, de modo que el sistema robotico pueda señalar plantas candidatas a inspeccion o tratamiento. Se entrenaron los pesos partiendo del checkpoint preentrenado en COCO de YOLO11S, durante un maximo de 100 epocas y en una sola GPU.

Es relevante ahora como referencia metodologica mas que como detector listo para produccion: los propios resultados declarados por el autor son bajos (mAP@50 del 20,2 % y mAP@50-95 del 5,2 %) y la model card advierte explicitamente de que debe tratarse como una linea base. Su valor esta en fijar un punto de partida transparente, con datos y metricas documentados, para futuras iteraciones de deteccion de plagas en agricultura robotizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, red de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a un detector de imagenes) |
| Licencia | AGPL-3.0 (pesos, por haber sido producidos con Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria `ultralytics`) |

## Arquitectura y entrenamiento
Se trata de un detector YOLO11 en su variante de tamano S, entrenado por Ultralytics con resolucion de entrada de 640 px y partiendo de pesos preentrenados en COCO. La tarea es de deteccion en una etapa con una sola clase (`aphid_infestation`), donde cada caja delimita un area de colonia visible y no un insecto individual.

El entrenamiento duro como maximo 100 epocas en una sola GPU. El conjunto de datos de origen contiene 84 imagenes de 4056x3040 px y 202 cajas, de las cuales 46 imagenes son negativos (sin infestacion). Todas las imagenes provienen de una misma sesion de captura y la particion se hizo por bloques contiguos de grabacion (59 / 12 / 13), con etiquetas generadas en una unica pasada sin verificacion independiente. No se documenta ningun tipo de optimizacion posterior como RLHF, DPO o destilado, ni augmentaciones especificas.

## Capacidades
- Deteccion de objetos en imagenes RGB con una unica clase: areas de infestacion de pulgon en col rizada de invernadero.
- Salida de cajas delimitadoras con puntuacion de confianza por deteccion, directamente sobre la API de Ultralytics.
- Inferencia a 640 px, compatible con la misma tuberia de entrenamiento y validacion de Ultralytics.
- Uso embebido en sistemas roboticos o de vision industrial mediante Python (`ultralytics`).
- No dispone de capacidades generativas, de razonamiento, de codigo ni multilingues; es un modelo puramente discriminativo de vision.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso
- Inspeccion robotica en invernadero: el modelo se ejecuta sobre el flujo de imagen de la camara del robot para señalar regiones donde hay una colonia visible de pulgon, de forma que el robot pueda priorizar plantas para revision o tratamiento.
- Filtrado previo de alertas en vigilancia de cultivos: aunque el mAP es bajo, puede utilizarse combinado con una revision humana y un umbral de confianza alto para descartar imagenes sin pulgon (hay 46 imagenes negativas en el entrenamiento, lo que ayuda a no disparar falsas alarmas excesivas).
- Linea base para desarrollo de investigacion en deteccion de plagas: permite comparar rapidamente mejoras (augmentaciones, mas datos, arquitecturas mayores) usando exactamente las mismas particiones y metricas.
- Automatizacion de protocolos de muestreo: integrado en un guion que escanea capturas periodicas del robot y genera registros de zonas sospechosas, que luego se verifican manualmente.
- Reentrenamiento con fine-tuning en nuevos invernaderos: los pesos sirven como dominio cercano para aplicar transferencia en fincas vecinas con pestes similares.
- Integracion en un pipeline de CI de vision: sirve para probar la cadena completa (`hf_hub_download` + `YOLO.predict` a 640 px) y validar la infraestructura antes de sustituir el modelo por uno con mejor rendimiento.

## Benchmarks y rendimiento
Datos declarados por el autor (`verified: false`) sobre el conjunto de validacion de `berkimren/kale-aphid-greenhouse-robot-yolo`:

| Metrica | Caja (box) |
|---|---|
| mAP@50 | 20,248 % (0,20248) |
| mAP@50-95 | 5,203 % (0,05203) |
| Precision | 36,1 % |
| Recall | 30,9 % |
| AP@50 clase `aphid_infestation` | 21,3 % |
| Precision clase `aphid_infestation` | 43,2 % |
| Recall clase `aphid_infestation` | 27,3 % |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estos valores de validacion del propio conjunto.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. Para un YOLO11S a 640 px, el rango habitual de inferencia en FP32/FP16 se sitúa entre 1 y 3 GB, aunque esta cifra no es un dato confirmado del autor.
- GPU recomendadas: no disponible en la model card; el entrenamiento se realizo en una sola GPU (modelo no especificado).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano de variante "S" es esperable que funcione en GPUs de consumo actuales, pero el autor no lo documenta.
- Opciones de despliegue: la referenciada es la libreria `ultralytics` desde Python (`YOLO(hf_hub_download(...)).predict(..., imgsz=640)`), con exportacion a formatos alternativos no documentada en la model card.
- Latencia y throughput: no disponibles.
- Plataforma de entrenamiento citada: EVREN (`https://evren.ssyz.org.tr/models/u9f8927a84422/serada-kara-lahanada-yaprak-biti-istilasi-tes-yolo11s`).

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano / contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kale-aphid-greenhouse-robot-yolo11s-640-v1 | YOLO11S, 640 px, 1 clase | Variante S; vision, sin contexto textual | mAP@50 20,2 %; mAP@50-95 5,2 % (autor, no verificado) | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| YOLO11S COCO preentrenado (Ultralytics) | YOLO11S | Variante S | Referencia generalista de la familia YOLO11, no comparable directamente en esta tarea | AGPL-3.0 / licencia enterprise | Ultralytics |
| Otras variantes YOLO11 (N, M, L, X) | YOLO11 en varios tamanos | Variante N a X | No se reportan resultados especificos para esta tarea | AGPL-3.0 / licencia enterprise | Ultralytics |

No se dispone de datos publicados de otros detectores de pulgon en col rizada de invernadero en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas especificas queda como "no disponible".

## Limitaciones y advertencias
- Rendimiento bajo: el propio autor califica el modelo como linea base y advierte de que los scores son reducidos (mAP@50 20,2 %, mAP@50-95 5,2 %, recall 30,9 %). No es un detector finalizado.
- Dataset muy pequeno: 84 imagenes y 202 cajas, con 46 imagenes negativas. Riesgo alto de sobreajuste.
- Procedencia unica: todas las imagenes proceden de una misma sesion de captura, con particion por bloques contiguos (59 / 12 / 13), lo que limita la generalizacion a otras condiciones de iluminacion, cultivos, camaras o invernaderos.
- Etiquetado en una sola pasada sin verificacion independiente; cada caja representa un area de colonia visible y no un insecto individual, por lo que las detecciones no deben interpretarse como conteos de insectos.
- Riesgo de falsos positivos y falsos negativos alto por el bajo recall; no conviene automatizar decisiones de tratamiento sin revision humana.
- Sesgos conocidos: no documentados; previsiblemente sesgado hacia las condiciones de iluminacion, angulos y variedad de col presentes en la sesion de captura.
- Idioma: no aplica (modelo de vision); las etiquetas de clase estan en ingles (`aphid_infestation`).
- Licencia: los pesos estan bajo AGPL-3.0 por haber sido producidos con Ultralytics YOLO, lo que implica obligaciones copyleft y que el uso comercial requiere, segun la model card, una licencia enterprise de Ultralytics. Los datos de entrenamiento estan bajo CC BY 4.0 y requieren atribucion a los autores del dataset.
- No se documentan requisitos de hardware, cuantizacion ni latencias, por lo que el despliegue en produccion debe evaluarse con mediciones propias.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/kale-aphid-greenhouse-robot-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/kale-aphid-greenhouse-robot-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.24084267
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/serada-kara-lahanada-yaprak-biti-istilasi-tes-yolo11s
