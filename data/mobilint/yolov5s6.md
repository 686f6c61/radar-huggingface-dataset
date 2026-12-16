# mobilint/YOLOv5s6

## Resumen

YOLOv5s6 es una variante del detector de objetos YOLOv5 de Ultralytics, en su version "s6" orientada a resoluciones de entrada mayores (hasta 1280 px), distribuida por Mobilint como un modelo cuantizado en formato propietario MXQv7 para su plataforma Aries-RB. No es un modelo de lenguaje, sino un detector de objetos de una sola etapa basado en una red convolucional (CNN) con arquitectura tipo CSPDarknet y cabeza de deteccion anchor-based.

El modelo se publica como artefacto compilado y cuantizado (variante c0923-asym-gptq), con pesos en formato MXQv7 y soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8` del runtime de Mobilint. Su relevancia es practica: permite desplegar deteccion de objetos en el hardware acelerador de Mobilint con un peso de solo ~14,8 MB, manteniendo un mAP@[0.5:0.95] de 0,43821 sobre COCO val2017 (5000 muestras), lo que supone una retencion del 98,45 % respecto al modelo de referencia.

La ficha se centra en el artefacto publicado en Hugging Face; los detalles de entrenamiento originales corresponden al repositorio de Ultralytics/YOLOv5 y no se reproducen aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos de una etapa (familia YOLOv5, variante s6 de Ultralytics) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion asimetrica GPTQ (variante c0923-asym-gptq); modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo incluye tambien artefactos ONNX segun los tags |
| Tamano del artefacto | 14 784 486 bytes (~14,8 MB) |
| SHA-256 | a206a1f4ef95b70c8a7eb995238f911e8251b55b01eb0730c824c574fb46bfeb |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv5 (relacion: quantized) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de YOLOv5s6 de Ultralytics: una red convolucional de una etapa con backbone CSPDarknet, cuello PANet y cabeza de deteccion con anchors. La variante "s6" emplea una escala pequena (s) con un stride de salida P6, pensada para detectar objetos pequenos en imagenes de mayor resolucion que la variante estandar. El modelo publicado por Mobilint es una version cuantizada del original, generada mediante cuantizacion asimetrica GPTQ y compilada al formato MXQv7 para el runtime Aries-RB.

No se proporcionan en la informacion disponible datos sobre el numero de tokens (no aplica), la composicion del dataset de entrenamiento original ni si hubo tecnicas de ajuste fino adicionales. La evaluacion publicada corresponde a la release check 1.5.1 (run 20261205T102207Z-c99842ef, toolchain 2ce0bc8a4676) sobre COCO val2017 con 5000 muestras, con protocolo coco/coco-bbox-map@1.

## Capacidades

- Deteccion de objetos en imagenes (bounding boxes) sobre las clases de COCO.
- Deteccion a resoluciones elevadas gracias a la variante s6 (stride P6), adecuada para objetos pequenos.
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint.
- Inferencia cuantizada en hardware Aries-RB con un artefacto de ~14,8 MB.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni agentes: es exclusivamente un detector de objetos.
- No hay capacidades multilingues ni modo "thinking".

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con acelerador Aries-RB: el modelo cuantizado de ~14,8 MB cabe en memoria reducida y se ejecuta con los modos del runtime de Mobilint, lo que lo hace adecuado para camaras inteligentes y vigilancia.
- Analisis de imagenes de alta resolucion para objetos pequenos: la variante s6 con salida P6 mejora la deteccion de objetos de menor tamano en escenas complejas frente a las variantes s estandar.
- Automatizacion de inventario y conteo en retail: el detector puede localizar y contar productos en estanterias a partir de imagenes fijas o de video.
- Control de calidad industrial: deteccion de defectos o piezas en lineas de produccion mediante inferencia local en el acelerador, sin depender de la nube.
- Sistemas de asistencia a la conduccion o robotica: localizacion de peatones, vehiculos y obstaculos en imagenes de camara, con latencia baja al ejecutarse en hardware dedicado.
- Filtrado y moderacion de contenido visual: deteccion de objetos y regiones de interes en pipelines de procesamiento de imagenes antes de etapas posteriores.
- Prototipado rapido con ONNX: los tags indican soporte ONNX, lo que permite integrar el modelo en pipelines de inferencia estandar antes de portarlo al runtime de Mobilint.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP@[0.5:0.95] | 0,43821 | COCO val2017 (5000 muestras) | coco/coco-bbox-map@1 |
| Retencion de mAP@[0.5:0.95] | 98,45 % | COCO val2017 | respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (mAP@0.5, latencia, throughput) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el artefacto MXQv7 ocupa ~14,8 MB, por lo que el requisito de memoria es muy reducido.
- GPU recomendadas: el modelo esta compilado para la plataforma Aries-RB de Mobilint; no se especifican GPU convencionales (A100, H100, RTX 4090) en la informacion disponible.
- Compatibilidad con GPU consumer: no disponible; al ser un formato propietario MXQv7, la ejecucion depende del runtime de Mobilint. La variante ONNX podria ejecutarse en GPU convencionales mediante ONNX Runtime, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: runtime de Mobilint (Aries-RB) con modos `single`, `multi`, `global4` y `global8`; ONNX Runtime para el artefacto ONNX si esta incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5s6 (Mobilint, cuantizado) | no disponible | no aplica | mAP@[0.5:0.95] 0,43821 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/YOLOv5s6) |
| YOLOv5s6 (Ultralytics, original) | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 | GitHub Ultralytics |
| YOLOv8s / YOLO11s (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | GPL-3.0 / AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos detallados de los modelos alternativos en la informacion proporcionada; la comparativa se limita a la licencia y la disponibilidad.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial puede exigir cumplir obligaciones de copyleft; revisar antes de integrar en productos propietarios.
- Formato propietario MXQv7: la ejecucion esta ligada al runtime y al hardware de Mobilint (Aries-RB); no es portable a otros aceleradores sin conversion.
- Modelo cuantizado: la cuantizacion asimetrica GPTQ introduce una perdida de precision (retencion del 98,45 % en mAP@[0.5:0.95]) que puede afectar a objetos pequenos o clases poco representadas.
- Entrenado sobre COCO: el vocabulario de clases esta limitado a las 80 clases de COCO; no detecta categorias fuera de ese conjunto.
- Riesgo de falsos positivos y negativos en escenas con oclusion, objetos muy pequenos o condiciones de iluminacion adversas, comun en detectores de una etapa.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso conversacional requiere un componente adicional.
- No se han publicado datos de sesgo, latencia ni throughput en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5s6
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5s6
- Repositorio de Ultralytics YOLOv5: https://github.com/ultralytics/yolov5
