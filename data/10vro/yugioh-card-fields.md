# 10vro/yugioh-card-fields

## Resumen

`10vro/yugioh-card-fields` es un detector de objetos basado en YOLO11n (variante nano de Ultralytics) entrenado para localizar los ocho campos estructurales de una carta de Yu-Gi-Oh! ya enderezada y recortada: nombre, atributo, nivel, ilustracion, codigo de set, caja de efecto, ATK/DEF y passcode. Lo desarrolla el usuario 10vro y forma parte de un pipeline de vision por computador junto al modelo `yugioh-card-finder` (que recorta la carta de la foto) y el Space `yugioh-card-lens`, que orquesta ambos.

El modelo resuelve un paso concreto de un sistema OCR estructurado: en lugar de aplicar OCR a toda la imagen, segmenta primero cada campo para que un lector posterior extraiga el texto de zonas acotadas. Con 8 clases y una entrada de 640 px, es un modelo muy ligero pensado para ejecutarse en CPU o GPU de consumo dentro de una aplicacion web o movil.

Su relevancia es acotada pero clara: demuestra un flujo completo de anotacion automatica con SAM3 sobre unas 3.000 fotos de cartas publicadas en Reddit, con metricas de validacion solidas (mAP50 0,951) y licencia AGPL-3.0 heredada de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen `imgsz=640`) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; exportacion a otros formatos via Ultralytics) |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, archivo `fields.pt`) |
| Clases detectadas | `name`, `attribute`, `level`, `artwork`, `set_code`, `effect`, `atk_def`, `passcode` |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

YOLO11n es la variante nano de la familia YOLO11 de Ultralytics: un detector de una etapa con backbone CSP y cabeza de deteccion acoplada, disenado para inferencia de baja latencia. El modelo se entrena con 8 clases sobre cartas enderezadas a 826x1204 px y se evalua con `imgsz=640`.

Los datos de entrenamiento proceden de aproximadamente 3.000 fotografias de cartas de Yu-Gi-Oh! publicadas en Reddit, anotadas de forma automatica con SAM3 (Segment Anything Model 3). No se indica el numero exacto de imagenes tras el filtrado, la division train/val ni si hubo aumentos de datos o ajuste fino posterior. El autor no documenta el proceso de generacion de cajas a partir de las mascaras de SAM3.

## Capacidades

- Deteccion de 8 campos estructurales en cartas de Yu-Gi-Oh! enderezadas y recortadas.
- Localizacion de cajas delimitadoras con puntuacion de confianza por clase.
- Inferencia sobre imagen RGB con resolucion de entrada configurable (`imgsz=640` por defecto).
- Deteccion implicita de orientacion: una carta sin `artwork` ni `effect` suele estar boca abajo, y comparar las puntuaciones en ambas orientaciones permite deducir cual es la correcta.
- Integracion con el ecosistema Ultralytics (exportacion a ONNX, TensorRT, OpenVINO, CoreML, etc., segun la libreria).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de objetos.

## Casos de uso

- Digitalizacion de colecciones: dado un lote de fotos de cartas, el modelo segmenta cada campo para que un OCR posterior extraiga nombre, ATK/DEF, nivel y efecto sin leer ruido de fondo ni ilustraciones.
- Tasacion y catalogacion automatica: combinado con una base de datos de cartas, el `passcode` y el `set_code` detectados permiten identificar la edicion exacta y consultar precios de mercado.
- Verificacion de autenticidad: la coherencia entre los campos detectados (por ejemplo, `attribute` y el texto de `effect`) sirve como senal para detectar cartas falsas o mal escaneadas.
- Clasificacion de cartas boca abajo: la ausencia simultanea de `artwork` y `effect` permite marcar la carta como no visible y solicitar una nueva captura, util en apps de escaneo en movil.
- Construccion de mazos asistida: al extraer nombre y efecto de cada carta, un sistema puede sugerir sinergias o comprobar legalidad de formato sin intervencion manual.
- Pipeline de anotacion para nuevos datasets: el detector sirve como preanotador sobre imagenes nuevas de cartas, reduciendo el coste de etiquetado manual antes de reentrenar.
- Demo interactiva en navegador: el Space `yugioh-card-lens` lo usa junto al card finder para ofrecer un flujo completo de foto a ficha estructurada.

## Benchmarks y rendimiento

Metricas de validacion reportadas por el autor (procedentes del entrenamiento):

| Metrica | Valor |
|---|---|
| mAP50 | 0,951 |
| mAP50-95 | 0,858 |
| Precision | 0,905 |
| Recall | 0,920 |

No se han publicado resultados de benchmarks comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de YOLO11n (del orden de millones de parametros) la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA, y en CPU con latencia aceptable para uso interactivo.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o CoreML; tambien es posible ejecutarlo con `huggingface_hub` + `ultralytics` tal como muestra la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros detectores de campos de cartas. Como referencia de categoria, se puede situar frente a otros detectores YOLO de Ultralytics:

| Modelo | Tarea | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `10vro/yugioh-card-fields` (YOLO11n) | Deteccion de 8 campos de carta Yu-Gi-Oh! | no disponible | AGPL-3.0 | Hugging Face |
| `10vro/yugioh-card-finder` | Localizacion y recorte de la carta completa | no disponible | AGPL-3.0 (presumible) | Hugging Face |
| YOLO11n generico (Ultralytics) | Deteccion de 80 clases COCO | no disponible | AGPL-3.0 | Ultralytics |

No disponible informacion sobre modelos equivalentes de terceros para esta tarea especifica.

## Limitaciones y advertencias

- En cartas magicas y de trampa a veces detecta el texto "ATK"/"DEF" dentro de la caja de efecto como `atk_def`; el autor recomienda comprobar primero el campo `attribute`.
- En cartas invertidas las puntuaciones bajan; es necesario comparar ambas orientaciones para determinar la correcta.
- El modelo asume que la carta ya esta enderezada y recortada a 826x1204 px; no realiza la correccion de perspectiva por si mismo.
- La licencia AGPL-3.0 de Ultralytics impone obligaciones de copyleft para uso en red y puede resultar incompatible con productos propietarios; conviene revisar el uso comercial.
- El entrenamiento se basa en fotos de Reddit anotadas automaticamente con SAM3, por lo que puede heredar sesgos de iluminacion, calidad y variedad de las imagenes fuente.
- No se documentan tasas de error por clase ni evaluacion en dominios distintos (por ejemplo, escaneos planos frente a fotos con flash).
- No dispone de ningun componente linguistico: cualquier extraccion de texto requiere un OCR adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/10vro/yugioh-card-fields
- Card finder relacionado: https://huggingface.co/10vro/yugioh-card-finder
- Space demo: https://huggingface.co/spaces/10vro/yugioh-card-lens
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
