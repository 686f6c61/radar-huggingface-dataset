# datalab-to/indra-ocr

## Resumen

Indra OCR 1.2.0 es un modelo de reconocimiento óptico de caracteres (OCR) desarrollado por Datalab, disenado para ejecutarse en CPU sobre documentos PDF e imagenes. A diferencia de los OCR basados en transformers de gran tamano, Indra OCR es un modelo extremadamente compacto (1.250.566 parametros, repo de 0,2 GB) que combina lectores especificos por escritura con capacidades de analisis de maquetacion (layout), extraccion de tablas y reconocimiento de formulas matematicas en LaTeX inline.

El modelo se distribuye en formato ONNX (con pesos safetensors) y se usa a traves del paquete Python `indra-ocr==1.2.0`, lo que lo hace adecuado para pipelines de extraccion documental de bajo coste computacional sin necesidad de GPU. Su relevancia actual radica en que ofrece un OCR multilingue (14 idiomas, incluyendo escrituras no latinas como hindi, bengali, griego, chino y cirilico) con soporte de matematicas activado por defecto, todo ello ejecutable en hardware modesto.

El reconocimiento matematico viene activado por defecto y puede desactivarse con `load(math=False)`. Segun la model card, el modelo obtiene una puntuacion de 78,9 en OmniParseBench (omni-parse-bench 1.7.0, 2.937 paginas, 16.288 tests) con matematicas activadas, y 71,6 con estas desactivadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR multi-lector con analisis de layout, tablas y LaTeX inline (detalles de arquitectura no disponibles) |
| Parametros totales | 1.250.566 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion principal en ONNX) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, ru, uk, el, hi, bn, zh |
| Licencia | datalab-openrail-m (terminos en LICENSE) |
| Formato de pesos | ONNX (onnxruntime), safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de OCR con "lectores especificos por escritura" (script-specific readers), modulo de layout, extraccion de tablas y reconocimiento de formulas matematicas. El modelo se ejecuta mediante onnxruntime en CPU, lo que sugiere una arquitectura optimizada para inferencia ligera. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es la integracion en un unico modelo de tareas habitualmente separadas (deteccion de layout, OCR por escritura, tablas y matematicas) con un coste de 1,25 M de parametros, y la posibilidad de desactivar el lector matematico para reducir carga. El paquete `indra-ocr` actua como capa de orquestacion sobre los pesos ONNX.

## Capacidades

- OCR de documentos PDF e imagenes con lectores especificos por escritura.
- Analisis de maquetacion (layout) de documentos.
- Extraccion de tablas.
- Reconocimiento de formulas matematicas y salida en LaTeX inline (activado por defecto).
- Soporte multilingue en 14 idiomas: ingles, frances, aleman, espanol, italiano, portugues, neerlandes, polaco, ruso, ucraniano, griego, hindi, bengali y chino.
- Ejecucion en CPU sin GPU.
- Integracion via libreria Python `indra-ocr==1.2.0`.
- No se documentan capacidades de tool calling, agentes ni generacion de texto libre.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo extrae texto y tablas de PDFs escaneados en CPU, adecuado para volumenes altos en servidores sin GPU.
- Procesamiento de articulos cientificos: el reconocimiento de LaTeX inline permite capturar formulas matematicas junto al texto, util para construir corpus academicos.
- Atencion al cliente con documentos adjuntos: extraccion de datos de PDFs e imagenes enviados por usuarios en idiomas como espanol, frances o aleman.
- Pipeline de archivo documental multilingue: al cubrir escrituras latinas, cirilicas, griegas, hindi, bengali y china, sirve para digitalizar fondos heterogeneos.
- Extraccion de tablas en informes financieros: el modulo de tablas permite convertir tablas de PDFs en datos estructurados para analitica.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con 0,2 GB de repo, encaja en contenedores pequenos o dispositivos edge.
- Preprocesado para sistemas RAG: la salida de texto y layout alimenta indices de recuperacion sobre documentos escaneados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OmniParseBench 1.7.0 (2.937 paginas, 16.288 tests), matematicas activadas | 78,9 |
| OmniParseBench 1.7.0, matematicas desactivadas | 71,6 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo OCR. No se proporcionan comparaciones con otros modelos OCR.

## Requisitos de hardware

- Inferencia en CPU por diseno (onnxruntime); no requiere GPU.
- Huella de almacenamiento: aproximadamente 0,2 GB de repo.
- VRAM estimada: no aplica (ejecucion en CPU); no disponible para despliegue en GPU.
- GPU recomendadas: no disponibles; el modelo esta pensado para CPU.
- Cabe en cualquier equipo consumer al ejecutarse en CPU; no se especifican requisitos minimos de RAM.
- Opciones de despliegue: paquete `indra-ocr==1.2.0` sobre onnxruntime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|
| Indra OCR 1.2.0 | 1.250.566 | no disponible | datalab-openrail-m | CPU (ONNX) |
| Alternativas OCR (p. ej. Tesseract, docTR) | no disponible | no disponible | no disponible | CPU/GPU |

No se han publicado comparaciones directas con estos u otros modelos OCR en la informacion disponible.

## Limitaciones y advertencias

- La escritura manual (handwriting), las tablas complejas y los escaneos degradados siguen siendo casos dificiles segun la propia model card.
- Desactivar el lector matematico no filtra los tests etiquetados como matematicos, por lo que la puntuacion baja de 78,9 a 71,6 sin que ello implique mejor precision en el resto.
- La licencia datalab-openrail-m es gratuita para investigacion, uso personal y startups que cumplan el umbral de facturacion inferior a 5 millones de dolares; el uso comercial fuera de esos terminos requiere revisar LICENSE.
- El codigo es Apache-2.0, pero los pesos tienen terminos propios distintos.
- No se documentan sesgos especificos; al ser un modelo OCR, el riesgo principal es de error de reconocimiento (caracteres, tablas, formulas) mas que de alucinacion generativa.
- Cobertura limitada a los 14 idiomas listados; otros idiomas no estan soportados.
- No se dispone de informacion sobre contexto, cuantizacion ni latencia para planificar produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/datalab-to/indra-ocr
- Repositorio de codigo: https://github.com/datalab-to/indra
- Comunidad Datalab Slack: https://www.datalab.to/community
- Changelog de la plataforma: https://docs.datalab.to/platform/changelog
