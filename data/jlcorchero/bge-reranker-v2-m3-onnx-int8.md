# JLCorchero/bge-reranker-v2-m3-onnx-int8

## Resumen

`JLCorchero/bge-reranker-v2-m3-onnx-int8` es una exportación a ONNX con cuantización dinámica INT8 del cross-encoder multilingüe `BAAI/bge-reranker-v2-m3`, publicada por el usuario JLCorchero bajo el paraguas del proyecto FinRAG. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el mismo binario que FinRAG empleó para calibrar su umbral de abstención τ, fijado por hash sha256 para garantizar reproducibilidad.

El modelo base es un reranker de tipo cross-encoder basado en la arquitectura XLM-RoBERTa, diseñado para puntuar pares consulta-documento en pipelines de recuperación aumentada por generación (RAG). La exportación usa opset 17 y cuantización dinámica por tensor sobre las operaciones `MatMul` y `Gemm`, con `reduce_range` activado, lo que reduce el peso del repositorio a aproximadamente 1,4 GB.

Su relevancia radica en dos factores: por un lado, ofrece una alternativa lista para producción en entornos donde no se dispone de GPU o se prefiere ONNX Runtime por su portabilidad; por otro, la fijación criptográfica del binario y la inclusión de `metadata.json` con las versiones exactas de `onnx`, `onnxruntime` y `torch` lo convierten en un artefacto auditable para sistemas RAG que necesitan trazabilidad. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (modelo base BAAI/bge-reranker-v2-m3) |
| Parametros totales | no disponible en la informacion proporcionada (el modelo base ronda los 568M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 dinamica por tensor (`MatMul`, `Gemm`, `reduce_range`) sobre exportacion ONNX opset 17 |
| Idiomas soportados | Multilingue; etiquetado explicitamente con `es` (espanol) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_quantized.onnx`), con tokenizador del modelo base y `metadata.json` |

## Arquitectura y entrenamiento

El artefacto es una exportacion ONNX del cross-encoder `BAAI/bge-reranker-v2-m3`, que emplea la arquitectura XLM-RoBERTa para producir una puntuacion de relevancia a partir de la concatenacion de consulta y documento. Al ser un cross-encoder, evalua conjuntamente ambos textos en lugar de comparar embeddings independientes, lo que tipicamente ofrece mayor precision en la fase de reordenacion de un pipeline RAG a costa de mayor coste computacional por par evaluado.

No se ha realizado entrenamiento adicional: la model card indica que se parte de la revision `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e` del modelo base y se aplica cuantizacion dinamica INT8 durante la exportacion a ONNX (opset 17). La innovacion tecnica del repositorio no reside en el modelo sino en el proceso de empaquetado: cuantizacion por tensor con `reduce_range`, fijacion del binario mediante sha256 (`00b83a14874007d49c92dab3c42ec9fffd7ffa11e0a1e822ba562485bee50159`) y documentacion de versiones de las herramientas en `metadata.json`. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO, ya que esos datos corresponden al modelo base y no se reproducen en esta ficha.

## Capacidades

- Reordenacion (reranking) de pares consulta-documento: asigna una puntuacion de relevancia a cada par, permitiendo reordenar los resultados de un retriever inicial.
- Puntuacion de abastecimiento para umbrales de abscision: el binario fue usado por FinRAG para calibrar el umbral τ, de modo que el sistema pueda decidir cuando no responder.
- Soporte multilingue, con etiquetado explicito de espanol, lo que permite reordenar documentos en castellano y en otros idiomas cubiertos por el modelo base.
- Inferencia en CPU mediante ONNX Runtime, gracias a la cuantizacion INT8 y a la exportacion portable.
- Integracion en pipelines RAG como segunda etapa de recuperacion (retrieve-then-rerank).
- No se documentan en la informacion disponible capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de scoring.

## Casos de uso

- Reordenacion en pipelines RAG sobre corpus en espanol: tras una primera recuperacion con un retriever bi-encoder, el cross-encoder puntua cada par consulta-fragmento y reordena los candidatos, mejorando la precision del contexto entregado al LLM generador.
- Calibracion de umbrales de abscision: dado que el binario es el mismo con el que FinRAG fijo su τ, puede reutilizarse para reproducir esa calibracion en sistemas que necesiten decidir cuando el contexto recuperado es insuficiente.
- Despliegue en entornos sin GPU: la cuantizacion INT8 y el formato ONNX permiten ejecutar el reranker en CPU con ONNX Runtime, adecuado para servicios en contenedores sin aceleracion hardware.
- Busqueda documental empresarial multilingue: reordenar resultados de busquedas internas que mezclan documentos en castellano y otros idiomas, aprovechando la cobertura multilingue del modelo base.
- Auditoria y reproducibilidad de sistemas RAG: el hash sha256 del binario y el `metadata.json` con versiones de `onnx`, `onnxruntime` y `torch` permiten fijar el artefacto exacto en entornos regulados o con requisitos de trazabilidad.
- Filtrado de candidatos en sistemas de preguntas y respuestas sobre normativa: puntuar fragmentos legales o administrativos frente a una consulta y descartar los que queden por debajo del umbral calibrado antes de pasarlos al generador.
- Evaluacion offline de retrievers: usar el reranker como juez de relevancia para comparar la calidad de distintos retrievers sobre un mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de rendimiento (NDCG, MRR, latencia o throughput) para esta exportacion ONNX INT8, ni comparaciones con el modelo base en precision FP32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,4 GB, lo que da una idea del orden de magnitud del binario cuantizado, pero no se detalla el consumo en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada. Al ser una exportacion ONNX INT8, esta pensada para ejecucion en CPU con ONNX Runtime, aunque podria ejecutarse en GPU si el runtime lo soporta.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del binario (1,4 GB), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (version documentada en `metadata.json`), con soporte para CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un cross-encoder de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| JLCorchero/bge-reranker-v2-m3-onnx-int8 | no disponible (base ~568M, no confirmado) | no disponible | ONNX INT8 | Apache-2.0 | Exportacion cuantizada del modelo base, fijada por sha256 |
| BAAI/bge-reranker-v2-m3 | no disponible en la informacion proporcionada | no disponible | safetensors (formato habitual del modelo base) | Apache-2.0 | Modelo original en precision completa; referencia de calidad |
| Otros rerankers multilingues (p. ej. familia bge-reranker) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre esta exportacion y el modelo base ni con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion INT8, puede existir una perdida de precision en las puntuaciones respecto al modelo base en FP32; no se documenta en la model card la magnitud de esa degradacion.
- Es un cross-encoder de scoring: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso; su uso esta limitado a la reordenacion de pares.
- La longitud de contexto no se detalla en la informacion disponible; documentos muy largos podrian requerir truncado, con la consiguiente perdida de informacion.
- Riesgo de sesgo heredado del corpus de entrenamiento del modelo base; no se documentan evaluaciones de sesgo en esta ficha.
- El umbral de abscision τ calibrado por FinRAG es especifico de su dominio y configuracion; reutilizarlo en otro corpus sin recalibrar puede producir abscisiones erroneas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria documentada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias (ONNX Runtime, torch) en el despliegue final.
- La fecha de creacion indicada (2026-12-07) resulta anomala respecto a la fecha actual; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JLCorchero/bge-reranker-v2-m3-onnx-int8
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Revision del modelo base referenciada: `953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e`
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a esta exportacion concreta.
