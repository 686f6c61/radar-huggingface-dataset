# arianaanna/parking-vehicle-orientation

## Resumen

`arianaanna/parking-vehicle-orientation` es un modelo de deteccion de objetos basado en la familia YOLO26 de Ultralytics, publicado por el usuario arianaanna. Resuelve una tarea muy concreta dentro de la vision por computador aplicada a vigilancia: determinar si cada vehiculo de un aparcamiento muestra al camara su parte frontal (`front`) o trasera (`rear`). Se distribuye en dos variantes, `yolo26n` (2,38 M de parametros) y `yolo26s` (9,47 M de parametros), ambas entrenadas a resolucion de entrada de 960 px sobre imagenes de camaras de vigilancia de 1920x1080.

El modelo es relevante porque cubre un nicho poco servido: la orientacion de vehiculos en aparcamientos, util para logica de acceso, control de aforo, analitica de ocupacion y sistemas de gestion de plazas. La variante `yolo26n` ocupa apenas 5,4 MB en pesos PyTorch (9,6 MB en ONNX) y alcanza unos 7 ms por imagen en una RTX 3090, lo que permite despliegues en tiempo real sobre hardware modesto.

La informacion disponible es limitada en varios frentes: el conjunto de datos es privado, el repositorio pesa 0,0 GB y no se publican detalles del dataset de preentrenamiento de los modelos base YOLO26. Ademas, la licencia AGPL-3.0 condiciona de forma importante su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2,38 M (`yolo26n`) / 9,47 M (`yolo26s`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt` y ONNX `.onnx` sin cuantizar) |
| Idiomas soportados | zh, en (etiquetas de documentacion; las clases son `front` y `rear`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y ONNX (`best.onnx`, solo variante `yolo26n`, entrada 960x960) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 de dos clases, entrenado mediante fine-tuning sobre los checkpoints `yolo26n.pt` y `yolo26s.pt` de Ultralytics. La salida es una caja delimitadora del vehiculo completo etiquetada como `front` (id 0) o `rear` (id 1), no un recorte de la parte frontal o trasera. La arquitectura interna de YOLO26 (backbone, cuello y cabeza) no se detalla en la informacion proporcionada; si se indica que la funcion de perdida emplea `l1_loss` en lugar de DFL, un cambio respecto a generaciones anteriores de YOLO.

Ambas variantes se entrenaron con la misma configuracion: 100 epocas, batch 16, `imgsz=960`, optimizador `auto`, learning rate inicial 0,01, `close_mosaic=10`, `patience=30`, seed 0 y precision AMP, sobre una NVIDIA RTX 3090 con Ultralytics 8.4.161. El dataset de entrenamiento es privado y consta de 140 imagenes de 1920x1080 con 898 cajas anotadas (558 `front` y 340 `rear`), divididas por tiempo en 112 imagenes de entrenamiento (722 cajas) y 28 de validacion (176 cajas) para evitar fuga entre fotogramas adyacentes. No se especifica el dataset de preentrenamiento de los modelos base ni si hubo tecnicas de aumento adicionales mas alla del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de vehiculos en imagenes de camaras de vigilancia de aparcamientos, con caja completa y clasificacion de orientacion (`front` / `rear`).
- Inferencia en tiempo real: aproximadamente 7 ms por imagen en RTX 3090 a `imgsz=960` (unos 140 FPS), desglosados en 2,5 ms de preprocesado, 3,5 ms de inferencia y 1,0 ms de postprocesado.
- Exportacion a ONNX para la variante `yolo26n` (entrada 960x960), util para despliegue con `onnxruntime` u otros runtimes.
- Integracion directa con el ecosistema Ultralytics: API Python (`YOLO(...).predict(...)`) y CLI (`yolo predict`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni agentes: es exclusivamente un detector de objetos.
- No se documentan capacidades multilingues mas alla de las etiquetas de clase y la documentacion bilingue zh/en.

## Casos de uso

- Control de acceso en aparcamientos: el modelo permite saber si un vehiculo entra de frente o de espaldas, lo que puede alimentar logica de apertura de barreras o de registro direccional en camaras de entrada y salida.
- Analitica de ocupacion y rotacion de plazas: clasificar la orientacion de cada vehiculo en una imagen fija permite inferir si una plaza esta ocupada y en que sentido, util para paneles de gestion de aparcamientos.
- Deteccion de maniobras anómalas: en combinacion con seguimiento multiobjeto (no incluido en el modelo), la etiqueta `front`/`rear` ayuda a distinguir maniobras de marcha atras o giros en pasillos estrechos.
- Auditoria de plazas reservadas: verificar que un vehiculo ocupa una plaza en la orientacion esperada (por ejemplo, plazas de carga o minusvalidos con acceso trasero) en imagenes capturadas periodicamente.
- Sistemas de vision en el borde: la variante `yolo26n` en ONNX (9,6 MB) cabe en dispositivos embebidos o mini-PC con GPU integrada para procesar camaras de aparcamiento a baja latencia.
- Prototipado rapido de pipelines de vision: gracias a la API de Ultralytics, se puede integrar en notebooks o scripts de investigacion para etiquetar automaticamente nuevos fotogramas de aparcamientos y acelerar el etiquetado asistido.
- Monitorizacion de flotas en parkings corporativos: contar entradas y salidas por orientacion para conciliar inventario de vehiculos en instalaciones con camaras fijas.

## Benchmarks y rendimiento

Los datos publicados corresponden a la validacion sobre 28 imagenes (176 cajas) del conjunto privado. No hay comparacion con modelos externos.

| Version | Precision | Recall | mAP50 | mAP50-95 | Mejor epoca | GFLOPs @640 / @960 |
|---|---|---|---|---|---|---|
| `yolo26n` | 0,938 | 0,937 | 0,958 | 0,890 | 85 | 5,3 / 12,3 |
| `yolo26s` | 0,915 | 0,896 | 0,957 | 0,895 | 82 | 20,8 / 47,4 |

Desglose por clase de `yolo26n` (revalidado con los pesos subidos, RTX 3090, `imgsz=960`, Ultralytics 8.4.161):

| Clase | Instancias | Precision | Recall | mAP50 | mAP50-95 |
|---|---|---|---|---|---|
| all | 176 | 0,938 | 0,937 | 0,959 | 0,890 |
| front | 120 | 0,962 | 0,933 | 0,976 | 0,917 |
| rear | 56 | 0,913 | 0,940 | 0,941 | 0,863 |

En la epoca 100 los valores caen ligeramente: `yolo26n` obtiene 0,937 / 0,868 (mAP50 / mAP50-95) y `yolo26s` 0,946 / 0,875. No se han publicado resultados de benchmarks estandar (COCO, MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por tamano de pesos (5,4 MB en `yolo26n`, 20,3 MB en `yolo26s`) y resolucion de entrada 960x960, el consumo es bajo, del orden de cientos de MB a 1-2 GB segun batch y runtime; no se proporciona una cifra oficial.
- GPU recomendadas: RTX 3090 es la GPU empleada para entrenamiento y validacion; cualquier GPU NVIDIA con soporte CUDA es adecuada para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en hardware integrado para `yolo26n` en ONNX, aunque no se aportan mediciones fuera de la RTX 3090.
- Opciones de despliegue: Ultralytics (PyTorch), `onnxruntime` para la variante ONNX de `yolo26n`, y previsiblemente exportaciones adicionales de Ultralytics (TensorRT, OpenVINO) no documentadas en la ficha.
- Latencia y throughput: unos 7 ms por imagen en RTX 3090 a `imgsz=960` (2,5 ms preprocesado + 3,5 ms inferencia + 1,0 ms postprocesado), aproximadamente 140 FPS para `yolo26n`. La velocidad de `yolo26s` no se midio por separado.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros detectores en la informacion proporcionada. Como referencia estructural, se puede contrastar con los modelos base de la propia familia y con detectores genericos:

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `parking-vehicle-orientation` (`yolo26n`) | 2,38 M | 960x960 | mAP50-95 0,890 (validacion propia, 28 imagenes) | AGPL-3.0 | Hugging Face |
| `parking-vehicle-orientation` (`yolo26s`) | 9,47 M | 960x960 | mAP50-95 0,895 (validacion propia, 28 imagenes) | AGPL-3.0 | Hugging Face |
| YOLO26n / YOLO26s base (Ultralytics) | 2,38 M / 9,47 M | 640 (estandar) | no disponible en la informacion | AGPL-3.0 (uso comercial requiere licencia Ultralytics) | Ultralytics |
| Detectores genericos COCO (p. ej. YOLOv8n) | no disponible | 640 | no comparable: no predicen orientacion front/rear | AGPL-3.0 | Ultralytics |

La comparativa con otros detectores especializados en orientacion de vehiculos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Unica escena: los datos provienen de un unico aparcamiento y no se ha validado la generalizacion a otras instalaciones, angulos de camara, iluminaciones o condiciones meteorologicas.
- Dataset muy pequeno: 140 imagenes y 176 cajas de validacion; las metricas tienen alta varianza y no se realizo validacion cruzada ni multiples seeds, por lo que diferencias de decimas entre `yolo26n` y `yolo26s` no deben sobreinterpretarse.
- Sensibilidad a la resolucion: el autor advierte que reducir `imgsz` de 960 a 640 degrada notablemente el rendimiento porque los vehiculos lejanos ocupan pocos pixeles en imagenes 1920x1080.
- Riesgo de alucinacion y falsos positivos: como todo detector, puede producir cajas espurias o clasificar mal la orientacion en vehiculos parcialmente ocultos, con poca luz o con angulos muy oblicuos; no se aportan tasas de error especificas por condicion.
- Sesgos: no se documentan sesgos demograficos ni geograficos, pero el conjunto proviene de un unico pais y tipo de aparcamiento, lo que puede sesgar el rendimiento hacia tipos de vehiculo y senalizacion locales.
- Licencia AGPL-3.0: cualquier uso en red (SaaS, API publica) obliga a liberar el codigo fuente derivado; para uso comercial propietario se requiere una licencia comercial de Ultralytics o una exencion expresa. Es un caveat critico para produccion.
- Dependencia de Ultralytics: el modelo se distribuye en formato Ultralytics y hereda sus condiciones de uso y su ecosistema; no se garantiza compatibilidad con otros frameworks sin exportacion.
- El repositorio no incluye imagenes reales ni anotaciones por privacidad (los datos de entrenamiento contienen matriculas y vehiculos identificables), lo que impide reproducir el entrenamiento o auditar el dataset.
- No se documentan pesos cuantizados (INT8, FP16) ni versiones TensorRT/OpenVINO, lo que limita el despliegue optimizado en el borde sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianaanna/parking-vehicle-orientation
- Documentacion de Ultralytics YOLO: https://docs.ultralytics.com/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
- No se han encontrado en la informacion proporcionada articulos, papers, blogs, demos ni repositorios adicionales especificos de este modelo.
