# kjarni-ai/ms-marco-MiniLM-L6-v2

## Resumen

ms-marco-MiniLM-L6-v2 es un cross-encoder de reordenamiento (reranking) de 22,7 millones de parametros, publicado originalmente por el equipo de sentence-transformers y reempaquetado por kjarni-ai para su uso con la libreria nativa Kjarni. Su funcion es la segunda etapa de un pipeline de busqueda: recibe una consulta y un pasaje candidato de forma conjunta y devuelve una puntuacion de relevancia (un logit crudo), lo que permite reordenar los resultados de una busqueda previa por embeddings o por palabras clave. Es relevante porque ofrece una mejora de precision sustancial sobre la comparacion directa de embeddings a un coste computacional muy bajo: 22,7 millones de parametros y aproximadamente 90 MB de pesos.

El modelo es un transformer BERT de tipo MiniLM con 6 capas, entrenado sobre el corpus MS MARCO de pasajes. Los pesos, la configuracion y el tokenizador son byte a byte identicos a los del modelo original `cross-encoder/ms-marco-MiniLM-L6-v2` en la revision `233902d25c440f23af6f7d6e94d2946bac0bee0a`; lo unico que cambia es el empaquetado y la model card, orientados a la ejecucion local sin Python, PyTorch, ONNX Runtime ni servidor.

La aportacion de kjarni-ai no es tecnica sobre el modelo, sino de distribucion: permite invocarlo desde linea de comandos, Python, Rust, C#, C++ y Go a traves de la libreria Kjarni, con descarga automatica en el primer uso. Esta pensado para entornos offline o con requisitos estrictos de latencia y dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT MiniLM, cross-encoder (6 capas) |
| Parametros totales | 22.714.113 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM-L6, una variante compacta de BERT con 6 capas y 22,7 millones de parametros. A diferencia de un bi-encoder, que codifica consulta y documento por separado y compara sus embeddings, un cross-encoder procesa la pareja (consulta, pasaje) de forma conjunta en una sola pasada, lo que le permite modelar la interaccion entre ambos y produce puntuaciones de relevancia mas precisas a cambio de mayor coste por par evaluado.

El entrenamiento se realizo sobre el corpus MS MARCO de pasajes (ranking de pasajes), segun indica la model card. No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; para un cross-encoder de reranking el objetivo habitual es una perdida de clasificacion por pares, pero este extremo no se confirma en los datos disponibles. La innovacion destacable no esta en el modelo sino en su empaquetado: los pesos son identicos al original y se distribuyen para ejecucion nativa en Kjarni sin runtime de Python ni ONNX.

## Capacidades

- Reordenamiento de pasajes: puntua la relevancia de un documento respecto a una consulta y devuelve los resultados ordenados de mayor a menor.
- Busqueda semantica de dos etapas: actua como segunda fase tras un recuperador por embeddings o por palabras clave.
- Puntuacion cruda por logit: las salidas son logits (mayor es mas relevante), convertibles a probabilidad mediante sigmoid en cada binding.
- Ejecucion local y offline: sin Python, PyTorch, ONNX Runtime ni servidor.
- Multiples lenguajes de integracion: linea de comandos, Python, Rust, C#, C++ (C++23) y Go.
- Integracion con `Searcher` de Kjarni para reranking en una sola llamada.
- Capacidades multilingues: limitadas al ingles (idioma declarado: en).
- Tool calling, agentes, vision, audio o modo thinking: no disponibles; el modelo es exclusivamente un reranker de texto.

## Casos de uso

- Busqueda empresarial interna: recuperar candidatos con un indice vectorial y reordenar los 20-50 primeros con este cross-encoder para mejorar la precision de los resultados mostrados al usuario, con un coste de inferencia minimo gracias a sus 22,7 millones de parametros.
- Atencion al cliente sobre base de conocimiento: dado un FAQ o articulo de ayuda, ordenar los fragmentos que mejor responden a la consulta del usuario antes de pasarlos a un LLM generador, reduciendo el contexto irrelevante.
- RAG (generacion aumentada por recuperacion): insertar el reranker entre el recuperador y el modelo generador para filtrar pasajes y mitigar alucinaciones derivadas de contexto ruidoso.
- Busqueda en documentacion tecnica: reordenar resultados de una busqueda por palabras clave en repositorios de documentacion, priorizando los fragmentos que responden realmente a la consulta.
- Sistemas embebidos y de escritorio: desplegar reranking en aplicaciones nativas sin dependencias de Python ni servicios externos, aprovechando los aproximadamente 90 MB del modelo y los bindings en Rust, C#, C++ y Go.
- Deduplicacion y priorizacion de resultados en pipelines de datos: puntuar pares consulta-documento en procesos batch para seleccionar los mejores candidatos antes de un procesamiento costoso.
- Filtrado previo en motores de busqueda de comercio electronico: reordenar productos recuperados por coincidencia de terminos segun su adecuacion a la consulta del comprador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa aproximadamente 90 MB en safetensors; en inferencia en FP32 requiere del orden de 0,1 GB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 4090 o A100 estan sobredimensionadas para este modelo y solo se justifican por volumen de peticiones concurrentes.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien es viable en CPU para cargas moderadas.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++, Go). No se documentan en la informacion proporcionada integraciones con vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por su tamano, el coste dominante sera el numero de pares consulta-documento evaluados, no el modelo en si.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/ms-marco-MiniLM-L6-v2 | 22,7 M | no disponible | Cross-encoder MiniLM-L6 | apache-2.0 | Hugging Face, Kjarni |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7 M | no disponible | Cross-encoder MiniLM-L6 | apache-2.0 | Hugging Face (modelo original) |
| cross-encoder/ms-marco-MiniLM-L12-v2 | no disponible | no disponible | Cross-encoder MiniLM-L12 | apache-2.0 | Hugging Face |

El modelo de kjarni-ai es funcionalmente identico al original de sentence-transformers, con pesos byte a byte iguales; la diferencia es el empaquetado y los bindings de ejecucion. La variante L12 ofrece mas capas y presumiblemente mayor precision a mayor coste, aunque no se dispone de cifras en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y declarado para ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- Coste por par: al ser un cross-encoder, evalua cada par consulta-documento por separado; no es adecuado para reordenar colecciones completas, solo los primeros resultados de una busqueda previa.
- Puntuaciones como logits: las salidas son logits crudos, no probabilidades calibradas; deben interpretarse como orden, no como confianza, salvo que se aplique sigmoid.
- Riesgo de alucinacion: no aplica en el sentido generativo (no produce texto), pero puede asignar puntuaciones altas a pasajes superficialmente relevantes si el dominio difiere de MS MARCO.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de MS MARCO, hereda las caracteristicas y posibles sesgos de ese corpus web.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones de la libreria Kjarni por separado de las del modelo.
- Dependencia del ecosistema Kjarni: el valor anadido del repositorio depende de esa libreria; fuera de ella, el modelo original de sentence-transformers es la referencia.
- Contexto maximo: no disponible en la informacion proporcionada; conviene consultar la configuracion del modelo original para pasajes largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/ms-marco-MiniLM-L6-v2
- Modelo original: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Documentacion de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Binding de Go: https://github.com/kjarni-ai/kjarni-go
