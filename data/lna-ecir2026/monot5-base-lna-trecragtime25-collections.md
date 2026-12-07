# lna-ecir2026/monot5-base.lna-trecragtime25-collections

## Resumen

monot5-base.lna-trecragtime25-collections es un conjunto de clasificadores de "nuggets" (unidades de informacion atomica) construido sobre el modelo MonoT5-base, desarrollado por el autor lna-ecir2026 para la evaluacion de sistemas RAG en la campana TREC RAGTIME 2025. El modelo resuelve un problema especifico: dado un nugget (una pregunta atomica sobre un tema) y una oracion de una respuesta generada por un sistema RAG, predecir la probabilidad de que esa oracion soporte el nugget. Esta capacidad es clave para evaluar automaticamente la cobertura y fidelidad de respuestas RAG sin intervencion humana.

Tecnicamente, el repositorio no contiene un unico modelo sino una jerarquia de tres niveles: un modelo de nivel de dataset (D), modelos afinados por tema (DT, 33 temas) y adaptadores LoRA especificos por nugget (DTN, 529 nuggets). Todos parten de castorini/monot5-base-msmarco-10k, un modelo T5-base (aproximadamente 220 millones de parametros) reentrenado como reranker de recuperacion. La ventana de contexto efectiva es de 512 tokens y el modelo solo soporta ingles.

La relevancia actual radica en que la evaluacion de sistemas RAG es un cuello de botella en la investigacion y el despliegue de asistentes basados en recuperacion. Este modelo ofrece un juez automatico especializado, con granularidad por nugget, que puede integrarse en pipelines de evaluacion de ECIR 2026 y en cualquier sistema que necesite medir la cobertura de informacion de respuestas generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-base), con adaptadores LoRA por nugget |
| Parametros totales | no disponible (T5-base base: ~220 M; el repo incluye multiples cabezas y adaptadores) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (el cuerpo de `Query: ... Document: ...` se trunca; se preserva siempre ` Relevant:</s>`) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors para temas, adapter_model.safetensors para LoRA) |

## Arquitectura y entrenamiento

El modelo base es MonoT5-base, una adaptacion de T5-base para reranking de pasajes: recibe un par consulta-documento con el formato `Query: ... Document: ... Relevant:</s>` y produce una distribucion sobre los tokens `▁false` y `▁true` en el primer paso del decodificador. La probabilidad de soporte se obtiene aplicando softmax sobre esos dos logits. El entrenamiento parte de castorini/monot5-base-msmarco-10k, afinado sobre el dataset MS MARCO.

Sobre esa base, el autor construye una jerarquia de tres etapas. La etapa D es un fine-tune completo sobre el dataset completo de TREC RAGTIME 2025. La etapa DT parte de D y se afina completamente sobre cada uno de los 33 temas individuales. La etapa DTN parte del modelo DT de su tema y anade un adaptador LoRA especifico para cada uno de los 529 nuggets. Los negativos se submuestrean para equilibrar las etiquetas. El input del lado del nugget puede incluir respuestas de referencia en el formato `{nugget} (Reference answers) {a1}; {a2}` (variante `ragtime`) o solo el nugget (variante `rag`). No se documentan detalles sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de soporte: dado un par (nugget, oracion de respuesta), devuelve P(soporte) con umbral 0.5 para etiqueta binaria.
- Evaluacion a nivel de tema (DT): un modelo por tema que puede juzgar cualquier nugget de ese tema.
- Evaluacion a nivel de nugget (DTN): un adaptador LoRA por nugget para juicios mas especificos.
- Procesamiento de respuestas de referencia: incorpora respuestas de referencia al input del nugget para mejorar el juicio.
- Integracion con pipelines RAG: disenado para evaluar la cobertura de informacion de respuestas generadas.
- Solo ingles: no soporta otros idiomas.
- Sin tool calling, sin capacidades de agente, sin vision ni audio: es un clasificador de pares, no un modelo generativo de proposito general.

## Casos de uso

- Evaluacion automatica de sistemas RAG: en un pipeline de evaluacion, cada oracion de una respuesta generada se empareja con cada nugget del tema y se puntua con DTN; el agregado de probabilidades mide la cobertura de nuggets del sistema sin anotacion humana.
- Benchmarking de recuperadores y generadores: permite comparar variantes de un sistema RAG (distintos retrievers, prompts o modelos generadores) midiendo cuantos nuggets cubre cada configuracion, con un juez reproducible y de bajo coste.
- Control de calidad en produccion: en un asistente documental, el modelo puede filtrar oraciones que no soportan ningun nugget esperado, detectando respuestas incompletas o fuera de tema antes de mostrarlas al usuario.
- Investigacion en evaluacion de ECIR/TREC: sirve como baseline o componente en experimentos de la campana RAGTIME, con granularidad por tema y por nugget que facilita el analisis de errores.
- Deteccion de alucinaciones a nivel de oracion: si una oracion obtiene probabilidad baja para todos los nuggets del tema, puede marcarse para revision; el umbral 0.5 permite calibrar la sensibilidad.
- Construccion de datasets de evaluacion: el modelo puede preetiquetar pares (nugget, oracion) para acelerar la anotacion humana, con el modelo DT como primera pasada y DTN para refinamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se interrumpe en la seccion de evaluacion y no incluye tablas de metricas.

## Requisitos de hardware

- VRAM estimada: el backbone T5-base en fp32 ocupa aproximadamente 0.9 GB; en fp16 unos 0.45 GB. Cada adaptador LoRA anade solo unos pocos MB. El repositorio completo (43.2 GB) contiene todos los modelos por tema y adaptadores, pero en inferencia solo se carga un tema y, opcionalmente, un adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el backbone; A100, H100 o RTX 4090 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con peft (el metodo documentado), y potencialmente vLLM o TGI para el backbone T5, aunque los adaptadores LoRA por nugget requieren carga dinamica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monot5-base.lna-trecragtime25-collections | T5-base (~220 M) + LoRA | 512 tokens | Clasificacion de nuggets para evaluacion RAG | Apache 2.0 | Hugging Face |
| castorini/monot5-base-msmarco-10k | T5-base (~220 M) | 512 tokens | Reranking de pasajes | Apache 2.0 | Hugging Face |
| DylanJHJ/monot5-base.lna-trecragtime25-D | T5-base (~220 M) | 512 tokens | Clasificacion de nuggets (nivel dataset) | no disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia MonoT5; no se dispone de informacion sobre modelos alternativos de evaluacion de nuggets con los que comparar rendimiento.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas, lo que limita su uso en sistemas RAG multilingues.
- Ventana de 512 tokens: el input se trunca y puede perder informacion relevante en respuestas largas o nuggets con muchas respuestas de referencia.
- Modelo especializado: no es un modelo generativo de proposito general; solo clasifica pares (nugget, oracion).
- Jerarquia compleja: requiere cargar el tema correcto y, para DTN, el adaptador del nugget exacto; un nugget desconocido solo puede juzgarse con el modelo DT de su tema.
- Riesgo de sesgo: al estar afinado sobre un dataset especifico (TREC RAGTIME 2025), puede no generalizar a otros dominios o estilos de respuesta.
- Riesgo de alucinacion en el sentido de falsos positivos: el modelo puede asignar probabilidad alta a oraciones que superficialmente se parecen al nugget pero no lo soportan; se recomienda validacion con umbrales calibrados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MonoT5 y los datos de entrenamiento pueden tener sus propias restricciones; verificar la licencia de castorini/monot5-base-msmarco-10k.
- Repositorio de 43.2 GB: la descarga completa es costosa; se recomienda descargar solo el tema y adaptador necesarios mediante `subfolder=` o `snapshot_download` con patrones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lna-ecir2026/monot5-base.lna-trecragtime25-collections
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco-10k
- Modelo de nivel dataset (D): https://huggingface.co/DylanJHJ/monot5-base.lna-trecragtime25-D
- Coleccion LNA ECIR 2026: https://huggingface.co/collections/lna-ecir2026/lna-6aff27c627a3d3478f245a88
- Campana TREC RAGTIME 2025: no disponible en la informacion proporcionada
