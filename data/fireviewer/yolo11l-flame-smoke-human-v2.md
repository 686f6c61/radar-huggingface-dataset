# fireviewer/yolo11l-flame-smoke-human-v2

## Resumen

YOLO11l Flame & Smoke Human v2 es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante "large" (l), desarrollado por el usuario fireviewer y publicado en Hugging Face bajo licencia AGPL-3.0. El modelo esta especializado en la deteccion de dos clases concretas: llama (flame, clase 0) y humo (smoke, clase 1), orientado a sistemas de alerta temprana de incendios mediante vision por computador.

Se trata de un fine-tuning del checkpoint fireviewer/yolo11l-flame-smoke-human-cadryl, a su vez derivado de un modelo anotado a 928 px. El autor indica que se completaron 15 epochs adicionales sobre una NVIDIA L4, con un tamano de entrada solicitado de 920 px y 928 px efectivos tras el alineamiento al stride de la red. El conjunto de entrenamiento y validacion combinado asciende a 125.763 y 16.023 imagenes respectivamente, con origen en el dataset FireAndSmoke v1 de Catargiu et al.

El modelo es relevante para investigadores y desarrolladores que trabajan en deteccion temprana de incendios, ya que ofrece un checkpoint especializado de dos clases con un volumen de datos de entrenamiento considerable. No obstante, el propio autor lo describe como un checkpoint de investigacion privado y advierte que las metricas de results.csv corresponden a validacion durante el entrenamiento, no a un test independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante large, "l") de Ultralytics |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt; exportable a otros formatos via Ultralytics) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, best.pt y last.pt) |
| Tamano del repositorio | 3,8 GB |
| Resolucion de entrada | 920 px solicitados / 928 px efectivos (alineamiento al stride) |
| Clases | 0 = flame, 1 = smoke |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante large, una red de deteccion de objetos de una sola etapa (single-stage) de la familia Ultralytics, que combina un backbone convolucional con un cuello de agregacion de caracteristicas y una cabeza de deteccion. La variante "l" se situa en el rango medio-alto de la familia en cuanto a capacidad, por encima de las variantes n, s y m, y por debajo de x.

El entrenamiento consistio en 15 epochs adicionales sobre una GPU NVIDIA L4, inicializado desde el checkpoint humano-revisado Cadryl. Se utilizaron 125.763 imagenes de entrenamiento y 16.023 de validacion, con un tamano de entrada efectivo de 928 px tras el alineamiento al stride. Los datos provienen del dataset FireAndSmoke v1 (Catargiu et al., DOI 10.3390/s24175597), con la version V3 fijada en la procedencia. El autor no publica la composicion detallada del dataset ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. No se indica el uso de RLHF ni tecnicas de refuerzo, algo por otra parte no aplicable a un detector de objetos supervisado.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: llama (flame) y humo (smoke).
- Localizacion mediante cajas delimitadoras (bounding boxes) con puntuaciones de confianza por deteccion.
- Inferencia sobre imagenes individuales y, por herencia de Ultralytics, sobre flujos de video y lotes de imagenes.
- Exportacion a formatos de despliegue alternativos (ONNX, TensorRT, OpenVINO, entre otros) mediante la libreria ultralytics, aunque no se confirma que el autor haya validado dichas exportaciones.
- Capacidad de reanudacion de entrenamiento interrumpido mediante el checkpoint last.pt.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Vigilancia forestal con camaras fijas: el modelo puede procesar fotogramas de camaras de vigilancia en bosques o zonas de riesgo para detectar columnas de humo incipientes antes de que el fuego se propague, aprovechando la clase smoke como alerta temprana.
- Monitorizacion de infraestructuras industriales: en plantas quimicas, refinerias o almacenes, el detector puede integrarse en circuitos cerrados de television para disparar alarmas ante la aparicion de humo o llama en areas criticas.
- Sistemas de alerta en edificios: combinado con un pipeline de video en tiempo real, el modelo puede complementar los detectores de humo fisicos detectando visualmente conatos de incendio en pasillos, garajes o naves.
- Analisis forense de imagenes: dado su entrenamiento con un volumen elevado de imagenes, puede emplearse para revisar grabaciones o fotografias y localizar evidencias de combustion en tareas de investigacion de incendios.
- Drones de patrullaje: la variante large y la resolucion de 928 px permiten su despliegue en plataformas aereas para inspeccion de tendidos electricos o zonas de interfaz urbano-forestal.
- Investigacion academica en deteccion de incendios: sirve como checkpoint de partida o linea base para comparar tecnicas de deteccion temprana, dado que su procedencia y dataset de origen estan documentados.
- Prototipado rapido con Ultralytics: al seguir el formato estandar de la libreria, un desarrollador puede cargar best.pt y ejecutar inferencia en pocas lineas para validar un caso de uso antes de invertir en un modelo propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las metricas presentes en results.csv corresponden a la validacion durante el entrenamiento y no a un test independiente, por lo que no se ofrecen cifras de mAP, precision o recall verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para una variante YOLO11l, la inferencia en FP32 suele requerir del orden de 2 a 4 GB de VRAM, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L4; para inferencia son adecuadas GPUs de consumo como RTX 3060, RTX 4070 o superiores, asi como GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con 6 GB o mas de VRAM, aunque no se confirma con datos oficiales.
- Opciones de despliegue: libreria ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics; no se confirma compatibilidad con vLLM, llama.cpp u Ollama, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/yolo11l-flame-smoke-human-v2 | no disponible (variante l) | 928 px | 2 (flame, smoke) | AGPL-3.0 | Hugging Face |
| fireviewer/yolo11l-flame-smoke-human-cadryl (modelo base) | no disponible (variante l) | no disponible | 2 (flame, smoke) | AGPL-3.0 | Hugging Face |
| YOLO11l estandar (Ultralytics) | no disponible (variante l) | configurable | 80 (COCO) | AGPL-3.0 | Ultralytics |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros estructurales y licencia.

## Limitaciones y advertencias

- El autor describe explicitamente el modelo como un checkpoint de investigacion privado; no esta validado para produccion.
- Las metricas de results.csv son de validacion durante el entrenamiento, no de un test independiente, por lo que pueden sobreestimar el rendimiento real.
- Solo detecta dos clases (flame y smoke); no reconoce personas, vehiculos ni otros objetos, pese a que el nombre del modelo base incluya "human".
- Riesgo de falsos positivos ante fuentes de humo no relacionadas con incendios (vapor, niebla, polvo) y de falsos negativos en condiciones de baja visibilidad, nocturnas o con humo muy tenue.
- No se publica informacion sobre sesgos del dataset ni sobre su composicion geografica o de iluminacion, lo que limita la evaluacion de su generalizacion.
- La licencia AGPL-3.0 impone obligaciones copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado. Debe revisarse antes de cualquier uso comercial.
- El autor indica que no se han subido imagenes del dataset y pide respetar los terminos de la fuente original (FireAndSmoke v1, Catargiu et al.).
- El modelo se inicializo desde un checkpoint "humano-revisado" (Cadryl), pero no se detalla el proceso de revision ni su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-v2
- Modelo base (Cadryl): https://huggingface.co/fireviewer/yolo11l-flame-smoke-human-cadryl
- Dataset de origen (paper FireAndSmoke v1, Catargiu et al.): https://doi.org/10.3390/s24175597
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
