# berkimren/cijevi-gasplume-yolo26s-640-v1

## Resumen

`cijevi-gasplume-yolo26s-640-v1` es un detector de objetos basado en Ultralytics YOLO26S, en su variante "small", entrenado a 640 px durante 100 epocas sobre una unica GPU para detectar plumas de gas (nubes de burbujas) en tuberias submarinas. Lo publica el usuario de Hugging Face `berkimren` y esta pensado para inspeccion subacuatica: localizar fugas de gas en video o imagen capturada por ROV, AUV o camaras fijas de vigilancia de infraestructura.

El modelo se entrena desde pesos preentrenados en COCO y se ajusta sobre el conjunto de datos Cijevi, un corpus curado y anotado especificamente para deteccion de plumas de gas bajo el agua. La tarea es de deteccion de una sola clase (`leak`), con cajas delimitadoras sobre la nube de burbujas. La relevancia practica esta en que permite automatizar la revision de horas de grabacion de inspeccion submarina, algo que hasta ahora se hacia de forma manual.

La ficha es breve porque la informacion publicada es escasa: no se detallan parametros exactos, contexto (no aplica, es un detector visual) ni cuantizaciones. Los datos de rendimiento provienen de la validacion declarada por el autor sobre 258 imagenes, de las cuales solo 22 contienen pluma, por lo que las metricas tienen una incertidumbre alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, variante small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato PyTorch de Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics); exportable a otros formatos segun la libreria |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26 en su variante small, de una sola etapa, con backbone y cabeza de deteccion tipo YOLO. El entrenamiento parte de pesos preentrenados en COCO y se ajusta durante 100 epocas a resolucion de 640 px sobre una unica GPU. No se especifica la composicion exacta del backbone ni el numero de parametros en la informacion disponible.

El conjunto de datos es Cijevi (1.029 imagenes en total, 155 positivas con pluma), con particion realizada por `source_group` para evitar fuga de informacion entre entrenamiento y validacion: los grupos 3 y `katkrkl` se reservan para validacion (258 imagenes, 22 positivas) y el resto para entrenamiento (771 imagenes, 133 positivas), manteniendo 874 imagenes negativas como fondo. El dataset esta bajo licencia CC BY 4.0 y se referencia con DOI 10.5281/zenodo.25297680. No se menciona uso de tecnicas como RLHF, DPO ni aumentos de datos especificos.

## Capacidades

- Deteccion de objetos de una clase (`leak`): localiza la nube de burbujas que indica fuga de gas en imagenes submarinas.
- Inferencia a 640 px con la API de Ultralytics (`model.predict(..., imgsz=640)`).
- Salida con cajas delimitadoras y puntuaciones de confianza por deteccion.
- Capacidad de ejecutarse sobre imagenes individuales o flujos de video (el pipeline de Ultralytics lo soporta de forma estandar).
- No dispone de capacidad de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling.
- No dispone de soporte multilingue (no es un modelo de lenguaje).
- No dispone de modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Inspeccion de tuberias submarinas con ROV: el modelo procesa los fotogramas capturados por la camara del vehiculo y marca automaticamente las plumas de gas, reduciendo el tiempo de revision manual de horas de grabacion.
- Vigilancia continua de infraestructura subsea: integrado en un pipeline de captura de camaras fijas, genera alertas cuando se detecta una pluma con confianza superior a un umbral, permitiendo respuesta temprana ante fugas.
- Revision posterior de archivos de video: se ejecuta de forma offline sobre grabaciones historicas para catalogar episodios de fuga y construir un registro de eventos.
- Auditoria medioambiental: sirve para cuantificar la frecuencia y localizacion de emisiones en campanas de monitorizacion, aportando evidencia anotada con cajas y confianza.
- Mantenimiento predictivo de gasoductos: combinado con datos de presion y telemetria, ayuda a correlacionar detecciones visuales con anomalias operativas.
- Investigacion academica en vision submarina: sirve como linea base reproducible (pesos y particion documentados) para comparar nuevos detectores sobre el dataset Cijevi.
- Prototipado rapido en EVREN o entornos Ultralytics: al estar en formato `.pt` y cargarse con `YOLO(...)`, se integra en pocas lineas en cuadernos de experimentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de validacion de Cijevi (258 imagenes, 22 positivas), segun el `model-index` de la model card:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,89842 (89,8 %) |
| box mAP@50-95 | 0,62372 (62,4 %) |
| Precision | 94,4 % |
| Recall | 76,3 % |
| F1 | 80,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| leak | 89,4 % | 89,9 % | 72,7 % |

Nota del autor: solo hay 22 imagenes positivas en validacion, por lo que la incertidumbre de las metricas es alta y conviene revalidar en camaras y entornos distintos. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparaciones con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano "small" de YOLO26 y la resolucion de 640 px, es esperable que quepa en GPUs de consumo, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en una unica GPU, sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; por la categoria del modelo (YOLO small a 640 px) es plausible en RTX de gama media, pero no hay dato oficial.
- Opciones de despliegue: la libreria declarada es Ultralytics (`ultralytics`), con carga via `huggingface_hub.hf_hub_download` y `YOLO(...)`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni despliegues con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia cualitativa, la categoria de detectores de una etapa tipo YOLO small a 640 px suele incluir variantes de YOLOv8, YOLO11 y YOLO26 de Ultralytics, pero no hay datos de rendimiento de esas alternativas en la informacion proporcionada para establecer una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cijeva-gasplume-yolo26s-640-v1 | no disponible | no aplica | mAP@50 89,8 % / mAP@50-95 62,4 % (validacion Cijevi) | AGPL-3.0 | Hugging Face |
| Alternativas YOLO small (YOLOv8s, YOLO11s, YOLO26s genericos) | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |

## Limitaciones y advertencias

- Tamano de validacion muy reducido: solo 22 imagenes positivas, lo que implica alta incertidumbre en mAP, precision y recall. El propio autor recomienda revalidar en camaras y entornos distintos.
- Sesgo de dominio: entrenado exclusivamente con imagenes del dataset Cijevi; el rendimiento puede degradarse con otras camaras, condiciones de iluminacion, turbidez, tipos de gas o geometrias de tuberia no representadas.
- Riesgo de falsos positivos y negativos: con precision 94,4 % y recall 76,3 %, se esperan omisiones de plumas reales (especialmente tenues o pequenas) y detecciones espurias en fondos con particulas o burbujas no asociadas a fuga.
- Restricciones de licencia: los pesos estan bajo AGPL-3.0 por haberse producido con Ultralytics YOLO26; el uso comercial requiere una licencia Enterprise de Ultralytics. El dataset de entrenamiento es CC BY 4.0 y exige atribucion a los autores.
- Una sola clase (`leak`): no distingue tipos de fuga, tamanos ni severidad; cualquier otra categoria requiere reentrenamiento.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni razonamiento multi-paso.
- No se documentan cuantizaciones ni formatos exportados, por lo que el despliegue en edge o en hardware no NVIDIA requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/cijevi-gasplume-yolo26s-640-v1
- Dataset Cijevi (DOI): https://doi.org/10.5281/zenodo.25297680
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/cijevi-gasplume-yolo26s-640-v1
- Repositorio Ultralytics (libreria): https://github.com/ultralytics/ultralytics
