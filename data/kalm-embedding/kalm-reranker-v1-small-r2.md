# KaLM-Embedding/KaLM-Reranker-V1-Small-R2

## Resumen

KaLM-Reranker-V1-Small-R2 es un modelo de reranking (text-ranking) desarrollado por el equipo KaLM-Embedding, pensado para reordenar documentos candidatos en pipelines de recuperacion de informacion y RAG. Se construye sobre google/t5gemma-2-1b-1b, un transformer encoder-decoder de tipo T5Gemma 2, y emplea una arquitectura propia denominada FBNL (fast but not late interaction) que comprime las representaciones de los documentos para reducir el coste de inferencia sin renunciar a la calidad del ranking. Con 2.115.977.456 parametros totales y licencia Apache 2.0, se posiciona como una alternativa de tamano medio dentro de la familia KaLM-Reranker-V1 (Nano, Small y Large).

La version R2 es una revision sustancial del checkpoint original: mantiene la misma interfaz de inferencia, pero introduce una receta de entrenamiento en tres etapas (SFT, destilacion con etiquetas suaves y model soup) que amplia el rango validado de compresion Matryoshka de 1x-32x a 1x-128x y mejora el rendimiento multilingue de forma notable. Segun la model card, en el ratio de compresion por defecto de 4x el modelo Small-R2 alcanza 61,07 de nDCG@10 medio en BEIR y 74,06 en MIRACL, con una mejora de +7,17 puntos en MIRACL respecto a la version anterior.

Su relevancia actual radica en que permite escalar el computo en tiempo de prueba: un mismo checkpoint puede usarse con representaciones muy comprimidas para filtrar candidatos de forma barata y, despues, gastar mas computo solo en los mas prometedores. Esto encaja con las necesidades de sistemas RAG en produccion, donde el reranking suele ser el cuello de botella de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5Gemma 2) con interaccion FBNL y pooling Matryoshka (MEP) |
| Parametros totales | 2.115.977.456 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (evaluado en los 18 idiomas de MIRACL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/t5gemma-2-1b-1b, un encoder-decoder de la familia T5Gemma 2, y lo adapta a la tarea de reranking mediante la arquitectura FBNL (fast but not late interaction). A diferencia de los rerankers de interaccion tardia tipo ColBERT, FBNL comprime las representaciones de los documentos y calcula la puntuacion de relevancia sobre esas representaciones comprimidas, lo que reduce el coste computacional. El pooling Matryoshka (MEP) permite truncar las representaciones a distintos ratios de compresion (de 1x a 128x) manteniendo una calidad degradada de forma controlada.

El entrenamiento de la version R2 sigue tres etapas: primero un ajuste supervisado (SFT) de alta calidad; despues una destilacion con etiquetas suaves que genera dos checkpoints intermedios con configuraciones r64-a32 y r96-a48; y finalmente un model soup que combina ambos checkpoints para producir el modelo final. Los datos de entrenamiento provienen de los conjuntos KaLM-reranker-training-data, KaLM-embedding-finetuning-data y Shitao/bge-m3-data. La model card indica que en el ratio de compresion de 128x los tres tamanos conservan al menos el 92% de su nDCG@10 medio a 2x en BEIR y MIRACL.

## Capacidades

- Reranking de documentos para recuperacion de informacion: asigna una puntuacion de relevancia a pares consulta-documento.
- Compresion Matryoshka ajustable de 1x a 128x, lo que permite intercambiar calidad por latencia en tiempo de inferencia.
- Cascada coarse-to-fine: filtrar candidatos con representaciones muy comprimidas y rerankear solo los mejores con menos compresion.
- Multilingue: evaluado en los 18 idiomas de MIRACL, con mejoras sustanciales respecto a la version anterior.
- Multidominio: evaluado en BEIR, con mejora en los tres tamanos de la familia.
- Integracion con sentence-transformers y transformers (pipeline text-ranking).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un reranker, no un generador de proposito general).
- Capacidades especiales: etiquetas think no disponibles; no se documenta modo de razonamiento ni vision.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial densa o lexica, el modelo reordena los candidatos con una puntuacion supervisada, mejorando la precision del contexto que se pasa al generador.
- Filtrado barato de candidatos a gran escala: usando el ratio de compresion alto (por ejemplo 32x o 64x) se pueden descartar documentos irrelevantes con poco computo antes de un reranking mas preciso.
- Cascada coarse-to-fine en produccion: combinar una pasada a 128x para todos los candidatos con una segunda pasada a 4x solo sobre el top-k, reduciendo la latencia media del sistema.
- Busqueda multilingue: al cubrir los 18 idiomas de MIRACL, sirve para reordenar resultados en sistemas de busqueda con usuarios en varios idiomas sin desplegar un reranker por idioma.
- Busqueda empresarial multidominio: su evaluacion en BEIR lo hace adecuado para reordenar resultados en corpus heterogeneos (documentacion tecnica, articulos, soporte).
- Ajuste fino sobre dominios verticales: al estar bajo Apache 2.0 y construirse sobre T5Gemma 2, se puede afinar con datos propios de un dominio concreto (legal, medico, financiero) sin restricciones de licencia.
- Evaluacion de calidad de recuperacion: usar el modelo como juez de relevancia para construir conjuntos de evaluacion y comparar sistemas de retrieval.

## Benchmarks y rendimiento

Resultados de la model card para KaLM-Reranker-V1-Small-R2 con ratio de compresion por defecto r=4:

| Benchmark | KaLM-Reranker-V1-Small | KaLM-Reranker-V1-Small-R2 | Delta |
|---|---:|---:|---:|
| BEIR (nDCG@10 medio) | 60,01 | 61,07 | +1,06 |
| MIRACL (nDCG@10 medio) | 66,89 | 74,06 | +7,17 |

Robustez a la compresion en BEIR (nDCG@10 medio) para la familia R2, segun la model card:

| Modelo | 2x | 4x | 8x | 16x | 32x | 64x | 128x |
|---|---:|---:|---:|---:|---:|---:|---:|
| KaLM-Reranker-V1-Nano | 57,69 | 57,41 | 56,46 | 55,19 | 52,88 | no disponible | no disponible |
| KaLM-Reranker-V1-Small-R2 | no disponible | 61,07 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card afirma que, incluso a 128x, los tres tamanos conservan al menos el 92% de su nDCG@10 medio a 2x en BEIR y MIRACL, pero la tabla completa por tamano no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4,2 GB solo para pesos (2,12 mil millones de parametros), mas memoria para activaciones y el corpus a rerankear.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2,1 GB; en 4 bits, alrededor de 1,1 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para alto throughput en produccion; RTX 4090, RTX 3090 o L40S para despliegues de menor volumen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: sentence-transformers y transformers (compatibilidad declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. La compresion Matryoshka permite reducirlos, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR (nDCG@10) | MIRACL (nDCG@10) | Licencia |
|---|---|---:|---:|---:|---|
| KaLM-Reranker-V1-Small-R2 | 2,12 B | no disponible | 61,07 (r=4) | 74,06 (r=4) | Apache 2.0 |
| KaLM-Reranker-V1-Nano-R2 | no disponible | no disponible | 58,54 (r=4) | 71,11 (r=4) | Apache 2.0 |
| KaLM-Reranker-V1-Large-R2 | no disponible | no disponible | 63,53 (r=4) | 74,92 (r=4) | Apache 2.0 |
| KaLM-Reranker-V1-Small (version anterior) | no disponible | no disponible | 60,01 (r=4) | 66,89 (r=4) | Apache 2.0 |

No se dispone de datos en la informacion proporcionada para comparar con rerankers de otros autores (por ejemplo, bge-reranker o Cohere Rerank).

## Limitaciones y advertencias

- Es un modelo de reranking, no un generador: no debe usarse para generar texto, codigo ni respuestas.
- Riesgo de sesgo inherido de los datos de entrenamiento (KaLM-reranker-training-data, KaLM-embedding-finetuning-data y Shitao/bge-m3-data), no cuantificado en la informacion disponible.
- Riesgo de alucinacion en el sentido de puntuaciones de relevancia poco calibradas en dominios alejados de los datos de entrenamiento.
- La longitud de contexto no esta documentada; documentos muy largos pueden requerir truncado o troceado.
- El rendimiento multilingue esta validado en los 18 idiomas de MIRACL, pero no se garantiza para idiomas fuera de esa lista.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/t5gemma-2-1b-1b, que puede tener terminos adicionales.
- Las cifras de benchmarks provienen de la model card del autor y no han sido verificadas de forma independiente.
- El uso de ratios de compresion muy altos (64x o 128x) degrada la calidad; la model card solo garantiza que se conserva al menos el 92% del nDCG@10 a 2x.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Small-R2
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Coleccion KaLM-Reranker: https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker-and-jev
- Paper (arXiv 2606.22807): https://arxiv.org/abs/2606.22807
- Paper adicional (arXiv 2506.20923): https://arxiv.org/abs/2506.20923
- Paper adicional (arXiv 2501.01028): https://arxiv.org/abs/2501.01028
- Codigo en GitHub: https://github.com/HITsz-TMG/Lychee-Reranker
- Playground en Replicate: https://replicate.com/itsukifujii/kalm-reranker-v1-small-r2
- Checkpoint Stage 1: https://huggingface.co/Yuki131/KaLM-Reranker-V1-Small-R2-Stage1
- Checkpoint Stage 2 (r64-a32): https://huggingface.co/Yuki131/KaLM-Reranker-V1-Small-R2-Stage2-r64-a32
- Checkpoint Stage 2 (r96-a48): https://huggingface.co/Yuki131/KaLM-Reranker-V1-Small-R2-Stage2-r96-a48
- Modelo Nano-R2: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano-R2
- Modelo Large-R2: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large-R2
