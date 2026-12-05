# mradermacher/MiniCPM5-2B-Pashto-GGUF

## Resumen

MiniCPM5-2B-Pashto-GGUF es una coleccion de cuantizaciones GGUF del modelo nassimjp/MiniCPM5-2B-Pashto, publicada por mradermacher. El modelo base es una adaptacion del MiniCPM5-2B orientada al pashto mediante cirugia de tokenizador (tokenizer surgery), un proceso que amplia el vocabulario original con tokens especificos del pashto y lenguas vecinas (urdu, farsi, arabe) sin reentrenar el modelo completo. El resultado son pesos de 2.516.944.896 parametros (aproximadamente 2,5 mil millones) distribuidos en formato GGUF para inferencia local.

Este repositorio no contiene un modelo nuevo ni un ajuste fino supervisado: la model card indica explicitamente las etiquetas has-not-been-finetuned y has-not-been-supervised-finetuned. Es decir, el autor de las cuantizaciones se limita a convertir y comprimir los pesos del modelo base a distintos niveles de precision, de modo que puedan ejecutarse en llama.cpp y herramientas compatibles. La relevancia practica esta en que permite desplegar un modelo multilingue de 2,5B con enfasis en pashto en hardware de consumo, algo imposible con los pesos originales en safetensors.

La licencia declarada es Apache 2.0 y el repositorio incluye 12 variantes de cuantizacion desde Q2_K (1,1 GB) hasta f16 (5,1 GB). El modelo esta etiquetado como conversacional y compatible con endpoints, aunque no se han publicado datos de benchmarks ni una descripcion detallada de la arquitectura interna en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de MiniCPM5-2B; detalles internos no disponibles) |
| Parametros totales | 2.516.944.896 (2,52B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ps (pashto), ur (urdu), fa (farsi), ar (arabe) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 22,8 GB (todas las variantes) |
| Modelo base | nassimjp/MiniCPM5-2B-Pashto |
| Etiquetas destacadas | tokenizer-surgery, multilingual, conversational, not-for-all-audiences |

## Arquitectura y entrenamiento

El modelo base sigue la familia MiniCPM5 de 2B parametros, una arquitectura transformer decoder-only orientada a eficiencia en inferencia. La intervencion principal documentada es la cirugia de tokenizador: se amplia el vocabulario del modelo original para cubrir caracteres y subpalabras del pashto, asi como del urdu, farsi y arabe, lenguas que comparten escritura arabe-persa. Este enfoque reduce la fragmentacion de tokens en pashto y mejora la eficiencia efectiva del contexto, aunque no consta en la informacion disponible cuantos tokens se anadieron ni si se realizo un ajuste posterior de los embeddings.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Las etiquetas del repositorio indican que el modelo no ha pasado por un ajuste fino supervisado adicional tras la cirugia de tokenizador. Las cuantizaciones de mradermacher son estaticas (static quants) y no incluyen variantes ponderadas con imatrix, segun la propia model card.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational del repositorio.
- Cobertura multilingue de pashto, urdu, farsi, arabe e ingles, con enfasis en la escritura arabe-persa.
- Procesamiento de texto en pashto con tokenizacion mejorada gracias a la cirugia de tokenizador.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Ejecucion en llama.cpp y ecosistema GGUF (Ollama, LM Studio, etc.).
- No consta soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- No consta soporte de etiquetas think ni de modos de pensamiento.

## Casos de uso

- Atencion al cliente en pashto: el modelo puede gestionar conversaciones multi-turno en pashto con una tokenizacion adaptada que reduce el coste por caracter y mejora la coherencia en comparacion con modelos genericos de 2B.
- Traduccion asistida pashto-ingles: util para preprocesar y traducir contenido en pashto en pipelines de datos, con la ventaja de un modelo pequeno que cabe en una sola GPU de consumo.
- Procesamiento de documentos en escritura arabe-persa: clasificacion, resumen y extraccion de entidades en textos en urdu, farsi o arabe, aprovechando el vocabulario ampliado.
- Despliegue en entornos con recursos limitados: la variante Q4_K_M (1,7 GB) permite ejecutar el modelo en portatiles con 8 GB de RAM o en GPUs de gama baja, ideal para prototipos y demos.
- Investigacion en tokenizacion multilingue: sirve como caso de estudio para evaluar el impacto de la cirugia de tokenizador en lenguas de bajos recursos como el pashto.
- Chatbot local sin conexion: integrable en aplicaciones de escritorio o moviles mediante llama.cpp u Ollama, con licencia Apache 2.0 que permite uso comercial.
- Generacion de contenido educativo en pashto: redaccion de materiales didacticos o resumenes para comunidades con poca cobertura de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,5 GB (Q2_K) y 6 GB (f16), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en todas las variantes hasta Q8_0 (2,8 GB); f16 requiere aproximadamente 5-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-2B-Pashto-GGUF (este) | 2,52B | no disponible | en, ps, ur, fa, ar | Apache 2.0 | GGUF |
| MiniCPM5-2B (base) | ~2B | no disponible | principalmente en, zh | no disponible | safetensors |
| Qwen2.5-1.5B | 1,5B | 32K (segun model card publica) | multilingue amplio | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B | 2,6B | 8K (segun model card publica) | multilingue | Gemma license | safetensors, GGUF |

La ventaja diferencial de este modelo frente a alternativas genericas es la cobertura especifica del pashto mediante tokenizer surgery. Frente a Qwen2.5-1.5B o Gemma-2-2B, el modelo de este repositorio ofrece menor tamano en cuantizacion Q4 y una tokenizacion mas eficiente para pashto, aunque no hay benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad; el rendimiento real en pashto es desconocido.
- El modelo no ha sido ajustado con supervision (has-not-been-supervised-finetuned), por lo que puede mostrar un comportamiento de instrucciones limitado.
- La etiqueta not-for-all-audiences sugiere que el modelo base puede generar contenido inapropiado en determinados contextos; se recomienda filtrado en produccion.
- Riesgo de alucinacion inherente a modelos de 2B parametros, especialmente en tareas de conocimiento factual.
- La longitud de contexto no esta documentada; no se debe asumir una ventana amplia.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad de forma notable segun la propia model card; se recomienda Q4_K_M o superior para produccion.
- No hay cuantizaciones ponderadas con imatrix disponibles, lo que limita la calidad de las variantes de baja precision.
- La licencia Apache 2.0 permite uso comercial, pero el autor de las cuantizaciones no ofrece garantias sobre el modelo base.
- El soporte de tool calling y agentes no esta documentado; no se debe asumir.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/MiniCPM5-2B-Pashto-GGUF
- Modelo base: https://huggingface.co/nassimjp/MiniCPM5-2B-Pashto
- Pagina de descargas del autor: https://hf.tst.eu/model#MiniCPM5-2B-Pashto-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
