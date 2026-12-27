# berkimren/cfwed-2020-wheat-ears-yolo26s-640-v1

## Resumen

cfwed-2020-wheat-ears-yolo26s-640-v1 es un detector de objetos basado en la arquitectura YOLO26S de Ultralytics, ajustado para la deteccion y el conteo de espigas de trigo en imagenes nadir (cenitales) de parcelas experimentales. Lo publica el usuario berkimren en Hugging Face y deriva de pesos preentrenados en COCO, entrenados hasta 100 epocas a 640 px sobre una unica GPU.

El modelo resuelve un problema agronomico concreto: cuantificar automaticamente el numero de espigas en ensayos de fertilizacion nitrogenada contrastada (CFWED 2020, Belgica), una tarea que tradicionalmente requiere conteo manual y que resulta clave para estimar el rendimiento del cultivo. Al tratarse de un detector de una sola clase ("wheat ear"), la salida es directamente utilizable como herramienta de conteo.

Su relevancia radica en que ofrece una linea base reproducible, con metricas publicadas y un dataset de entrenamiento documentado (701 imagenes de 1024x1024 px y 77.656 cajas), lo que facilita tanto la replicacion como el punto de partida para ajustes posteriores en otros cultivos o condiciones de campo. La licencia AGPL-3.0 impuesta por Ultralytics es el principal condicionante para su adopcion en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria `ultralytics`) |

## Arquitectura y entrenamiento

YOLO26S es un detector de objetos de una etapa de la familia Ultralytics YOLO, que predice cajas delimitadoras y clases en una sola pasada sobre la imagen. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px de resolucion durante un maximo de 100 epocas, sobre una unica GPU, tal como indica la model card.

Los datos de entrenamiento proceden del dataset CFWED 2020 (Dandrifosse et al., 2022, DOI 10.5281/zenodo.5709821), que reune 701 imagenes nadir de 1024x1024 px con 77.656 cajas etiquetadas, tomadas en dos ensayos desde el espigado hasta la madurez. Se excluyo una caja de menos de un pixel de ancho. El autor aplica una particion agrupada por micro-parcela dentro de cada ensayo (523 / 83 / 95 imagenes para train/val/test), de forma que todas las fotos y tiles de una misma parcela permanecen juntas y se evita la fuga de informacion entre conjuntos. No se reportan tecnicas de RLHF/DPO (no aplicables a un detector) ni innovaciones tecnicas adicionales mas alla del ajuste descrito.

## Capacidades

- Deteccion de objetos de clase unica: identifica espigas de trigo ("wheat ear") en imagenes nadir.
- Conteo automatico: al tratarse de una sola clase, el numero de cajas detectadas equivale al numero de espigas.
- Entrada de imagen a 640 px de resolucion (parametro `imgsz=640`).
- Integracion con la libreria `ultralytics` de Python (carga via `YOLO(...)` y `model.predict(...)`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision generativa; es exclusivamente un detector de vision por computador.
- Capacidades multilingues: no aplicables.

## Casos de uso

- Fenotipado agronomico automatizado: procesar imagenes nadir de parcelas para contar espigas y estimar el efecto de distintos niveles de fertilizacion nitrogenada; el modelo alcanza 94,6% de mAP@50 y 88,5% de recall, adecuado para conteo masivo con revision humana de casos dudosos.
- Estudio del rendimiento del cultivo: derivar el numero de espigas por parcela como variable proxy del rendimiento, reduciendo el conteo manual en ensayos de campo.
- Segmentacion por micro-parcela en experimentos: usar la particion agrupada y el detector para cuantificar cada micro-parcela de forma consistente dentro de un mismo ensayo.
- Investigacion reproducible: servir como linea base documentada (dataset, DOI y metricas) para comparar nuevas arquitecturas o tecnicas de aumento de datos en deteccion de espigas.
- Prototipado en plataformas de entrenamiento: el modelo se ha entrenado en la plataforma EVREN, por lo que puede emplearse como referencia al replicar el flujo en dicha infraestructura.
- Integracion en pipelines de agricultura de precision (uso no comercial): alimentar procesos de monitorizacion de parcelas mediante la libreria Ultralytics en entornos de investigacion o con licencia Enterprise.

## Benchmarks y rendimiento

Metricas declaradas por el autor (campo `verified: false`) sobre el conjunto de validacion del dataset CFWED 2020 (1 clase):

| Metrica | Valor (box) |
|---|---|
| mAP@50 | 0,94594 |
| mAP@50-95 | 0,57547 |
| Precision | 92,5% |
| Recall | 88,5% |

Rendimiento por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wheat ear | 94,5% | 93,1% | 88,4% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Un detector YOLO de escala "s" a 640 px opera tipicamente en el rango de unos pocos GB de VRAM, pero no se dispone de dato verificado para este modelo concreto.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en 1 GPU, cuyo modelo no se indica.
- Cabe en GPU consumer: no confirmado en la informacion disponible; previsiblemente si por la escala "s" de YOLO, pero sin dato verificado.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) mediante `best.pt`; no se documentan exportaciones a ONNX, TensorRT, GGUF ni despliegues con vLLM, llama.cpp u Ollama (no aplicables a un detector YOLO).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada; el autor no publica comparaciones con arquitecturas alternativas (por ejemplo, otras variantes de YOLO o detectores en tiempo real).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cfwed-2020-wheat-ears-yolo26s-640-v1 | no disponible | no disponible (640 px) | mAP@50 0,946; mAP@50-95 0,575 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos son AGPL-3.0 (producidos con Ultralytics YOLO); el uso comercial requiere una licencia Ultralytics Enterprise.
- Los datos de entrenamiento son CC BY 4.0; el uso del modelo obliga a citar a los autores del dataset (Dandrifosse et al., 2022, DOI 10.5281/zenodo.5709821).
- Dominio muy especifico: entrenado solo con imagenes nadir de trigo en dos ensayos de Belgica (2020); el rendimiento fuera de ese dominio (otras perspectivas, cultivos, condiciones de iluminacion o camaras) no esta verificado.
- Clase unica: no distingue estados fenologicos ni variedades; solo detecta "wheat ear".
- Dataset pequeno (701 imagenes), lo que aumenta el riesgo de sobreajuste y de menor generalizacion; los resultados de validacion no estan verificados externamente (`verified: false`).
- Riesgo de falsos positivos y negativos en espigas solapadas o de bajo contraste: el recall de 88,4% implica que una fraccion notable de espigas puede no contarse.
- No se documentan sesgos especificos ni requisitos minimos de hardware.
- El repositorio figura con tamano de 0.0 GB y sin descargas ni likes, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/cfwed-2020-wheat-ears-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/cfwed-2020-wheat-ears-yolo
- DOI del dataset original (CFWED 2020): https://doi.org/10.5281/zenodo.5709821
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/farkli-azot-gubrelemesinde-bugday-basagi-tesp-yolo26s
