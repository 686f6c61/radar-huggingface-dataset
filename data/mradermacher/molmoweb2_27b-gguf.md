# mradermacher/molmoweb2_27B-GGUF

## Resumen

`mradermacher/molmoweb2_27B-GGUF` es la version cuantizada en formato GGUF del modelo `allenai/molmoweb2_27B`, desarrollado por el Allen Institute for AI (AI2). Se trata de un modelo multimodal especializado en tareas de agente web, computer-use y automatizacion de navegador: interpreta capturas de pantalla y texto para decidir acciones sobre interfaces web, lo que lo orienta a flujos de navegacion autonoma y grounding visual de elementos de interfaz.

El modelo base cuenta con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los metadatos del Hub) y fue entrenado sobre los conjuntos de datos MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding. Esta publicacion de mradermacher ofrece cuantizaciones estaticas en GGUF, ademas de ficheros `mmproj` para el componente multimodal, lo que permite ejecutar el modelo en entornos con llama.cpp y herramientas compatibles sin necesidad de GPU de gama alta.

Su relevancia radica en que cubre un nicho poco poblado en modelos abiertos: agentes capaces de operar navegadores y aplicar acciones sobre paginas a partir de observaciones visuales, con licencia Apache 2.0 y disponibilidad publica en pesos cuantizados. El repo ocupa 189,8 GB en total, e incluye variantes desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal transformer; detalles de la arquitectura base no publicados en la informacion disponible) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y pesos originales del modelo base en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `allenai/molmoweb2_27B` (tipo de transformer, atencion, capas, etc.). Los metadatos confirman que se trata de un modelo multimodal conversacional, con un componente de vision independiente empaquetado en los ficheros `mmproj` (Q8_0 de 0,7 GB y f16 de 1,0 GB) que acompana a los pesos cuantizados. El modelo base se distribuye en formato transformers y esta etiquetado como `endpoints_compatible`.

El entrenamiento se realizo sobre tres datasets de AI2: `allenai/MolmoWebMix2`, `allenai/MolmoWebMix2-VQA` (preguntas y respuestas visuales) y `allenai/MolmoWebMix2-Grounding` (localizacion de elementos en pantalla). No se especifica en la informacion proporcionada el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. Las cuantizaciones de mradermacher son estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y el autor indica que existen variantes ponderadas con imatrix en el repositorio `mradermacher/molmoweb2_27B-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles.
- Comprension visual: procesamiento de capturas de pantalla e imagenes mediante el componente `mmproj`.
- Grounding visual: localizacion de elementos de interfaz en pantalla, segun el dataset MolmoWebMix2-Grounding.
- VQA (visual question answering) sobre contenido de paginas y pantallas.
- Agente web y computer-use: planificacion de acciones sobre navegador y automatizacion de tareas.
- Soporte multimodal con entrada de imagen y texto combinados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Automatizacion de navegador para tareas repetitivas: el modelo puede recibir capturas de pantalla de una pagina y decidir clics, relleno de formularios o navegacion entre secciones, aprovechando su entrenamiento en MolmoWebMix2 para agentes web.
- Testing de interfaces web (QA visual): integrado en pipelines de pruebas, el modelo analiza capturas y detecta elementos rotos o mal renderizados mediante grounding visual.
- Asistentes de accesibilidad: descripcion de paginas y localizacion de controles a partir de imagenes, usando las capacidades VQA y de grounding.
- Extraccion de datos de paginas con estructura variable: el modelo interpreta visualmente el layout y responde preguntas sobre el contenido, util cuando el HTML es dinamico o poco accesible.
- Agentes de compra o reserva: flujos multi-paso donde el modelo observa el estado de la pagina tras cada accion y decide el siguiente paso.
- Prototipado de agentes computer-use en local: con las cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) puede ejecutarse en una GPU de consumo de 24 GB para experimentar con automatizacion de escritorio o navegador sin depender de APIs.
- Evaluacion de modelos de agentes web en investigacion: el formato GGUF y la licencia Apache 2.0 facilitan reproducir experimentos y comparar cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni el componente mmproj):
  - Q2_K: ~11,2 GB
  - Q3_K_S: ~12,2 GB
  - Q3_K_M: ~13,6 GB
  - Q3_K_L: ~14,9 GB
  - IQ4_XS: ~15,6 GB
  - Q4_K_S: ~15,7 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,8 GB
  - Q5_K_M: ~19,5 GB
  - Q6_K: ~22,2 GB
  - Q8_0: ~28,7 GB
  - Sumar ~0,7 GB (mmproj Q8_0) o ~1,0 GB (mmproj f16) para el componente multimodal.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible; por tamano, Q4_K_M y Q5_K_M encajan en GPUs de 24 GB (RTX 4090, RTX 3090) con margen limitado para KV cache; Q8_0 requiere ~30 GB o mas (A100 40 GB, H100, o configuraciones multi-GPU).
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones Q3 o Q2 y contexto reducido.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama y otros frontends basados en llama.cpp; el modelo base en formato transformers puede servirse con vLLM o TGI, aunque la informacion no confirma compatibilidad especifica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas verificables:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| molmoweb2_27B (GGUF, mradermacher) | ~26,9 B | no disponible | Agente web multimodal | apache-2.0 | GGUF en Hugging Face |
| allenai/molmoweb2_27B (base) | ~26,9 B | no disponible | Agente web multimodal | apache-2.0 | Pesos transformers en Hugging Face |
| Alternativas de agentes web abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta documentado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; en tareas de agente web, las acciones erroneas sobre interfaces pueden tener consecuencias reales, por lo que se recomienda supervision humana en produccion.
- Longitud de contexto: no disponible; esto limita la planificacion de tareas largas con muchas observaciones acumuladas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base `allenai/molmoweb2_27B` y de los datasets de entrenamiento.
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; el autor recomienda Q4_K_S o Q4_K_M como equilibrio rapido y Q8_0 como mejor calidad.
- El componente multimodal requiere cargar el fichero `mmproj` correspondiente; sin el, las capacidades de vision no estan disponibles.
- No hay informacion sobre tool calling, modo de razonamiento ni latencias, lo que impide garantizar su idoneidad para pipelines de agentes en produccion sin evaluacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/molmoweb2_27B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_27B
- Cuantizaciones ponderadas (imatrix): https://huggingface.co/mradermacher/molmoweb2_27B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#molmoweb2_27B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/allenai/MolmoWebMix2 , https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA , https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
