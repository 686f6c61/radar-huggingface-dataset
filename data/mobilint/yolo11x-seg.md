# mobilint/YOLO11x-seg

## Resumen

mobilint/YOLO11x-seg es una version cuantizada y compilada para el acelerador ARIES-RB de mobilint del modelo YOLO11x-seg de Ultralytics, orientado a segmentacion de instancias sobre imagenes. El modelo original es un detector y segmentador de la familia YOLO11 en su variante "x" (la de mayor capacidad), y esta publicacion lo distribuye en formato MXQv7 (propietario de mobilint) y ONNX, listo para desplegar en el hardware de la compania.

El problema que resuelve es la inferencia de segmentacion de instancias en el borde (edge), con una perdida minima de precision respecto al modelo original: la retencion reportada de mAP50-95 es del 99,9 %. La relevancia actual radica en que permite ejecutar un modelo de segmentacion de gama alta en un acelerador dedicado con modos de ejecucion configurables (single, multi, global4, global8), algo poco habitual en el ecosistema open source.

No es un modelo de lenguaje ni un modelo generativo: es un modelo de vision por computador de un solo paso, con pesos derivados de Ultralytics/YOLO11 y licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x-seg (detector y segmentador de instancias de un solo paso, familia YOLO11) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | compilado a MXQv7 para ARIES-RB; se distribuye tambien en ONNX |
| Idiomas soportados | no aplica (vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (fichero de 70.879.980 bytes) y ONNX |

## Arquitectura y entrenamiento

YOLO11x-seg es un modelo de vision de un solo paso que combina deteccion de cajas y prediccion de mascaras de instancia. La variante "x" es la de mayor escala de la familia YOLO11 de Ultralytics; el modelo base esta publicado en Ultralytics/YOLO11. Los detalles de arquitectura interna (numero de capas, canales, cabezas) no se detallan en la informacion disponible.

La publicacion de mobilint es una version cuantizada y compilada del modelo base, no un reentrenamiento. Segun la model card, el artefacto `aries-rb/` contiene el MXQ generado por la release check 1.5.1 (run `20261205T091501Z-d76d6d2b`, toolchain `2ce0bc8a4676`), con modos de nucleo soportados `single`, `multi`, `global4` y `global8`. La evaluacion se realizo sobre COCO val2017 completo (5000 muestras) con el protocolo `coco/coco-mask-map@1`, obteniendo un mAP50-95 de 0,42988 y una retencion del 99,907 % respecto al modelo de referencia. No se indica en la informacion disponible si hubo tecnicas adicionales de cuantizacion (por ejemplo, QAT o calibracion especifica) mas alla del proceso de compilacion de mobilint.

## Capacidades

- Segmentacion de instancias sobre imagenes: genera mascaras por objeto ademas de las cajas delimitadoras.
- Deteccion de objetos multi-clase sobre las 80 clases de COCO, segun el protocolo de evaluacion reportado.
- Ejecucion en el acelerador ARIES-RB de mobilint en cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`).
- Exportacion ONNX incluida en el repositorio, lo que permite inferencia fuera del runtime de mobilint.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision-lenguaje, audio ni modos de "thinking".

## Casos de uso

- Segmentacion de instancias en produccion sobre edge: el modelo se ejecuta en el acelerador ARIES-RB con los modos `single`/`multi`/`global4`/`global8`, lo que permite desplegar segmentacion de alta precision en dispositivos con restricciones de consumo y latencia.
- Analisis de imagenes industriales: deteccion y segmentacion de defectos o piezas en lineas de fabricacion, aprovechando que el modelo mantiene el 99,9 % del mAP del original tras la compilacion.
- Vision para robotica y vehiculos: segmentacion de obstaculos y objetos en tiempo real en plataformas embebidas, donde el formato MXQv7 evita la sobrecarga de un runtime generico.
- Procesamiento de imagenes medicas o cientificas: segmentacion de regiones de interes cuando se requiere un modelo de un solo paso y se dispone de hardware ARIES-RB; la licencia AGPL-3.0 condiciona la distribucion del codigo que lo integre.
- Pipelines de anotacion automatica: generacion de mascaras preliminares para conjuntos de datos de vision, usando la exportacion ONNX en servidores con GPU convencional.
- Benchmarking y validacion de toolchains: el repositorio incluye hashes, run IDs y resultados de evaluacion reproducibles, por lo que sirve como referencia para validar compiladores de mobilint frente al modelo Ultralytics original.
- Integracion en aplicaciones de conteo y seguimiento: al producir mascaras por instancia, se puede alimentar un modulo de tracking o conteo de objetos en video.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 (mascaras) | 0,42988 | COCO val2017 (5000 muestras) | coco/coco-mask-map@1 |
| Retencion de mAP50-95 | 99,907 % | COCO val2017 | respecto al modelo de referencia |
| Release check | 1.5.1 (run 20261205T091501Z-d76d6d2b) | - | toolchain 2ce0bc8a4676 |

No se han publicado en la informacion disponible resultados de mAP50, mAP75, latencia, throughput ni comparativas numericas con otras variantes de YOLO11.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El artefacto MXQv7 ocupa 70.879.980 bytes (aproximadamente 67,6 MiB), pero el consumo de memoria en ejecucion depende del runtime y del modo de nucleo.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de mobilint; no se documentan GPU convencionales compatibles con el formato MXQv7.
- Cabe en consumer GPU: no disponible. La exportacion ONNX podria ejecutarse en GPU convencionales, pero no se aportan requisitos de VRAM ni resultados de latencia.
- Opciones de despliegue: runtime de mobilint (libreria `mobilint`) para MXQv7; ONNX Runtime u otros motores compatibles con ONNX para la exportacion ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLO11x-seg | no disponible | no aplica | mAP50-95 0,42988 en COCO val2017 | AGPL-3.0 | Hugging Face (8 descargas) |
| Ultralytics/YOLO11 (base) | no disponible | no aplica | referencia del 99,907 % de retencion | AGPL-3.0 | Hugging Face / GitHub Ultralytics |
| Otras variantes YOLO11-seg (n, s, m, l) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Hugging Face / GitHub Ultralytics |

La comparativa se limita a la familia YOLO11 porque no se han proporcionado datos de modelos alternativos de segmentacion de instancias (por ejemplo, Mask R-CNN o Segment Anything) en la informacion disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red o distribucion del software que integre el modelo obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion relevante para productos comerciales cerrados.
- El formato principal MXQv7 es propietario de mobilint y esta ligado al acelerador ARIES-RB; fuera de ese hardware solo es utilizable la exportacion ONNX.
- Riesgo de alucinacion en el sentido de falsos positivos y mascaras imprecisas en objetos pequenos u ocluidos, comun en detectores de un solo paso; no se aportan metricas por clase ni curvas de precision/recall.
- Evaluacion limitada a COCO val2017; no hay datos de generalizacion a dominios distintos (industrial, medico, satelital).
- No se documentan sesgos por clase ni comportamiento en imagenes de baja resolucion o condiciones de iluminacion adversas.
- El repositorio tiene un tamano de 1,0 GB y solo 8 descargas, lo que sugiere una adopcion muy limitada y poca validacion externa.
- No se especifican los requisitos de version del runtime `mobilint` ni la compatibilidad con versiones futuras del toolchain.
- Al ser un modelo de vision, no admite prompts en lenguaje natural ni instrucciones; cualquier control debe hacerse a traves de la configuracion del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO11x-seg
- Repositorio de artefactos de mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLO11x_seg
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
