# berkimren/goat-head-body-yolo26s-640-v1

## Resumen

`goat-head-body-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar cabras lecheras, cabezas y cuerpos en imagenes de camaras cenitales instaladas en establos. El modelo parte de pesos preentrenados en COCO y se ajusta durante 150 epocas a 640 px sobre el dataset "Dairy Goat Detection and Pose Estimation Dataset" (CC BY 4.0, DOI 10.5281/zenodo.19416750).

La tarea resuelta es la monitorizacion automatica de ganado caprino en explotaciones lecheras: localizar cada animal y distinguir su cabeza del cuerpo, lo que habilita analisis de comportamiento, conteo y seguimiento en granjas. Se trata de un modelo de vision por computador especializado, no de un modelo de lenguaje, por lo que no tiene parametros de lenguaje, contexto textual ni capacidades multilingues.

Su relevancia radica en que ofrece una linea base reproducible (split 424/121/61, 10.933 cajas, semilla 42) con metricas publicadas y una licencia de pesos AGPL-3.0 derivada de Ultralytics, lo que obliga a revisar las condiciones de uso comercial antes de desplegarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics YOLO26, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de Ultralytics, arquitectura de deteccion de objetos de una sola etapa con backbone y cabeza acoplados, entrenado a resolucion de 640 px. Se inicializa desde pesos preentrenados en COCO y se ajusta durante 150 epocas en una unica GPU sobre el dataset de cabras lecheras. La salida son cajas delimitadoras para tres clases: `goat`, `body` y `head`.

El dataset de entrenamiento procede del "Dairy Goat Detection and Pose Estimation Dataset" (CC BY 4.0), con un split aleatorio 424/121/61 (semilla 42) y 10.933 cajas anotadas. El autor advierte que los fotogramas provienen de los mismos videos y que el split es aleatorio, por lo que las metricas pueden ser optimistas; ademas, solo se etiquetan las cabras claramente visibles en cada fotograma. El entrenamiento se preparo y ejecuto en la plataforma EVREN (dataset version v1.0, "Ahırda Süt Keçisi, Baş ve Gövde Tespiti (3 Sınıf, CC BY 4.0)").

## Capacidades

- Deteccion de objetos en imagenes de camaras cenitales de establo.
- Tres clases detectables: `goat` (cabra completa), `body` (cuerpo) y `head` (cabeza).
- Localizacion por cajas delimitadoras con precision y recall reportados por clase.
- Inferencia a 640 px mediante la libreria Ultralytics (`YOLO.predict`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de vision generativa ni de salida de texto: solo cajas y etiquetas de clase.

## Casos de uso

- Conteo automatico de cabras en establo: el modelo detecta la clase `goat` con AP@50 del 94,8%, lo que permite contar animales por fotograma de camara cenital para control de censo y ocupacion de corrales.
- Analisis de comportamiento y postura: al separar `head` y `body`, se puede estimar la orientacion del animal y detectar patrones de actividad (cabeza agachada, cuerpo en movimiento) a partir de secuencias de video.
- Monitorizacion de bienestar animal: la deteccion continua de cabezas y cuerpos permite generar alertas cuando un animal permanece inmovil o en posturas atipicas durante periodos prolongados.
- Gestion de explotaciones lecheras: integracion en paneles de control que combinan conteo, distribucion espacial y ocupacion por zona del establo para optimizar la gestion del rebano.
- Auditoria y trazabilidad en granja: registro automatico de la presencia y posicion de animales en imagenes con marca temporal, util para informes de bienestar y cumplimiento normativo.
- Linea base para investigacion en vision aplicada a ganaderia: el modelo sirve como punto de partida reproducible (split y semilla documentados) para comparar detectores en el dataset de cabras lecheras.
- Prototipado de sistemas de seguimiento multi-camara: al ser un detector ligero YOLO26S, puede desplegarse en edge devices junto a un tracker para asociar detecciones entre fotogramas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,90431 (90,4%) |
| box mAP@50-95 | 0,55564 (55,6%) |
| Precision | 86,9% |
| Recall | 87,5% |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| goat | 94,8% | 89,2% | 92,5% |
| body | 88,8% | 85,0% | 86,6% |
| head | 86,5% | 84,0% | 83,1% |

Dataset de evaluacion: "Dairy Goat Detection and Pose Estimation Dataset" (tipo custom). El autor indica que las metricas pueden ser optimistas porque los fotogramas proceden de los mismos videos y el split es aleatorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser un YOLO26S a 640 px, el consumo es bajo y cabe en GPUs consumer, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 1 GPU, sin especificar modelo.
- Cabe en GPU consumer: si, por la clase de modelo (YOLO26S, variante small), aunque no se detalla cual.
- Opciones de despliegue: libreria Ultralytics (`ultralytics.YOLO`), con carga de `best.pt` via `huggingface_hub.hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo comparte familia con otros detectores Ultralytics YOLO (variantes S, M, L, X) y con detectores de una etapa como YOLOv8 o YOLO11, pero no se dispone de metricas de esos modelos sobre este dataset para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goat-head-body-yolo26s-640-v1 | no disponible | no aplica | mAP@50 90,4% | AGPL-3.0 | Hugging Face |
| Alternativas YOLO de la misma familia | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena solo con cabras lecheras en establos vistos desde camaras cenitales; su rendimiento fuera de ese dominio (otras razas, iluminacion, angulos o exteriores) no esta documentado.
- Riesgo de alucinacion: como detector, puede producir falsos positivos y cajas imprecisas, especialmente en animales parcialmente ocultos; el autor solo etiqueta cabras claramente visibles.
- Limitaciones de contexto o idioma: no aplica idioma; la resolucion de entrada es 640 px y no se documenta comportamiento con resoluciones distintas.
- Restricciones de licencia: los pesos son AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0). El uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- Caveat de evaluacion: split aleatorio sobre fotogramas de los mismos videos, por lo que las metricas pueden ser optimistas y no reflejan necesariamente generalizacion a videos o granjas nuevas.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/goat-head-body-yolo26s-640-v1
- Dataset (DOI): https://doi.org/10.5281/zenodo.19416750
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/goat-head-body-yolo26s-640-v1
