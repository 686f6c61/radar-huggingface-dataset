# claaat/gte-multilingual-reranker-base-onnx-int8

## Resumen
`claaat/gte-multilingual-reranker-base-onnx-int8` es una version cuantizada a INT8 en formato ONNX del cross-encoder multilingue `Alibaba-NLP/gte-multilingual-reranker-base`, pensada para reordenar (reranking) pasajes recuperados por un sistema de busqueda o de RAG en CPUs sin necesidad de GPU ni de PyTorch. El problema que resuelve es el habitual de las primeras fases de recuperacion (BM25 o embeddings densos): devuelven candidatos razonables pero mal ordenados; este modelo puntua cada par (pregunta, pasaje) de forma conjunta y coloca arriba los que realmente responden a la consulta.

Tecnicamente es un modelo base de tipo transformer encoder de ~306 millones de parametros (dato no indicado en la model card; se infiere del nombre "base" y del tamano del checkpoint PyTorch de 612 MB, por lo que debe tratarse como no confirmado). El repo en ONNX pesa 376 MB frente a los 612 MB del original, con una ventana de 512 tokens y 15 idiomas declarados. Su relevancia practica es que las ganancias tipicas de un reranker cross-encoder suelen quedar fuera del alcance de despliegues CPU-only; esta cuantizacion conserva segun el autor el 99,6 % de la calidad medida en un test propio y reduce el tiempo de inferencia aproximadamente 2,5 veces respecto a PyTorch.

Publicado el 29 de diciembre de 2026 por el usuario `claaat` (no es el repositorio oficial de Alibaba), con 0 descargas y 0 likes en el momento de redactar esta ficha, lo que refleja una disponibilidad muy reciente y escasa validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (cross-encoder, pipeline `text-ranking`); arquitectura exacta del modelo base no disponible en la informacion proporcionada |
| Parametros totales | No disponible en la model card (el nombre "base" y los 612 MB del checkpoint PyTorch apuntan a ~306 M, dato no confirmado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado explicito en el ejemplo de tokenizacion) |
| Tipos de cuantizacion | INT8 (ONNX quantized, `model_quantized.onnx`, 376 MB); el ejemplo en JavaScript usa `dtype: "q8"` |
| Idiomas soportados | 15: arabe, bengali, aleman, ingles, espanol, persa, finlandes, frances, hindi, indonesio, japones, ruso, suajili, tailandes y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (modelo cuantizado INT8) junto con `tokenizer.json` |

## Arquitectura y entrenamiento
Segun los metadatos del repositorio, el modelo es un cross-encoder: recibe pares (consulta, texto) concatenados y emite un único logit de relevancia por par, de modo que las puntuaciones solo son comparables dentro de la misma consulta (la propia model card advierte "compare only numbers of the same question"). El tokenizado sigue el patron `<s> pregunta </s></s> texto </s>` con un maximo de 512 tokens. La cuantizacion a INT8 y la exportacion a ONNX han sido realizadas por `claaat` a partir de `Alibaba-NLP/gte-multilingual-reranker-base`; no se libre inferencia alguna con codigo remoto (`trust_remote_code` no es necesario), solo `onnxruntime`, `tokenizers` y `numpy`.

La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF, DPO o aprendizaje contrastivo supervisado. Tampoco describe innovaciones de decodificacion o atencion: al ser un modelo de ranking, no genera texto, por lo que tecnicas como decodificacion especulativa o modo "thinking" (etiquetas think) no aplican. La unica particularidad tecnica destacable de esta version es la propia cuantizacion INT8: el autor reporta una perdida de calidad del 0,4 % respecto al original y una aceleracion de 2,5 a 2,7 veces en una CPU de 12 hilos.

## Capacidades
- Ranking y reordenacion de pasajes en 15 idiomas, con salida de un score continuo por par (pregunta, texto).
- Recuperacion mejorada en canalizaciones RAG: el propio autor la propone para chatbots que responden sobre documentos propios.
- Ejecucion en CPU sin PyTorch mediante `onnxruntime`, y en JavaScript via `@huggingface/transformers` (transformers.js) con el modelo en `dtype: "q8"`.
- Uso en lote: el tokenizador admite `encode_batch`, lo que permite puntuar decenas de candidatos en una sola pasada de inferencia.
- Recomendable con cualquier fase de recuperacion previa (BM25, embeddings densos, busqueda hibrida).
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, no ejecuta razonamiento multi-paso por si mismo y no dispone de capacidades de vision o audio.
- No dispone de modo de pensamiento extendido ni de etiquetas think.

## Casos de uso
- **Reordenacion en canalizaciones RAG sobre corpus en castellano**: se recuperan los 30-50 candidatos mas cercanos con un embedding o BM25 y este modelo los reordena antes de pasarlos al LLM; el limite de 512 tokens por par obliga a fragmentar los documentos, lo que encaja con el troceado habitual de un RAG.
- **Despliegue en CPU-only o en el cliente web**: el modelo pesa 376 MB y corre con `onnxruntime` sin PyTorch; el ejemplo del autor mide 1,1 s para 30 parrafos de ~90 palabras en un Threadripper PRO 9975WX con 12 hilos, lo que habilita servidores sin GPU o busquedas locales en el navegador con transformers.js.
- **Busqueda documental multilingue en una empresa**: un unico modelo cubre 15 idiomas (incluido espanol), de modo que las preguntas y los pasajes pueden coincidir en idioma sin mantener un reranker por lengua.
- **Cribado de respuestas en soporte al cliente**: dada una queja y un conjunto de articulos de la base de conocimiento, el modelo coloca primero el articulo mas aplicable y los agentes humanos o el LLM solo reciben los dos primeros.
- **Filtrado de pruebas de tests automáticos en QA de modelos**: sirve para verificar si una respuesta generada es relevante frente a una consulta y mejorar el reranking de respuestas candidatas antes de presentarlas.
- **Sistemas de busqueda interno sobre wikis tecnicas**: para consultas como la del ejemplo de la model card ("How long can I keep cooked rice?"), el modelo separa correctamente la respuesta devolviendo 1,28 frente a 0,00 o -0,39 para pasajes no relevantes.
- **Canalizacion de recuperacion legal o normativa**: consultas en persa, arabe o tailandes junto con documentos traducidos o nativos se pueden puntuar con el mismo modelo, aprovechando la cobertura de idiomas no latinos.
- **Procesamiento de datos anonimizado sin salida a red**: el tokenizador y el modelo se descargan con `snapshot_download` o `from_pretrained` y se ejecutan en local, lo que encaja con despliegues donde las consultas no pueden salir de la intranet.

## Benchmarks y rendimiento
Los unicos datos disponibles son los de la model card: evaluacion propia sobre 1.500 preguntas de MIRACL en 15 idiomas, ordenando 40 pasajes de Wikipedia por pregunta, con textos en ingles y un Threadripper PRO 9975WX de 12 hilos (parrafos de ~90 palabras).

| Modelo | Tamano | Calidad (nDCG@10) | Calidad conservada | Tiempo para 30 parrafos |
|---|---|---|---|---|
| Este modelo (INT8 ONNX) | 376 MB | 0,806 | 99,6 % | 1,1 s |
| Original (PyTorch) | 612 MB | 0,809 | 100 % | 2,8 s |
| `model_quantized.onnx` de onnx-community | 341 MB | 0,792 | 97,9 % | 1,0 s |
| `model_yd-q4sf16.onnx` de Younicorn | 209 MB | no disponible | "tambien conserva la calidad" (sin cifra) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR) en la informacion disponible; los datos anteriores son una evaluacion del propio autor no revisada por terceros. La model card menciona tambien la disponibilidad de un checkpoint de 209 MB de Younicorn con menos perdida de calidad, pero no da cifras.

## Requisitos de hardware
- VRAM: no aplica en el caso documentado; el modelo esta pensado para CPU (`CPUExecutionProvider`). Tamaño del artefacto: 376 MB, aproximadamente; el modelo cuantizado de 209 MB de Younicorn es una alternativa de menor huella.
- GPU: al estar en ONNX, puede ejecutarse con los providers CUDA o ROCm de `onnxruntime`, aunque la model card no ofrece mediciones en GPU. Para el checkpoint original en PyTorch se recomendan GPU de 24 GB o mas (A100, H100, RTX 4090) si se procesan lotes grandes; no hay latencias publicadas en GPU.
- Consumer GPU: no esta documentado; un modelo de ~300 M de parametros en INT8 se puede cargar en cualquier GPU de consumo con al menos 2-4 GB libres, extremo no verificado.
- Opciones de despliegue: `onnxruntime` en Python; `@huggingface/transformers` (transformers.js) en JavaScript con `dtype: "q8"`; servidores de inferencia compatibles con ONNX Runtime (no se documenta vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput documentados: 1,1 s para 30 pares (12 hilos, CPU AMD Threadripper PRO 9975WX, textos en ingles de ~90 palabras). No se publican cifras de throughput por segundo ni latencias p95.
- Memoria: el repo completo ocupa 0,4 GB; `numpy`, `onnxruntime`, `tokenizers` y `huggingface_hub` son las unicas dependencias en Python y no requieren PyTorch.
- Telemetria: el ejemplo incluye `ORT_DISABLE_TELEMETRY=1`; conviene desactivarla en entornos con requisitos de privacidad.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gte-multilingual-reranker-base INT8 ONNX) | 376 MB (parametros exactos no disponibles) | 512 tokens | nDCG@10 0,806 (test propio del autor, MIRACL 15 idiomas) | Apache 2.0 | Publico en HF, creado el 29-12-2026, 0 descargas |
| Alibaba-NLP/gte-multilingual-reranker-base (original) | 612 MB | 512 tokens (segun uso en el ejemplo) | nDCG@10 0,809 | Apache 2.0 | Publico en HF |
| onnx-community/gte-multilingual-reranker-base (`model_quantized.onnx`) | 341 MB | no disponible | nDCG@10 0,792 | Apache 2.0 | Publico en HF |
| Younicorn/gte-multilingual-reranker-base-ONNX (`model_yd-q4sf16.onnx`) | 209 MB | no disponible | no disponible (el autor afirma que conserva la calidad) | no disponible | Publico en HF |

## Limitaciones y advertencias
- **Repositorio de terceros**: el modelo lo publica el usuario `claaat`, no el equipo de Alibaba-NLP; conviene verificar los pesos antes de usarlos en produccion y, si es posible, reproducir la evaluacion.
- **Sin validacion comunitaria**: 0 descargas y 0 likes en el momento de la ficha; no hay informes independientes que confirmen las cifras del autor.
- **Puntuaciones no calibradas**: son logits relativos por consulta; no se pueden comparar entre preguntas distintas ni interpretar como probabilidades. El ejemplo muestra valores de -0,56 a 1,28.
- **Ventana de 512 tokens**: pares pregunta+documento que la excedan se truncan; documentos largos requieren troceado previo.
- **Riesgo de alucinacion**: al no generar texto, no alucina contenido, pero puede ordenar mal pasajes cuando la respuesta exige razonamiento multi-salto o el pasaje es muy ambiguo; el reranker no corrige un recall bajo en la fase precedente.
- **Idiomas**: se han probado los 15 declarados en la model card; otros idiomas no tienen garantia de comportamiento.
- **Licencia**: Apache 2.0, sin restricciones conocidas para uso comercial, siempre que se conserven avisos y atribuciones; la licencia del modelo base es la misma.
- **NDCG de referencia**: el 0,806 proviene de una evaluacion propia no revisada; el nDCG@10 no equivale al rendimiento en un dominio concreto (legal, medico, codigo) y deberia medirse por caso.
- **Correctitud de los ejemplos**: la model card incluye codigo listo para usar, pero fija decisiones (padding con `pad_id=1`, truncado a 512, nombre de salida `logits`) que dependen del archivo `model_quantized.onnx`; cualquier reexportacion puede cambiarlas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/claaat/gte-multilingual-reranker-base-onnx-int8
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Cuantizacion alternativa de onnx-community: https://huggingface.co/onnx-community/gte-multilingual-reranker-base
- Cuantizacion alternativa de Younicorn: https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Paper referenciado en las etiquetas (arXiv:2407.19669): https://arxiv.org/abs/2407.19669
- Libreria onnxruntime: https://onnxruntime.ai/
- Transformers.js (proveedor JavaScript): https://huggingface.co/docs/transformers.js
