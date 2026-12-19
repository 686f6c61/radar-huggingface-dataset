# abdullah8718/construction-safety-yolov8

## Resumen

`abdullah8718/construction-safety-yolov8` es un modelo de deteccion de objetos basado en YOLOv8n (variante nano de Ultralytics) entrenado para identificar equipos de seguridad, trabajadores y vehiculos en entornos de obra. Lo desarrolla Abdullah Arif Basha, estudiante de B.Tech en Inteligencia Artificial y Ciencia de Datos, como proyecto experimental de deteccion de seguridad laboral. El modelo distingue 17 clases, entre ellas casco, chaleco de seguridad, mascarilla, guantes, zapatos de seguridad, personas, barreras y vehiculos pesados como excavadoras, camiones y cargadoras.

Se trata de un modelo muy pequeno (YOLOv8n) entrenado durante 50 epocas con imagenes de 640 px sobre un dataset publico de solo 398 imagenes (307 de entrenamiento). Los resultados de evaluacion son modestos: precision del 64,33 %, recall del 34,68 %, mAP@50 del 35,23 % y mAP@50-95 del 23,19 %. Es relevante como ejemplo de fine-tuning ligero de YOLOv8 para una tarea de nicho, pero no esta listo para despliegue real en seguridad industrial, tal como advierte el propio autor.

El repositorio de Hugging Face ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta. No se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics, red convolucional de deteccion de objetos en una etapa) |
| Parametros totales | no disponible (YOLOv8n tiene aproximadamente 3,2 M de parametros segun Ultralytics, dato no indicado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica a un detector de objetos) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`best.pt`, cargable con Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n de Ultralytics, un detector de objetos en una sola etapa basado en una red troncal convolucional con cuello PAN-FPN y cabecera de deteccion sin anclas. Se entreno con el framework Ultralytics durante 50 epocas, con imagenes redimensionadas a 640 px y sobre 17 clases.

El dataset utilizado es `keremberke/construction-safety-object-detection`, con 307 imagenes de entrenamiento, 57 de validacion y 34 de prueba (398 en total). No se indica en la model card el uso de tecnicas de aumento de datos, funciones de perdida especificas, inicializacion desde pesos preentrenados en COCO ni procesos de ajuste fino adicionales. Tampoco se menciona ninguna innovacion tecnica (decodificacion especulativa, atencion lineal, etc.), al tratarse de un fine-tuning estandar de YOLOv8n.

## Capacidades

- Deteccion de objetos en imagenes de obra con 17 clases: barricade, dumpster, excavators, gloves, hardhat, mask, no-hardhat, no-mask, no-safety vest, person, safety net, safety shoes, safety vest, dump truck, mini-van, truck y wheel loader.
- Localizacion con cajas delimitadoras y etiquetas de clase mediante `model.predict()` de Ultralytics.
- Deteccion de incumplimientos de seguridad (clases `no-hardhat`, `no-mask`, `no-safety vest`).
- Deteccion de vehiculos y maquinaria de obra (excavators, dump truck, mini-van, truck, wheel loader).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Prototipado academico de deteccion de EPI: el modelo sirve como punto de partida para estudiantes o investigadores que quieran reproducir un pipeline de fine-tuning de YOLOv8 sobre un dataset de seguridad laboral, gracias a su bajo coste computacional (YOLOv8n) y a su integracion directa con Ultralytics.
- Auditoria automatica de imagenes fijas de obra: se puede ejecutar `model.predict()` sobre fotografias de inspeccion para obtener cajas de casco, chaleco y personas, aunque el recall del 34,68 % limita su uso a escenarios de baja criticidad o como filtro preliminar.
- Generacion de etiquetas asistida en datasets propios: las detecciones del modelo pueden emplearse como preetiquetado semi-automatico de imagenes de obra, que luego un humano revisa y corrige antes de reentrenar.
- Demostraciones y material docente: por su tamano reducido y su formato `.pt` estandar, es adecuado para talleres sobre deteccion de objetos con Ultralytics, mostrando el ciclo completo de entrenamiento, evaluacion y despliegue.
- Integracion en pipelines de vision con camaras: el modelo puede conectarse a un flujo de captura de video (OpenCV o similar) para detectar personas y vehiculos en tiempo real en un entorno controlado, siempre que se acepte su precision limitada.
- Analisis de riesgos en imagenes historicas: permite cuantificar de forma aproximada la presencia de clases como `no-hardhat` o `no-safety vest` en un lote de imagenes para estudios exploratorios, no para sanciones ni decisiones operativas.
- Base para comparativas de modelos: sirve como referencia de un detector nano en tareas de nicho, frente a los que medir mejoras al ampliar el dataset o subir a variantes YOLOv8s/m.

## Benchmarks y rendimiento

Resultados de evaluacion en el split de test (34 imagenes) segun la model card:

| Metrica | Valor |
|---|---|
| Precision | 64,33 % |
| Recall | 34,68 % |
| mAP@50 | 35,23 % |
| mAP@50-95 | 23,19 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible. El propio autor indica que el rendimiento varia entre clases y que se necesita mas datos equilibrados antes de un despliegue real.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 1-2 GB para YOLOv8n a 640 px en FP16/FP32 (estimacion orientativa; no se indica en la model card).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una NVIDIA RTX 3060 o superior ejecuta la inferencia con holgura. Para entrenamiento, una RTX 4090 o una A100 acortan las 50 epocas, aunque el dataset es tan pequeno que incluso una GPU consumer basica es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: Ultralytics (`ultralytics`), exportacion a ONNX, TensorRT, OpenVINO, CoreML y TFLite mediante `model.export()`; tambien es posible servir con TorchServe o FastAPI envolviendo `model.predict()`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. YOLOv8n a 640 px suele alcanzar decenas de FPS en GPU consumer, pero no se aporta medicion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abdullah8718/construction-safety-yolov8` | YOLOv8n (aprox. 3,2 M, no indicado en la card) | Imagen 640 px | mAP@50 35,23 % en su test | no disponible | Hugging Face, 0 descargas |
| YOLOv8n preentrenado en COCO (Ultralytics) | aprox. 3,2 M | Imagen 640 px | mAP@50-95 aprox. 37,3 % en COCO val | AGPL-3.0 / licencia comercial Ultralytics | Ampliamente disponible |
| YOLOv8s preentrenado en COCO (Ultralytics) | aprox. 11,2 M | Imagen 640 px | mAP@50-95 aprox. 44,9 % en COCO val | AGPL-3.0 / licencia comercial Ultralytics | Ampliamente disponible |
| Detectores de EPI en datasets publicos (por ejemplo, modelos derivados de `keremberke/construction-safety-object-detection`) | variable | variable | no disponible | variable | no disponible |

La comparativa con los modelos preentrenados de Ultralytics es solo orientativa: miden tareas distintas (COCO frente a seguridad en obra) y no se han encontrado en la informacion disponible modelos comparables especificos de deteccion de EPI con resultados publicados.

## Limitaciones y advertencias

- Rendimiento bajo: recall del 34,68 % y mAP@50 del 35,23 % implican numerosos falsos negativos, inaceptables en seguridad laboral real.
- Dataset muy pequeno (398 imagenes, 34 de test), lo que limita la generalizacion y hace que las metricas tengan alta varianza.
- El autor advierte explicitamente de que es un proyecto experimental y que se necesitan datos de entrenamiento equilibrados y mejoras antes de un despliegue real.
- Rendimiento desigual entre clases: al haber clases con muy pocas instancias (por ejemplo, `safety net`, `safety shoes`, `gloves`), es probable que algunas clases se detecten muy mal, aunque no se aportan metricas por clase.
- Sesgos conocidos: no disponibles; al entrenarse solo con imagenes de un dataset concreto, puede fallar ante condiciones de iluminacion, angulos, resolucion o tipos de obra distintos.
- Riesgo de confusion entre clases semanticamente cercanas (`hardhat` frente a `no-hardhat`, `mask` frente a `no-mask`, `safety vest` frente a `no-safety vest`).
- Restricciones de licencia: la model card no declara licencia, por lo que no se puede asumir uso comercial sin consultar al autor. Ademas, Ultralytics YOLOv8 se distribuye bajo AGPL-3.0 o licencia comercial, lo que afecta a los pesos derivados.
- No apto para decisiones automaticas de seguridad, sanciones ni alertas criticas sin revision humana.
- Repositorio sin descargas ni likes y con tamano de 0,0 GB, lo que sugiere que los pesos podrian no estar subidos o ser muy ligeros; conviene verificar la disponibilidad de `best.pt` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/abdullah8718/construction-safety-yolov8
- Dataset utilizado: https://huggingface.co/datasets/keremberke/construction-safety-object-detection
- Documentacion de Ultralytics YOLOv8: https://docs.ultralytics.com/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
