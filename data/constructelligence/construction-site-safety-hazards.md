# constructelligence/construction-site-safety-hazards

## Resumen

`constructelligence/construction-site-safety-hazards` es un detector de objetos basado en YOLOv8s, desarrollado por Constructelligence y publicado en formato Ultralytics y ONNX, orientado a la deteccion de equipos de proteccion personal (EPP) y maquinaria pesada en imagenes y fotogramas de obra. Resuelve un problema acotado pero critico: localizar en una sola pasada a trabajadores, EPP puesto y ausente (cascos, chalecos de alta visibilidad, guantes, gafas, botas de seguridad) y planta pesada (excavadoras, palas cargadoras, camiones volquete) con un modelo de 44,8 MB que puede ejecutarse en el propio dispositivo, incluso en navegador.

El modelo deriva de `ultralytics/yolov8` afinado sobre datos de COCO y se distribuye como tier abierto ("lite") para investigacion y evaluacion; la empresa reserva modelos de mayor tamano para su oferta comercial. Con 14 clases, entrada de 640 x 640 y una licencia AGPL-3.0 en los pesos, es relevante ahora porque demuestra que un detector pequeno y desplegable en edge puede cubrir tareas de monitorizacion de seguridad con metricas publicadas y verificables frente a otros detectores publicos del mismo ambito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), afinado desde COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt` y ONNX) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | PyTorch `.pt` y ONNX (`buildvision-hazards-v0.3.onnx`) |

Datos adicionales de la model card: version v0.3, entrada RGB `1x3x640x640` en `float32` con rango `[0, 1]` y letterbox con relleno gris (114); salida `1x18xanchors` con `cx, cy, w, h` en pixeles de entrada seguidos de una puntuacion por clase (requiere NMS). Archivos del repo: `buildvision-hazards-v0.3.onnx`, `buildvision-hazards-v0.3.pt`, `predict_onnx.py`, `config.json`, `metrics.json`. Tamano del repositorio: 0,1 GB.

Las 14 clases son: `person`, `hardhat`, `no-hardhat`, `safety vest`, `no-safety vest`, `no-mask`, `gloves`, `safety shoes`, `excavator`, `wheel loader`, `dump truck`, `goggles`, `no-goggles`, `no-gloves`.

## Arquitectura y entrenamiento

Se trata de un detector de una etapa de la familia YOLOv8 en variante `s` (small), afinado desde pesos preentrenados en COCO mediante la libreria Ultralytics. La inferencia es de pasada unica: la red predice cajas y puntuaciones por clase sobre una rejilla de anclas y el postprocesado aplica supresion de no maximos. No hay componente de lenguaje ni mecanismo de atencion de contexto largo; el "contexto" del modelo es la imagen de 640 x 640.

El entrenamiento combina datos de dos conjuntos publicos: `roboflow-universe-projects/construction-site-safety` y `roboflow-100/construction-safety-gsnvb`. La evaluacion se realizo sobre 573 imagenes reservadas procedentes de los splits de test de cuatro conjuntos publicos de seguridad en obra, con eliminacion de duplicados cercanos respecto a las imagenes de entrenamiento y validacion. No se detallan en la informacion disponible el numero de tokens (no aplica), el volumen exacto de imagenes de entrenamiento, la composicion por fuente ni si se aplicaron tecnicas de aumento o balanceo de clases mas alla de lo implicito en el pipeline de Ultralytics.

## Capacidades

- Deteccion de objetos en una sola pasada sobre imagenes y fotogramas de video de obra.
- Deteccion de personas (`person`) como clase base para el conteo de trabajadores.
- Deteccion de EPP puesto: `hardhat`, `safety vest`, `gloves`, `safety shoes`, `goggles`.
- Deteccion de EPP ausente: `no-hardhat`, `no-safety vest`, `no-mask`, `no-goggles`, `no-gloves`.
- Deteccion de maquinaria pesada: `excavator`, `wheel loader`, `dump truck`.
- Ejecucion en dispositivo: pesos PyTorch, exportacion ONNX y ejecucion en navegador via ONNX Runtime.
- Script de inferencia incluido (`predict_onnx.py`) para integracion directa.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision generativa, audio ni modo de pensamiento; es exclusivamente un detector de objetos.

## Casos de uso

- Monitorizacion de EPP en tiempo real desde camaras fijas de obra: el modelo procesa fotogramas a 640 x 640 y emite cajas por clase, lo que permite contar trabajadores con y sin casco o chaleco en cada frame y generar alertas cuando la proporcion de `no-hardhat` o `no-safety vest` supera un umbral.
- Revision de fotografias de inspeccion en lote: al ejecutarse en ONNX Runtime, puede integrarse en un pipeline que recorra carpetas de fotos de inspeccion y marque automaticamente las imagenes con EPP ausente para revision humana prioritaria.
- Control de acceso y presencia de maquinaria: las clases `excavator`, `wheel loader` y `dump truck` permiten detectar planta pesada en zonas de paso de peatones y activar avisos cuando se combinan con detecciones de `person` en la misma region.
- Despliegue en navegador para evaluacion sin instalacion: la model card ofrece un Space donde se sube una foto y la inferencia ocurre en el cliente, util para que equipos de seguridad prueben el detector sin infraestructura ni envio de imagenes a servidores.
- Edge AI en dispositivos de campo: con 44,8 MB de pesos y exportacion ONNX, el modelo puede ejecutarse en mini-PC, Jetson o portatiles de obra para preprocesar video y enviar solo los fotogramas con incidencias.
- Analisis retrospectivo de incidentes: dado un video de una incidencia, el detector permite localizar los fotogramas donde un trabajador aparece sin casco o chaleco y acotar la ventana temporal para la investigacion posterior.
- Alimentacion de paneles de indicadores de seguridad: las detecciones agregadas por clase y por franja horaria sirven para construir metricas de cumplimiento de EPP por turno o por zona, siempre como apoyo a la decision y no como registro de cumplimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto de test "Construction safety test set (573 images, 4 sources)" (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,6337 |
| mAP@50-95 | 0,3729 |

La model card amplia estos datos con precision y recall globales y desglose por clase:

| Metrica | Valor |
|---|---|
| mAP@50 | 0,634 |
| mAP@50-95 | 0,373 |
| Precision | 0,754 |
| Recall | 0,604 |

Desglose por clase (precision, recall, mAP@50, mAP@50-95 y mAP@50 de la version v0.1):

| Clase | Cajas | Precision | Recall | mAP@50 | mAP@50-95 | v0.1 mAP@50 |
|---|---:|---:|---:|---:|---:|---:|
| `person` | 713 | 0,874 | 0,892 | 0,908 | 0,555 | 0,807 |
| `hardhat` | 547 | 0,873 | 0,861 | 0,899 | 0,468 | 0,795 |
| `no-hardhat` | 126 | 0,452 | 0,381 | 0,379 | 0,143 | 0,047 |
| `safety vest` | 382 | 0,827 | 0,809 | 0,860 | 0,508 | 0,708 |
| `no-safety vest` | 222 | 0,635 | 0,581 | 0,522 | 0,241 | 0,368 |
| `no-mask` | 2 | 1,000 | 0,000 | 0,000 | 0,000 | 0,000 |
| `gloves` | 248 | 0,917 | 0,685 | 0,776 | 0,341 | 0,000 |
| `safety shoes` | 268 | 0,840 | 0,616 | 0,709 | 0,399 | 0,000 |
| `excavator` | 133 | 0,864 | 0,895 | 0,928 | 0,699 | 0,698 |
| `wheel loader` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `dump truck` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `goggles` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `no-goggles` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| `no-gloves` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara ademas un resultado de mAP@50 de 0,660 para "core PPE" sobre 131 imagenes ajenas a los datos de entrenamiento, validacion y test, y afirma que ocupa el puesto 1 de 10 detectores publicos de seguridad en obra en un benchmark propio (octubre de 2026, corregido en diciembre de 2026), frente a 0,575 del siguiente mejor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 44,8 MB de pesos en `.pt` y una entrada de 640 x 640, la huella de memoria de inferencia es pequena y cabe en cualquier GPU consumer, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de modelo, es ejecutable en GPU de gama media y en aceleradores de borde, pero el autor no enumera modelos concretos.
- Cabe en GPU consumer: si, por el tamano reducido del modelo (44,8 MB) y la resolucion de entrada de 640 x 640; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch con Ultralytics, ONNX Runtime (incluido en navegador) y el script `predict_onnx.py` proporcionado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `constructelligence/construction-site-safety-hazards` (v0.3) | no disponible (44,8 MB de pesos) | Imagen 640 x 640 | mAP@50 0,634; mAP@50-95 0,373 en 573 imagenes de test; 0,660 en "core PPE" sobre 131 imagenes externas | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Publico en Hugging Face, formatos `.pt` y ONNX |
| Siguiente mejor modelo publico de seguridad en obra segun el benchmark del autor | no disponible | no disponible | 0,575 de mAP@50 en "core PPE" sobre las mismas 131 imagenes | no disponible | Publico en Hugging Face (nombre no indicado en la informacion) |
| `ultralytics/yolov8` (modelo base, variante s) | no disponible | Imagen 640 x 640 | no disponible en la informacion | AGPL-3.0 (distribucion Ultralytics) | Publico |

No se dispone de nombres, parametros ni metricas detalladas de los otros ocho detectores incluidos en la comparativa del autor, por lo que la comparativa cuantitativa se limita al dato agregado de 0,660 frente a 0,575 en "core PPE".

## Limitaciones y advertencias

- El propio autor indica que el modelo es soporte a la decision: no esta certificado para seguridad, no sustituye la inspeccion por una persona competente y no debe usarse como registro de cumplimiento normativo.
- Es un tier "lite" liberado para investigacion y evaluacion; los modelos de produccion de Constructelligence son una gama separada y de mayor tamano.
- Rendimiento muy desigual por clase: `no-hardhat` obtiene mAP@50 de 0,379 y `no-safety vest` de 0,522, frente a 0,908 de `person` o 0,899 de `hardhat`. Las clases de EPP ausente son las mas debiles y las mas criticas para la tarea.
- `no-mask` no se detecta en absoluto (mAP@50 0,000 con solo 2 cajas en el conjunto de evaluacion); la clase esta practicamente inoperativa.
- No se publican metricas por clase para `wheel loader`, `dump truck`, `goggles`, `no-goggles` ni `no-gloves` en la informacion disponible, por lo que su fiabilidad es desconocida.
- Las metricas del `model-index` estan marcadas como no verificadas (`"verified": false`) y proceden del propio autor; el benchmark comparativo tambien es propio y fue corregido en diciembre de 2026.
- Licencia AGPL-3.0 en los pesos: impone obligaciones de copyleft que afectan al uso comercial en productos o servicios distribuidos o expuestos por red; debe revisarse antes de integrarlo en produccion.
- Entrada fija de 640 x 640 con letterbox: objetos muy pequenos o lejanos en imagenes de alta resolucion pueden perder detalle tras el reescalado.
- Etiquetas de clase solo en ingles y sin soporte multilingue; cualquier interfaz en castellano requiere mapeo manual de las 14 clases.
- No se detallan sesgos demograficos, condiciones de iluminacion, clima ni tipos de obra cubiertos por los datos de entrenamiento, por lo que el comportamiento fuera de la distribucion de los conjuntos de Roboflow es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Demo en navegador (Space): https://huggingface.co/spaces/constructelligence/construction-site-safety-detector
- Web de Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/
- Todos los modelos del autor en Hugging Face: https://huggingface.co/constructelligence
- Dataset `roboflow-universe-projects/construction-site-safety`: https://huggingface.co/datasets/roboflow-universe-projects/construction-site-safety
- Dataset `roboflow-100/construction-safety-gsnvb`: https://huggingface.co/datasets/roboflow-100/construction-safety-gsnvb
- Modelo base: https://huggingface.co/ultralytics/yolov8
