# huneyn2321/hisam-finance-embedding-tr-v1

## Resumen

Hisam (`hisam-finance-embedding-tr-v1`) es un modelo de embeddings de 305 millones de parámetros desarrollado por huneyn2321, especializado en recuperación semántica y RAG para el dominio financiero en turco e inglés, incluyendo recuperación cruzada TR↔EN. Está construido como un fine-tuning de `Alibaba-NLP/gte-multilingual-base` mediante aprendizaje contrastivo con negativos duros generados por BM25, calibración de polaridad en turco y un model soup WiSE-FT que mezcla los pesos del modelo ajustado (0,85) con los del modelo base (0,15).

Su relevancia radica en combinar un tamaño compacto (305 M de parámetros, aproximadamente la mitad que alternativas como `bge-m3` o `multilingual-e5-large`) con mejoras sustanciales en recuperación financiera en turco: el modelo card reporta un salto de 0,8046 a 0,9337 en nDCG@10 sobre `val_fin_tr` respecto al modelo base. Además, incorpora Matryoshka Representation Learning (MRL), lo que permite truncar las representaciones a 768, 512, 256 o 128 dimensiones sin reentrenar, reduciendo el almacenamiento del índice vectorial hasta un 66,7 % en el caso de 256 dimensiones.

El modelo se publica bajo licencia Apache-2.0, es compatible con `sentence-transformers` y está pensado estrictamente para representación semántica y grounding en RAG, no para predicción de precios ni señales de inversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `Alibaba-NLP/gte-multilingual-base`, familia GTE) |
| Parametros totales | 305.368.320 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, evaluado en BF16) |
| Idiomas soportados | Turco (tr), ingles (en) y recuperacion cruzada TR↔EN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `sentence-transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Alibaba-NLP/gte-multilingual-base`, un encoder transformer de 305 M de parámetros orientado a representaciones de oraciones multilingües. Sobre esa base se aplica un ajuste fino contrastivo específico para el dominio financiero, con negativos duros seleccionados mediante BM25, lo que fuerza al modelo a discriminar entre documentos financieros léxicamente parecidos pero semánticamente distintos.

El pipeline de entrenamiento descrito en la model card incluye cuatro elementos destacables: (1) aprendizaje contrastivo con negativos duros BM25; (2) Matryoshka Representation Learning, que entrena las representaciones para que sean útiles en múltiples dimensiones (768, 512, 256 y 128); (3) una segunda etapa de calibración de polaridad en turco, orientada a distinguir pares direccionales (por ejemplo, deuda frente a activo); y (4) un Model Soup WiSE-FT que mezcla los pesos del modelo calibrado (`hisam_cal_a100`, peso 0,85) con los del modelo base (`gte-multilingual-base`, peso 0,15) para equilibrar rendimiento específico y generalización. El modelo final se denomina internamente `hisam_soup_a085`.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación (pipeline `sentence-similarity`).
- Recuperación bilingüe y cruzada turco↔inglés, con evaluación específica TR↔EN (nDCG@10 = 1,0000).
- Matryoshka Representation Learning: truncado de dimensiones a 768, 512, 256 o 128 con L2-normalización posterior.
- Discriminación de polaridad direccional en turco (pares como deuda/activo, corto/largo plazo).
- Uso directo en pipelines RAG con FAISS u otros índices vectoriales.
- No dispone de tool calling, generación de texto, visión ni modo de razonamiento; es exclusivamente un modelo de representación.

## Casos de uso

- RAG sobre informes financieros turcos: indexar memorias anuales, informes trimestrales y notas de la dirección en un índice FAISS con embeddings de 768 dimensiones y recuperar pasajes relevantes para preguntas en turco, aprovechando el salto de 12,91 puntos en nDCG@10 sobre `val_fin_tr` respecto al modelo base.
- Búsqueda semántica cruzada TR↔EN en bases documentales mixtas: una consulta en inglés puede recuperar documentos en turco (y viceversa) con nDCG@10 de 1,0000 en el benchmark TR↔EN del autor, útil para equipos con documentación en ambos idiomas.
- Indexación a gran escala con MRL: al truncar a 256 dimensiones se reduce el almacenamiento del índice un 66,7 % manteniendo nDCG@10 de 0,9274 en `val_fin_tr`, adecuado para corpus de millones de fragmentos con presupuesto de memoria limitado.
- Deduplicación y clustering de noticias financieras: agrupar titulares y comunicados similares en turco e inglés usando similitud coseno sobre embeddings normalizados.
- Recuperación de normativa contable y regulatoria: localizar fragmentos de estándares (por ejemplo, TMS 29 o Basel III) relevantes para una consulta concreta en un sistema de soporte a analistas.
- Filtrado de polaridad en documentos financieros turcos: distinguir pares direccionales (deuda frente a activo, corto frente a largo plazo) para clasificación o enrutado de fragmentos antes de pasarlos a un LLM generador.
- Enrutado de consultas en asistentes financieros: usar el embedding de la consulta del usuario para seleccionar la base de conocimiento o el índice correcto antes de invocar un modelo generativo.

## Benchmarks y rendimiento

Resultados reportados en la model card (nDCG@10 salvo indicación; evaluación con FAISS `IndexFlatIP`, normalización L2 y BF16):

| Modelo | Parametros / Licencia | val_fin_tr | val_fin_en | FinanceBench | FiQA | TR↔EN | Hard Triplet (Acc / Margen) | Polaridad direccional (Acc / Margen) | Latencia (ms/q) |
|---|---|---|---|---|---|---|---|---|---|
| bm25 | Algoritmo | 0,7965 | 0,6979 | 0,4250 | 0,2337 | 0,3125 | — | — | 0,31–1,55 |
| gte_multilingual_base | 305M / Apache-2.0 | 0,8046 | 0,7157 | 0,8210 | 0,4448 | 0,9759 | 0,7500 / 0,0794 | 0,3333 / -0,0744 | 0,43–1,67 |
| bge_m3 | 568M / MIT | 0,8744 | 0,7568 | 0,8355 | 0,4108 | 1,0000 | 0,6667 / 0,0800 | 0,1667 / -0,0932 | 0,61–0,82 |
| qwen3_embedding_0_6b | 596M / Apache-2.0 | 0,8411 | 0,7537 | 0,8351 | 0,4634 | 0,9795 | 0,6667 / 0,0446 | 0,0000 / -0,2215 | 1,20–2,75 |
| multilingual_e5_large | 560M / MIT | 0,8734 | 0,7440 | 0,8656 | 0,4367 | 0,8928 | 0,7500 / 0,0309 | 0,3333 / -0,0233 | 0,62–0,94 |
| Hisam (hisam_soup_a085) | 305M / Apache-2.0 | 0,9337 | 0,7914 | 0,8740 | 0,4460 | 1,0000 | 0,7500 / 0,1521 | 0,3333 / -0,0541 | 0,51–0,93 |

Compresión Matryoshka (nDCG@10):

| Dimension | Ahorro de almacenamiento | val_fin_tr | val_fin_en | TR↔EN | FiQA | FinanceBench |
|---|---|---|---|---|---|---|
| 768d | 0,0 % | 0,9343 | 0,7911 | 1,0000 | 0,4462 | 0,8748 |
| 512d | 33,3 % | 0,9345 | 0,7909 | 0,9897 | 0,4363 | 0,8713 |
| 256d | 66,7 % | 0,9274 | 0,7826 | 0,9759 | 0,4000 (valor truncado en la source) | No disponible |

Stage-5 Composite Champion Score definido por el autor: `0,35×val_fin_tr + 0,25×directional_polarity + 0,15×financebench + 0,15×fiqa + 0,10×tr_en` = 0,7081 para `hisam_soup_a085`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en BF16 para los pesos (el repositorio ocupa 0,6 GB); el pico real depende del tamaño del lote y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para lotes pequeños; A100 o H100 para indexación masiva en paralelo.
- Compatible con GPU de consumo: sí; cabe con holgura en RTX 3060, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: `sentence-transformers` (librería nativa), `transformers>=5.24.0` con `trust_remote_code=True`, y servidores compatibles con embeddings (por ejemplo, vLLM o TGI en modo embedding, aunque no están verificados en la model card). También es posible exportar a ONNX o usar `text-embeddings-inference` en despliegues estándar.
- Latencia reportada por el autor: 0,51–0,93 ms por consulta en GPU, frente a 0,61–0,82 ms de `bge_m3`, 0,62–0,94 ms de `multilingual_e5_large` y 1,20–2,75 ms de `qwen3_embedding_0_6b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | val_fin_tr | TR↔EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hisam | 305M | No disponible | 0,9337 | 1,0000 | Apache-2.0 | Hugging Face |
| bge_m3 | 568M | No disponible | 0,8744 | 1,0000 | MIT | Hugging Face |
| multilingual_e5_large | 560M | No disponible | 0,8734 | 0,8928 | MIT | Hugging Face |
| qwen3_embedding_0_6b | 596M | No disponible | 0,8411 | 0,9795 | Apache-2.0 | Hugging Face |

Hisam obtiene el mejor resultado en `val_fin_tr` y `val_fin_en` con la mitad de parámetros que sus competidores directos, y empata en TR↔EN con `bge_m3`. En FiQA queda ligeramente por debajo de `qwen3_embedding_0_6b` (0,4460 frente a 0,4634), y en FinanceBench queda por debajo de `multilingual_e5_large` (0,8740 frente a 0,8656, prácticamente empatado).

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en turco e inglés; el rendimiento en otros idiomas no está evaluado y previsiblemente será inferior al del modelo base multilingüe.
- Riesgo de alucinación: no aplica directamente porque el modelo no genera texto, pero como componente de RAG puede recuperar pasajes incorrectos si la consulta está fuera del dominio financiero.
- Limitaciones de contexto: la model card no especifica la longitud máxima de secuencia; conviene verificarla antes de indexar documentos largos.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones relevantes, siempre que se mantenga el aviso de licencia.
- Alcance declarado por el autor: el modelo está diseñado estrictamente para representación semántica, recuperación y grounding en RAG, no para predicción de precios, señales de trading ni asesoramiento financiero.
- Requisito técnico: el soporte nativo de `GteModel` exige `transformers>=5.24.0`; para versiones anteriores es necesario `trust_remote_code=True`.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/huneyn2321/hisam-finance-embedding-tr-v1
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Paper GTE (referencia del base): no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada
