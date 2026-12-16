# mobilint/YOLOv5m6

## Resumen

YOLOv5m6 es una variante de deteccion de objetos de la familia YOLOv5 de Ultralytics, en su configuracion "m6" (medium, con resolucion de entrada ampliada a 1280 px), distribuida por Mobilint como un artefacto compilado y cuantizado en formato MXQv7 para su acelerador ARIES-RB. El repositorio no contiene pesos en safetensors ni ONNX estandar, sino el binario MXQ generado por su toolchain de compilacion (release 1.5.1), pensado para ejecutarse en el hardware de Mobilint con distintos modos de ejecucion (single, multi, global4, global8).

El modelo resuelve el problema de deteccion de objetos con cajas delimitadoras sobre imagenes, con una precision reportada de mAP@0.5:0.95 de 0,50586 sobre las 5000 imagenes de validacion de COCO (val2017). Es relevante porque demuestra un flujo de despliegue edge/NPU con cuantizacion que conserva el 99,03 % del mAP del modelo original, lo que permite evaluar la perdida de precision introducida por la compilacion antes de integrarlo en produccion.

Al tratarse de un artefacto derivado de YOLOv5m6 (aproximadamente 41,3 millones de parametros en el modelo base de Ultralytics), hereda la licencia GPL-3.0 del proyecto original y no incorpora capacidades linguisticas ni de contexto: es exclusivamente un detector visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv5 (variante m6, backbone CSP + PANet), compilada a MXQv7 |
| Parametros totales | Aproximadamente 41,3 M (modelo base YOLOv5m6 de Ultralytics); no disponible en la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | Cuantizacion propia del toolchain Mobilint (MXQv7); modos single, multi, global4, global8 |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (binario de 40.762.759 bytes, SHA-256 8727c716...d394c6); tambien etiquetado como ONNX en los tags del repositorio |

## Arquitectura y entrenamiento

YOLOv5m6 es una red neuronal convolucional de una sola etapa para deteccion de objetos, con backbone CSPDarknet, cuello PANet y cabeza de deteccion multi-escala. La variante "m6" de Ultralytics emplea el tamano medium con una resolucion de entrada de 1280 px, lo que mejora la deteccion de objetos pequenos a costa de mayor coste computacional. El modelo base fue entrenado por Ultralytics sobre COCO y otros datasets, pero la model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO (no aplica en vision).

La innovacion relevante de esta distribucion es el proceso de compilacion y cuantizacion de Mobilint: el modelo se convierte a MXQv7 mediante su toolchain (hash 2ce0bc8a4676) y se evalua con un protocolo de release check (version 1.5.1, run 20261205T091500Z-2c873e5b). El resultado reporta una retencion del 99,029 % del mAP@0.5:0.95 respecto al modelo de referencia, con cuatro modos de ejecucion configurables (single, multi, global4, global8) que permiten ajustar el compromiso entre latencia y precision en el acelerador ARIES-RB.

## Capacidades

- Deteccion de objetos con cajas delimitadoras sobre imagenes (pipeline object-detection).
- Evaluacion sobre el conjunto COCO val2017 completo (5000 muestras) con protocolo coco/coco-bbox-map@1.
- Ejecucion en cuatro modos de compilacion: single, multi, global4 y global8, orientados a distintos niveles de paralelismo o cuantizacion en el acelerador ARIES-RB.
- Inferencia optimizada para hardware NPU de Mobilint mediante el formato MXQv7.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Deteccion de objetos en camaras de vigilancia o trafico: el modelo procesa imagenes de 1280 px y detecta objetos pequenos con mAP@0.5:0.95 de 0,50586, adecuado para conteo de vehiculos o peatones en dispositivos edge con acelerador ARIES-RB.
- Automatizacion industrial y control de calidad: inspeccion de piezas en linea de produccion usando el modo single o multi segun la latencia requerida, aprovechando la cuantizacion que mantiene el 99 % del mAP original.
- Robotica y vehiculos autonomos de bajo coste: percepcion visual embarcada en plataformas con NPU Mobilint, donde el formato MXQv7 reduce el consumo y el tamano del binario a unos 40,8 MB.
- Analisis de imagenes aereas o de dron: la resolucion de entrada de 1280 px de la variante m6 favorece la deteccion de objetos pequenos en escenas de gran campo de vision.
- Sistemas de conteo y analitica retail: deteccion de personas y productos en imagenes fijas o flujos de video, integrable en pipelines de vision por computador.
- Prototipado y validacion de despliegues NPU: el repositorio incluye el protocolo de release check y las metricas de retencion, util para comparar la perdida de precision antes de pasar a produccion.
- Investigacion en cuantizacion de detectores: los cuatro modos de ejecucion permiten estudiar el compromiso entre latencia y precision en un mismo modelo compilado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto | Notas |
|---|---|---|---|---|
| COCO bbox | mAP@0.5:0.95 | 0,50586 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T091500Z-2c873e5b |
| COCO bbox | Retencion de mAP@0.5:0.95 | 99,029 % | COCO val2017 | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, latencia, throughput o mAP@0.5) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el binario MXQv7 ocupa 40.762.759 bytes (aproximadamente 40,8 MB), lo que sugiere un requisito de memoria muy reducido en el acelerador.
- GPU recomendadas: el modelo esta compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es especifico del hardware de Mobilint, por lo que no se puede confirmar su ejecucion en GPU consumer sin reconversion al modelo base YOLOv5m6.
- Opciones de despliegue: toolchain y libreria `mobilint` sobre ARIES-RB; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector visual).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv5m6 (Mobilint, MXQv7) | Aproximadamente 41,3 M (base) | No aplica | mAP@0.5:0.95 0,50586 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/YOLOv5m6) |
| YOLOv5m6 (Ultralytics, original) | Aproximadamente 41,3 M | No aplica | No disponible en la informacion | GPL-3.0 | GitHub Ultralytics |
| YOLOv8m | No disponible en la informacion | No aplica | No disponible en la informacion | GPL-3.0 (AGPL-3.0 en Ultralytics) | Ultralytics |
| YOLOv5l6 | No disponible en la informacion | No aplica | No disponible en la informacion | GPL-3.0 | GitHub Ultralytics |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al entrenarse sobre COCO, hereda los sesgos de ese dataset en cuanto a clases y contextos representados.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y cajas mal localizadas; el mAP@0.5:0.95 de 0,50586 indica un margen de error considerable en localizacion precisa.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa imagenes y no tiene capacidades linguisticas.
- Restricciones de licencia: GPL-3.0, lo que impone obligaciones de copyleft si se distribuye el modelo o software derivado; debe revisarse antes de uso comercial propietario.
- Dependencia de hardware: el formato MXQv7 y los modos single/multi/global4/global8 estan ligados al acelerador ARIES-RB y al toolchain de Mobilint (release 1.5.1); no es portable directamente a otras plataformas sin reconversion.
- Caveat de produccion: la evaluacion se realizo con un unico run de release check sobre COCO val2017; no se reportan latencias, throughput ni pruebas en dominios distintos de COCO.
- El repositorio tiene un numero muy bajo de descargas (19) y likes (1), lo que sugiere un uso limitado y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5m6
- Repositorio de modelos Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5m6
- Codigo fuente de YOLOv5: https://github.com/ultralytics/yolov5
