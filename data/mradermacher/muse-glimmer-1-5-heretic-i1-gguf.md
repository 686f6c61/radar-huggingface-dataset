# mradermacher/Muse-Glimmer-1.5-Heretic-i1-GGUF

## Resumen

Muse-Glimmer-1.5-Heretic-i1-GGUF es una coleccion de cuantizaciones GGUF (generadas con el metodo imatrix de mradermacher) del modelo Biogoly/Muse-Glimmer-1.5-Heretic, una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Muse-Glimmer 1.5. El modelo base cuenta con 27.854.794.240 parametros (aproximadamente 27,9 mil millones) y esta etiquetado como conversacional y multimodal, con soporte de vision mediante ficheros mmproj.

El repositorio ofrece 24 cuantizaciones que van desde 6,6 GB (i1-IQ1_S) hasta 23,0 GB (i1-Q6_K), lo que permite desplegar un modelo de casi 28B en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual radica en que combina un modelo multimodal grande con cuantizaciones optimizadas por imatrix, facilitando su ejecucion en GPUs consumer, aunque el caracter "Heretic" (abliteration) implica que los filtros de seguridad han sido eliminados deliberadamente, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformer multimodal en el Hub) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los metadatos del Hub lo etiquetan como `transformers`, `muse_glimmer`, `conversational`, `multimodal` y `bf16`, lo que indica un transformer multimodal con pesos en bf16 en su version original. El repositorio es una cuantizacion GGUF generada por mradermacher a partir de Biogoly/Muse-Glimmer-1.5-Heretic mediante el metodo imatrix (weighted/imatrix quants), que usa una matriz de importancia para reducir el error de cuantizacion en modelos grandes.

El sufijo "Heretic" y la etiqueta `abliteration` indican que el modelo base fue sometido a un proceso de abliteration, una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el ajuste de seguridad. Los datasets listados en la model card (`mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`) son los habituales en pipelines de abliteration para medir y calibrar la supresion del comportamiento de rechazo. No se especifican el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales (vision): el autor indica explicitamente que es un modelo de vision y que los ficheros mmproj, si existen, estan en el repositorio estatico.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo "thinking": no disponible.
- Comportamiento sin rechazo (abliterated): el modelo no aplica los filtros de seguridad tipicos del modelo original.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de modelos abliterated frente a prompts maliciosos, comparando respuestas con la version original para evaluar el impacto de la tecnica.
- Despliegue local de un modelo multimodal de ~28B: las cuantizaciones i1-Q4_K_M (17,0 GB) o i1-IQ4_XS (15,3 GB) permiten ejecutar un modelo de vision en una GPU consumer de 24 GB con llama.cpp.
- Prototipado de asistentes conversacionales en ingles: el modelo esta etiquetado como conversacional y puede usarse para generar dialogos multi-turno en entornos de desarrollo.
- Evaluacion de cuantizaciones: el repositorio incluye 24 variantes con tamanos desde 6,6 GB, lo que permite medir el compromiso calidad/tamano en un modelo de 27,9B con imatrix.
- Analisis de imagenes en pipelines offline: al ser multimodal y ejecutable en local, puede integrarse en flujos que requieran privacidad de datos sin depender de APIs externas.
- Generacion de datos sinteticos sin restricciones: util en investigacion para generar datasets de comportamiento adversarial o para estudiar sesgos, siempre con las cautelas legales y eticas correspondientes.
- Benchmarking de motores de inferencia: sirve como carga de trabajo de ~17 GB para comparar throughput entre llama.cpp, Ollama y otros motores GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): desde ~6,6 GB (i1-IQ1_S) hasta ~23,0 GB (i1-Q6_K). La cuantizacion recomendada i1-Q4_K_M ocupa 17,0 GB.
- GPU recomendadas: para i1-Q4_K_M o superiores, GPU de 24 GB (RTX 3090, RTX 4090, A10G) o profesional (A100 40/80 GB, H100) si se quiere contexto amplio y margen de memoria.
- Cabe en GPU consumer: si, en RTX 3090/4090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones IQ3/IQ2 (12,1-13,8 GB) y contexto reducido; en 12 GB solo con IQ2 (8,1-10,8 GB) con perdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj para vision estan en el repositorio estatico (mradermacher/Muse-Glimmer-1.5-Heretic-GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables identificados en la informacion proporcionada. Como referencia estructural, el modelo comparte categoria (multimodal de ~28B en GGUF) con otros modelos de vision de tamano similar, pero no hay datos suficientes para una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-Heretic-i1-GGUF | ~27,9B | no disponible | Apache 2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo abliterated: los filtros de seguridad han sido eliminados deliberadamente; puede generar contenido danino, ilegal o eticamente problematico. No es apto para produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; al ser un modelo conversacional de ~28B, el riesgo de alucinacion es relevante en tareas factuales.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar despliegues con ventanas largas.
- Cuantizaciones extremas (IQ1, IQ2, Q2): el propio autor las marca como "for the desperate" o de baja calidad; pueden degradar gravemente la coherencia y la capacidad multimodal.
- Vision: los ficheros mmproj no estan en este repositorio sino en el estatico; hay que descargarlos por separado para usar la modalidad de imagen.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador la responsabilidad legal sobre el contenido generado.
- Datos de entrenamiento del modelo base no documentados: no se conoce la composicion del dataset original ni posibles sesgos heredados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/Biogoly/Muse-Glimmer-1.5-Heretic
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-Heretic-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-Heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
