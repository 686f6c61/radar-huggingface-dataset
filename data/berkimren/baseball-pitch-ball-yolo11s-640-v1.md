# berkimren/baseball-pitch-ball-yolo11s-640-v1

## Resumen

`baseball-pitch-ball-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario de Hugging Face berkimren, especializado en la localizacion de la pelota de beisbol en fotogramas de video de lanzamientos grabados con una unica camara. Resuelve un problema de deteccion de objetos pequenos en escenas deportivas, donde la pelota ocupa una fraccion muy reducida del encuadre y el movimiento rapido dificulta su seguimiento.

Se trata de un modelo de una sola clase (`ball`) entrenado a partir de pesos preentrenados en COCO durante hasta 100 epocas con imagenes de 640 px. El autor lo presenta explicitamente como una linea base (baseline) y no como un detector terminado: los resultados de validacion son bajos (mAP@50 del 34,9 %), lo que lo hace util como punto de partida reproducible para investigacion y experimentacion.

Su relevancia actual es acotada: no es un modelo de proposito general ni compite con los grandes modelos multimodales, pero sirve como referencia tecnica documentada para pipelines de vision por computador aplicados a la estimacion de velocidad de lanzamiento en beisbol, con dataset y metodo de entrenamiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, red convolucional de deteccion en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11S de Ultralytics, una red de deteccion en una etapa que predice cajas delimitadoras y clases en una sola pasada. Se inicializo con pesos preentrenados en COCO y se ajusto finamente durante hasta 100 epocas sobre imagenes de 640 px, en una unica GPU. La tarea es de deteccion de una sola clase (`ball`), orientada a objetos pequenos y en movimiento dentro de video.

Los datos de entrenamiento provienen del dataset `berkimren/baseball-pitch-ball-yolo` (CC BY 4.0), que contiene 608 fotogramas de 512x512 px con una caja por fotograma etiquetada como `ball`. La particion se realizo por secuencia (426 / 91 / 91), de modo que todos los fotogramas de una misma secuencia permanecen en un mismo split, evitando fuga de informacion entre entrenamiento y validacion. El entrenamiento se ejecuto en la plataforma EVREN. No se documentan tecnicas adicionales como RLHF, decodificacion especulativa ni aumentos de datos especificos en la informacion disponible.

## Capacidades

- Deteccion de objetos de una sola clase (`ball`) en imagenes y fotogramas de video.
- Deteccion de objetos pequenos en escenas deportivas de una unica camara.
- Inferencia sobre imagenes individuales mediante la API de Ultralytics (`model.predict`).
- Aplicacion a fotogramas de video para tareas de seguimiento y analisis de lanzamientos.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales.
- No soporta tool calling, function calling ni uso como agente.
- No dispone de soporte multilingue (modelo puramente visual).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Linea base de investigacion en deteccion de pelotas de beisbol: el modelo proporciona un punto de partida reproducible con metrica documentada (mAP@50 = 34,9 %) para comparar metodos posteriores de deteccion de objetos pequenos en video.
- Prototipado de estimacion de velocidad de lanzamiento: puede integrarse en un pipeline que detecte la pelota fotograma a fotograma y calcule su trayectoria para estimar la velocidad del lanzamiento, siempre completando con un seguimiento robusto dado el bajo recall.
- Analisis automatico de video amateur de entrenamiento: para grabaciones de una unica camara, el modelo localiza la pelota en fotogramas de 640 px, util en sesiones de practica donde no se dispone de infraestructura profesional.
- Filtrado y etiquetado asistido de nuevos dataset: las detecciones del modelo pueden servir como preetiquetado para revisar y corregir manualmente, acelerando la construccion de conjuntos de datos propios.
- Evaluacion comparativa de arquitecturas de deteccion en escenas deportivas: con la misma particion de datos y metodo de validacion, sirve de referencia frente a otros tamanos de YOLO11 (n, m, l) u otras familias.
- Demostraciones y material docente de vision por computador: ejemplo didactico de ajuste fino de YOLO11 con Ultralytics, descarga desde Hugging Face Hub e inferencia en codigo minimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (metrica sobre el dataset `berkimren/baseball-pitch-ball-yolo`, validacion, no verificados por terceros):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,34871 (34,9 %) |
| box mAP@50-95 | 0,13243 (13,2 %) |

Metricas adicionales de la model card:

| Metrica | Box |
|---|---|
| Precision | 50,0 % |
| Recall | 29,6 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| ball | 31,4 % | 47,0 % | 31,2 % |

No se han publicado resultados de benchmarks frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S (small) de YOLO11 y la resolucion de 640 px, es esperable un consumo bajo, apto para GPU de consumo, aunque el dato exacto no esta documentado.
- GPU recomendadas: no disponibles en la informacion; el autor indica que el entrenamiento se realizo en 1 GPU sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion, pero la variante S de YOLO11 suele caber en GPU de consumo; verificar empiricamente.
- Opciones de despliegue: Ultralytics (libreria Python), exportacion a otros formatos no documentada en la informacion (no se listan GGUF, ONNX ni TensorRT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, otras variantes de la misma familia (YOLO11n, YOLO11m, YOLO11l) comparten arquitectura y licencia AGPL-3.0, pero no se han publicado resultados comparativos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baseball-pitch-ball-yolo11s-640-v1 | no disponible | no aplica | mAP@50 34,9 % | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que las puntuaciones son bajas y de que el modelo debe tratarse como linea base, no como detector terminado: mAP@50 = 34,9 %, recall = 29,6 %, lo que implica perder la mayor parte de las pelotas en validacion.
- Precision del 50,0 %: elevado riesgo de falsos positivos en escenas con objetos redondos o pequenos.
- Entrenado con solo 608 fotogramas de 512x512 px y una unica clase; la generalizacion a otras camaras, iluminaciones, estadios o ligas no esta garantizada.
- No se documentan sesgos especificos, pero el dataset proviene solo de grabaciones redistribuibles de los autores (sin emisiones de MLB ni material de terceros), lo que reduce la diversidad de dominios.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial requiere licencia enterprise de Ultralytics.
- Los datos de entrenamiento estan bajo CC BY 4.0 y requieren citar a los autores del dataset (Sumon et al., 2026, Zenodo).
- Las metricas del model-index no estan verificadas (`verified: false`); conviene reproducirlas antes de tomar decisiones de produccion.
- No hay informacion sobre cuantizacion, latencias ni rendimiento en video en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/baseball-pitch-ball-yolo11s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/baseball-pitch-ball-yolo
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.24597201
- Plataforma EVREN (pagina del modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/beyzbol-atisinda-top-tespiti-tek-kamera-hiz-t-yolo11s
