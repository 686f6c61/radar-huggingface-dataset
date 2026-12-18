# kjarni-ai/ms-marco-MiniLM-L6-v2

## Resumen

`kjarni-ai/ms-marco-MiniLM-L6-v2` es un cross-encoder de reordenamiento (reranking) de pasajes en ingles, publicado por kjarni-ai. No es un modelo nuevo: se trata de una copia byte a byte de los pesos, la configuracion y el tokenizador de `cross-encoder/ms-marco-MiniLM-L6-v2` (revision `233902d25c440f23af6f7d6e94d2946bac0bee0a`), reempaquetada para ejecutarse localmente con la libreria nativa Kjarni sin runtime de Python, PyTorch, ONNX Runtime ni servidor.

El modelo resuelve la segunda etapa de un pipeline de busqueda: dada una consulta y un conjunto de pasajes candidatos, puntua cada par consulta-pasaje de forma conjunta y los ordena por relevancia. Con 22,7 millones de parametros y unos 90 MB de pesos, es lo bastante pequeno para ejecutarse en CPU en cualquier maquina, lo que lo hace relevante para busqueda semantica offline y despliegues embebidos donde no se quiere arrastrar un stack de inferencia completo.

Su interes practico esta en el empaquetado y las integraciones (CLI, Python, Rust, C# con C++23, Go) mas que en el modelo en si, cuyas capacidades y limites son exactamente los del cross-encoder original de sentence-transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder, MiniLM-L6) |
| Parametros totales | 22.714.113 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT MiniLM-L6: un transformer de 6 capas que procesa la consulta y el pasaje concatenados como una unica secuencia, de modo que la atencion opera conjuntamente sobre ambos textos. La salida es un unico logit crudo por par consulta-pasaje; valores mas altos indican mayor relevancia. Las puntuaciones son aptas para ordenar, no para interpretarse directamente como probabilidad, aunque las bindings permiten aplicar una sigmoide para convertir el logit en probabilidad.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Por el nombre y el modelo base, el entrenamiento corresponde al cross-encoder MS MARCO MiniLM-L6-v2 de sentence-transformers, pero la model card de esta copia no aporta cifras al respecto. La innovacion tecnica del repositorio no es arquitectonica: consiste en ofrecer el mismo modelo como libreria nativa multilingue en varios lenguajes de programacion con descarga bajo demanda en el primer uso.

## Capacidades

- Reordenamiento de pasajes: puntua pares consulta-pasaje y devuelve los resultados ordenados de mayor a menor relevancia.
- Busqueda semantica en dos etapas: pensado para reordenar las primeras decenas de resultados de una busqueda por palabra clave o por embeddings.
- Ejecucion local y offline: sin Python, PyTorch, ONNX Runtime ni servidor; la libreria Kjarni carga el modelo directamente.
- Integracion mediante CLI (`kjarni rerank`), Python (`Reranker`), Rust, C# y C++23, y Go.
- Salida de logits crudos con opcion de sigmoide en las bindings.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es un modelo de ranking, no un LLM generativo.

## Casos de uso

- Reordenamiento en motores de busqueda documental: tras una primera fase de recuperacion por BM25 o embeddings, se envian los 20-50 candidatos al cross-encoder para obtener el orden final. Es adecuado porque la atencion conjunta consulta-pasaje capta relevancia que la similitud de embeddings pierde.
- Busqueda en bases de conocimiento internas offline: el modelo cabe en 90 MB y se ejecuta en CPU, por lo que puede desplegarse en entornos sin acceso a internet ni GPU, como intranets o dispositivos con recursos limitados.
- Atencion al cliente con FAQ: dado un conjunto de respuestas candidatas, ordena las mas pertinentes a la pregunta del usuario; el ejemplo de la model card (consulta sobre restablecer contrasena) ilustra exactamente este escenario.
- Integracion en pipelines nativos sin Python: equipos con servicios en Rust, Go o C# pueden incorporar reordenamiento usando las bindings de Kjarni sin levantar un microservicio Python.
- Filtrado de resultados en aplicaciones de escritorio o movil: el tamano reducido permite empaquetar el modelo en aplicaciones cliente para busqueda local en documentacion o ayuda integrada.
- Evaluacion y clasificacion de pares en procesos de anotacion: los logits permiten priorizar pares consulta-documento para revision humana en tareas de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU; los pesos ocupan unos 90 MB (aproximadamente 22,7 M de parametros en 32 bits), por lo que la inferencia en CPU usa del orden de unos cientos de MB de RAM incluyendo el runtime.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU.
- Cabe en cualquier GPU consumer y en cualquier equipo de escritorio o servidor actual, aunque no es necesario.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++23, Go); el modelo original tambien puede ejecutarse con sentence-transformers o transformers, aunque esta copia esta pensada para Kjarni.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card advierte que, al ser un cross-encoder, es mas lento que comparar embeddings y debe aplicarse solo a las primeras decenas de resultados, no a una coleccion completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/ms-marco-MiniLM-L6-v2 | 22,7 M | no disponible | Cross-encoder | Apache 2.0 | Hugging Face, libreria Kjarni |
| cross-encoder/ms-marco-MiniLM-L6-v2 | 22,7 M | no disponible | Cross-encoder | Apache 2.0 | Hugging Face, sentence-transformers |
| Modelos bi-encoder tipo MiniLM (similitud de embeddings) | no disponible | no disponible | Bi-encoder | no disponible | Hugging Face |

Frente al cross-encoder original, esta copia es identica en pesos y configuracion; la diferencia es el empaquetado para Kjarni y las bindings en varios lenguajes. Frente a un bi-encoder, el cross-encoder es mas preciso al puntuar pares conjuntamente pero mas lento, por lo que se usa en la segunda etapa de reordenamiento.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas y pasajes en otros idiomas no estan cubiertos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero los logits no son probabilidades calibradas: deben usarse para ordenar, no como medida de confianza.
- Es un cross-encoder: no debe aplicarse a colecciones completas por su coste computacional; solo a los primeros candidatos de una recuperacion previa.
- La longitud de contexto no esta documentada en la informacion disponible; pasajes muy largos pueden truncarse.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- La libreria Kjarni es el canal principal de uso de esta copia; fuera de ella, el modelo se comporta exactamente como el original de sentence-transformers.
- Sesgos conocidos: no se documentan en la informacion proporcionada; al estar entrenado sobre MS MARCO en ingles, hereda los sesgos de ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/ms-marco-MiniLM-L6-v2
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- Guia de reranking sin PyTorch: https://kjarni.ai/blog/cross-encoder-reranking-python/
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
