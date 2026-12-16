# mobilint/YOLOv5s

## Resumen

YOLOv5s es un modelo de deteccion de objetos en una sola etapa, aqui redistribuido por Mobilint como artefacto cuantizado en formato MXQv7 para su hardware de inferencia Aries-RB. El modelo deriva del YOLOv5s original de Ultralytics, una red convolucional (CNN) de la familia YOLO ampliamente utilizada en produccion por su equilibrio entre precision y coste computacional. Este paquete no contiene los pesos en PyTorch ni en ONNX estandar, sino una version compilada y cuantizada asimetricamente (variante `c0923-asym-gptaq`) optimizada para los modos de ejecucion del acelerador de Mobilint.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue especifico para una plataforma de hardware concreta, no de un modelo generalista. El modelo reporta un mAP@[.5:.95] de 0,36893 sobre las 5000 imagenes de validacion de COCO (val2017), con una retencion del 98,27 % respecto al modelo de referencia, segun la release check 1.5.1 de Mobilint. El repositorio ocupa aproximadamente 0,1 GB y el archivo MXQ pesa 8.561.414 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos en una etapa (YOLOv5s de Ultralytics) |
| Parametros totales | no disponible (el modelo base YOLOv5s tiene del orden de 7,2 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion asimetrica GPTAQ, variante `c0923-asym-gptaq`; modos de nucleo soportados: `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo tambien incluye etiquetas ONNX y la libreria `mobilint` |
| Tamano del artefacto | 8.561.414 bytes (aprox. 8,2 MiB) |
| SHA-256 | `0d60f0b2e4f32b51cc489e5fbf7aae5c8c41d9d19eefbd140213154e92c87479` |
| Esquema de inferencia | `all` (campo `compile.inference_scheme`) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo base es YOLOv5s de Ultralytics, una red neuronal convolucional de deteccion en una etapa que predice cajas delimitadoras y clases directamente sobre una rejilla de caracteristicas multiescala. La arquitectura emplea un backbone CSPDarknet con bloques C3 y una cabeza PANet para fusion de caracteristicas; la variante "s" es la mas pequena de la familia YOLOv5 y prioriza velocidad de inferencia sobre precision maxima.

Mobilint no ha reentrenado el modelo: lo ha cuantizado y compilado para su plataforma Aries-RB. La cuantizacion es asimetrica (GPTAQ, presumiblemente GPTQ adaptado a activaciones o pesos asimetricos) y el artefacto resultante se ejecuta en cuatro modos de nucleo (`single`, `multi`, `global4`, `global8`), lo que sugiere distintos niveles de paralelismo o agrupacion de canales en el acelerador. No se dispone de informacion sobre el dataset de calibracion, el numero de tokens (no aplica) ni si hubo ajuste fino posterior a la cuantizacion.

## Capacidades

- Deteccion de objetos en imagenes con cajas delimitadoras y clases del conjunto COCO (80 categorias).
- Inferencia en una sola etapa, adecuada para escenarios de tiempo real.
- Ejecucion en hardware Aries-RB de Mobilint mediante la libreria `mobilint`, con cuatro modos de nucleo configurables.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un detector puro.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Deteccion de objetos en tiempo real en camaras de vigilancia o trafico: el modelo procesa fotogramas individuales con baja latencia al ser una CNN pequena cuantizada, adecuada para conteo de vehiculos o peatones en bordes.
- Automatizacion de inventario en retail: deteccion de productos en estanterias a partir de imagenes capturadas por camaras fijas, aprovechando las clases COCO como punto de partida o tras un ajuste fino.
- Control de calidad industrial: localizacion de defectos o piezas en cintas transportadoras cuando el defecto se ha modelado como una clase adicional y el modelo se reentrena sobre el backbone YOLOv5s.
- Sistemas de asistencia a la conduccion (ADAS) en prototipos: deteccion de vehiculos, senales y peatones con un modelo de 8 MiB apto para placas embebidas.
- Robotica movil: percepcion de obstaculos y objetos en robots de interior, donde el bajo consumo del acelerador Aries-RB y el tamano reducido del modelo permiten ejecucion a bordo.
- Analisis de imagenes aereas o de dron: deteccion de objetos sobre fotogramas de video, con la ventaja de que el modelo cuantizado reduce el ancho de banda y el consumo frente a variantes en punto flotante.
- Integracion en pipelines de video analitico: el formato MXQ permite desplegar el detector en el hardware de Mobilint sin necesidad de convertir manualmente desde PyTorch, simplificando el ciclo de despliegue.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la release check 1.5.1 de Mobilint (run `20261205T101929Z-2976fdcc`, toolchain `2ce0bc8a4676`) sobre COCO val2017 con 5000 muestras.

| Metrica | Valor |
|---|---|
| mAP@[.5:.95] (COCO val2017, 5000 muestras) | 0,36893 |
| Retencion de mAP@[.5:.95] frente al modelo de referencia | 98,2739 % |
| Protocolo | `coco/coco-bbox-map@1` |
| Conjunto de evaluacion | `coco/val2017/all` |

No se han publicado en la informacion disponible resultados de mAP@0.5, latencia, throughput ni comparativas con otras variantes de YOLOv5.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 8,2 MiB, por lo que la huella de memoria es muy reducida, pero no se especifica el consumo exacto en el acelerador.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta compilado para el acelerador Aries-RB de Mobilint. No se indica compatibilidad con GPU NVIDIA, AMD u otras.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 no es un formato estandar ejecutable en CUDA sin conversion previa.
- Opciones de despliegue: libreria `mobilint` sobre hardware Aries-RB. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime en esta ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@[.5:.95] COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv5s (MXQv7) | no disponible (base YOLOv5s ~7,2 M, no confirmado) | no aplica | 0,36893 (val2017, 5000 muestras) | GPL-3.0 | Hugging Face, hardware Aries-RB |
| Ultralytics/YOLOv5s (original) | ~7,2 M (dato no confirmado en la informacion) | no aplica | no disponible en esta ficha | GPL-3.0 | GitHub Ultralytics, PyTorch |
| Otras variantes YOLOv5 (m, l, x) | mayores que "s" | no aplica | no disponible en esta ficha | GPL-3.0 | GitHub Ultralytics |

La comparativa se limita al modelo base porque no se han proporcionado datos de benchmarks de alternativas en la informacion disponible.

## Limitaciones y advertencias

- El artefacto esta acoplado al hardware Aries-RB y al formato MXQv7; no es portable a otras plataformas sin reconversion.
- La licencia GPL-3.0 es copyleft: el uso comercial en productos distribuidos puede obligar a liberar el codigo derivado. Conviene revisar la implicacion legal antes de integrarlo en un producto propietario.
- No se documenta el dataset de calibracion de la cuantizacion ni el impacto por clase; la retencion global del 98,27 % no garantiza el mismo comportamiento en todas las categorias.
- El modelo base YOLOv5s tiene una precision modesta en objetos pequenos y escenas densas; la cuantizacion puede acentuar esta limitacion.
- No hay informacion sobre sesgos, dominios de aplicacion validados ni evaluaciones fuera de COCO.
- El modelo solo detecta las 80 clases de COCO salvo que se reentrene; no es un detector de proposito general.
- No se proporcionan datos de latencia ni throughput, por lo que no se puede garantizar cumplimiento de requisitos de tiempo real sin medirlo en el hardware objetivo.
- El repositorio tiene 23 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv5s
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/YOLOv5s
- YOLOv5 original de Ultralytics: https://github.com/ultralytics/yolov5
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLOv5
