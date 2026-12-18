# berkimren/goat-icaerus-yolo26s-1280-v1

## Resumen

`goat-icaerus-yolo26s-1280-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado especificamente para detectar ganado caprino y pequenos rumiantes en imagenes capturadas por drones. Lo publica el usuario `berkimren` en Hugging Face, y deriva de pesos preentrenados en COCO ajustados durante 200 epocas a resolucion de 1280 pixeles sobre el conjunto de datos ICAERUS (imagenes aereas de cabras y pequenos rumiantes, licencia CC BY 4.0).

El modelo resuelve un problema concreto de agricultura de precision y ganaderia extensiva: el recuento y localizacion automatizada de animales en pastos mediante UAV. Su relevancia radica en que aplica una arquitectura YOLO de ultima generacion (YOLO26S) a un dominio especializado con imagenes de dron, donde los objetos son pequenos, aparecen en alta densidad y con oclusion frecuente.

El modelo declara una unica clase detectada (`sheep`) y metricas de validacion de mAP@50 del 98,9 % y mAP@50-95 del 77,3 %. El autor advierte explicitamente de que los fotogramas provienen de solo 5 videos con particion aleatoria, por lo que los resultados sobre metraje nuevo seran previsiblemente inferiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector one-stage basado en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; compatible con exportacion a ONNX/TensorRT via Ultralytics, no confirmado por el autor) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia YOLO, en su variante YOLO26S (tamano "small"). El modelo parte de pesos preentrenados en COCO y se ajusta (fine-tuning) durante 200 epocas sobre el conjunto ICAERUS a una resolucion de entrada de 1280 x 1280 pixeles, empleando 1 GPU. No se especifica en la informacion disponible el numero de imagenes, el optimizador, la tasa de aprendizaje ni el esquema de aumento de datos.

El conjunto de datos ICAERUS contiene imagenes y anotaciones de cabras y pequenos rumiantes capturadas con dron, publicado en Zenodo con DOI 10.5281/zenodo.14929694 y licencia CC BY 4.0 (autores: Lebreton, Duval, Depuille, Nicolas y Helary, 2025). La particion empleada fue aleatoria 70/20/10 sobre fotogramas extraidos de 5 videos, un detalle que el propio autor senala como limitacion metodologica. El entrenamiento se preparo y ejecuto en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV/dron) de ganado caprino y pequenos rumiantes.
- Localizacion con cajas delimitadoras (bounding boxes) de una unica clase etiquetada como `sheep`.
- Inferencia a alta resolucion (1280 px), adecuada para objetos pequenos en escenas aereas.
- Procesamiento de imagen individual mediante la API de Ultralytics (`model.predict`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad texto-imagen.
- No dispone de soporte multilingue (no es un modelo de lenguaje).

## Casos de uso

- Recuento automatizado de ganado en pastos: procesar lotes de imagenes capturadas por dron para estimar el numero de cabras u ovinos en una parcela, usando la salida de cajas delimitadoras para contar instancias.
- Monitorizacion de rebanos en ganaderia extensiva: vuelos periodicos sobre dehesas o pastizales para detectar presencia y distribucion espacial del ganado sin desplazamiento fisico del ganadero.
- Gestion de pastoreo y carga ganadera: combinar las detecciones con la georreferenciacion de las imagenes para estimar densidad animal por zona y planificar rotaciones de pasto.
- Deteccion de animales dispersos o perdidos: analisis de imagenes aereas de amplias superficies para localizar individuos aislados del grupo, con la resolucion de 1280 px como ventaja para objetos pequenos.
- Integracion en pipelines de vision por computador agricola: el formato `best.pt` de Ultralytics permite encadenar el modelo con scripts de conteo, trazado de trayectorias entre fotogramas o exportacion a ONNX/TensorRT para despliegue en el borde.
- Investigacion en vision aerea: linea base (baseline) para experimentos de deteccion de pequenos rumiantes en imagenes de dron, con metricas de referencia publicadas por el autor.
- Prototipado en plataformas UAV: uso como punto de partida para sistemas de vigilancia ganadera embarcados, siempre que se respete la licencia AGPL-3.0 o se adquiera licencia enterprise de Ultralytics.

## Benchmarks y rendimiento

Resultados de validacion declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,98909 (98,9 %) |
| box mAP@50-95 | 0,77254 (77,3 %) |
| Precision | 96,3 % |
| Recall | 98,8 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| sheep | 98,9 % | 96,3 % | 98,8 % |

Conjunto de evaluacion: "Drone images and annotations of goats/small ruminants (ICAERUS)", tarea `object-detection`. El autor advierte de que los fotogramas proceden de 5 videos con particion aleatoria, por lo que pueden existir fotogramas casi duplicados en entrenamiento y validacion, y los resultados sobre metraje nuevo seran previsiblemente mas bajos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un detector YOLO de tamano "small" a 1280 px se espera un consumo moderado (del orden de 1-3 GB en FP16), pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizo en 1 GPU (modelo no indicado).
- Compatibilidad con GPU de consumo: previsiblemente si (gama RTX 30/40 o superior), aunque no confirmado.
- Opciones de despliegue: libreria Ultralytics (PyTorch), con posibilidad de exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics (no confirmado por el autor). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos. Como referencia de categoria, este modelo pertenece a la familia Ultralytics YOLO (variante small, 1280 px) especializada en deteccion de ganado en imagenes de dron; no se dispone de datos de otros detectores comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goat-icaerus-yolo26s-1280-v1 | no disponible | no aplica | mAP@50 98,9 %; mAP@50-95 77,3 % (validacion propia) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de sobreajuste por fuga de datos: los fotogramas provienen de solo 5 videos con particion aleatoria 70/20/10, por lo que fotogramas casi identicos pueden aparecer en entrenamiento y validacion. El rendimiento en grabaciones nuevas sera inferior al reportado.
- Una unica clase (`sheep`): el modelo no distingue especies (cabras, ovejas, etc.) pese a que el conjunto ICAERUS incluye cabras y pequenos rumiantes; las detecciones se etiquetan todas como `sheep`.
- Dominio muy restringido: entrenado exclusivamente con imagenes de dron del conjunto ICAERUS; no se garantiza su comportamiento con imagenes terrestres, otras altitudes, condiciones de iluminacion o especies distintas.
- Licencia AGPL-3.0 en los pesos (heredada de Ultralytics YOLO26): el uso comercial requiere una licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen atribucion a los autores del dataset.
- Sin datos publicados de sesgos demograficos ni de robustez frente a oclusion, movimiento o resolucion reducida.
- No se han publicado parametros totales, requisitos de hardware ni tiempos de inferencia, lo que dificulta la planificacion de despliegues en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/goat-icaerus-yolo26s-1280-v1
- Dataset ICAERUS (Zenodo): https://doi.org/10.5281/zenodo.14929694
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/goat-icaerus-yolo26s-1280-v1
- Ultralytics (libreria y licencia): https://github.com/ultralytics/ultralytics
