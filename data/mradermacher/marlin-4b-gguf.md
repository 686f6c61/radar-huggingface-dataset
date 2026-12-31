# mradermacher/Marlin-4B-GGUF

## Resumen

Marlin-4B-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo Marlin-4B, publicado originalmente por SimeronAI y convertido a GGUF por mradermacher. Se trata de un modelo conversacional de aproximadamente 4.205.751.296 parametros (unos 4,2 mil millones) orientado a inferencia local eficiente, con etiquetas que lo asocian a la familia qwen3_5 y a la funcionalidad de "silent-reasoning" (razonamiento interno sin exponer la traza).

La relevancia de esta publicacion reside en que ofrece 12 variantes de cuantizacion estaticas (desde Q2_K de 2,1 GB hasta f16 de 8,5 GB), lo que permite ejecutar un modelo de ~4B en GPU de consumo y en CPU mediante llama.cpp u Ollama. El modelo esta declarado unicamente en ingles y bajo licencia Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

La informacion disponible sobre el modelo base es escasa: la model card del repositorio GGUF no detalla arquitectura interna, datos de entrenamiento, longitud de contexto ni resultados de benchmarks. Esta ficha recoge exclusivamente los datos verificables de los metadatos y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como qwen3_5; se infiere transformer, sin confirmar) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base mas alla de las etiquetas del Hub: `qwen3_5`, `silent-reasoning`, `marlin`, `local-llm` y `efficient-inference`. La etiqueta `qwen3_5` sugiere que el modelo deriva o se inspira en la familia Qwen 3.5, pero no hay confirmacion explicita en la informacion disponible. El recuento de parametros (4.205.751.296) indica un modelo denso de ~4,2B; no se menciona estructura MoE ni parametros activos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. La etiqueta `silent-reasoning` apunta a una capacidad de razonamiento oculto (sin emitir la traza de pensamiento al usuario), pero la model card no detalla el mecanismo. La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2); el autor indica que en ese momento no hay cuantizaciones weighted/imatrix disponibles.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`).
- Razonamiento interno etiquetado como "silent-reasoning": el modelo razona sin exponer necesariamente la traza al usuario.
- Inferencia local optimizada: cuantizaciones GGUF pensadas para ejecucion en hardware modesto.
- Compatibilidad con endpoints y librerias de inferencia local (tags `endpoints_compatible`, `local-llm`).
- Uso como modelo base cuantizable en flujos transformers.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando Q4_K_M (2,8 GB) mediante llama.cpp u Ollama, manteniendo conversaciones en ingles sin depender de la nube.
- Prototipado de aplicaciones de razonamiento silencioso: la funcionalidad `silent-reasoning` permite integrar al modelo en pipelines donde el resultado final importa mas que la traza de pensamiento, por ejemplo en clasificacion o respuesta a preguntas.
- Entornos con restricciones de conectividad o privacidad: al ser un modelo local de ~4B con licencia Apache 2.0, encaja en despliegues on-premise donde no se pueden enviar datos a servicios externos.
- Evaluacion y benchmarking de cuantizaciones: las 12 variantes permiten comparar calidad frente a tamano (por ejemplo, Q2_K de 2,1 GB frente a Q8_0 de 4,6 GB) en la misma tarea, algo util para investigadores que estudian el impacto de la cuantizacion.
- Generacion de texto por lotes en CPU: con las variantes Q2_K o Q3_K_S (2,1-2,2 GB) el modelo puede correr en CPU con RAM limitada para tareas de generacion no interactiva.
- Educacion y experimentacion: sirve como modelo pequeno de referencia para probar flujos de cuantizacion GGUF, despliegue en llama.cpp y comparativas con otros modelos de ~4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): ~2,1 GB para Q2_K, ~2,8 GB para Q4_K_M, ~3,6 GB para Q6_K y ~4,6 GB para Q8_0; el f16 requiere ~8,5 GB.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M; modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100 son sobradamente suficientes para todas las cuantizaciones.
- Cabe en GPU de consumo: si, desde tarjetas con 4 GB de VRAM usando Q4_K_S/IQ4_XS/Q4_K_M (2,7-2,8 GB); tambien es viable en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base original puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marlin-4B-GGUF (este) | ~4,2B | No disponible | No disponible | Apache 2.0 | GGUF en HF |
| Modelos de ~4B de la familia Qwen (inferida por tag) | No disponible | No disponible | No disponible | No disponible en esta ficha | No disponible |
| Otros GGUF de ~4B de mradermacher | No disponible | No disponible | No disponible | Variable | HF |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; solo puede afirmarse que, dentro de los modelos de ~4B cuantizados en GGUF, Marlin-4B destaca por su licencia permisiva (Apache 2.0) y por la amplitud de variedades de cuantizacion ofrecidas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas para este modelo.
- Limitaciones de idioma: el modelo esta declarado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Limitaciones de contexto: la longitud de contexto no aparece en los metadatos; no debe asumirse una ventana amplia sin comprobarla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion; conviene conservar los avisos de licencia y atribucion.
- Caveats de produccion: las cuantizaciones Q2_K y Q3_K_S sacrifican calidad por tamano; para uso en produccion se recomienda Q4_K_M, Q5_K_M o superiores. Las cuantizaciones estaticas no tienen versiones weighted/imatrix en el momento de la publicacion.
- El repositorio es reciente (creado el 2026-12-30) y no registra descargas ni likes, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Marlin-4B-GGUF
- Modelo base: https://huggingface.co/SimeronAI/Marlin-4B
- Licencia del modelo base: https://huggingface.co/SimeronAI/Marlin-4B/blob/main/LICENSE
- Pagina de descargas de cuantizaciones: https://hf.tst.eu/model#Marlin-4B-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
