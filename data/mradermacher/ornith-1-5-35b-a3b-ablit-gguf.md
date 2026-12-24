# mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF

## Resumen

Ornith-1.5-35B-A3B-ablit-GGUF es la publicacion de cuantizaciones GGUF estaticas, realizada por el usuario mradermacher, del modelo peelsa/Ornith-1.5-35B-A3B-ablit. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.505.251.456 parametros totales en pesos y una nomenclatura "A3B" que indica aproximadamente 3.000 millones de parametros activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia reducido gracias a la activacion dispersa. La variante "ablit" corresponde a una version abliterada, es decir, con las direcciones de rechazo eliminadas del modelo base.

El modelo esta orientado a generacion de texto conversacional en ingles y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales. Su relevancia practica esta en que las cuantizaciones GGUF publicadas (desde Q2_K de 13,4 GB hasta Q8_0 de 37,9 GB, ademas de complementos multimodales mmproj) permiten ejecutar un modelo MoE de 35B en hardware de consumo con llama.cpp, Ollama u otros motores compatibles con GGUF, algo inviable con los pesos completos.

La informacion disponible no incluye detalles sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que buena parte de las especificaciones se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun la nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B; dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; existen versiones con imatrix en el repo i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones estaticas); incluye mmproj-f16 y mmproj-Q8_0 para multimodalidad |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE), deducida de la denominacion "35B-A3B": 35,5 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. No se dispone en la informacion proporcionada de detalles sobre el numero de expertos, la estrategia de enrutamiento, la atencion (MHA, GQA, MLA, etc.) ni la longitud de contexto nativa. La variante "ablit" indica que el modelo ha sido sometido a abliteracion, una tecnica de edicion de pesos que proyecta fuera las direcciones de activacion asociadas al rechazo para reducir las negativas del modelo.

Tampoco hay datos disponibles sobre el corpus de entrenamiento (numero de tokens, composicion, fases de SFT, RLHF o DPO) ni sobre innovaciones tecnicas especificas. La presencia de ficheros mmproj en el repositorio sugiere capacidad multimodal (vision) en el modelo base, aunque no se detalla el codificador visual ni los datos de entrenamiento multimodal. Esta ficha describe la conversion a GGUF realizada por mradermacher, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta conversational y pipeline no disponible).
- Razonamiento y generacion de codigo presumibles por su naturaleza de LLM, aunque no hay evaluaciones publicadas en la informacion disponible.
- Capacidad multimodal: el repositorio incluye ficheros mmproj-f16 (1,0 GB) y mmproj-Q8_0 (0,7 GB), lo que indica soporte de vision en llama.cpp.
- Desactivacion de rechazos mediante abliteracion, orientada a reducir negativas y censura en las respuestas.
- Contexto largo y soporte de tool calling: no disponible en la informacion proporcionada.
- Idiomas: solo ingles declarado oficialmente.
- Ejecucion local mediante motores compatibles con GGUF (llama.cpp, Ollama, LM Studio y similares).

## Casos de uso

- Asistentes conversacionales locales en ingles: el modelo puede gestionarse en una estacion de trabajo con Q4_K_M (21,8 GB) usando llama.cpp u Ollama, ofreciendo respuestas de un modelo de 35B con coste de computo de un MoE de ~3B activos.
- Prototipado de agentes y chatbots sin restricciones de API: la licencia MIT facilita integrarlo en productos comerciales y la abliteracion reduce las negativas en dominios sensibles (seguridad ofensiva, redaccion creativa), siempre con las cautelas legales oportunas.
- Analisis de imagenes en local: con el complemento mmproj (Q8_0 o f16) y un runtime de llama.cpp con soporte multimodal, puede realizar descripcion de imagenes y preguntas visuales sin salida a la nube en entornos de privacidad.
- Experimentacion en investigacion sobre abliteracion y seguridad: permite comparar el comportamiento del modelo base frente a la variante abliterada en tareas de rechazo y alineacion.
- Despliegue en hardware de consumo con cuantizaciones bajas: Q2_K (13,4 GB) y Q3_K_S (15,7 GB) permiten ejecutar el modelo en GPUs de 16-24 GB, util para demos y pruebas offline.
- Generacion de codigo y texto tecnico en pipelines internos: el modelo puede servir como backend de autocompletado o redaccion en herramientas de desarrollo no conectadas a internet, sujeto a validacion humana por la ausencia de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead del runtime):
  - Q2_K: 13,4 GB.
  - Q3_K_S: 15,7 GB; Q3_K_M: 17,3 GB; Q3_K_L: 18,7 GB.
  - Q4_K_S: 20,5 GB; Q4_K_M: 21,8 GB (recomendadas por el autor de la cuantizacion).
  - Q5_K_S: 24,7 GB; Q5_K_M: 25,5 GB.
  - Q6_K: 29,3 GB.
  - Q8_0: 37,9 GB.
  - Complementos multimodales: mmproj-Q8_0 0,7 GB; mmproj-f16 1,0 GB.
- GPUs recomendadas: las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 4090, RTX 3090, A5000). Q8_0 requiere ~40 GB, adecuado para A100 40GB/80GB, H100 o configuraciones de dos GPU de 24 GB. Las variantes Q2_K/Q3_K caben en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB).
- En GPU de consumo: si cabe en GPUs de 16-24 GB con cuantizaciones Q2 a Q6; con Q8_0 se necesita hardware profesional o offloading parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; existe tambien una version con cuantizaciones ponderadas/imatrix en mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF, recomendada por el autor frente a las estaticas de tamano similar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con ~3B activos, se espera un rendimiento mucho mayor que un modelo denso de 35B, pero no hay mediciones publicadas en esta ficha.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni modelos comparables especificos en la informacion disponible. Como referencia estructural, se compara con la variante base y otras cuantizaciones del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-ablit (original, peelsa) | 35,5B totales / ~3B activos | No disponible | MIT | Safetensors (transformers) | Modelo base abliterado |
| Ornith-1.5-35B-A3B-ablit-GGUF (este) | 35,5B totales / ~3B activos | No disponible | MIT | GGUF (Q2_K a Q8_0) | Cuantizaciones estaticas de mradermacher |
| Ornith-1.5-35B-A3B-ablit-i1-GGUF | 35,5B totales / ~3B activos | No disponible | MIT | GGUF imatrix | Cuantizaciones ponderadas, recomendadas por el autor |

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Ausencia de benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de las cuantizaciones en esta informacion.
- Abliteracion: la edicion de pesos para eliminar rechazos puede degradar capacidades de razonamiento, aumentar la probabilidad de contenido danino y reducir la fiabilidad en tareas de seguridad. No se ha publicado ninguna evaluacion del impacto de la abliteracion.
- Riesgo de alucinacion: inherente a los LLM y no cuantificado aqui; al ser un modelo abliterado, conviene validacion humana y filtros externos en produccion.
- Sin contexto declarado: no se conoce la ventana de contexto nativa, lo que dificulta planificar aplicaciones de texto largo.
- Multimodalidad: la presencia de mmproj sugiere soporte de vision, pero no se documenta la calidad ni los datos de entrenamiento visual.
- Licencia MIT: permisiva para uso comercial, sin restricciones de uso; aun asi, el usuario asume la responsabilidad legal sobre el contenido generado.
- Repositorio recien creado (24 de diciembre de 2026) con 0 descargas, lo que implica falta de validacion comunitaria del funcionamiento de los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-GGUF
- Modelo base: https://huggingface.co/peelsa/Ornith-1.5-35B-A3B-ablit
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Ornith-1.5-35B-A3B-ablit-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Ornith-1.5-35B-A3B-ablit-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor de la cuantizacion (nethype GmbH): https://www.nethype.de/
