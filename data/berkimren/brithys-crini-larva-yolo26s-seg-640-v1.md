# berkimren/brithys-crini-larva-yolo26s-seg-640-v1

## Resumen

`brithys-crini-larva-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, entrenado a 640 px durante 150 epocas sobre una unica GPU. Lo publica el usuario `berkimren` en Hugging Face y su proposito es detectar y segmentar larvas de la polilla *Brithys crini pancratii* sobre la flor de mar (kum zambagi) en dunas costeras. El modelo parte de pesos preentrenados en COCO y se ajusta sobre un conjunto de datos especifico de una sola clase.

El modelo resuelve un problema de monitorizacion ecologica: la identificacion automatica de orugas de esta especie en habitats de duna costera, con vistas a su uso en robots de suelo para seguimiento de poblaciones en areas de conservacion. Su relevancia actual radica en que demuestra un flujo completo de segmentacion de instancias aplicado a conservacion de insectos, con un rendimiento declarado de 0,820 de mAP@50 en cajas y 0,575 de mAP@50-95 en cajas sobre el conjunto de validacion.

Al tratarse de un modelo de vision de tamano pequeno (variante S de YOLO26), es ligero y adecuado para despliegue en dispositivos de borde, aunque su licencia AGPL-3.0 impone restricciones importantes para uso comercial sin licencia empresarial de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 x 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (formato Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO26S-SEG de Ultralytics, una red de una etapa para deteccion y segmentacion de instancias que predice simultaneamente cajas delimitadoras y mascaras por instancia. Se inicializa desde pesos preentrenados en COCO y se ajusta durante 150 epocas a resolucion de 640 px sobre una sola GPU en la plataforma EVREN. La variante S corresponde a la gama pequena de la familia YOLO26, pensada para un equilibrio entre precision y coste computacional.

El conjunto de entrenamiento es el *Brythis Crini Pancratii Instance Segmentation Dataset* (CC BY 4.0, DOI 10.5281/zenodo.17455971), con una particion de 1.944 imagenes de entrenamiento, 333 de validacion y 333 de prueba. Se incluyeron 567 imagenes vacias como negativos duros durante el entrenamiento, lo que ayuda a reducir falsos positivos en fondos sin orugas. La unica clase es `Brithys_crini`. Las imagenes fueron estiradas a 640 x 640 por la fuente del conjunto de datos. No se documenta en la informacion disponible el uso de tecnicas como RLHF, DPO o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Segmentacion de instancias de una sola clase: detecta y genera mascara por instancia de larvas de *Brithys crini pancratii*.
- Deteccion mediante cajas delimitadoras con precision y recall reportados.
- Inferencia a resolucion de 640 x 640 px.
- Entrenado con negativos duros (567 imagenes vacias) para reducir falsos positivos.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `model.predict(...)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de vision generativa ni de audio; es exclusivamente un modelo discriminativo de vision.

## Casos de uso

- Monitorizacion ecologica en dunas costeras: el modelo segmenta larvas de *Brithys crini* sobre flores de mar en imagenes capturadas en campo, permitiendo cuantificar presencia y densidad de orugas en parcelas de conservacion.
- Robotica de suelo para seguimiento de plagas: al ser un modelo S ligero a 640 px, puede embeberse en un robot terrestre que recorra areas protegidas y detecte orugas en tiempo real con una GPU de borde o incluso CPU.
- Inventario de biodiversidad asistido: procesar lotes de fotografias de campo para generar mascaras por instancia que alimenten bases de datos de seguimiento de poblaciones.
- Validacion de protocolos de muestreo: comparar detecciones automaticas con conteos manuales para estimar sesgos y esfuerzo de muestreo en estudios de conservacion.
- Filtrado de imagenes en trampas de camara o estaciones fijas: usar el modelo para descartar imagenes sin orugas (aprovechando los negativos duros del entrenamiento) antes de revision humana.
- Investigacion academica en vision aplicada a entomologia: servir como linea base reproducible (YOLO26S-SEG, 150 epocas, 640 px) para comparar con otros detectores o arquitecturas en el mismo conjunto de datos.
- Educacion y divulgacion: demostracion practica de segmentacion de instancias con Ultralytics en un caso real de conservacion, con codigo de uso directo con `huggingface_hub` y `ultralytics`.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion del *Brythis Crini Pancratii Instance Segmentation Dataset* (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 82,0 % (0,82026) | 81,2 % |
| mAP@50-95 | 57,5 % (0,57487) | 50,9 % |
| Precision | 88,8 % | 88,9 % |
| Recall | 72,1 % | 71,5 % |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Brithys_crini | 82,2 % | 85,4 % | 74,8 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser una variante S de YOLO26 a 640 px, el consumo es bajo y cabe en GPUs de consumo, aunque no se proporciona cifra concreta.
- GPU recomendadas: no se especifican en la informacion disponible; el entrenamiento se realizo en una sola GPU en la plataforma EVREN sin detallar el modelo.
- Cabe en GPU de consumo: si, por el tamano reducido de la variante S, aunque no se indica un modelo concreto.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) mediante `YOLO(...)` y `model.predict(...)`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia generica de la misma categoria, podrian considerarse otras variantes de la familia YOLO (por ejemplo, YOLOv8-seg o YOLO11-seg) y detectores de una etapa como RT-DETR, pero no se dispone de datos de rendimiento de esos modelos sobre este conjunto de datos para una comparacion rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brithys-crini-larva-yolo26s-seg-640-v1 | no disponible | 640 x 640 px | mAP@50 caja 82,0 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-seg | no disponible | variable | no disponible | AGPL-3.0 | Hugging Face / Ultralytics |
| RT-DETR | no disponible | variable | no disponible | variable | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena sobre un unico conjunto de datos y una sola clase (`Brithys_crini`); su generalizacion a otras especies, condiciones de iluminacion o camaras no esta evaluada.
- Riesgo de falsos positivos y negativos: el recall declarado es del 72,1 % en cajas y 71,5 % en mascaras, por lo que puede omitir una parte significativa de las larvas presentes.
- Limitacion de resolucion: las imagenes se estiraron a 640 x 640 por la fuente, lo que puede distorsionar la geometria original y afectar a la precision de las mascaras.
- Limitaciones de contexto o idioma: no aplica como modelo de vision; no procesa texto ni multiples idiomas.
- Restricciones de licencia: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0); el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del conjunto de datos.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); conviene revalidar en el dominio de despliegue antes de usarlo en sistemas criticos.
- Almacenamiento del repositorio: el tamano indicado es 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o que la medicion es incompleta; verificar la disponibilidad real de `best.pt` antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/brithys-crini-larva-yolo26s-seg-640-v1
- Conjunto de datos (DOI): https://doi.org/10.5281/zenodo.17455971
- Plataforma EVREN (ficha del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/brithys-crini-larva-yolo26s-seg-640-v1
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
