# mobilint/NanoDet_g_416

## Resumen

NanoDet_g_416 es un modelo de deteccion de objetos publicado por mobilint en Hugging Face, derivado del proyecto open source NanoDet de RangiLyu. Se trata de un detector ligero de una sola etapa, pensado para ejecutarse en hardware de borde y en aceleradores de mobilint (familia Aries, modos single, multi, global4 y global8), y se distribuye en formato MXQv7, el formato propietario de compilacion de mobilint, junto con los metadatos de evaluacion.

El modelo esta orientado a la deteccion de bounding boxes sobre imagenes, con un rendimiento reportado de mAP@[.50:.95] de 0,22763 sobre el conjunto COCO val2017 completo (5000 muestras), medido en la release check 1.5.1 con el toolchain 2ce0bc8a4676. La retencion de precision tras la compilacion es del 99,41 % respecto al modelo de referencia, lo que indica que la conversion a MXQ apenas degrada la calidad.

Su relevancia radica en que es un artefacto de despliegue listo para produccion en el stack de mobilint, no un modelo generativo: no es un LLM ni un modelo multimodal, sino un detector convolucional compacto (el archivo MXQ pesa 4.793.994 bytes, aproximadamente 4,6 MiB) con licencia Apache-2.0. La ficha se centra, por tanto, en su uso como componente de vision por computador embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa tipo NanoDet (familia anchor-free, basada en el proyecto NanoDet de RangiLyu) |
| Parametros totales | no disponible (el artefacto MXQ ocupa 4.793.994 bytes; el numero de parametros no se declara) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | Compilacion MXQv7 con modos de nucleo single, multi, global4 y global8; no se detallan esquemas de cuantizacion por bit |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el tag de la ficha indica tambien onnx |

## Arquitectura y entrenamiento

NanoDet_g_416 es un detector de objetos de una sola etapa, sin anclas (anchor-free), de la familia NanoDet. La variante "g" corresponde a la configuracion de mayor capacidad de la familia NanoDet en el repositorio original, y el sufijo 416 indica la resolucion de entrada de 416 x 416 pixeles. El modelo produce predicciones de bounding boxes y clases sobre COCO, evaluado con el protocolo coco/coco-bbox-map@1 sobre coco/val2017/all (5000 muestras).

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre tecnicas de ajuste como RLHF o DPO, que no aplican a un detector. La innovacion destacable del artefacto es su empaquetado para despliegue: mobilint compila el modelo a MXQv7 y verifica que la precision se mantenga (retencion del 99,41 % en mAP@[.50:.95]), con soporte para cuatro modos de ejecucion en el acelerador (single, multi, global4 y global8). El modelo se publica como resultado de una release check (run 20261205T091500Z-55a87cf8, toolchain 2ce0bc8a4676), con hash SHA-256 0c1132b1db7fd0b27d1b0db45415275d54acc9a16600569114d50f822b8c8c1f.

## Capacidades

- Deteccion de objetos en imagenes: localizacion de bounding boxes y clasificacion de clases COCO.
- Inferencia a resolucion de entrada de 416 x 416 pixeles.
- Ejecucion en aceleradores mobilint (familia Aries) en los modos single, multi, global4 y global8.
- Distribucion en formato MXQv7 listo para compilacion y despliegue en el stack de mobilint; el tag de la ficha incluye onnx.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de deteccion.

## Casos de uso

- Deteccion de objetos en dispositivos de borde: el modelo, con un artefacto de unos 4,6 MiB y entrada de 416 x 416, es adecuado para sistemas embebidos con recursos limitados que necesitan localizar objetos en tiempo real sin depender de la nube.
- Vision en camaras de vigilancia o control industrial: permite detectar personas, vehiculos u objetos en flujos de video, ejecutandose en los modos multi o global4/global8 del acelerador para procesar varias entradas o lotes.
- Preprocesado de pipelines de analitica de imagen: como etapa de deteccion previa a un clasificador o a un OCR, reduciendo el area de interes antes de ejecutar modelos mas pesados.
- Robotica y vehiculos autonomos de bajo coste: la deteccion de obstaculos y clases COCO a 416 x 416 encaja en lazos de control que requieren baja latencia y consumo reducido.
- Aplicaciones de conteo y aforo: deteccion de personas y vehiculos en imagenes fijas o secuencias para estimar ocupacion o trafico.
- Validacion de despliegue en hardware mobilint: el artefacto incluye metadatos de release check y retencion de precision, por lo que sirve como referencia para verificar que la cadena de compilacion MXQv7 funciona correctamente en un acelerador Aries.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP@[.50:.95] | 0,22763 | COCO val2017 (5000 muestras) | Release check 1.5.1, run 20261205T091500Z-55a87cf8 |
| Retencion de mAP@[.50:.95] | 99,41 % | COCO val2017 | Respecto al modelo de referencia tras compilacion |

No se han publicado resultados de benchmarks adicionales (mAP@50, latencia, throughput) en la informacion disponible, ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQ ocupa 4.793.994 bytes (aproximadamente 4,6 MiB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: aceleradores mobilint de la familia Aries (modos single, multi, global4 y global8); no se especifican GPU de proposito general compatibles.
- Cabe en GPU de consumo: no disponible; al ser un formato MXQv7 propietario, la ejecucion en GPU consumer no esta documentada.
- Opciones de despliegue: runtime de mobilint con formato MXQv7; el tag onnx sugiere disponibilidad del grafo en ONNX, aunque no se documenta el procedimiento de exportacion ni de ejecucion con ONNX Runtime, vLLM, llama.cpp, Ollama o TGI (estos ultimos no aplican a un detector).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoDet_g_416 (mobilint) | no disponible (MXQ de 4,6 MiB) | no aplica | mAP@[.50:.95] 0,22763 en COCO val2017 | Apache-2.0 | Hugging Face (mobilint/NanoDet_g_416) |
| NanoDet original (RangiLyu) | no disponible en la informacion | no aplica | no disponible en la informacion | Apache-2.0 (declarada upstream) | GitHub RangiLyu/nanodet |
| Otros detectores ligeros (YOLO, SSD, etc.) | no disponible en la informacion | no aplica | no disponible en la informacion | no disponible | no disponible |

La comparativa se limita al proyecto upstream NanoDet, del que este artefacto es una compilacion para hardware mobilint; no se dispone de datos de otros detectores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no genera texto ni responde a instrucciones.
- El rendimiento reportado (mAP@[.50:.95] de 0,22763) es moderado y corresponde a un detector ligero; puede ser insuficiente en escenarios con objetos pequenos o clases poco representadas en COCO.
- El formato MXQv7 es propietario de mobilint: la inferencia fuera de su runtime y de los aceleradores Aries no esta documentada, lo que limita la portabilidad.
- No se detallan sesgos del dataset COCO ni el comportamiento en dominios distintos al de entrenamiento; el riesgo de falsos positivos y negativos en entornos reales debe validarse.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del proyecto upstream NanoDet y de los pesos originales.
- El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es 2026-12-15; se recomienda comprobar la vigencia y el soporte del artefacto antes de integrarlo en produccion.
- No se documentan requisitos de hardware fuera de la familia Aries ni metricas de latencia, por lo que no se puede garantizar un rendimiento en tiempo real en plataformas alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_g_416
- Repositorio upstream NanoDet: https://github.com/RangiLyu/nanodet
- Archivo del modelo en mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_g_416
