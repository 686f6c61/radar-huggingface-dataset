# antareep-18/dlp-mosquito-yolo11l

## Resumen

dlp-mosquito-yolo11l es un modelo de deteccion de objetos basado en Ultralytics YOLO11l, ajustado por el usuario antareep-18 para la deteccion y clasificacion de seis tipos de mosquito en condiciones de baja luminosidad. El modelo parte de la arquitectura YOLO11 en su variante "large" y ha sido reentrenado sobre un conjunto de datos especifico de mosquitos, con el objetivo de identificar especies como Aedes aegypti, Aedes albopictus, Anopheles, Culex, Culiseta y el complejo Japonicus/Koreicus.

La relevancia de este modelo radica en su aplicacion a salud publica y vigilancia entomologica: la deteccion automatica de especies de mosquito vectoras permite monitorizar poblaciones en trampas inteligentes o en flujos de imagen de camaras de bajo coste. El modelo reporta un mAP@0.5 de 0.4131 y un mAP@0.5:0.95 de 0.3174 en validacion, lo que indica un rendimiento moderado y un margen de mejora considerable.

Se trata de un modelo de nicho, sin descargas ni interacciones registradas en el momento de la consulta, con licencia no especificada y sin informacion sobre idiomas (dato irrelevante para una tarea de vision). Su utilidad practica depende de la validacion en el dominio concreto de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante large, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch .pt; compatible con exportacion a ONNX/TensorRT via Ultralytics) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11l, un detector de objetos de una sola etapa (single-stage) de la familia Ultralytics, que emplea un backbone convolucional con modulos de atencion y un cabezal de deteccion anclado libre. La variante "large" equilibra precision y coste computacional dentro de la familia YOLO11. El ajuste fino se ha realizado sobre un dataset de imagenes de mosquitos en condiciones de baja luminosidad, con seis clases de especie.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, las tecnicas de aumento de datos empleadas ni si se aplicaron estrategias de regularizacion o destilacion. La model card unicamente reporta los resultados de validacion (mAP@0.5 = 0.4131 y mAP@0.5:0.95 = 0.3174) y un ejemplo de inferencia con `imgsz=640`, `conf=0.001` y `augment=True`, lo que sugiere el uso de test-time augmentation para maximizar el recall en la evaluacion.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica mosquitos en seis categorias (aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus).
- Clasificacion de especie integrada en el cabezal de deteccion (deteccion con clase).
- Funcionamiento en condiciones de baja luminosidad (según la denominacion del modelo).
- Inferencia por imagen individual mediante la API de Ultralytics (`model.predict`).
- Soporte de test-time augmentation (`augment=True`) para mejorar la robustez en la evaluacion.
- Exportacion a otros formatos (ONNX, TensorRT, CoreML, etc.) a traves de las utilidades de Ultralytics, aunque no se documenta explicitamente en la model card.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingues.

## Casos de uso

- Vigilancia entomologica automatizada: el modelo puede procesar imagenes de trampas de mosquitos para contar y clasificar especies, facilitando la monitorizacion de poblaciones vectoras en programas de salud publica.
- Trampas inteligentes con camara: integrado en dispositivos de bajo consumo (tras exportacion a ONNX o TensorRT), permite la deteccion en el borde (edge) de mosquitos capturados y el envio de alertas.
- Estudios de biodiversidad: clasificacion de capturas en muestreos de campo para estimar la distribucion de especies de culicidos en una region.
- Control de vectores en entornos urbanos: deteccion temprana de Aedes aegypti y albopictus en puntos de vigilancia para activar protocolos de fumigacion o eliminacion de criaderos.
- Investigacion academica: base para experimentos de deteccion de insectos en condiciones de baja luminosidad, con posibilidad de reentrenamiento o comparacion con otros detectores.
- Preprocesado en pipelines de analisis de imagenes de microscopia o trampas de luz: filtrado y etiquetado automatico de imagenes antes de la revision por entomologos.
- Educacion y divulgacion: demostraciones de vision por computador aplicada a la entomologia con un modelo ligero y facil de desplegar.

## Benchmarks y rendimiento

| Metrica (validacion, top-1 box por imagen) | Valor |
|---|---|
| mAP@0.5 | 0.4131 |
| mAP@0.5:0.95 | 0.3174 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores reportados corresponden exclusivamente al conjunto de validacion del autor y no permiten una comparacion directa con detectores genericos sin conocer el dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para una variante YOLO11l en FP32 a 640x640 se estima un consumo en torno a 2-4 GB, aunque no se confirma en la model card.
- GPU recomendadas: no especificadas. Por el tamano de la variante "large", es adecuada para GPU de consumo como RTX 3060/4060 en adelante, y para GPU de datacenter (A100, H100) en despliegues de alto throughput.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con al menos 4-6 GB de VRAM, aunque no se documenta.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX Runtime, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dlp-mosquito-yolo11l | YOLO11l (fine-tune) | no disponible | no aplica | 0.4131 | no disponible | Hugging Face |
| YOLO11l (COCO, preentrenado) | YOLO11l | no disponible | no aplica | no comparable (clases COCO) | AGPL-3.0 (Ultralytics) | Ultralytics |
| YOLOv8l (COCO) | YOLOv8l | no disponible | no aplica | no comparable (clases COCO) | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone de modelos comparables especificos de deteccion de mosquitos en la informacion proporcionada. La comparacion con detectores genericos no es directa porque las clases y el dataset de evaluacion difieren.

## Limitaciones y advertencias

- Rendimiento moderado: un mAP@0.5 de 0.4131 indica que el modelo comete errores frecuentes de localizacion y clasificacion; no es apto para decisiones criticas sin revision humana.
- Dataset de entrenamiento no documentado: se desconoce el numero de imagenes, la distribucion de clases y las condiciones de captura, lo que impide evaluar su generalizacion.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de un despliegue en produccion.
- Sesgo potencial hacia las condiciones de baja luminosidad y al tipo de camara del dataset original; el rendimiento puede degradarse con otras condiciones de iluminacion, resoluciones o especies no representadas.
- Riesgo de falsos positivos y negativos en imagenes con mosquitos parcialmente ocluidos, solapados o de tamano muy reducido.
- Sin informacion sobre sesgos geograficos: la distribucion de especies puede variar por region y el modelo podria no cubrir bien poblaciones locales.
- Modelo de nicho con cero descargas y sin validacion independiente por la comunidad; usar con cautela y validar en el dominio propio.
- No apto para tareas de texto, razonamiento ni agentes; su uso esta limitado a vision por computador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antareep-18/dlp-mosquito-yolo11l
- Ultralytics YOLO11 (documentacion): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
