# mradermacher/raiw-text-rewriter-12b-i1-GGUF

## Resumen

`mradermacher/raiw-text-rewriter-12b-i1-GGUF` es la version cuantizada en formato GGUF del modelo `wiltodelta/raiw-text-rewriter-12b`, un reescritor de texto orientado a la "humanizacion" de contenido generado por IA. Lo publica mradermacher, un conocido cuantizador de la comunidad open source, y su modelo base lo desarrolla wiltodelta. El modelo tiene 11.907.350.576 parametros (aproximadamente 12B) y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: reescribir texto con estilo de IA para que suene mas natural y humano, manteniendo el contenido factual. Segun las etiquetas de la model card, esta orientado a tareas de reescritura, parafraseo, transferencia de estilo y eliminacion de marcas de agua de IA (incluyendo deteccion tipo GPTZero). Soporta nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y se ha afinado con DPO sobre un dataset propio de evaluacion (`wiltodelta/ai-text-humanizer-bench`).

La relevancia actual radica en que la deteccion de texto generado por IA se ha convertido en un cuello de botella para muchos flujos editoriales y de contenido, y este modelo ofrece una alternativa local y abierta frente a servicios propietarios de "humanizacion". El repositorio GGUF incluye cuantizaciones con imatrix (metodo i1) desde IQ1_S (3,1 GB) hasta Q6_K (9,9 GB), lo que permite ejecutarlo en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `gemma4` en la model card; detalles exactos no disponibles) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La model card etiqueta el modelo base con `gemma4`, lo que sugiere que deriva de la familia Gemma 4 de Google, aunque no se detallan los hiperparametros exactos (numero de capas, dimensiones, atencion, etc.). El modelo tiene ~12B parametros y se ha afinado mediante DPO (Direct Preference Optimization), segun las etiquetas de la model card, sobre el dataset `wiltodelta/ai-text-humanizer-bench`, un benchmark propio orientado a evaluar la calidad de la humanizacion de texto.

El proceso de cuantizacion de mradermacher utiliza pesos ponderados con imatrix (metodo i1), lo que permite generar cuantizaciones de baja precision (IQ1, IQ2, IQ3) con una perdida de calidad menor que las cuantizaciones estaticas equivalentes. La model card indica que se trata de un modelo de vision (menciona archivos mmproj en el repositorio estatico), aunque las capacidades de vision no se detallan en la informacion disponible.

## Capacidades

- Reescritura y parafraseo de texto con transferencia de estilo (factual-style-transfer).
- "Humanizacion" de texto generado por IA, orientada a reducir la detectabilidad por clasificadores como GPTZero.
- Eliminacion de marcas de agua de IA (etiqueta `ai-watermark-removal`).
- Conversacion multi-turno (etiqueta `conversational`).
- Soporte multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Capacidad de vision mencionada en la model card (archivos mmproj en el repositorio estatico), aunque sin detalles de implementacion.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Humanizacion de contenido editorial: el modelo reescribe borradores generados por IA para publicaciones de blog, manteniendo el contenido factual pero con un estilo mas natural, lo que reduce la probabilidad de ser marcado por detectores.
- Reescritura de correos y comunicaciones corporativas: permite adaptar textos generados automaticamente a un tono mas humano y cercano antes de enviarlos, en los nueve idiomas soportados.
- Parafraseo de documentacion tecnica: util para reformular manuales y guias generadas por IA sin alterar los datos tecnicos, gracias a su enfoque de transferencia de estilo factual.
- Localizacion multilingue: al soportar espanol, frances, aleman, portugues, ruso, chino, japones y coreano, puede reescribir y adaptar contenido en distintos mercados sin depender de servicios externos.
- Procesamiento por lotes en local: las cuantizaciones GGUF permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp u Ollama, lo que lo hace adecuado para pipelines de reescritura masiva de textos en entornos con requisitos de privacidad.
- Investigacion sobre deteccion de IA: el modelo y su benchmark asociado (`ai-text-humanizer-bench`) sirven para estudiar la robustez de los clasificadores de texto generado por IA frente a reescrituras.
- Preparacion de contenido para plataformas con politicas estrictas de contenido generado: reescritura previa a la publicacion para cumplir con requisitos de estilo editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el dataset `wiltodelta/ai-text-humanizer-bench` como base de evaluacion, pero no incluye cifras de rendimiento en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~3,1 GB (cuantizacion i1-IQ1_S) y ~9,9 GB (i1-Q6_K); la cuantizacion recomendada i1-Q4_K_M ocupa 7,5 GB.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 con cuantizaciones Q4_K_M o superiores. Para cuantizaciones de baja precision (IQ2, IQ3) basta con GPUs de 6-8 GB (RTX 3060, RTX 4060). En entornos de servidor, A100 o H100 permiten ejecutar el modelo en precision completa o cuantizaciones Q6_K con margen amplio.
- Cabe en consumer GPU: si, en la mayoria de GPUs modernas con 8 GB o mas de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta `ollama`), MLX (etiqueta `mlx`), y compatibilidad con endpoints (etiqueta `endpoints_compatible`). El modelo base se puede usar con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables directos en la informacion proporcionada. Como referencia estructural, el modelo comparte tamano (~12B) con otros modelos abiertos de la familia Gemma, pero no hay cifras que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| raiw-text-rewriter-12b-i1-GGUF | ~12B | No disponible | Apache 2.0 | GGUF | Reescritor/humanizador, 9 idiomas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo esta especializado en reescritura y humanizacion; su rendimiento en tareas generales de razonamiento, codigo o matematicas no esta documentado y probablemente sea limitado frente a modelos generalistas del mismo tamano.
- Riesgo de alucinacion: al reescribir texto, puede introducir cambios de significado o inventar detalles si no se controla la temperatura y el prompt; el enfoque "factual-style-transfer" no garantiza fidelidad absoluta.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en documentos largos.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la model card advierte explicitamente de ello ("very low quality", "for the desperate").
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el proposito declarado de eliminar marcas de agua de IA puede entrar en conflicto con las politicas de plataformas o con normativas de transparencia sobre contenido generado por IA; conviene evaluar el marco legal aplicable antes de usarlo en produccion.
- La model card menciona capacidades de vision, pero no se detallan ni se proporcionan archivos mmproj en este repositorio (estan en el repositorio estatico), por lo que su uso como modelo multimodal no esta verificado.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/raiw-text-rewriter-12b-i1-GGUF
- Modelo base: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/raiw-text-rewriter-12b-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#raiw-text-rewriter-12b-i1-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/wiltodelta/ai-text-humanizer-bench
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
