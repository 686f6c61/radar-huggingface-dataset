# mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF

## Resumen

`mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated`, una variante del Gemma 4 de 26B con arquitectura MoE (4B parametros activos, segun la nomenclatura "A4B") que ha sido sometida a un proceso de "abliteration" para eliminar los mecanismos de rechazo del modelo original. El modelo base deriva de la familia Gemma 4 de Google y ha sido modificado por el usuario italianconcerto para producir respuestas sin las restricciones de seguridad tipicas del modelo instruct original.

La relevancia de esta ficha radica en que mradermacher, un cuantizador muy conocido en el ecosistema GGUF, ha generado el conjunto completo de cuantizaciones (desde Q2_K hasta Q8_0, mas los ficheros mmproj para vision) para que el modelo pueda ejecutarse en hardware de consumo mediante llama.cpp, Ollama o interfaces compatibles. El repositorio acumula casi 6.000 descargas y ocupa 184,9 GB en total, lo que refleja el interes de la comunidad por modelos MoE de este tamano con capacidades multimodales y sin filtros.

El modelo se distribuye bajo licencia Apache 2.0 segun los metadatos del Hub, aunque la model card enlaza a la licencia de Gemma 4 de Google, lo que introduce una ambiguedad legal que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), derivada de Gemma 4 |
| Parametros totales | 25.233.142.046 (~25,2B) |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | apache-2.0 (metadatos Hub); la model card enlaza a Gemma 4 License |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una variante "abliterated" de Gemma 4 26B-A4B-it, es decir, un modelo instruct de arquitectura MoE con aproximadamente 25,2 mil millones de parametros totales y unos 4 mil millones activos por token. La arquitectura MoE permite que, pese al tamano total, el coste computacional por token sea comparable al de un modelo denso de ~4B, lo que facilita su despliegue en GPUs de consumo. La variante incluye soporte multimodal (los ficheros `mmproj` acompanan a las cuantizaciones, lo que indica capacidad de procesamiento de imagen).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La modificacion "Rogue-Abliterated" consiste en una intervencion sobre los pesos para suprimir las direcciones de activacion asociadas al rechazo de peticiones, un procedimiento conocido como abliteration que se aplica tipicamente sin reentrenamiento adicional. El autor del modelo base es `italianconcerto`, y mradermacher solo ha realizado la cuantizacion estatica a GGUF.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado en los metadatos).
- Razonamiento y respuesta a instrucciones en formato chat (etiqueta `it` en el nombre).
- Capacidad multimodal: los ficheros `mmproj` (Q8_0 y f16) indican soporte de entrada de imagen.
- Comportamiento sin filtros de seguridad ("uncensored" / "abliterated"): el modelo no aplica los rechazos tipicos del Gemma instruct original.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se declara soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- No se declara soporte multilingue mas alla del ingles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteration en el comportamiento del modelo comparandolo con el Gemma 4 instruct original en tareas de rechazo, sesgo y jailbreak.
- Generacion de contenido creativo sin restricciones editoriales: util para escritura de ficcion, guiones o narrativa donde el modelo original aplicaria rechazos por contenido sensible.
- Despliegue local en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_S (15,6 GB) y Q4_K_M (16,9 GB), el modelo cabe en GPUs de 24 GB como la RTX 4090 y ofrece un throughput alto por ser MoE con ~4B activos.
- Analisis de imagen en local: los ficheros mmproj permiten ejecutar tareas de vision (descripcion de imagenes, OCR basico) sin depender de APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece el rango completo de cuantizaciones (Q2_K a Q8_0) para medir el impacto de la cuantizacion en perplejidad y calidad, con graficas de referencia incluidas en la model card.
- Prototipado de asistentes conversacionales en ingles: el formato chat y la naturaleza instruct permiten integrarlo en pipelines de conversacion multi-turno mediante llama.cpp u Ollama.
- Red teaming y pruebas de robustez: util para generar respuestas adversarias y evaluar defensas en sistemas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,7 GB
  - Q3_K_M: ~13,4 GB
  - Q4_K_S: ~15,6 GB (recomendado por el autor como "fast")
  - Q4_K_M: ~16,9 GB (recomendado)
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
  - Anadir ~0,9-1,3 GB si se usa el mmproj para vision.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente.
  - Workstation: A6000 (48 GB), RTX A6000 Ada para Q8_0 con contexto amplio.
  - Datacenter: A100 40/80 GB, H100 para maximizar throughput y contexto.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con Q3_K_M o Q4_K_S ajustando contexto; en 24 GB con Q4_K_M o Q5_K_M con comodidad.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, koboldcpp. Para el modelo base en safetensors: vLLM, TGI y transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con ~4B activos, se espera un throughput notablemente superior al de un denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF (este) | 25,2B totales / ~4B activos | no disponible | apache-2.0 (metadatos) / Gemma 4 License (model card) | GGUF en HF | Variante abliterated, multimodal, solo ingles |
| Gemma 4 26B-A4B-it (original de Google) | 25,2B totales / ~4B activos | no disponible | Gemma 4 License | safetensors y GGUF | Modelo instruct con filtros de seguridad activos |
| Mixtral 8x7B Instruct | 46,7B totales / ~12,9B activos | 32k | Apache 2.0 | GGUF, safetensors | MoE mas grande, sin vision, multilingue |
| Qwen2.5-32B-Instruct | 32,5B densos | 128k | Apache 2.0 | GGUF, safetensors | Denso, mas costoso por token, multilingue |

La comparativa con el Gemma 4 original es la mas directa: misma arquitectura y tamano, pero con la abliteration aplicada. Frente a Mixtral 8x7B, este modelo tiene menos parametros activos (~4B vs ~12,9B) y soporte multimodal, aunque no declara multilingue. Frente a Qwen2.5-32B, la ventaja es el coste por token (MoE) y la desventaja es la ausencia de contexto largo declarado y de soporte multilingue.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion: no hay datos de benchmarks que permitan estimar la tasa de alucinacion, pero la modificacion de pesos puede degradar la coherencia en tareas factuales.
- Idioma: solo se declara ingles en los metadatos; el rendimiento en castellano no esta garantizado.
- Ambiguedad de licencia: los metadatos del Hub indican Apache 2.0, pero la model card enlaza a la Gemma 4 License de Google, que impone restricciones adicionales (uso comercial permitido con condiciones, prohibicion de usos daninos). Conviene consultar la licencia del modelo base antes de produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no asumir ventanas largas sin verificar en el modelo base.
- El proceso de abliteration puede degradar capacidades instruct (seguimiento de instrucciones, formato) en comparacion con el Gemma 4 original.
- El repositorio ocupa 184,9 GB por incluir todas las cuantizaciones; descargar solo la variante necesaria.
- No se declara soporte de tool calling ni de modo de razonamiento extendido; verificar antes de integrar en pipelines agenticos.
- La fecha de creacion (2026-12-13) y actualizacion (2026-12-15) son recientes; el modelo puede no haber sido ampliamente validado por la comunidad (0 likes).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF
- Modelo base: https://huggingface.co/italianconcerto/gemma-4-26B-A4B-it-Rogue-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/gemma-4-26B-A4B-it-Rogue-Abliterated-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-26B-A4B-it-Rogue-Abliterated-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
