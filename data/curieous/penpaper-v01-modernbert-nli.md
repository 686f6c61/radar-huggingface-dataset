# curieous/penpaper-v01-modernbert-nli

## Resumen

`curieous/penpaper-v01-modernbert-nli` es un cross-encoder de inferencia de lenguaje natural (NLI) publicado por el usuario `curieous` como parte del proyecto PenPaper v0.1 (linaje "M2 Lineage NLI"). A pesar de que el identificador del repositorio menciona ModernBERT, la model card indica que el modelo base real es `cross-encoder/nli-distilroberta-base`, afinado sobre el conjunto de datos `D4_nli_patches.jsonl`.

El modelo resuelve la tarea de clasificar pares de frases (hipótesis y premisa) en relaciones de implicación, contradicción o neutralidad, con un enfoque específico en la detección de contradicciones dentro de un sistema de linaje documental. Se distribuye en formato ONNX cuantizado a INT8 con un tamaño de 78,71 MB, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en el equilibrio entre precisión y coste computacional: reporta un Macro-F1 de 0,9888 en el conjunto de test reservado y una latencia de 33,96 ms por par en un Apple M4 en modo batched, con una concordancia del 0,9938 frente a la versión en PyTorch. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en `cross-encoder/nli-distilroberta-base` (transformer encoder, DistilRoBERTa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (INT8), 78,71 MB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de clasificación de pares de frases construido sobre `cross-encoder/nli-distilroberta-base`, una variante destilada de RoBERTa orientada a NLI. El encoder procesa conjuntamente premisa e hipótesis y produce una puntuación de relación entre ambas, lo que lo hace adecuado para tareas de verificación y detección de contradicciones.

El ajuste fino se realizó sobre `D4_nli_patches.jsonl`, con 4.824 ejemplos de entrenamiento, 804 de validación y 804 de test reservado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El resultado se exportó a ONNX con cuantización INT8, manteniendo una concordancia del 0,9938 con la versión PyTorch y una diferencia media de probabilidad de 0,0016.

## Capacidades

- Clasificación de pares de frases en relaciones NLI (implicación, contradicción, neutralidad).
- Detección de contradicciones con un recall de 0,9888 en el conjunto de test reservado.
- Inferencia en formato ONNX INT8, adecuada para despliegue en CPU y dispositivos con poca memoria.
- Ejecución por lotes (batched), con latencia medida de 33,96 ms por par en Apple M4.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificación de consistencia documental: el modelo compara pares de afirmaciones extraídas de documentos y detecta contradicciones, útil en sistemas de linaje o trazabilidad donde varias fuentes describen el mismo hecho.
- Moderación de contenido factual: permite señalar afirmaciones que contradicen una base de conocimiento previa, aprovechando el alto recall en contradicción (0,9888).
- Control de calidad en pipelines de anotación: como filtro automático de pares etiquetados, marcando aquellos con relación NLI inconsistente antes de la revisión humana.
- Deduplicación semántica y detección de duplicados contradictorios: al clasificar pares de registros como implicación o contradicción, ayuda a identificar entradas redundantes o conflictivas en bases de datos.
- Enrutamiento en sistemas RAG: evaluar si un fragmento recuperado implica o contradice la consulta del usuario para decidir si se incluye en la respuesta.
- Despliegue en entornos con recursos limitados: gracias al formato ONNX INT8 de 78,71 MB, puede ejecutarse en CPU o en dispositivos como Apple M4 con latencias de decenas de milisegundos por par.
- Evaluación de coherencia en resúmenes: comprobar si las frases de un resumen son implicadas por el texto fuente o lo contradicen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test reservado | 0,9888 |
| Recall de contradicción en test reservado | 0,9888 |
| Baseline por reglas (Macro-F1) | 0,6164 |
| Ablación solo upstream (Macro-F1) | 0,2117 |
| Concordancia PyTorch vs ONNX INT8 | 0,9938 |
| Diferencia media de probabilidad | 0,0016 |
| Latencia batched en Apple M4 | 33,96 ms / par |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto ONNX INT8 ocupa 78,71 MB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo está optimizado para inferencia ONNX, ejecutable en CPU y en Apple M4 (latencia medida de 33,96 ms por par).
- Cabe en GPU de consumo: sí, dado el tamaño reducido del artefacto INT8, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (formato nativo del repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 33,96 ms por par en Apple M4 en modo batched; no se reportan datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NLI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| curieous/penpaper-v01-modernbert-nli | no disponible | no disponible | Macro-F1 0,9888 (test propio) | no disponible | Hugging Face (0 descargas) |
| cross-encoder/nli-distilroberta-base | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Alternativas NLI cross-encoder | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas queda limitada porque no se dispone de métricas homogéneas ni de especificaciones de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- El identificador del repositorio menciona ModernBERT, pero la model card indica que el modelo base es `cross-encoder/nli-distilroberta-base`; conviene verificar la arquitectura real antes de integrarlo.
- No se especifica la licencia, por lo que el uso comercial no está garantizado y debe confirmarse con el autor.
- No se documentan los idiomas soportados; el entrenamiento parece centrado en un dataset propio (`D4_nli_patches.jsonl`) del que no se detalla composición ni dominio.
- Las métricas reportadas (Macro-F1 0,9888) proceden de un test reservado propio de 804 ejemplos, no de benchmarks públicos, por lo que la generalización a otros dominios es incierta.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de falsos positivos y negativos en la clasificación de relaciones NLI.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día, lo que indica ausencia de validación externa.
- No se dispone de información sobre sesgos, longitud de contexto máxima ni comportamiento en textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/curieous/penpaper-v01-modernbert-nli
- Modelo base citado: `cross-encoder/nli-distilroberta-base` (no se proporciona URL en la información disponible)
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
