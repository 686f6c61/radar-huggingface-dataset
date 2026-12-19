# constructelligence/construction-site-safety-hazards

## Resumen

Construction Site Safety Hazards es un detector de objetos YOLOv8s desarrollado por Constructelligence, orientado a la monitorizacion de seguridad en obras de construccion. Identifica en una sola pasada trabajadores, equipos de proteccion individual (EPI) presentes y ausentes (cascos, chalecos de alta visibilidad, guantes, gafas, botas de seguridad) y maquinaria pesada (excavadoras, cargadoras, camiones volquete). El modelo esta afinado desde pesos COCO de Ultralytics y se distribuye en formato ONNX y PyTorch, con un peso de aproximadamente 44,8 MB, lo que permite inferencia en dispositivo, incluido navegador.

Con 14 clases y una entrada de 640x640, el modelo esta pensado como soporte a la decision para equipos de obra: senala imagenes o fotogramas que merecen revision, no sustituye la inspeccion de una persona competente. La version publicada es una tier "lite" de evaluacion e investigacion; la empresa reserva modelos mas grandes para su oferta comercial. Su relevancia actual radica en que ocupa el primer puesto de 10 detectores publicos de seguridad en obra en Hugging Face segun el benchmark declarado por el autor (octubre de 2026), con un mAP@50 de 0,634 en un conjunto de test reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (Ultralytics), fine-tuned desde COCO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 1x3x640x640) |
| Tipos de cuantizacion | no disponible (se distribuye en float32; exportacion ONNX) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | AGPL-3.0 (pesos) · CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | ONNX (`buildvision-hazards-v0.3.onnx`) y PyTorch (`buildvision-hazards-v0.3.pt`) |

Datos adicionales de la model card: version v0.3, entrada RGB `1x3x640x640` en `float32` con rango `[0,1]` y letterbox con relleno gris (114); salida `1x18xanchors` con `cx, cy, w, h` en pixeles de entrada mas una puntuacion por clase (requiere NMS). Las 14 clases son: `person`, `hardhat`, `no-hardhat`, `safety vest`, `no-safety vest`, `no-mask`, `gloves`, `safety shoes`, `excavator`, `wheel loader`, `dump truck`, `goggles`, `no-goggles`, `no-gloves`. El repositorio ocupa 0,1 GB e incluye `predict_onnx.py`, `config.json` y `metrics.json`.

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una etapa basado en YOLOv8s de Ultralytics, afinado desde pesos preentrenados en COCO. La arquitectura sigue el esquema estandar de YOLOv8: backbone con bloques C2f, cuello PAN-FPN y cabeza desacoplada que predice cajas y clases sobre multiples escalas, con NMS posterior. No hay informacion disponible sobre el numero exacto de parametros, la composicion detallada del dataset de entrenamiento ni el numero de tokens o imagenes de entrenamiento.

Los datos proceden de dos conjuntos publicos de Roboflow: `roboflow-universe-projects/construction-site-safety` y `roboflow-100/construction-safety-gsnvb`. La evaluacion se realiza sobre 573 imagenes reservadas provenientes de los splits de test de 4 datasets publicos de seguridad en construccion, con eliminacion de casi-duplicados respecto a entrenamiento y validacion. No se indica en la informacion disponible si hubo tecnicas de aumento de datos, balanceo de clases o ajuste fino especifico por clase, aunque el desglose por clase sugiere un tratamiento desigual (por ejemplo, `no-mask` con solo 2 cajas y mAP@50 de 0,000).

## Capacidades

- Deteccion de objetos en una sola pasada sobre imagenes y fotogramas de video de obras.
- Deteccion de personas (`person`) con mAP@50 de 0,908.
- Deteccion de EPI presente: casco (`hardhat`, 0,899), chaleco de alta visibilidad (`safety vest`, 0,860), guantes (`gloves`, 0,776), botas de seguridad (`safety shoes`, 0,709) y gafas (`goggles`, valor no desglosado en la informacion disponible).
- Deteccion de EPI ausente: `no-hardhat` (0,379), `no-safety vest` (0,522), `no-goggles` y `no-gloves` (valores no desglosados).
- Deteccion de maquinaria pesada: `excavator` (0,928), `wheel loader` y `dump truck` (valores no desglosados).
- Ejecucion en dispositivo: PyTorch, ONNX Runtime y navegador web (demo en Hugging Face Spaces).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es un modelo puramente de vision por computador.
- No dispone de modo "thinking", vision multimodal, audio ni generacion de texto.

## Casos de uso

- Monitorizacion de seguridad en obra en tiempo real: el modelo procesa fotogramas de camaras fijas o drones y emite alertas cuando detecta `no-hardhat` o `no-safety vest`, permitiendo al responsable de seguridad revisar solo los fotogramas marcados.
- Auditoria de cumplimiento de EPI en imagenes historicas: analisis por lotes de fotografias de obra para generar informes de incidencias por clase y fecha, con el modelo ejecutandose en ONNX Runtime sobre CPU.
- Control de acceso en caseta de obra: integracion del detector en un pipeline de camara IP para verificar que los trabajadores entran con casco y chaleco, usando la salida `hardhat`/`no-hardhat` y `safety vest`/`no-safety vest`.
- Seguridad en torno a maquinaria pesada: deteccion de `excavator`, `wheel loader` y `dump truck` junto con `person` para identificar proximidad de trabajadores a equipos en movimiento y generar avisos preventivos.
- Analisis de video para investigacion de incidentes: extraccion de fotogramas clave de grabaciones y deteccion de ausencia de EPI o presencia de maquinaria en el momento del incidente, con el modelo ejecutandose en local sin enviar imagenes a la nube.
- Demo y prototipado en navegador: la demo publica en Hugging Face Spaces permite probar el modelo subiendo una foto sin instalacion, util para validar casos de uso antes de integrarlo en produccion.
- Integracion en aplicaciones edge: al pesar 44,8 MB y exportarse a ONNX, puede desplegarse en dispositivos de borde (Raspberry Pi, Jetson, mini-PC) en obras sin conectividad estable.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| mAP@50 | 0,6337 |
| mAP@50-95 | 0,3729 |

Dataset de evaluacion: Construction safety test set (573 imagenes, 4 fuentes), split test. La model card reporta ademas precision 0,754 y recall 0,604.

Desglose por clase (datos de la model card):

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

El autor declara que el modelo ocupa el puesto 1 de 10 detectores publicos de seguridad en construccion en Hugging Face en un benchmark comparativo (octubre de 2026), con mAP@50 de 0,642 en EPI core frente a 0,543 del siguiente mejor. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.), al no ser aplicables a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un peso de 44,8 MB en float32 y entrada 640x640, el consumo es bajo y cabe en GPUs consumer.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en RTX 4090, RTX 3090, RTX 3060 y GPUs de gama media; tambien en A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM; tambien en CPU via ONNX Runtime.
- Opciones de despliegue: PyTorch (Ultralytics), ONNX Runtime, navegador web (demo en Spaces). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El autor declara que el modelo ocupa el puesto 1 de 10 detectores publicos de seguridad en construccion en Hugging Face (octubre de 2026), con mAP@50 de 0,642 en EPI core frente a 0,543 del siguiente mejor. No se detallan en la informacion disponible los nombres ni las metricas individuales de los modelos comparados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| construction-site-safety-hazards (v0.3) | no disponible | no aplica (vision) | mAP@50 0,634 (test 573 imagenes) | AGPL-3.0 | Hugging Face, ONNX + PyTorch |
| Siguiente mejor en el benchmark del autor | no disponible | no aplica | mAP@50 0,543 (EPI core) | no disponible | no disponible |
| Otros 8 detectores publicos comparados | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo es una tier "lite" de evaluacion e investigacion; la empresa reserva modelos mas grandes para su oferta comercial, por lo que el rendimiento en produccion puede diferir.
- No es un sistema certificado de seguridad: no sustituye la inspeccion de una persona competente ni debe usarse como registro de cumplimiento normativo.
- Riesgo de alucinacion y falsos positivos/negativos: el recall global es 0,604 y precision 0,754; clases como `no-hardhat` tienen precision 0,452 y recall 0,381, lo que implica detecciones poco fiables en ausencia de EPI.
- Clases con rendimiento nulo o no desglosado: `no-mask` tiene mAP@50 de 0,000 con solo 2 cajas en test; `no-goggles`, `no-gloves`, `wheel loader` y `dump truck` no tienen metricas desglosadas en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos demograficos, de iluminacion o de tipo de obra en la informacion proporcionada; el entrenamiento con datasets publicos de Roboflow puede introducir sesgos de dominio (tipo de obra, geografia, condiciones de camara).
- Limitaciones de contexto e idioma: es un modelo de vision sin capacidad de texto; las etiquetas estan en ingles y no hay soporte multilingue.
- Restricciones de licencia: AGPL-3.0 para los pesos, lo que impone obligaciones de copyleft en uso comercial y distribucion; los datos de entrenamiento son CC BY 4.0. Revisar compatibilidad con el modelo de negocio antes de usar en produccion.
- Caveat para produccion: el umbral de confianza recomendado en la model card es >= 0,4; conviene validar con datos propios antes de desplegar y considerar el coste de AGPL-3.0 en productos propietarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/construction-site-safety-hazards
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/constructelligence/construction-site-safety-detector
- Web de Constructelligence: https://constructelligence.co/
- Herramientas y modelos open source: https://constructelligence.co/open-source/
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/
- Todos los modelos en Hugging Face: https://huggingface.co/constructelligence
- Dataset: roboflow-universe-projects/construction-site-safety
- Dataset: roboflow-100/construction-safety-gsnvb
- Modelo base: https://huggingface.co/ultralytics/yolov8
