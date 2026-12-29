# berkimren/side-scan-sonar-boulders-yolo26s-seg-640-v1

## Resumen

El modelo `side-scan-sonar-boulders-yolo26s-seg-640-v1` es un detector y segmentador de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario berkimren para identificar rocas (boulders) y sus sombras en imagenes de sonar de barrido lateral (side-scan sonar). Resuelve un problema especifico de percepcion submarina: la deteccion y delineado automatico de obstaculos en el fondo marino a partir de imagenes acusticas de baja resolucion (chips de 128x128 px), una tarea relevante para cartografia del lecho marino, inspeccion de infraestructuras submarinas y aplicaciones de defensa.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU. La tarea se formula como segmentacion de instancias en tres clases: `boulder`, `shadow` y `boulder_with_shadow`, donde la tercera es la union de las dos primeras, por lo que las mascaras se solapan intencionadamente. Se distribuye como un unico fichero `best.pt` compatible con la libreria `ultralytics`, con licencia AGPL-3.0.

Es relevante ahora porque el autor publica el conjunto de datos y el punto de control como linea base reproducible para una tarea de nicho poco cubierta en modelos abiertos. Los resultados son moderados (mAP@50 de cajas del 65,0 % y de mascaras del 42,7 %), por lo que debe entenderse como un baseline sobre el que iterar mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector y segmentador de instancias de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de entrenamiento 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria `ultralytics`) |

## Arquitectura y entrenamiento

YOLO26S-SEG es un modelo de vision de una sola etapa que predice simultaneamente cajas delimitadoras y mascaras de instancia. Se inicializa desde pesos preentrenados en COCO y se ajusta con imagenes de 640 px durante un maximo de 100 epocas en una sola GPU, en la plataforma EVREN. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni metodos hibridos; la model card no aporta detalles sobre funcion de perdida, aumentos de datos o estrategia de optimizacion.

El conjunto de entrenamiento es el dataset publico `berkimren/side-scan-sonar-boulders-yoloseg`, con 1.845 chips de sonar de 128x128 px y 6.000 poligonos repartidos en tres clases (2.000 por clase: `boulder`, `shadow` y `boulder_with_shadow`). La particion de origen se respeta (1.478 / 183 / 184 para entrenamiento, validacion y prueba) y el autor indica que no se encontraron imagenes casi identicas entre particiones. Los datos se convirtieron desde formato COCO y, segun la model card, no contienen minas. El origen del dataset es el trabajo de Motylinski, Higham y Plater (2025), publicado en Zenodo con DOI 10.5281/zenodo.15167183 y licencia CC BY 4.0.

## Capacidades

- Segmentacion de instancias de rocas y sombras en imagenes de sonar de barrido lateral, con tres clases solapantes.
- Deteccion de cajas delimitadoras adicional a la mascara para cada instancia.
- Inferencia sobre imagenes individuales a 640 px mediante la API de `ultralytics` (`model.predict`).
- Compatible con el ecosistema Ultralytics (validacion, exportacion a formatos de despliegue de la libreria).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de vision general, audio ni otras modalidades fuera del sonar de barrido lateral para el que fue entrenado.

## Casos de uso

- Cartografia de obstaculos en el lecho marino: el modelo permite pre-anotar rocas y sombras en mosaicos de sonar de barrido lateral, reduciendo el trabajo manual de revision en estudios de habitat y navegacion.
- Inspeccion de infraestructuras submarinas: como filtro previo para localizar bloques o escombros cerca de cables y tuberias, senalando regiones candidatas para revision por un operador.
- Apoyo a la planificacion de rutas y dragados: deteccion automatica de rocas en levantamientos batimetricos para priorizar zonas de riesgo.
- Investigacion acustica reproducible: linea base para comparar nuevas arquitecturas o estrategias de aumento de datos sobre el mismo dataset publico.
- Aplicaciones de defensa y seguridad maritima: el autor etiqueta el modelo con la etiqueta "defense"; puede usarse como componente de un pipeline de analisis de fondo marino, siempre que se respete la licencia y se tenga en cuenta que el dataset no contiene minas.
- Docencia y prototipado en vision por computador: ejemplo practico de segmentacion de instancias en un dominio de baja resolucion y alta relacion senal-ruido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validacion del dataset `berkimren/side-scan-sonar-boulders-yoloseg` (3 clases). No estan verificados de forma independiente.

| Metrica | Cajas | Mascaras |
|---|---|---|
| mAP@50 | 65,0 % (0,65045) | 42,7 % |
| mAP@50-95 | 22,1 % (0,22126) | 14,5 % |
| Precision | 57,1 % | 35,9 % |
| Recall | 65,8 % | 44,8 % |

Desglose por clase (cajas, AP@50 / precision / recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| boulder_with_shadow | 72,6 % | 61,3 % | 74,4 % |
| shadow | 63,2 % | 54,2 % | 71,0 % |
| boulder | 58,6 % | 55,0 % | 54,0 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el tamano de la variante S de YOLO y la resolucion de entrada de 640 px, se espera que quepa en GPU de consumo, pero no hay mediciones publicadas en la model card.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU de la plataforma EVREN sin especificar modelo.
- GPU de consumo: previsiblemente compatible con tarjetas consumer recientes, sin datos confirmados por el autor.
- Opciones de despliegue: libreria `ultralytics` (carga via `hf_hub_download` y `YOLO`), con exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, entre otros) sujeta a la licencia AGPL-3.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados con resultados sobre este mismo dataset en la informacion disponible. Como referencia de categoria, YOLO26S-SEG es la variante pequena de la familia YOLO26 de Ultralytics, pero no hay datos publicados para contrastar rendimiento en sonar de barrido lateral.

| Modelo | Tarea | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| side-scan-sonar-boulders-yolo26s-seg-640-v1 | Segmentacion de instancias | no disponible | no aplica | mAP@50 cajas 65,0 % / mascaras 42,7 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO26-SEG generalistas | Segmentacion de instancias | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Otros modelos de segmentacion en sonar | Segmentacion | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados moderados: mAP@50-95 de mascaras del 14,5 % y precision de mascaras del 35,9 %, lo que indica mascaras poco precisas y una tasa apreciable de falsos positivos. No es apto para uso autonomo sin revision humana.
- Clases solapantes por diseno: `boulder_with_shadow` es la union de `boulder` y `shadow`, por lo que las mascaras se solapan y las metricas por clase no son independientes. Cualquier postproceso debe tenerlo en cuenta.
- Entrenado sobre chips de 128x128 px reescalados a 640 px: el modelo no ha visto imagenes de mayor resolucion y puede degradarse fuera de esa distribucion.
- Dominio muy especifico (sonar de barrido lateral): no se espera generalizacion a otros sensores, condiciones de agua o calidad de imagen distintos sin reentrenamiento.
- El dataset no contiene minas: no debe presentarse como un modelo de deteccion de artefactos explosivos.
- Sesgos: no se documentan analisis de sesgo por tipo de fondo, profundidad o region geografica.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/side-scan-sonar-boulders-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/side-scan-sonar-boulders-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.15167183
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/yan-taramali-sonarda-kaya-ve-golge-bolutleme-yolo26s-seg
