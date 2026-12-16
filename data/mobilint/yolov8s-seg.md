# mobilint/YOLOv8s-seg

## Resumen

YOLOv8s-seg es la variante "small" del modelo de segmentacion de instancias YOLOv8 de Ultralytics, redistribuido por Mobilint como un artefacto cuantizado en formato MXQv7 para su acelerador Aries-RB. El modelo original resuelve la tarea de segmentacion de instancias (deteccion de objetos con mascara por instancia) en una sola pasada de red, y esta publicacion concreta proporciona el binario compilado y verificado para el hardware de Mobilint, no los pesos en formato estandar.

La relevancia de esta ficha es practica: Mobilint publica un "release check" reproducible con metricas de evaluacion sobre COCO val2017 (5000 muestras) y un hash de toolchain, lo que permite auditar la fidelidad de la cuantizacion frente al modelo base. El resultado reportado es un mAP50-95 de 0,35843, con una retencion del 99,4 % respecto al modelo de referencia, lo que indica una perdida de precision muy baja tras la compilacion.

Se trata de un modelo de vision por computador de ~11,2 M de parametros (variante "s" de YOLOv8) con licencia AGPL-3.0, orientado a despliegue en el silicio de Mobilint y no a inferencia generica en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8 (backbone CSPDarknet + neck PAN-FPN + cabeza de segmentacion) |
| Parametros totales | ~11,2 M (variante "s" de YOLOv8; no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); modos soportados: single, multi, global4, global8 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (binario compilado para Aries-RB); el modelo base esta en formato Ultralytics/ONNX |

## Arquitectura y entrenamiento

YOLOv8s-seg es una red convolucional de una etapa para segmentacion de instancias. El backbone extrae caracteristicas multiescala, el neck PAN-FPN las fusiona y la cabeza produce simultaneamente cajas delimitadoras, clases y mascaras por instancia (prototipos de mascara combinados con coeficientes por deteccion). La variante "s" (small) es un compromiso entre latencia y precision dentro de la familia YOLOv8.

El modelo base fue entrenado por Ultralytics sobre COCO y datasets adicionales; esta publicacion de Mobilint no documenta el proceso de entrenamiento original, solo el proceso de compilacion y cuantizacion al formato MXQv7 para el acelerador Aries-RB. El release check 1.5.1 (run `20261205T091459Z-f56b0353`, toolchain `2ce0bc8a4676`) evalua el binario sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-mask-map@1`, obteniendo mAP50-95 = 0,35843 y una retencion del 99,40 % respecto al modelo de referencia. El binario MXQv7 ocupa 15 219 392 bytes (unos 15,2 MB) con SHA-256 `0c21bb49d3d6f12e01b35137edcd672a00a7f805205ffb747b884383c4b50ffe`.

## Capacidades

- Segmentacion de instancias: deteccion de objetos y generacion de mascara binaria por instancia en una sola pasada.
- Deteccion de objetos con cajas delimitadoras y clases COCO (80 categorias).
- Inferencia en cuatro modos de ejecucion del acelerador: single, multi, global4 y global8.
- Ejecucion compilada para el acelerador Aries-RB de Mobilint (no es un modelo de proposito general para GPU).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Segmentacion de objetos en pipelines de vision industrial: el modelo produce mascaras por instancia utiles para medir areas, contar piezas o detectar defectos en lineas de produccion, con latencia baja al ejecutarse compilado en el acelerador Aries-RB.
- Analisis de imagenes medicas o cientificas de segmentacion generica: al estar entrenado sobre COCO, sirve como punto de partida para tareas de segmentacion de instancias con categorias cercanas a las de COCO (personas, vehiculos, animales, utensilios).
- Preprocesado para sistemas de videoanalisis: deteccion y segmentacion de personas y vehiculos en fotogramas para alimentar contadores, trazadores o sistemas de control de aforo.
- Automatizacion de etiquetado (pre-anotacion): generar mascaras iniciales que un anotador humano revisa, reduciendo el coste de construir datasets propios de segmentacion.
- Robotica y navegacion: segmentacion de obstaculos y objetos del entorno en tiempo real en dispositivos embebidos con acelerador Aries-RB.
- Investigacion en cuantizacion y compilacion de modelos: el release check reproducible con hashes de toolchain y dataset permite comparar fidelidad de cuantizacion entre versiones del compilador de Mobilint.
- Demos y prototipos de segmentacion en el borde: al ocupar ~15 MB el binario compilado, cabe en dispositivos con memoria muy limitada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 (mascara) | 0,35843 | COCO val2017 (5000 muestras) | coco/coco-mask-map@1 |
| Retencion mAP50-95 | 99,40 % | COCO val2017 | respecto al modelo de referencia |
| Tamano del binario MXQv7 | 15 219 392 bytes | — | — |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (mAP50, latencia, throughput) ni comparativas con el modelo base en formato ONNX/PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU generica; el artefacto esta compilado para el acelerador Aries-RB de Mobilint, no para CUDA.
- GPU recomendadas: no aplica; el modelo MXQv7 no se ejecuta en A100, H100 ni RTX 4090 sin reconversion al modelo base Ultralytics/YOLOv8.
- Cabe en GPU consumer: solo si se usa el modelo base Ultralytics/YOLOv8 en formato PyTorch/ONNX, no este binario MXQv7.
- Opciones de despliegue: runtime de Mobilint para Aries-RB (libreria `mobilint`); para GPU/CPU habria que partir del modelo base Ultralytics/YOLOv8 y exportarlo a ONNX, TensorRT o similar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8s-seg (Mobilint, MXQv7) | ~11,2 M | Segmentacion de instancias | no aplica | AGPL-3.0 | Hugging Face (binario Aries-RB) |
| Ultralytics/YOLOv8 (base, variante s-seg) | ~11,2 M | Segmentacion de instancias | no aplica | AGPL-3.0 | GitHub Ultralytics, PyTorch/ONNX |
| YOLOv8m-seg | ~25,9 M | Segmentacion de instancias | no aplica | AGPL-3.0 | Ultralytics |
| YOLOv8n-seg | ~3,4 M | Segmentacion de instancias | no aplica | AGPL-3.0 | Ultralytics |

Los datos de parametros de las variantes YOLOv8 son aproximados y no estan confirmados en la informacion proporcionada; la comparativa con otros modelos de segmentacion (Mask R-CNN, SAM) no esta disponible en la fuente.

## Limitaciones y advertencias

- El artefacto publicado es un binario MXQv7 para el acelerador Aries-RB de Mobilint; no es directamente utilizable en GPU, CPU ni en frameworks estandar sin partir del modelo base.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos cerrados requiere evaluacion legal o licencia comercial de Ultralytics.
- Entrenado sobre COCO (80 clases): el rendimiento fuera de esas categorias o en dominios muy distintos (medico, satelital, industrial) puede degradarse notablemente.
- Riesgo de alucinacion en el sentido de falsos positivos y mascaras imprecisas en objetos pequenos, ocluidos o con bordes ambiguos, comun en modelos de una etapa.
- La cuantizacion a MXQv7 introduce una perdida de precision del ~0,6 % en mAP50-95 segun el release check; en dominios distintos de COCO la perdida podria ser mayor.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre el proceso de entrenamiento original en esta publicacion.
- El modelo no tiene capacidades de texto, razonamiento ni multilingues; no debe usarse para tareas fuera de vision.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8s-seg
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv8s_seg
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
