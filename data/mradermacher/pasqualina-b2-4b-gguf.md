# mradermacher/pasqualina-b2-4b-GGUF

## Resumen

`pasqualina-b2-4b-GGUF` es la version cuantizada en formato GGUF del modelo `marinarosa/pasqualina-b2-4b`, una adaptacion LoRA afinada con DPO sobre una base de la familia Qwen3. El modelo esta especializado en correccion de errores gramaticales en ingles americano mediante edicion minima, con atencion particular a calcos del portugues al ingles. La cuantizacion la ha realizado mradermacher, un autor habitual en la publicacion de versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo esta pensado para investigacion y tareas muy concretas de correccion gramatical, no como un asistente generalista. Su relevancia radica en que ofrece una alternativa ligera (los cuantizados Q4 rondan los 2,5 GB) para integrar correccion de texto en pipelines locales sin depender de APIs externas. La licencia es research-only, lo que restringe su uso comercial.

La informacion disponible no detalla la longitud de contexto, el numero exacto de parametros ni los datos de entrenamiento; el identificador sugiere un tamano de aproximadamente 4.000 millones de parametros, pero no se confirma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | no disponible (el nombre sugiere ~4B, sin confirmar) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en); no se detallan otros |
| Licencia | research-only (other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo base `marinarosa/pasqualina-b2-4b` parte de una arquitectura transformer de la familia Qwen3 y ha sido adaptado mediante LoRA y posteriormente afinado con DPO (Direct Preference Optimization), segun las etiquetas de la model card. El objetivo declarado es la correccion de errores gramaticales con edicion minima en ingles americano, con enfasis en calcos linguisticos provenientes del portugues.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de anotacion de preferencias ni hiperparametros del DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal. La cuantizacion GGUF la ha generado mradermacher con cuantizaciones estaticas; no habia cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion.

## Capacidades

- Correccion de errores gramaticales en ingles americano con edicion minima (minimal editing).
- Deteccion y correccion de calcos del portugues al ingles.
- Generacion de texto conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta modo de razonamiento con etiquetas think.
- Capacidades multilingues no detalladas; solo se declara ingles.

## Casos de uso

- Correccion gramatical en editores de texto locales: el modelo puede integrarse en un editor o procesador de textos para sugerir correcciones minimas en ingles americano, ejecutandose en local con llama.cpp gracias a los cuantizados de 2-3 GB.
- Revision de textos de hablantes nativos de portugues: su especializacion en calcos portugues-ingles lo hace adecuado para revisar traducciones o redacciones de autores lusofonos que escriben en ingles.
- Preprocesado en pipelines de datos: puede usarse para normalizar y corregir textos en ingles antes de alimentar otros modelos o bases de datos, reduciendo ruido gramatical.
- Herramientas de aprendizaje de idiomas: integrado en aplicaciones de practica de ingles para senalar errores y proponer ediciones minimas.
- Prototipado de investigacion en NLP: sirve como modelo de referencia para estudios sobre edicion minima y correccion gramatical con modelos pequenos.
- Evaluacion de tecnicas de cuantizacion: al ofrecer un abanico amplio de cuantizaciones (de Q2_K a f16), es util para medir el impacto de la cuantizacion en tareas de correccion gramatical.
- Filtrado de calidad en foros o comentarios: puede aplicarse para detectar y corregir errores gramaticales en contenido generado por usuarios antes de su publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizaciones Q4_K_S/Q4_K_M; unos 4,4 GB con Q8_0; unos 8,2 GB con f16.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para cuantizaciones Q4-Q8; para f16 se recomienda al menos 10-12 GB. GPU de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas (por ejemplo, RTX 3050, RTX 4060, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| pasqualina-b2-4b-GGUF | ~4B (sin confirmar) | no disponible | Correccion gramatical (en) | research-only | GGUF |
| Qwen3 4B (base) | ~4B | no disponible | Generalista | Apache 2.0 (segun Qwen3) | safetensors, GGUF |
| Modelos GEC especializados (p. ej., T5-based) | 0,2-3B | variable | Correccion gramatical | variable | safetensors, GGUF |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; la tabla anterior solo refleja categorias generales y debe verificarse contra las fichas de cada modelo.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorizacion expresa; revisar el archivo LICENSE del modelo base.
- Especializacion estrecha: el modelo esta afinado para correccion gramatical en ingles americano y calcos portugues-ingles; su rendimiento en otras tareas generales no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; en tareas de edicion minima, un modelo pequeno puede introducir cambios no deseados.
- Sesgos conocidos: no documentados.
- Contexto e idiomas: no se especifica la longitud de contexto ni el soporte de idiomas distintos del ingles.
- Cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad; la propia model card recomienda Q4_K_S/Q4_K_M como opcion rapida y Q8_0 como mejor calidad.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- El recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir del identificador.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/pasqualina-b2-4b-GGUF
- Modelo base: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Pagina de descargas y vision general: https://hf.tst.eu/model#pasqualina-b2-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
