# mradermacher/Cyberdonia-24B-v15-GGUF

## Resumen

Cyberdonia-24B-v15-GGUF es la colección de cuantizaciones en formato GGUF generada por mradermacher a partir del modelo base 24B-Suite/Cyberdonia-24B-v15. El modelo original cuenta con aproximadamente 23.570 millones de parámetros (unos 23,6 B) y está orientado a uso conversacional en inglés, según los metadatos del repositorio. Esta publicación no entrena un modelo nuevo: su valor está en ofrecer versiones comprimidas listas para ejecutarse con llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF, desde 9,0 GB (Q2_K) hasta 25,2 GB (Q8_0).

La relevancia de esta ficha radica en que facilita el despliegue local de un modelo de 24 B en hardware de consumo o en servidores con una única GPU, algo imposible con los pesos en precisión completa. El repositorio agrupa doce cuantizaciones estáticas (Q2_K hasta Q8_0, más IQ4_XS) y enlaza a una variante adicional con cuantización ponderada por imatrix.

Conviene señalar que la model card es mínima: no documenta arquitectura, contexto, datos de entrenamiento ni licencia del modelo base, por lo que gran parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es de tipo transformer conversacional; no se detalla en la informacion disponible) |
| Parametros totales | 23.572.403.200 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; ademas, variante imatrix en repositorio separado |
| Idiomas soportados | ingles (etiqueta del repositorio); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en formato Hugging Face/transformers |
| Tamano total del repositorio | 161,4 GB |
| Tamano de cada cuantizacion | 9,0 GB (Q2_K) a 25,2 GB (Q8_0) |
| Herramienta de cuantizacion | mradermacher (quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base 24B-Suite/Cyberdonia-24B-v15: la model card de esta publicación no indica si se trata de un transformer denso, un modelo MoE ni detalles sobre número de capas, dimensiones de atención o mecanismo de contexto. Tampoco se documenta el proceso de entrenamiento (número de tokens, composición del corpus, uso de RLHF o DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal.

Lo único verificable es el proceso de cuantización: mradermacher emplea su pipeline habitual de conversión desde Hugging Face a GGUF con cuantizaciones estáticas (Q2_K a Q8_0) e IQ4_XS, y publica además una variante ponderada con imatrix en el repositorio Cyberdonia-24B-v15-i1-GGUF, que suele ofrecer mejor calidad por bit que las cuantizaciones estáticas equivalentes.

## Capacidades

- Conversación multi-turno en inglés, según la etiqueta conversacional del repositorio.
- Generación de texto general.
- Compatible con endpoints y pipelines basados en transformers (etiqueta endpoints_compatible).
- Ejecución local mediante motores GGUF (llama.cpp y derivados).
- Razonamiento, código, matemáticas, tool calling, capacidades de agentes, visión o audio: no disponibles, no se documentan en la información proporcionada.

## Casos de uso

- Ejecución local en estación de trabajo: con la cuantización Q4_K_M (14,4 GB) el modelo puede correr en una GPU con al menos 16 GB de VRAM, útil para prototipado y pruebas conversacionales sin depender de API externas.
- Servicio de chat con presupuesto de memoria reducido: la variante Q2_K (9,0 GB) permite desplegar el modelo en GPUs de 12 GB o incluso en CPU con RAM abundante, sacrificando calidad a cambio de caber en el hardware.
- Investigación comparativa de cuantizaciones: el repositorio ofrece doce variantes del mismo modelo base, lo que permite medir el impacto de la cuantización (perplejidad, calidad de respuesta) de forma controlada, por ejemplo comparando Q4_K_S con Q8_0 o IQ4_XS.
- Integración en aplicaciones de escritorio: los GGUF son el formato nativo de herramientas como LM Studio u Ollama, por lo que este repositorio permite empaquetar el modelo en aplicaciones conversacionales offline.
- Evaluación previa a la producción: al no disponer aún de datos de benchmarks ni de licencia publicada, la cuantización Q4_K_S (13,6 GB, marcada como "fast, recommended") sirve para realizar evaluaciones internas de calidad antes de adoptar el modelo base.
- Despliegue en servidores con una única GPU para tareas de generación de texto en inglés y asistentes conversacionales, siempre que se verifique previamente la licencia del modelo base para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: 9,0 GB.
  - Q3_K_S / Q3_K_M / Q3_K_L: 10,5 – 12,5 GB.
  - IQ4_XS / Q4_K_S / Q4_K_M: 13,0 – 14,4 GB.
  - Q5_K_S / Q5_K_M: 16,4 – 16,9 GB.
  - Q6_K: 19,4 GB.
  - Q8_0: 25,2 GB.
- GPUs recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100 de 40/80 GB; para Q8_0, una GPU de 32 GB o superior (A100 40 GB, H100) o repartir capas en CPU (offloading parcial).
- Cabe en GPU de consumo: Q2_K en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070), Q4_K_M en una RTX 4090 con margen justo; la longitud de contexto y el tamaño del KV cache no están documentados, por lo que el margen real puede reducirse con contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; para el modelo base sin cuantizar, transformers.
- Latencia y throughput: no disponibles. No se documentan mediciones de tokens por segundo ni el hardware empleado.

## Comparativa con modelos similares

| Aspecto | Cyberdonia-24B-v15-GGUF | Modelo base sin cuantizar (24B-Suite/Cyberdonia-24B-v15) | Variante imatrix (Cyberdonia-24B-v15-i1-GGUF) |
|---|---|---|---|
| Parametros | 23,57 B | 23,57 B | 23,57 B |
| Formato | GGUF (12 cuantizaciones) | Por confirmar (formato HF/transformers) | GGUF (cuantizaciones ponderadas) |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | no disponible | no disponible | no disponible |
| Uso principal | inferencia local con llama.cpp y derivados | inferencia en transformers | inferencia local con mejor calidad por bit que los cuants estáticos |

No se conocen en la información proporcionada otros modelos comparables de la misma familia o categoría; esta información se indica como no disponible.

## Limitaciones y advertencias

- Licencia no publicada: no es posible confirmar los términos de uso ni si se permite uso comercial; conviene consultar el repositorio del modelo base 24B-Suite/Cyberdonia-24B-v15 antes de cualquier despliegue.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Alucinación: el comportamiento exacto no está documentado en la model card; al ser un modelo de 24 B sin benchmarks publicados en esta información, sus tasas de fiabilidad son desconocidas.
- Cuantizaciones de baja precisión: Q2_K y Q3_K_M (marcada como "lower quality" por el autor de la cuantización) degradan notablemente la calidad; el propio repositorio recomienda Q4_K_S o Q4_K_M como equilibrados y Q6_K/Q8_0 como los de mejor calidad.
- KV cache y contexto largo: al no publicarse la longitud de contexto, el consumo real de memoria en producción podría ser mayor que el tamaño del archivo GGUF.
- Sin benchmarks ni evaluaciones: no hay datos de MMLU, HumanEval ni similares que permitan comparar el modelo con alternativas.
- Repositorio grande: el conjunto total ocupa 161,4 GB; descargar todas las variantes no es necesario, pero hay que seleccionar el archivo adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-GGUF
- Modelo base: https://huggingface.co/24B-Suite/Cyberdonia-24B-v15
- Variante imatrix: https://huggingface.co/mradermacher/Cyberdonia-24B-v15-i1-GGUF
- Página informativa de cuantizaciones: https://hf.tst.eu/model#Cyberdonia-24B-v15-GGUF
- Solicitudes de cuantización (FAQ del autor): https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF referenciada (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
