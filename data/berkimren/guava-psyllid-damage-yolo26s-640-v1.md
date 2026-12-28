# berkimren/guava-psyllid-damage-yolo26s-640-v1

## Resumen

`guava-psyllid-damage-yolo26s-640-v1` es un modelo de deteccion de objetos de una sola clase entrenado para localizar danos causados por psilidos (psyllid) en hojas de guayaba. Lo publica el usuario de Hugging Face `berkimren` como baseline de la familia Ultralytics YOLO26 en variante "s" (small), entrenado a partir de pesos preentrenados en COCO y ajustado a resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU.

El modelo esta pensado como pieza de vision por computador para agricultura de precision: detectar de forma automatica manchas o zonas foliares danadas por esta plaga en imagenes de campo o de invernadero, de modo que un sistema aguas abajo pueda estimar incidencia y priorizar inspecciones. Su interes practico radica en que ofrece pesos ya ajustados a un dataset semilla pequeno (261 imagenes, 402 cajas) y con metricas declaradas de mAP@50 del 90,9 %.

La relevancia es acotada: se trata de un baseline inicial, con dataset pequeno y particionado por bloques de fotos consecutivas en lugar de por arbol, y con licencia AGPL-3.0 derivada del framework Ultralytics, lo que condiciona el uso comercial. No obstante, sirve como punto de partida reproducible para quien quiera entrenar detectores de plagas similares o integrar un detector ligero en pipelines de teledeteccion cercana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), variante "s" (small), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de entrenamiento 640 x 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos, por proceder de Ultralytics YOLO); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (Ultralytics PyTorch); no se documentan exportaciones ONNX, TensorRT ni GGUF |

## Arquitectura y entrenamiento

Se trata de un detector de objetos monocular de una etapa basado en Ultralytics YOLO26S, inicializado con pesos preentrenados en COCO y ajustado (fine-tuning) a 640 px de resolucion de entrada durante hasta 100 epocas en una sola GPU. La tarea es de deteccion con una unica clase, `psyllid_damage`, es decir, cajas delimitadoras alrededor de las zonas de hoja afectadas por psilidos.

El conjunto de datos procede de `berkimren/guava-psyllid-damage-yolo` (licencia CC BY 4.0, DOI 10.5281/zenodo.13953629) y contiene 261 imagenes de 640 x 640 px tomadas en 50 arboles, con 402 cajas anotadas. El autor sustituyo la particion aleatoria original por una particion en 31 bloques de fotos consecutivas con reparto 191 / 40 / 30 (entrenamiento / validacion / prueba), una decision metodologicamente mas conservadora que evita fuga de informacion entre fotogramas contiguos. El propio autor advierte de dos limitaciones de los datos: la fuente no indica que arbol aparece en cada foto, por lo que un mismo arbol puede aparecer en varias particiones, y algunas hojas danadas no estan etiquetadas. El entrenamiento se realizo en la plataforma EVREN. No consta informacion sobre aumento de datos, hiperparametros de optimizacion ni uso de tecnicas como RLHF (no aplicables a este tipo de modelo).

## Capacidades

- Deteccion de objetos de una clase (`psyllid_damage`) en imagenes de hojas de guayaba a resolucion de entrada de 640 px.
- Localizacion mediante cajas delimitadoras, con salida estandar de Ultralytics (cajas, confianza y clase).
- Inferencia via la libreria `ultralytics` en PyTorch (`best.pt`) y posibilidad de exportacion a otros formatos segun la herramienta Ultralytics (no documentada en la ficha).
- Procesamiento de una sola imagen por llamada en el fragmento de uso mostrado; el batching y el procesado por lotes no se documentan.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues propiamente; es exclusivamente un detector visual.
- No dispone de modo "thinking" ni etiquetas think porque no es un modelo de lenguaje.

## Casos de uso

- **Monitoreo fitosanitario en explotaciones de guayaba**: usando un telefono o una camara acoplada al tractor, se capturan fotos de hoja y se ejecuta el detector a 640 px; las detecciones agregadas por parcela permiten estimar la incidencia de psilidos y decidir si procede tratamiento, reduciendo la necesidad de inspeccion manual sistematica.
- **Soporte a inspectores de campo**: el modelo puede preetiquetar imagenes en una aplicación movil para que un tecnico agrario revise y confirme detecciones, acelerando el registro documental de afectaciones (con la advertencia de que el modelo solo conoce la clase `psyllid_damage`).
- **Investigacion y linea base en deteccion de plagas**: con mAP@50 de 0,909 y mAP@50-95 de 0,6481 declarados, sirve como referencia reproducible para comparar futuras arquitecturas (YOLOv8, YOLO11, YOLO26 de otros tamanos) o variantes de particionado sobre el mismo dataset.
- **Deteccion temprana en invernadero o vivero**: con camaras fijas y refresco periodico, el detector puede flagear hojas con signos iniciales de ataque, permitiendo retirar material afectado antes de que la plaga se extienda entre arboles vecinos.
- **Sistema de alerta en aplicaciones de extension agraria**: el resultado de las cajas se agrega por zona y fecha para construir series temporales de dano; el modelo se integraria como modulo de vision detras de una API ligera que recibe la imagen y devuelve el numero de detecciones y sus coordenadas.
- **Filtrado previo en pipelines de teledeteccion cercana**: en vuelos con dron a baja altura, las imagenes se pasan por el detector para descartar tomas sin sintomas y priorizar las que requieren analisis fino o relectura humana.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index):

| Conjunto / clase | Metrica | Valor |
|---|---|---|
| Dataset `berkimren/guava-psyllid-damage-yolo` (1 clase) | box mAP@50 | 0,90905 (90,9 %) |
| Dataset `berkimren/guava-psyllid-damage-yolo` (1 clase) | box mAP@50-95 | 0,6481 (64,8 %) |
| Clase `psyllid_damage` | Precision | 87,5 % |
| Clase `psyllid_damage` | Recall | 91,4 % |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible como dato oficial. Al tratarse de una variante "s" (small) de un detector YOLO a 640 px, la inferencia es muy ligera; el propio autor indica que el entrenamiento se realizo en 1 GPU, aunque no detalla el modelo.
- **GPU recomendadas**: no consta una recomendacion explicita. Para inferencia, cualquier GPU de consumo reciente es suficiente dado el tamano reducido de la arquitectura; no hay datos especificos sobre A100, H100 o similares en la informacion disponible.
- **Compatibilidad con GPU de consumo**: no se especifica, pero el modelo esta en formato PyTorch `.pt` y se carga con la libreria `ultralytics`, que admite CPU y GPU; el ajuste de 640 px y la variante small apuntan a portabilidad razonable en estaciones de trabajo con GPU de consumo.
- **Opciones de despliegue**: la ficha oficial solo documenta la libreria `ultralytics` en Python. No se mencionan `vLLM`, `llama.cpp`, `Ollama` ni `TGI`, que no aplican a este tipo de detector; si se quisiera exportar a ONNX o TensorRT habria que hacerlo con las utilidades del propio Ultralytics (no documentado en la model card).
- **Latencia y throughput**: no se han publicado mediciones de latencia ni de rendimiento de inferencia en la informacion disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la model card. Como referencias del mismo framework y tarea (deteccion de objetos con Ultralytics), la comparacion se limita a lo disponible:

| Modelo | Tarea / clase | Contexto aplicable | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `berkimren/guava-psyllid-damage-yolo26s-640-v1` | Deteccion, 1 clase `psyllid_damage` | 640 x 640 px de entrada | mAP@50: 0,90905; mAP@50-95: 0,6481 | AGPL-3.0 | Hugging Face, `best.pt` |
| Familias YOLO de Ultralytics (YOLOv8, YOLO11, YOLO26 n/s/m/l/x) | Deteccion generalista COCO | 640 x 640 px tipico | No comparable sin reentrenar | AGPL-3.0 / Enterprise | Amplia |
| Otros detectores de plagas en guayaba | Deteccion, distinto dataset | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Dataset pequeno y particionado poco controlado**: solo 261 imagenes y 402 cajas de 50 arboles; el autor reconoce que la fuente no identifica el arbol de cada foto, por lo que una misma planta puede aparecer en varias particiones y las metricas de validacion pueden estar optimistas.
- **Etiquetado incompleto**: algunas hojas danadas no estan etiquetadas segun la model card, lo que introduce ruido en el entrenamiento y puede penalizar tanto la precision como el recall en uso real.
- **Una unica clase**: el modelo solo distingue `psyllid_damage`; no detecta hojas sanas, otras plagas ni danos por otras causas, por lo que no cabe usar su salida como diagnostico completo.
- **Riesgo de falsos positivos y de alucinacion de cajas**: como detector, puede producir detecciones con confianza alta en texturas similares (manchas por hongos, secado foliar) o duplicados; se recomienda aplicar umbral de confianza y, en produccion, un paso de filtrado o revision humana.
- **Riesgo de sobreajuste al dominio fotografico del dataset**: el reparto por bloques consecutivos reduce la fuga, pero no se documenta evaluacion sobre imagenes de otras camaras, condiciones de iluminacion o variedades de guayaba distintas a las usadas.
- **Licencia AGPL-3.0 para los pesos**: el autor indica explicitamente que el uso comercial requiere una licencia Enterprise de Ultralytics, dado que los pesos se produjeron con Ultralytics YOLO. Quien quiera incorporarlo a un producto cerrado debe revisar esta restriccion antes de desplegar.
- **Licencia del dataset con conflicto menor**: la model card senala que el archivo Roboflow del archivo original declara MIT mientras que el registro Zenodo declara CC BY 4.0. La atribucion obligatoria de los autores del dataset (Mesquita et al., 2024) se debe mantener en cualquier uso.
- **Sin datos de cuantizacion ni de despliegue en produccion**: no hay informacion sobre exportaciones ONNX/TensorRT, cuantizacion int8 o latencias medidas, lo que obliga a una validacion propia antes de integrar en sistemas embebidos.
- **Idiomas no aplicables**: el modelo no procesa texto; no debe esperarse soporte linguistico ni interaccion conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/guava-psyllid-damage-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/guava-psyllid-damage-yolo
- DOI del dataset original (Zenodo): https://doi.org/10.5281/zenodo.13953629
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/guava-yapraginda-psillid-zarari-tespiti-yolo26s
- Framework Ultralytics (libreria): https://github.com/ultralytics/ultralytics
