# mradermacher/Inkling-2-Mini-Unbound-GGUF

## Resumen

Inkling-2-Mini-Unbound-GGUF es la distribucion en formato GGUF del modelo Inkling-2-Mini-Unbound, un finetune de tipo MoE (mixture of experts) derivado del modelo base LUCASLATRICU/Inkling-2-Mini-Unbound. El modelo ha sido modificado mediante tecnicas de "abliteration" y eliminacion de rechazos (refusal-removed), lo que significa que se ha intervenido sobre los pesos para reducir los comportamientos de negativa a responder ante ciertas peticiones. La cuantizacion la firma mradermacher, un autor habitual en el ecosistema GGUF, y se ofrece bajo licencia Apache 2.0.

El modelo cuenta con aproximadamente 26.070 millones de parametros totales segun los pesos en safetensors, y esta etiquetado como MoE, aunque no se detalla el numero de parametros activos por token. Esta pensado para inferencia local mediante llama.cpp y herramientas compatibles con GGUF, con un rango amplio de cuantizaciones que van desde Q2_K (11 GB) hasta Q8_0 (27,9 GB), lo que permite desplegarlo en hardware de consumo con suficiente VRAM o RAM.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo "uncensored" de tamano medio para escenarios donde se requiere menor resistencia a responder, siempre con las advertencias eticas y de seguridad correspondientes. La informacion publicada por el autor es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del autor; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se presenta como un MoE (mixture of experts) segun las etiquetas del autor, con aproximadamente 26.070 millones de parametros totales. No se dispone de informacion sobre el numero de expertos, la dimension de las capas, el numero de parametros activos por token ni la longitud de contexto nativa. La model card del repositorio GGUF no incluye detalles sobre la arquitectura interna mas alla de la etiqueta "moe".

El modelo base es LUCASLATRICU/Inkling-2-Mini-Unbound, del cual este repositorio es una cuantizacion estatica. Las etiquetas indican que se trata de un finetune con tecnicas de abliteration y refusal-removed, es decir, se han modificado los pesos para reducir la tendencia a rechazar peticiones. No se especifican los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La cuantizacion se ha realizado con la herramienta de mradermacher, con quants estaticos y una variante i1 (imatrix) disponible en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Razonamiento general y respuesta a instrucciones, aunque sin benchmarks publicados que lo confirmen.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (multi-modal supplement), lo que sugiere soporte de entrada de imagenes, aunque no se detalla el alcance.
- Comportamiento "uncensored" y "refusal-removed": menor probabilidad de rechazar peticiones que otros modelos alineados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking explicito: no disponible.

## Casos de uso

- Generacion creativa sin restricciones tematicas: el modelo, al tener reducida la tendencia al rechazo, puede emplearse en escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las negativas tipicas de modelos alineados. Requiere revision humana por el riesgo de contenido inapropiado.
- Investigacion sobre alineacion y seguridad: util para estudiar como la abliteration afecta al comportamiento del modelo, comparando respuestas con la version base no modificada.
- Prototipado de asistentes conversacionales en ingles: su tamano de ~26B totales y sus cuantizaciones de 16-20 GB permiten desplegarlo en estaciones de trabajo con una sola GPU de 24 GB (Q4_K_M) para pruebas de concepto.
- Experimentacion con modelos MoE en local: sirve para evaluar el comportamiento de arquitecturas MoE cuantizadas en llama.cpp y comparar latencia y calidad frente a modelos densos del mismo tamano.
- Analisis de texto y resumen en ingles: con contexto suficiente (no documentado) podria emplearse para tareas de procesamiento de lenguaje natural en pipelines internos, siempre con validacion.
- Evaluacion de cuantizaciones: el repositorio ofrece un rango amplio de quants (Q2 a Q8), lo que permite medir el impacto de la cuantizacion en la calidad para un modelo MoE de este tamano.
- Despliegue en entornos con RAM abundante: las versiones Q2_K (11 GB) y Q3_K (12,7-14,3 GB) permiten ejecucion en CPU con RAM suficiente, util para laboratorios sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,0 GB
  - Q3_K_S: ~12,7 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~14,3 GB
  - IQ4_XS: ~14,9 GB
  - Q4_K_S: ~16,2 GB
  - Q4_K_M: ~17,6 GB
  - Q5_K_S: ~18,7 GB
  - Q5_K_M: ~20,0 GB
  - Q6_K: ~23,6 GB
  - Q8_0: ~27,9 GB
  - mmproj (vision): ~0,4-0,7 GB adicionales
- GPU recomendadas: para Q4_K_M (~17,6 GB) cabe en una RTX 4090 (24 GB) o A100 40 GB; para Q8_0 (~27,9 GB) se necesita A100 40 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q6_K (~23,6 GB) o Q4_K_M con margen para contexto; en RTX 3090 (24 GB) de forma similar; en GPU de 16 GB solo caben Q2_K y Q3_K con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repositorio incluye ficheros mmproj para soporte multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de parametros activos del modelo, por lo que la comparativa cuantitativa no es posible. A continuacion se ofrece una comparacion estructural con alternativas de tamano y categoria similares, marcando los datos no confirmados.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound (este) | ~26,07 B (MoE) | no disponible | Apache 2.0 | GGUF | uncensored, refusal-removed, multimodal (mmproj) |
| Modelos densos ~27B (p. ej. Gemma 2 27B) | ~27 B | 8K | Gemma license | safetensors, GGUF | no uncensored, contexto documentado |
| MoE ~30B (p. ej. Mixtral 8x7B) | ~46,7 B | 32K | Apache 2.0 | safetensors, GGUF | mayor numero de parametros totales |
| Modelos uncensored ~20-30B en GGUF | variable | variable | variable | GGUF | ecosistema amplio, calidad variable |

La comparacion directa de rendimiento no es posible sin benchmarks publicados. Se recomienda evaluar el modelo en la tarea concreta antes de adoptarlo en produccion.

## Limitaciones y advertencias

- Modelo "uncensored" y "refusal-removed": la eliminacion de rechazos puede producir contenido inapropiado, ofensivo o peligroso. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar hechos, especialmente en tareas de conocimiento factual.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se documenta la longitud de contexto nativa, lo que impide planificar despliegues con ventanas largas.
- Arquitectura MoE sin parametros activos publicados: el coste real de inferencia y la latencia no se pueden estimar con precision.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre la legalidad del contenido generado.
- La model card del repositorio GGUF no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- El modelo base (LUCASLATRICU/Inkling-2-Mini-Unbound) no esta documentado en la informacion disponible; se desconoce su procedencia y calidad.
- Repositorio de 190,5 GB: requiere espacio en disco considerable para descargar todas las cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-Unbound-GGUF
- Modelo base: https://huggingface.co/LUCASLATRICU/Inkling-2-Mini-Unbound
- Quants imatrix (i1): https://huggingface.co/mradermacher/Inkling-2-Mini-Unbound-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Inkling-2-Mini-Unbound-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
