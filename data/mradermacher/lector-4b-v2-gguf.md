# mradermacher/lector-4b-v2-GGUF

## Resumen

Lector-4b-v2-GGUF es la version cuantizada en formato GGUF del modelo julioalonzom/lector-4b-v2, un modelo de vision-lenguaje de 4.205.751.296 parametros (~4,2 B) especializado en OCR y transcripcion diplomatica de documentos historicos en latin. La cuantizacion la ha realizado mradermacher, un conocido autor de cuantizaciones GGUF para la comunidad de inferencia local, y se distribuye bajo licencia Apache 2.0.

El modelo esta disenado para un nicho concreto: leer y transcribir documentos historicos escritos en latin, incluyendo transcripcion diplomatica (fiel a la grafia original, abreviaturas y particularidades paleograficas). Al ser un modelo de vision-lenguaje, acepta imagenes de paginas de manuscritos o impresos antiguos y produce la transcripcion textual correspondiente.

Su relevancia actual radica en que ofrece una alternativa de ~4 B parametros ejecutable en hardware de consumo (gracias a las cuantizaciones desde Q2_K hasta Q8_0 y f16), lo que permite desplegar pipelines de digitalizacion y transcripcion de fondos documentales historicos sin depender de infraestructura de GPU de datacenter. El repositorio incluye ficheros mmproj (proyeccion multimodal) necesarios para el procesamiento de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Latin (codigo `la`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

El modelo base es julioalonzom/lector-4b-v2, un modelo de vision-lenguaje de aproximadamente 4,2 B de parametros. La model card del repositorio cuantizado no detalla la arquitectura interna (tipo de vision encoder, backbone de lenguaje, mecanismo de atencion) ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se aplicaron tecnicas de RLHF/DPO. Tampoco se indica la longitud de contexto.

La informacion disponible indica que el modelo se asocia al dataset julioalonzom/lector-bench, presumiblemente utilizado para evaluacion o entrenamiento en tareas de transcripcion de documentos historicos. La cuantizacion GGUF la ha generado mradermacher con su pipeline habitual (convert_type hf, quantize_version 2), e incluye ficheros mmproj separados (Q8_0 y f16) que son el suplemento multimodal necesario para procesar imagenes en llama.cpp y derivados. No se han publicado cuantizaciones ponderadas/imatrix por parte de este autor en el momento de la ficha.

## Capacidades

- OCR de documentos historicos: extraccion de texto a partir de imagenes de paginas de manuscritos o impresos antiguos.
- Transcripcion diplomatica: reproduccion fiel de la grafia original, incluyendo abreviaturas y convenciones paleograficas.
- Procesamiento de latin: el modelo esta orientado al idioma latin (`la`).
- Vision-lenguaje: acepta imagenes como entrada junto con instrucciones textuales (requiere los ficheros mmproj).
- Generacion de texto conversacional: el repositorio esta marcado como `conversational` y compatible con endpoints.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo thinking, audio u otras capacidades.

## Casos de uso

- Digitalizacion de archivos historicos: procesar lotes de imagenes de manuscritos latinos y obtener transcripciones diplomaticas automatizadas, reduciendo el trabajo manual de paleografos en proyectos de digitalizacion masiva.
- Edicion critica de textos latinos: generar una primera transcripcion fiel que sirva de base para la edicion filologica posterior, gracias a la preservacion de grafias y abreviaturas.
- Catalogacion de fondos documentales en bibliotecas y archivos: extraer texto indexable de documentos antiguos para construir buscadores y catalogos consultables.
- Investigacion en humanidades digitales: alimentar corpus textuales de latin medieval o moderno a partir de reproducciones digitales de documentos, con un modelo ejecutable en infraestructura local.
- Despliegue en entornos con recursos limitados: al caber en cuantizaciones de 2-3 GB (Q2_K a Q4_K_M), permite ejecutar transcripcion en estaciones de trabajo con GPU de consumo o incluso CPU.
- Pipelines de verificacion humana asistida: usar el modelo como primer paso de transcripcion y reservar la revision humana para los casos de baja confianza, acelerando el flujo de trabajo en proyectos con grandes volumenes documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar overhead de contexto y vision):
  - Q2_K: ~2,1 GB
  - Q3_K_S / Q3_K_M / Q3_K_L: ~2,2-2,6 GB
  - Q4_K_S / IQ4_XS / Q4_K_M: ~2,7-2,8 GB
  - Q5_K_S / Q5_K_M: ~3,1-3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
  - Anadir ~0,5 GB (mmproj-Q8_0) u ~0,8 GB (mmproj-f16) para la parte multimodal.
- GPU recomendadas: no hay datos especificos del autor; por tamano, el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter (A100, H100) sin problema. Las cuantizaciones Q4_K_M (~2,8 GB + mmproj) son adecuadas para GPU con 6-8 GB de VRAM.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna con 6 GB o mas para cuantizaciones Q4/Q5; las versiones Q2/Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp) son el destino natural del formato GGUF; tambien es posible usar servidores compatibles con GGUF. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (vision-lenguaje ~4 B para OCR de documentos) con otros modelos pequenos de vision-lenguaje, pero no hay datos en la informacion disponible para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lector-4b-v2 (este) | ~4,2 B | No disponible | Apache 2.0 | Especializado en OCR de latin y transcripcion diplomatica |
| Alternativas | No disponible | No disponible | No disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- El modelo esta especializado en latin y documentos historicos; su rendimiento en otros idiomas o en OCR de documentos modernos no esta documentado y previsiblemente sera limitado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de fidelidad de transcripcion.
- La longitud de contexto no esta disponible, lo que dificulta planificar el procesamiento de paginas densas o documentos de gran extension.
- Riesgo de errores en paleografia compleja: la transcripcion diplomatica de abreviaturas y grafias ambiguas requiere revision humana en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no detalladas en la informacion disponible; conviene revisar la model card del modelo base (julioalonzom/lector-4b-v2).
- Las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de la transcripcion; se recomienda Q4_K_M o superior para tareas de OCR.
- Es necesario descargar y configurar correctamente los ficheros mmproj para que la parte multimodal funcione; sin ellos el modelo no procesa imagenes.
- El repositorio tiene pocas descargas (779) y 0 likes en el momento de la ficha, lo que indica un modelo de nicho con validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lector-4b-v2-GGUF
- Modelo base: https://huggingface.co/julioalonzom/lector-4b-v2
- Dataset asociado: https://huggingface.co/datasets/julioalonzom/lector-bench
- Pagina de descargas del autor: https://hf.tst.eu/model#lector-4b-v2-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
