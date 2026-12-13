# ECE-Software/t1-weapon-fp32

## Resumen

t1-weapon-fp32 es un modelo de deteccion de armas en imagenes publicado por ECE-Software dentro de la coleccion ECE Connect — T1 Models. Se distribuye exclusivamente en formato ONNX FP32, con un tamano de 12,27 MB, y esta pensado para ejecutarse en el servidor de ECE Connect al arrancar, procesando el 100 % de las subidas de imagenes como capa de moderacion automatica. Su funcion declarada es complementaria: segun la model card, captura el 100 % de los fallos de deteccion de armas del nivel T0 durante la verificacion.

El modelo clasifica cuatro clases de contenido potencialmente peligroso: arma de fuego (Gun), explosion, granada y cuchillo, con un umbral de decision fijado en 0,35. No se trata de un modelo generativo ni de un LLM, sino de un detector de imagenes orientado a produccion con requisitos de latencia baja y despliegue sencillo en CPU mediante ONNX Runtime.

La relevancia de esta ficha es limitada en terminos de documentacion: el autor no publica arquitectura, datos de entrenamiento, benchmarks ni informacion sobre sesgos. La informacion disponible se reduce a metadatos del repositorio, la model card y el fragmento de codigo de uso. Cualquier dato no presente en esa informacion se marca explicitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos ONNX de 12,27 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no texto) |
| Tipos de cuantizacion | FP32 (unica variante publicada en este repo) |
| Idiomas soportados | no aplica (entrada de imagen); no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx) |
| Modalidad | imagen |
| Tarea | deteccion de armas |
| Clases | Gun, explosion, grenade, knife |
| Umbral de decision | 0,35 |
| Tamano del repositorio | 0,0 GB (pesos de 12,27 MB) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-10-03 |
| Ultima actualizacion | 2026-10-08 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. La model card no especifica si se trata de un detector de una etapa (familia YOLO u similar), de dos etapas, o de un clasificador de imagen completa; tampoco indica backbone, resolucion de entrada, numero de capas ni tecnica de deteccion (bounding boxes, clasificacion por imagen o segmentacion). El unico dato estructural es el formato de exportacion: un grafo ONNX en precision FP32 de 12,27 MB, compatible con ONNX Runtime y ejecutable con el proveedor de CPU.

Tampoco hay informacion sobre el dataset de entrenamiento: no se indica numero de imagenes, composicion por clase, procedencia de los datos, tecnicas de aumento ni proceso de validacion. La model card menciona que el modelo captura el 100 % de los fallos de armas del nivel T0 en verificacion, lo que sugiere un pipeline interno de dos niveles (T0 y T1) en el que este modelo actua como segunda barrera, pero no se detalla como se midio esa cifra ni sobre que conjunto de evaluacion.

## Capacidades

- Deteccion de armas en imagenes con cuatro clases: arma de fuego, explosion, granada y cuchillo.
- Clasificacion binaria implicita mediante umbral de confianza de 0,35 para decidir si una imagen se marca como peligrosa.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion como capa de moderacion en servidor: segun la model card, se descarga al arrancar el servidor de ECE Connect y procesa el 100 % de las subidas.
- Uso complementario a un filtro previo (T0): el autor declara que cubre los fallos de deteccion de armas de ese nivel.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No se declaran capacidades multilingues ni procesamiento de audio o video.

## Casos de uso

- Moderacion de subidas de imagenes en plataformas UGC: el modelo se ejecutaria en el servidor sobre cada imagen recibida, aplicando el umbral de 0,35 para bloquear o encolar para revision humana las que contengan armas, explosivos o cuchillos. Es adecuado por su tamano reducido y su ejecucion en CPU.
- Segunda barrera tras un filtro rapido (T0): tal como lo describe el autor, se usaria como verificacion de las imagenes que el primer nivel deja pasar, reduciendo falsos negativos en la deteccion de armas.
- Moderacion en foros y comunidades de compraventa: deteccion de imagenes de armas o explosivos en anuncios clasificados, con envio a revision manual cuando la confianza supere el umbral.
- Filtrado previo en pipelines de vision por computador de terceros: al ser un grafo ONNX de 12 MB, puede insertarse como etapa de descarte antes de modelos mas costosos, reduciendo el volumen de imagenes que llegan a analisis posteriores.
- Cumplimiento de politicas de contenido en aplicaciones moviles con backend propio: la inferencia se delega al servidor, de modo que el cliente solo sube la imagen y recibe la decision de moderacion.
- Monitorizacion de contenido en entornos educativos o corporativos: deteccion de imagenes con armas blancas o de fuego en plataformas internas de intercambio de archivos, con registro de las decisiones para auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada por el autor es cualitativa: el modelo captura el 100 % de los fallos de deteccion de armas del nivel T0 en verificacion, sin especificar el conjunto de evaluacion, el numero de muestras ni la metrica empleada (recall, precision, F1). No se dispone de latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el grafo ONNX FP32 de 12,27 MB ocupa del orden de decenas de MB incluyendo buffers de activacion, aunque el autor no publica cifras.
- GPU recomendadas: no disponible. El modelo esta disenado para CPUExecutionProvider segun el ejemplo de la model card.
- Compatibilidad con GPU de consumo: previsiblemente cualquier GPU consumer puede ejecutarlo por su tamano, pero no hay datos publicados de rendimiento.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider documentado); otros runtimes compatibles con ONNX no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No se conocen alternativas de deteccion de armas con las que contrastar parametros, contexto, rendimiento o licencia a partir de los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| t1-weapon-fp32 | no disponible (ONNX de 12,27 MB) | no aplica | apache-2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no se publican arquitectura, dataset, metricas ni metodologia de evaluacion, lo que impide auditar el modelo o reproducir sus resultados.
- La afirmacion de capturar el 100 % de los fallos de T0 no es verificable con la informacion disponible y no debe interpretarse como garantia de recall en produccion.
- Riesgo de falsos positivos y falsos negativos desconocido: el umbral de 0,35 es fijo y no se documenta su calibracion ni el equilibrio precision/recall resultante.
- Ambito limitado a cuatro clases (Gun, explosion, grenade, knife); no se cubren otras categorias de contenido peligroso ni armas fuera de esas etiquetas.
- Sin informacion sobre sesgos: se desconoce el comportamiento del modelo ante distintas condiciones de iluminacion, resolucion, angulos, contextos culturales u objetos que puedan confundirse con armas.
- Modelo especifico del ecosistema ECE Connect: la model card indica que lo descarga el servidor de ECE Connect al arrancar y que no lo usan el Worker, el Space ni la app movil, por lo que su uso esta pensado para ese despliegue concreto.
- Licencia apache-2.0: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la responsabilidad del uso recae en el integrador.
- Sin datos de latencia ni de comportamiento bajo carga, lo que dificulta planificar su uso en pipelines de alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ECE-Software/t1-weapon-fp32
- Coleccion ECE Connect — T1 Models: https://huggingface.co/collections/ECE-Software/ece-connect-t1-models-6ac7442819e5aa2b520b0003
- Repositorio del autor: https://huggingface.co/ECE-Software
