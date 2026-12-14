# Hieule1/YOLO11_WoodCounterV2

## Resumen

YOLO11 WoodCounter v2 es un detector de objetos especializado en una unica tarea: localizar el extremo de cada tabla en la cara frontal de un paquete de madera apilada, de modo que el numero de tablas pueda contarse de forma automatica. Lo desarrolla el usuario Hieule1 y es el modelo que da soporte a la aplicacion GNL Vision: Wood Counter (repositorio GNL-System/gnl-vision), sustituyendo a la version anterior v1 (endface_v1.onnx). Esta construido sobre la arquitectura Ultralytics YOLO11s con cabeza de deteccion, exportado a ONNX con Ultralytics 8.4.215 en forma estatica.

El modelo resuelve un problema industrial concreto: el conteo manual de tablas en paquetes de madera aserrada es lento y propenso a errores, y este detector permite automatizarlo a partir de una fotografia. Su relevancia practica radica en que combina un detector ligero (37,9 MB) con una capa de postproceso (conteo por rejilla) que corrige la mayoria de los errores del detector puro, logrando 5 tablas erroneas sobre 4.408 en una validacion con paquetes contados a mano.

La version 2 mantiene la misma arquitectura y las mismas fotos publicas que v1, pero anade copias de modos de fallo (sombras duras, compresion JPEG de movil, desenfoque, polvo y reflejos) y un aumento de datos mas agresivo para fotos no totalmente frontales. La entrada es un tensor float32 de forma [1, 3, 640, 640] en RGB con valores 0-1 y relleno gris 114; la salida es un tensor [1, 5, 8400] con cx, cy, w, h y score por ancla, sin NMS incorporado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11s, cabeza de deteccion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640 x 640) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (forma estatica, 37,9 MB, SHA-256 37a0a7ff35480a34f960ab9ed4bd31974a6f0c63638739a56cb8fdce0ff19ead) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11s de Ultralytics con una unica clase (`0 = board_end`), exportado a ONNX con forma estatica. La entrada `images` es un tensor float32 [1, 3, 640, 640] en RGB con valores normalizados a 0-1 y letterbox con relleno gris 114; la salida `output0` es un tensor float32 [1, 5, 8400] que contiene cx, cy, w, h y score por ancla en el espacio de 640 px, sin NMS aplicado. El modelo fue entrenado sobre teselas de 640 px en las que el extremo tipico de una tabla mide unos 40 px de diagonal (√(w·h)), dato clave para el preprocesado.

El entrenamiento de v2 parte de las mismas fotos publicas que v1, pero incorpora copias de modos de fallo: sombras duras, compresion JPEG de movil, desenfoque y desenfoque de movimiento, desvanecimiento, polvo y reflejos (la mitad de las fotos reciben una copia extra). Ademas se aplica un aumento de datos mas fuerte para fotos no perfectamente frontales, con perspectiva 0.001 y rotacion de ±5 grados. No se especifica el numero de imagenes de entrenamiento ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Deteccion de objetos de una sola clase: localiza el extremo de cada tabla (`board_end`) en la cara frontal de un paquete de madera.
- Salida de cajas delimitadoras con puntuacion de confianza por ancla, en formato cx, cy, w, h, score.
- Funcionamiento sobre imagenes fijas de 640 x 640 con letterbox, pensado para procesarse por teselas con solapamiento.
- Integracion con la aplicacion Wood Counter, que aporta encuadre, redimensionado, teselado, fusion de cajas, conteo por rejilla y marcado por color de confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Conteo automatico de tablas en el patio de una serreria: se fotografia la cara frontal de un paquete, la aplicacion recorta el paquete, redimensiona para que la tabla tipica mida unos 40 px, tesela en bloques de 640 x 640 con 20 % de solapamiento y aplica el conteo por rejilla para obtener el numero de tablas.
- Control de inventario y trazabilidad: integrado en el backend de GNL Vision, el modelo permite registrar el numero de tablas de cada paquete entrante o saliente sin conteo manual, reduciendo el tiempo de inspeccion.
- Verificacion de pedidos en muelles de carga: una foto rapida del paquete permite comparar el conteo detectado con el numero declarado en el albaran y marcar discrepancias.
- Auditoria de calidad en produccion: el marcado amarillo de la aplicacion para paquetes con tablas finas e irregulares con huecos permite al operario revisar manualmente solo los casos dudosos, en lugar de contar todos.
- Generacion de datos de entrenamiento: la aplicacion permite introducir el conteo manual en el campo Hand count, de modo que cada paquete contado a mano se convierte en dato de entrenamiento o test para la siguiente version del modelo.
- Despliegue en dispositivos de borde: al ser un ONNX de 37,9 MB y ejecutarse con onnxruntime en CPU (proveedor CPUExecutionProvider en el ejemplo del autor), puede correr en un portatil o mini-PC en el propio patio sin GPU dedicada.
- Investigacion en vision industrial: sirve como punto de partida para tareas de deteccion densa de objetos repetidos y alineados, donde el postproceso por rejilla supera al conteo directo de cajas.

## Benchmarks y rendimiento

Resultados sobre 7 paquetes del patio del autor, 4.408 tablas, contados a mano y no usados en entrenamiento:

| Metodo de conteo | Tablas erroneas (total) | Paquetes exactos |
|---|---|---|
| Contar las cajas que encuentra el modelo | 250 | 0 / 7 |
| Aplicacion Wood Counter: conteo por rejilla (filas x columnas por pila, filas desde la foto cuando hay huecos) | 5 | 6 / 7 |
| Modelo v1 con el conteo por rejilla de la aplicacion | 25 | 4 / 7 |

El detector por si solo se queda en torno al 2 % de error en la mayoria de paquetes, pero sobre-detecta en tablas finas e irregulares con huecos entre ellas (en un paquete genero 699 cajas para 564 tablas). El conteo por rejilla de la aplicacion corrige la mayor parte de ese error y marca en amarillo los paquetes susceptibles de revision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO mAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU con onnxruntime en el ejemplo del autor, sin requisitos de GPU documentados.
- GPU recomendadas: no disponibles; al ser un ONNX de 37,9 MB y entrada 640 x 640, cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura, pero no hay datos oficiales.
- Cabe en GPU consumer: si, con cualquier GPU con al menos unos pocos GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: onnxruntime (CPUExecutionProvider en el ejemplo), backend FastAPI de GNL Vision con uvicorn en el puerto 8000, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11 WoodCounter v2 | no disponible (YOLO11s) | 640 x 640 fija | 5 tablas erroneas sobre 4.408 con conteo por rejilla; 250 con conteo directo de cajas | MIT | Hugging Face, ONNX |
| YOLO11 WoodCounter v1 | no disponible (YOLO11s) | 640 x 640 fija | 25 tablas erroneas sobre 4.408 con conteo por rejilla; 4/7 paquetes exactos | no disponible | Hugging Face, ONNX |
| YOLO11s generico (Ultralytics) | no disponible | 640 x 640 fija | no evaluado en esta tarea; requiere reentrenamiento para detectar `board_end` | AGPL-3.0 / comercial segun Ultralytics | Amplia |

La comparativa con detectores genericos no es directa: este modelo esta especializado en una unica clase y su rendimiento solo es interpretable dentro de la tarea de conteo de tablas. No se dispone de datos de otros modelos especializados en conteo de madera en la informacion proporcionada.

## Limitaciones y advertencias

- El detector por si solo sobre-detecta en tablas finas e irregulares con huecos entre ellas; un paquete genero 699 cajas para 564 tablas. El conteo fiable requiere el postproceso por rejilla de la aplicacion.
- El conteo directo de cajas no logro ningun paquete exacto en la validacion (0 de 7), por lo que usar el modelo sin la capa de conteo por rejilla produce resultados poco fiables.
- El encuadre es critico: un encuadre que corta la ultima fila pierde esa fila; la aplicacion ensancha encuadres que cortan tablas por la mitad, pero no los que omiten filas completas.
- El modelo fue entrenado con tablas de unos 40 px de diagonal en teselas de 640 px; usar otra escala sin redimensionar degrada la deteccion.
- No se documentan sesgos conocidos, riesgos de alucinacion (no aplica a un detector) ni limitaciones de idioma (no procesa texto).
- La licencia MIT permite uso comercial, pero el modelo deriva de Ultralytics YOLO11s, cuya licencia original (AGPL-3.0 o comercial) puede imponer obligaciones adicionales; conviene verificar la compatibilidad antes de un despliegue comercial.
- No hay informacion sobre cuantizaciones, latencia, throughput ni requisitos de GPU; el unico modo de ejecucion documentado es ONNX en CPU.
- El repositorio tiene 0 descargas y 0 likes, y el modelo se creo en noviembre de 2026; la validacion se limita a 7 paquetes del patio del autor, una muestra pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hieule1/YOLO11_WoodCounterV2
- Version anterior v1: https://huggingface.co/Hieule1/YOLO11_WoodCounterV1
- Repositorio de la aplicacion GNL Vision: https://github.com/GNL-System/gnl-vision
