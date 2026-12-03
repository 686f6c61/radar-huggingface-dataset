# haruaki-lab/bge-reranker-v2-m3-for-multihop

## Resumen

bge-reranker-v2-m3-for-multihop es un modelo de reordenación (reranker) de tipo cross-encoder desarrollado por haruaki-lab, obtenido mediante ajuste fino completo del modelo BAAI/bge-reranker-v2-m3 sobre datos en japonés orientados a pipelines de RAG multi-salto (multi-hop). Resuelve el problema de ordenar correctamente los candidatos recuperados en las dos fases de un pipeline RAG de dos pasadas, mejorando la precisión de selección del pasaje que contiene la evidencia primaria. Está pensado para integrarse en sistemas de búsqueda aumentada con generación en japonés donde la respuesta requiere combinar información de varias fuentes.

Arquitectura XLMRobertaForSequenceClassification con 567.755.777 parámetros totales (aproximadamente 568 millones), idéntica a la del modelo base, por lo que el coste de inferencia no se incrementa. El ajuste eleva la precisión Top-1 de validación de 0,635 a 0,735 (+10,0 puntos) y el MRR de 0,7285 a 0,7951 sobre un conjunto de 1.000 grupos. La longitud de entrada está fijada en 512 tokens.

Su relevancia actual radica en que demuestra que un ajuste fino específico sobre un reranker multilingüe consolidado puede aportar mejoras sustanciales en pipelines RAG de dominio concreto sin cambiar la arquitectura ni el coste computacional. La licencia MIT y la compatibilidad con text-embeddings-inference facilitan su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLMRobertaForSequenceClassification (cross-encoder transformer) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (max_length de entrenamiento); max_position_embeddings del backbone = 8194 |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; el modelo base admite cuantizaciones estándar de transformers) |
| Idiomas soportados | japonés (ja) y multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa para clasificación de secuencias, con la misma arquitectura que BAAI/bge-reranker-v2-m3 (revisión 953dc6f6f85a1b2dbfca4c34a2796e7dde08d41e). Recibe pares de consulta y pasaje en el formato `query` + `título del artículo\ncuerpo del chunk`, con truncamiento a 512 tokens y salida de una puntuación de relevancia por par. Se entrenó con precisión bfloat16 y ajuste fino completo.

El conjunto de entrenamiento consta de 49.876 grupos, con exclusión de 174.393 pares falsos negativos (mismo artículo, misma cadena de respuesta o entidades puente intermedias). La validación usa 1.000 grupos en un holdout sin solapamiento de títulos ni preguntas con el conjunto de evaluación. La función de pérdida combina InfoNCE listwise (temperatura 1,0) y MarginMSE pairwise con peso 0,5, con destilación suave mutua desde un ensamble no entrenado de dos modelos (0,55·z_ruri + 0,45·z_bge, teacher_scale 2,0). Hiperparámetros: 1,0 época (best_step 1.750 de 3.117), learning rate 1,5e-5 con decaimiento coseno y 8% de warmup, batch size 8 con acumulación de gradiente 2, máximo 11 negativos por grupo y semilla 42. Los datos provienen de un corpus de Wikipedia (bumbuboon/llm-course-final-2026), JaQuAD y JSQuAD de JGLUE; JEMHopQA se usó únicamente para calibrar la naturalidad de documentos multi-salto sintéticos (umbral de perplejidad del percentil 95 de 264,93) y no se incorporó al entrenamiento.

## Capacidades

- Reordenación de pasajes en tareas de recuperación aumentada (RAG): asigna una puntuación de relevancia a cada par consulta-pasaje.
- RAG multi-salto en japonés: diseñado para las fases Pass-1 y Pass-2 de pipelines de dos pasadas.
- Integración por ensamble: sus puntuaciones se normalizan con z-score por consulta y se combinan con otro reranker mediante pesos fijos (0,55·z(Ruri) + 0,45·z(BGE)).
- Compatibilidad directa con la interfaz del modelo base: mismo formato de entrada y salida que BAAI/bge-reranker-v2-m3.
- Capacidad multilingüe heredada del backbone XLM-RoBERTa, aunque el ajuste está orientado al japonés.
- No genera texto ni realiza tool calling ni razonamiento multi-paso por sí mismo: es un componente de puntuación dentro de un pipeline mayor.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Reordenación en pipelines RAG en japonés: se usa como segunda etapa tras una recuperación híbrida (BM25 + densa) para reordenar los 100 candidatos principales antes de la generación, mejorando la probabilidad de que el pasaje correcto quede en primera posición.
- RAG multi-salto de dos pasadas: en la Pass-1 reordena los candidatos iniciales y en la Pass-2 reordena los resultados de las consultas complementarias generadas por un modelo auxiliar, permitiendo responder preguntas que requieren combinar evidencia de varios documentos.
- Atención al cliente sobre base documental: con entradas de hasta 512 tokens por par, permite puntuar fragmentos de manuales o FAQ y seleccionar el contexto más relevante antes de pasarlo al modelo generador.
- Sistemas de búsqueda documental interna: integrado en un servidor de text-embeddings-inference, ofrece una API compatible con endpoints para reordenar resultados de búsqueda empresarial en japonés.
- Ensamble de rerankers: combinado con ruri-v3-reranker-310m-for-multihop mediante normalización z-score, aporta diversidad de señal al pipeline y reduce la dependencia de un único modelo.
- Evaluación y selección de contexto en QA extractivo: el pipeline asociado identifica pares ordenados de evidencia primaria y reduce el contexto a 5-7 fragmentos antes de la respuesta, lo que sirve para tareas de atribución de fuentes.
- Prototipado en investigación sobre RAG: al mantener la arquitectura y el coste de inferencia del modelo base, permite comparar el efecto del ajuste fino en pipelines existentes sin cambios de infraestructura.

## Benchmarks y rendimiento

| Modelo | val_top1_acc | val_mrr | val_loss | Notas |
|---|---|---|---|---|
| Base BAAI/bge-reranker-v2-m3 | 0,635 | 0,7285 | 8,667 | Línea base sin entrenar |
| Ajustado (step 1.750) | 0,735 (+10,0 pt) | 0,7951 (+0,0666) | 2,383 | Entrenado sobre 49.876 grupos |

Resultados de pipeline extremo a extremo (301 preguntas, Public LB): línea base sin entrenar 0,70930 → RL intermedio 0,73256 → configuración final con este reranker 0,84385, con un techo de recuperación Primary Recall@7 del 94,36%. En el conjunto local de 1.200 preguntas, la línea base sin entrenar obtiene EM 0,2692. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en bfloat16 para los pesos (568 M de parámetros); con activaciones y batch pequeño, el consumo se mantiene en torno a 2-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; T4, RTX 3060/4090, A100 y H100 son válidas. El autor indica que el tiempo de inferencia en T4 no aumenta respecto al modelo base (+0 segundos).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (etiqueta endpoints_compatible), y servidores compatibles con la interfaz del modelo base.
- Latencia y throughput: no se han publicado cifras de throughput en la información disponible; el autor solo confirma que no hay sobrecoste de inferencia frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haruaki-lab/bge-reranker-v2-m3-for-multihop | 568 M | 512 tokens | Top-1 0,735; MRR 0,7951 (validación propia) | MIT | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible en la información | 512 tokens (uso típico) | Top-1 0,635; MRR 0,7285 (misma validación) | MIT | Hugging Face |
| haruaki-lab/ruri-v3-reranker-310m-for-multihop | 310 M (según nombre) | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita al modelo base y al reranker japonés del mismo autor empleado en el ensamble; no se dispone de datos de otros rerankers multilingües en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino está orientado al japonés y a dominios de Wikipedia y QA; su rendimiento en otros idiomas o dominios puede degradarse respecto al modelo base multilingüe.
- La entrada se trunca a 512 tokens, por lo que pasajes más largos pierden información; el formato esperado incluye título del artículo y cuerpo del chunk.
- Es un componente de puntuación, no un generador: no produce respuestas ni razona de forma autónoma; depende del resto del pipeline.
- Riesgo de sesgo heredado del corpus de entrenamiento (Wikipedia, JaQuAD, JSQuAD), con posible infrarrepresentación de dominios especializados.
- Riesgo de alucinación indirecta: si el reranker puntúa mal, el generador puede recibir contexto irrelevante; el techo de recuperación del pipeline es del 94,36% (Primary Recall@7).
- El modelo se publicó con muy pocas descargas (61) y sin likes, por lo que no hay validación externa independiente de los resultados reportados.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los datasets de origen (CC BY-SA 3.0 y 4.0) si se redistribuyen datos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruaki-lab/bge-reranker-v2-m3-for-multihop
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Reranker complementario del ensamble: https://huggingface.co/haruaki-lab/ruri-v3-reranker-310m-for-multihop
- Generador de consultas Pass-2: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-q2-generator
- Modelo de respuesta: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-answerer
- Dataset de corpus: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishoya/JEMHopQA
