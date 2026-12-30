# BombyxNetwork/BGE-Reranker-v2-M3-bombyx

## Resumen

BombyxNetwork/BGE-Reranker-v2-M3-bombyx es un fine-tuning de calibration del reranker cross-encoder BAAI/bge-reranker-v2-m3, orientado a la ejecucion de inferencia en matrices int7 simetricas por fila (`[-63, 63]`) dentro del esquema Proof-of-Useful-Work (PoUW) de BombyxNetwork. El modelo mantiene los pesos en BF16 estandar en formato safetensors, sin adaptadores en tiempo de ejecucion, y se distribuye bajo licencia MIT.

El objetivo practico es reducir la degradacion numerica que introduce la cuantizacion int7 aplicada a las 144 capas lineales del encoder XLM-RoBERTa. Para ello se ha realizado un entrenamiento QAT-LoRA de rango 32 sobre todas esas capas, posteriormente fusionado en los `nn.Linear` base. El resultado es un modelo con 567.755.777 parametros (unos 567,8 M) que puntua pares consulta-pasaje para reordenar resultados de recuperacion.

Es relevante porque permite ejecutar el reranker dentro de un pipeline PoUW con aritmetica int7 sin penalizacion de latencia adicional, manteniendo una correlacion de Pearson de 0,991989 frente a la referencia BF16 y un MAE de logits de 0,4180 tras recarga limpia desde disco. El repositorio ocupa 1,2 GB y la arquitectura subyacente es XLM-RoBERTa (encoder transformer multilingue).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer cross-encoder para reranking) |
| Parametros totales | 567.755.777 (aproximadamente 567,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BAAI/bge-reranker-v2-m3, no especificada en la informacion) |
| Tipos de cuantizacion | int7 simetrico por fila `[-63, 63]` (QAT); pesos publicados en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de `BAAI/bge-reranker-v2-m3`, un cross-encoder basado en XLM-RoBERTa que puntua pares (query, passage) y devuelve un logit de relevancia mediante la cabeza de clasificacion de secuencias. BombyxNetwork aplica un QAT-LoRA de rango 32 con `alpha=64.0` sobre las 144 capas lineales del encoder, con dimensiones 1024x1024, 1024x4096 y 4096x1024. Todas ellas cumplen las restricciones de matrices PoUW: `k` en el rango [1024, 65536], `k % 64 == 0` y `n >= 74`.

El entrenamiento consta de 96 pasos con learning rate 0,0002 y un tiempo de pared de 162,6 s sobre backend `mps`. Los adaptadores se fusionan en los pesos BF16 de `model.safetensors`, de modo que no hay capas extra ni sobrecoste en inferencia. Se incluyen artefactos de trazabilidad: `qat_report.json` (informe completo) y `SHA256SUMS.txt` (manifiesto de integridad). No se especifican datos sobre el corpus de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la informacion disponible se limita a la evaluacion sobre 216 pares query-passage held-out.

## Capacidades

- Reranking de pares consulta-pasaje: puntuacion de relevancia mediante cross-encoder.
- Reordenacion de resultados en pipelines de recuperacion (RAG, busqueda documental, QA abierta).
- Ejecucion compatible con cuantizacion int7 simetrica por fila para acreditacion PoUW.
- Integracion directa con `transformers`, `vLLM`, `sentence-transformers` y `bombyx_worker`.
- Compatibilidad drop-in con el modelo base: no requiere adaptadores ni capas adicionales.
- Multilingue: el base XLM-RoBERTa es multilingue, pero el conjunto exacto de idiomas no esta documentado en la informacion disponible.
- No se documentan capacidades de generacion, tool calling, agentes, vision ni audio: es un modelo de clasificacion/puntuacion.

## Casos de uso

- Reordenacion en RAG: como segunda etapa del pipeline de recuperacion, se puntuan los top-k pasajes recuperados por un retriever bi-encoder y se reordena por logit; el modelo esta calibrado para ejecutarse en int7 dentro de nodos PoUW.
- Busqueda semantica en corpus documentales: reordenar resultados de un indice vectorial para mejorar precision@k en consultas de usuarios, aprovechando la compatibilidad drop-in con `sentence-transformers`.
- Sistemas de QA abierta: filtrar y ordenar candidatos de respuesta antes de pasar el contexto a un LLM generador, reduciendo tokens de contexto irrelevantes.
- Atencion al cliente con base de conocimiento: seleccionar los articulos mas relevantes para cada consulta y pasarlos al modelo generativo o a un flujo de respuesta automatica.
- Verificacion de citas en herramientas de investigacion: puntuar pares (afirmacion, fragmento de documento) para comprobar soporte documental en revisiones o fact-checking.
- Mineria de inferencia PoUW: servir cargas de reranking en nodos que requieren que las GEMM cumplan las restricciones `k % 64 == 0` y `n >= 74`, con pesos ya calibrados para int7.
- Evaluacion de calidad de conjuntos de datos: ordenar pares pregunta-respuesta sinteticos por relevancia para depurar datasets de entrenamiento.

## Benchmarks y rendimiento

Evaluacion held-out con 216 pares query-passage, ejecutada tras exportar a disco y recargar con cuantizacion int7 `[-63, 63]` por fila:

| Metrica | int7 ingenuo | Bombyx QAT int7 (recargado) |
|---|---:|---:|
| MAE de logits frente a BF16 | 0,6712 | 0,4180 |
| RMSE de logits frente a BF16 | 0,9917 | 0,6477 |
| Correlacion de Pearson frente a BF16 | 0,986713 | 0,991989 |
| Correlacion de Spearman frente a BF16 | 0,957780 | 0,969950 |
| Acuerdo en orden por pares | 92,11 % | 91,52 % |
| Acuerdo en Top-1 | 97,2 % | 91,7 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, BEIR, MTEB) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,1-1,3 GB para pesos (567,8 M parametros), mas activaciones y cache; con lotes pequenos suele caber en torno a 2-3 GB.
- VRAM estimada en int7: aproximadamente 0,5 GB para pesos, mas activaciones (no se proporcionan mediciones concretas).
- GPU recomendadas: por tamano, cabe en GPU de consumo como RTX 3060 (6 GB), RTX 4060, RTX 4070 o RTX 4090; en entornos de servidor, A100, H100 o L40S son adecuadas para alto throughput.
- Cabe en GPU de consumo: si, con cuantizacion int7 o BF16 en GPUs de 4-8 GB o superiores.
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification`), `vLLM`, `sentence-transformers` y `bombyx_worker` para ejecucion PoUW.
- Latencia y throughput: no disponibles. El entrenamiento se completo en 162,6 s sobre `mps` con 96 pasos, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| BombyxNetwork/BGE-Reranker-v2-M3-bombyx | 567,8 M | no disponible | QAT-LoRA para int7 `[-63, 63]` | MIT | Hugging Face (0 descargas) |
| BAAI/bge-reranker-v2-m3 | 567,8 M (heredado) | no disponible | BF16 estandar | MIT (segun la model card de este repo) | Hugging Face |
| Otros cross-encoders basados en XLM-R / mBERT | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa frente a otros rerankers no esta documentada en la informacion disponible; solo se dispone de la comparacion interna entre int7 ingenuo y la version QAT publicada.

## Limitaciones y advertencias

- Evaluacion muy reducida: 216 pares held-out, lejos de estandares publicos como BEIR o MTEB; las cifras no garantizan generalizacion.
- El acuerdo en Top-1 empeora respecto a int7 ingenuo (91,7 % frente a 97,2 %), aunque mejora MAE, RMSE, Pearson y Spearman.
- No hay datos publicados sobre sesgos, idiomas exactos, longitud maxima de contexto ni comportamiento en dominios especializados.
- Riesgo de alucinacion no aplica en un modelo de puntuacion, pero la calibracion de logits puede degradar el umbral de relevantes/no relevantes en produccion.
- Licencia MIT declarada por el autor derivando del base MIT; conviene verificar la licencia original de `BAAI/bge-reranker-v2-m3` antes de despliegues comerciales.
- Modelo sin uso documentado: 0 descargas y 0 likes en el Hub; validacion externa inexistente.
- La cuantizacion int7 `[-63, 63]` es especifica del ecosistema Bombyx PoUW; fuera de el, el modelo se comporta como los pesos BF16 sin ventaja de cuantizacion.
- No se documentan garantias de recalibracion en otros conjuntos de datos o de mantenimiento del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/BombyxNetwork/BGE-Reranker-v2-M3-bombyx
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Articulos, papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.
