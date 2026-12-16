# mobilint/YOLOv8x-seg

## Resumen

YOLOv8x-seg es la variante de mayor tamano de la familia YOLOv8 de Ultralytics especializada en segmentacion de instancias, redistribuida por Mobilint en formato MXQ para su acelerador ARIES-RB. El modelo original detecta objetos y genera mascaras de segmentacion por instancia en una sola pasada, y esta version cuantizada mantiene el 99,83 % de la metrica mAP50-95 del modelo base sobre COCO val2017.

Mobilint publica el artefacto como parte de su repositorio de modelos de referencia, con modos de ejecucion `single`, `multi`, `global4` y `global8` para su toolchain. El paquete MXQ ocupa unos 83 MB (frente a los 1,2 GB del repositorio completo), lo que refleja la compresion obtenida al cuantizar los pesos originales de Ultralytics.

Es relevante para desarrolladores que despliegan segmentacion de instancias en hardware de borde o aceleradores dedicados, ya que ofrece pesos ya compilados y verificados con una evaluacion reproducible sobre el conjunto de validacion de COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8x-seg (detector de una etapa con rama de segmentacion de instancias, backbone CSPDarknet y cabeza desacoplada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan esquemas de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQ (MXQv7), con artefactos ONNX referenciados en los tags |

## Arquitectura y entrenamiento

YOLOv8x-seg es un detector de una etapa con arquitectura anchor-free. El backbone emplea bloques CSP con convoluciones y el cuello combina caracteristicas multi-escala; la cabeza predice simultaneamente cajas, clases y coeficientes de mascara que se combinan con prototipos de mascara para producir segmentaciones por instancia. La variante "x" es la de mayor profundidad y anchura de la familia.

Los pesos originales provienen de Ultralytics (entrenados sobre COCO y datasets adicionales segun la documentacion de Ultralytics, no detallada en esta ficha). Mobilint aplica un proceso de cuantizacion y compilacion a MXQv7 con su toolchain (hash `2ce0bc8a4676`, release 1.5.1). La evaluacion de release se ejecuta sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-mask-map@1`, obteniendo mAP50-95 de 0,42171 y una retencion del 99,83 % respecto al modelo de referencia. No se documentan detalles de aumentos de datos, funcion de perdida ni tecnicas de destilacion en la informacion disponible.

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto ademas de cajas delimitadoras y etiquetas de clase.
- Deteccion de objetos multi-clase sobre las 80 categorias de COCO.
- Inferencia en una sola pasada, adecuada para tiempo real.
- Ejecucion en los modos `single`, `multi`, `global4` y `global8` del runtime de Mobilint ARIES-RB.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es un modelo exclusivamente de vision.
- Capacidades multilingues: no aplica.

## Casos de uso

- Segmentacion en sistemas de videovigilancia: el modelo produce mascaras por instancia en cada fotograma, lo que permite contar personas o vehiculos y medir areas ocupadas en escenas con oclusion parcial.
- Analisis de imagen medica o industrial: las mascaras de instancia facilitan la delimitacion de defectos o regiones de interes sobre imagenes de inspeccion, siempre que se valide el dominio fuera de COCO.
- Robotica de borde: al ejecutarse en el acelerador ARIES-RB con modos multi-core, puede alimentar tareas de manipulacion o navegacion que requieren segmentacion a baja latencia.
- Automocion y conduccion asistida: deteccion y segmentacion de peatones, vehiculos y senales como entrada a modulos de percepcion.
- Agricultura de precision: segmentacion de plantas, frutos o malas hierbas en imagenes de campo para conteo y estimacion de superficie.
- Analisis de imagenes satelitales o aereas: delimitacion de edificios, vehiculos y parcelas mediante mascaras de instancia.
- Prototipado de pipelines de vision: como referencia cuantizada para comparar precision frente al modelo Ultralytics original antes de desplegar en produccion.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 (mascara) | 0,42171 | COCO val2017 (5000 muestras) | coco/coco-mask-map@1 |
| Retencion mAP50-95 | 99,83 % | COCO val2017 | respecto al modelo de referencia |
| Release check | 1.5.1, run 20261205T091501Z-67ac450c | - | toolchain 2ce0bc8a4676 |

No se han publicado en la informacion disponible resultados de mAP50, mAP75, latencia ni throughput.

## Requisitos de hardware

- El artefacto MXQ ocupa 83.295.146 bytes (unos 83 MB), por lo que la huella de pesos es muy reducida frente a los 1,2 GB del repositorio completo.
- Hardware objetivo: acelerador Mobilint ARIES-RB, con modos `single`, `multi`, `global4` y `global8` para repartir la carga entre nucleos.
- VRAM estimada en GPU generica: no disponible; al ser un formato MXQ propietario, no se especifica despliegue en CUDA.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8x-seg (MXQ) | no disponible | no aplica | mAP50-95 mascara 0,42171 en COCO | AGPL-3.0 | Hugging Face, formato MXQ |
| Ultralytics YOLOv8x-seg (original) | no disponible en la informacion | no aplica | referencia base del cuantizado | AGPL-3.0 | Ultralytics / GitHub |
| Otras variantes YOLOv8-seg (s, m, l) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos con Mask R-CNN u otros segmentadores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el codigo fuente; revisar implicaciones antes de uso comercial cerrado.
- El formato MXQv7 es propietario de Mobilint y esta ligado al toolchain y al acelerador ARIES-RB; no es portable a runtimes genericos sin conversion.
- Solo se evalua en COCO val2017; el rendimiento en dominios distintos (medico, industrial, satelital) no esta garantizado.
- Riesgo de falsos positivos y mascaras imprecisas en objetos pequenos u ocluidos, comun en detectores de una etapa.
- No se documentan sesgos especificos ni composicion del dataset de entrenamiento en la model card.
- No hay informacion sobre cuantizacion exacta (bits, calibracion) ni sobre perdida de precision por clase.
- El repositorio tiene muy pocas descargas (16) y 0 likes; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8x-seg
- Repositorio de modelos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv8x_seg
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
