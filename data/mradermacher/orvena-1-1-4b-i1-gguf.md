# mradermacher/Orvena-1.1-4B-i1-GGUF

## Resumen

Orvena-1.1-4B-i1-GGUF es la distribucion en formato GGUF del modelo Orvena-1.1-4B, publicada por el cuantizador mradermacher. El modelo base, desarrollado por Orvena, es un transformer de 4.326.350.848 parametros (aproximadamente 4,3 mil millones) orientado especificamente al uso de herramientas (tool-use), function calling y flujos de agente, con un enfoque declarado en la model card hacia el despliegue on-device, incluyendo mención explicita a iPhone y soporte de MCP (Model Context Protocol).

La relevancia de esta publicacion reside en que ofrece cuantizaciones con imatrix (importancia matricial) de un modelo compacto y multilingue (30 idiomas) bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de agentes y su ejecucion en hardware de consumo. El repositorio incluye un espectro amplio de cuantizaciones que van desde Q2_K (2,1 GB) hasta Q6_K (3,7 GB), permitiendo ajustar el equilibrio entre calidad y requisitos de memoria.

Esta ficha describe principalmente la distribucion GGUF y las caracteristicas declaradas del modelo base; los detalles de arquitectura interna, datos de entrenamiento y benchmarks no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle interno no disponible) |
| Parametros totales | 4.326.350.848 (~4,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M |
| Idiomas soportados | bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi (30 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Orvena-1.1-4B mas alla de su naturaleza transformer y su tamano de 4,3 mil millones de parametros. La model card del repositorio GGUF no incluye datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El aspecto tecnico destacable de esta publicacion es el uso de cuantizaciones con imatrix (importancia matricial), que ponderan la cuantizacion segun la relevancia de cada tensor para preservar la calidad en tamanos reducidos. Segun las notas del autor, las variantes IQ suelen superar a las cuantizaciones no-IQ de tamano similar; por ejemplo, se indica que i1-IQ3_S supera a las Q3_K* y que i1-Q4_K_M es una opcion rapida y recomendada. El repositorio incluye ademas el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Uso de herramientas y function calling (tags "tool-use", "function-calling").
- Flujos de agente y razonamiento multi-paso (tag "agent").
- Soporte de MCP (Model Context Protocol) segun los tags del repositorio.
- Despliegue on-device, con mencion explicita a iPhone en los tags.
- Capacidades multilingues en 30 idiomas, incluyendo espanol, ingles, aleman, frances, italiano, portugues, ruso, japones, coreano, hindi y vietnamita, entre otros.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Posible soporte de vision: la model card indica que es un modelo de vision y que los ficheros mmproj, si existen, estarian en el repositorio estatico. Este punto no esta confirmado en la informacion disponible.

## Casos de uso

- Agentes de automatizacion con function calling: el modelo esta entrenado y etiquetado para tool-use, por lo que puede invocar APIs y estructurar llamadas a funciones en pipelines de automatizacion.
- Asistentes conversacionales multilingues: con 30 idiomas declarados, es adecuado para atencion al usuario en mercados europeos y asiaticos sin necesidad de multiples modelos.
- Despliegue en movil y edge: las cuantizaciones de 2,1 a 3,7 GB permiten ejecucion en dispositivos con memoria limitada, incluyendo telefonos de gama alta, segun el enfoque on-device declarado.
- Integracion con MCP: puede conectarse a servidores MCP para exponer herramientas externas a un agente, lo que facilita arquitecturas de agentes modulares.
- Prototipado rapido en local: con llama.cpp u Ollama y una cuantizacion Q4_K_M (2,9 GB), un desarrollador puede validar flujos de agente en un portatil sin GPU dedicada.
- Traduccion y procesamiento de texto multilingue: cobertura de idiomas eslavos, nordicos, balticos y asiaticos para tareas de clasificacion, resumen o extraccion en entornos multilingues.
- Backend ligero de agentes en produccion: la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales, util para servicios SaaS de bajo coste por inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (peso de los pesos, sin contar KV cache):
  - i1-Q2_K: ~2,1 GB
  - i1-IQ3_S: ~2,3 GB
  - i1-Q4_K_M: ~2,9 GB (recomendada por el autor)
  - i1-Q5_K_M: ~3,3 GB
  - i1-Q6_K: ~3,7 GB
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cualquier GPU con 4-6 GB de VRAM libre puede alojar las cuantizaciones Q4 y Q5; para Q6_K se recomienda al menos 6 GB.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo OpenAI-compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Orvena-1.1-4B (este) | ~4,3 B | no disponible | Apache 2.0 | GGUF (i1) y safetensors | Enfoque tool-use, 30 idiomas, on-device |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la informacion disponible |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; se recomienda evaluacion propia antes de uso en produccion.
- Riesgo de alucinacion no cuantificado; al ser un modelo de 4,3 B, es esperable una tasa mayor que en modelos de mayor tamano en tareas de razonamiento complejo.
- La longitud de contexto no esta documentada, lo que impide garantizar conversaciones de contexto largo.
- El soporte de vision no esta confirmado: la model card menciona que es un modelo de vision, pero los ficheros mmproj, si existen, estarian en el repositorio estatico, no en este.
- Las cuantizaciones de baja calidad (Q2_K, IQ1, IQ2) degradan notablemente la calidad; el propio autor recomienda IQ3_XXS o superiores.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base en su repositorio original.
- El repositorio tiene 0 likes y un volumen de descargas moderado (3.487), lo que sugiere una comunidad pequena y menor validacion externa.
- No hay informacion sobre latencia, throughput ni comportamiento en produccion.

## Enlaces

- Repositorio GGUF (esta ficha): https://huggingface.co/mradermacher/Orvena-1.1-4B-i1-GGUF
- Modelo base: https://huggingface.co/Orvena/Orvena-1.1-4B
- Licencia del modelo base: https://huggingface.co/Orvena/Orvena-1.1-4B/blob/main/LICENSE
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Orvena-1.1-4B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Orvena-1.1-4B-i1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
