# mahiyama/sae-splade-ja-30m-onnx

## Resumen

sae-splade-ja-30m-onnx es la exportación a formato ONNX del codificador de consultas (encode_query) del modelo japonés de recuperación dispersa aprendida mahiyama/sae-splade-ja-30m, desarrollado por el usuario mahiyama. Está pensado para codificar consultas en CPU de forma rápida dentro de arquitecturas de recuperación de información de dos torres, donde las consultas se codifican con este modelo ligero y los documentos se codifican con el modelo mayor sae-splade-ja-310m.

El modelo proyecta el texto a un espacio de características disperso de 65.536 dimensiones, del cual solo se devuelven las 40 dimensiones con mayor valor (pares índice/valor). Esta representación dispersa permite indexación invertida clásica y puntuación por producto escalar, combinando la eficiencia de BM25 con la semántica de un codificador neuronal de tipo ModernBERT.

Es relevante porque ofrece una latencia de codificación de consulta de aproximadamente 2 ms por consulta en CPU de un solo hilo, con una pérdida de precisión nula respecto a la versión PyTorch fp32 y de 0,18 puntos de nDCG@10 en la variante INT8, lo que lo hace viable para despliegues de búsqueda a gran escala sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ModernBERT con pooling SAETopKPooling (recuperación dispersa aprendida, estilo SPLADE) |
| Parametros totales | no disponible (modelo base de 30m; recuento exacto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en evaluación se truncan consultas a 256 tokens y documentos a 1.024) |
| Tipos de cuantizacion | fp32 (model.onnx) e INT8 dinámica en las matmuls del Transformer (model_int8.onnx); la capa de salida de 65.536 × 256 permanece en fp32 |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.onnx, model_int8.onnx) más tokenizer.json y tokenizer_config.json |

## Arquitectura y entrenamiento

El modelo es un codificador Transformer de tipo ModernBERT de aproximadamente 30 millones de parámetros que se entrena para producir vectores dispersos de recuperación. La salida pasa por una capa de proyección de 65.536 dimensiones y por un mecanismo de pooling SAETopKPooling que selecciona las 40 dimensiones de mayor valor. El espacio de características de 65.536 dimensiones es compartido con sae-splade-ja-310m, de modo que las consultas codificadas por este modelo son directamente comparables con los documentos codificados por el modelo grande.

La exportación ONNX replica exactamente el cálculo de encode_query (Transformer y SAETopKPooling) hasta el top-40 en un único grafo mediante torch.onnx.export con el exportador dynamo. La cuantización INT8 se aplicó con quantize_dynamic de ONNX Runtime; se decidió no cuantizar la capa de salida porque degradaba la coincidencia del conjunto top-40 respecto a PyTorch (Jaccard mediana de 0,86). No se dispone de detalles sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Codificación de consultas en japonés a vectores dispersos de 65.536 dimensiones con un máximo de 40 dimensiones no nulas.
- Salida en formato de pares índice/valor (int64 y float32) lista para indexación invertida.
- Recuperación de información de dos torres: consultas con este modelo y documentos con sae-splade-ja-310m.
- Puntuación por producto escalar entre consulta y documento, compatible con motores de búsqueda dispersa.
- Inferencia rápida en CPU mediante ONNX Runtime con proveedor CPUExecutionProvider.
- No incluye codificación de documentos (encode_document); esa función corresponde al modelo de 310m.
- Capacidad multilingüe limitada al japonés.
- No dispone de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Búsqueda empresarial en japonés: desplegar un motor de recuperación de dos torres donde las consultas se codifican con este ONNX en CPU y los documentos con sae-splade-ja-310m, obteniendo latencias de ~2 ms por consulta y puntuación por producto escalar sobre índice invertido.
- Atención al cliente con FAQ: indexar artículos de ayuda en japonés con el modelo de documentos y resolver consultas de usuarios en tiempo real con este codificador ligero, sin necesidad de GPU en el lado de consulta.
- Búsqueda en aplicaciones móviles o de escritorio: al ejecutarse en CPU con 215 MB (fp32) o 184 MB (INT8), cabe en entornos con recursos limitados y evita dependencias de aceleradores.
- Filtrado previo en pipelines RAG: usar la recuperación dispersa como primera etapa de recuperación sobre un corpus japonés y reordenar después con un cross-encoder, aprovechando el bajo coste por consulta.
- Servicios de búsqueda con alto QPS: la latencia de 1,92 ms con 4 hilos y el tamaño reducido permiten escalar horizontalmente en contenedores CPU sin GPUs.
- Investigación en recuperación dispersa: servir como línea base ligera y reproducible para comparar estrategias de indexación o cuantización en tareas JMTEB.
- Búsqueda interna en documentación técnica japonesa: indexar manuales y notas con el modelo de 310m y consultar con este modelo para obtener coincidencias léxico-semánticas sobre términos especializados.

## Benchmarks y rendimiento

Evaluación sobre las 11 tareas de recuperación de NanoJMTEB-v2 (200 consultas por tarea), consultas truncadas a 256 tokens y documentos a 1.024, con documentos representados por las 400 dimensiones principales de sae-splade-ja-310m:

| Codificador de consulta | nDCG@10 medio | Diferencia vs PyTorch | Coincidencia del top-40 (Jaccard mediana) |
|---|---:|---:|---:|
| sae-splade-ja-30m (PyTorch, fp32) | 77,43 | — | — |
| model.onnx | 77,43 | 0,00 | 1,000 |
| model_int8.onnx | 77,25 | -0,18 | 0,951 |

Latencia de codificación de una consulta en CPU (mediana / percentil 90, sin tokenización de ~0,05 ms), medida con ONNX Runtime 1.31.1 en un Mac mini (Apple M6) sobre 500 consultas de JMTEB v2 lite (29,7 tokens de media):

| Codificador | Tamano | 1 hilo | 4 hilos |
|---|---:|---:|---:|
| model.onnx | 215 MB | 2,46 / 5,23 ms | 2,20 / 4,36 ms |
| model_int8.onnx | 184 MB | 2,27 / 5,08 ms | 1,92 / 4,02 ms |
| sae-splade-ja-310m (lado consulta, ONNX fp32) | 1.463 MB | 15,18 / 32,00 ms | 17,19 / 31,58 ms |
| sae-splade-ja-310m (lado consulta, base INT8) | 755 MB | 9,93 / 23,72 ms | 9,43 / 19,38 ms |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- RAM: suficiente con unos pocos cientos de MB para cargar el grafo ONNX (215 MB fp32, 184 MB INT8).
- GPU: no necesaria; puede ejecutarse con proveedores de ONNX Runtime en GPU, pero la model card no documenta ese escenario.
- Cabe en cualquier equipo de consumo, incluidos portátiles y dispositivos de gama baja.
- Despliegue: ONNX Runtime (CPUExecutionProvider); el modelo de documentos asociado se sirve con sentence-transformers mediante SparseEncoder y trust_remote_code.
- Latencia: 2,46 ms mediana con 1 hilo y 2,20 ms con 4 hilos en fp32; 2,27 ms y 1,92 ms respectivamente en INT8, sobre Apple M6.
- Throughput: no documentado explícitamente; con ~2 ms por consulta en un solo hilo se pueden procesar del orden de 500 consultas por segundo y núcleo en condiciones ideales, aunque la cifra real dependerá del hardware y del batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (NanoJMTEB-v2) | Licencia | Formato |
|---|---|---|---|---|---|
| sae-splade-ja-30m-onnx (este) | ~30m (no confirmado) | no disponible | 77,43 (fp32) / 77,25 (INT8) | MIT | ONNX |
| sae-splade-ja-30m (PyTorch) | ~30m (no confirmado) | no disponible | 77,43 | MIT | safetensors (no confirmado) |
| sae-splade-ja-310m (lado consulta) | ~310m | no disponible | no disponible en esta ficha | MIT | ONNX y PyTorch |

No se dispone de datos de otros modelos comparables de recuperación dispersa en japonés en la información proporcionada.

## Limitaciones y advertencias

- Solo codifica consultas; requiere sae-splade-ja-310m para codificar documentos y debe usarse en ese emparejamiento para mantener la coherencia del espacio de características.
- Entrenado exclusivamente para japonés; el rendimiento en otros idiomas no está garantizado.
- La salida se limita a las 40 dimensiones principales; consultas con menos dimensiones no nulas rellenan con valores 0 e índices sin significado.
- La cuantización INT8 de la capa de salida degrada la coincidencia top-40 (Jaccard 0,86) y por eso no se aplicó; no se recomienda cuantizarla sin validación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de recuperaciones irrelevantes en dominios muy alejados del entrenamiento.
- Sesgos: no documentados en la información disponible.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento no detallados.
- Los resultados de nDCG dependen de la configuración de evaluación (truncado a 256/1.024 tokens y top-400 dimensiones de documento); variaciones en esa configuración pueden alterar las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/sae-splade-ja-30m-onnx
- Modelo base: https://huggingface.co/mahiyama/sae-splade-ja-30m
- Modelo de documentos: https://huggingface.co/mahiyama/sae-splade-ja-310m
- README en japonés: https://huggingface.co/mahiyama/sae-splade-ja-30m-onnx/blob/main/README_ja.md
- Dataset de evaluación NanoJMTEB-v2: https://huggingface.co/datasets/hakari-bench/NanoJMTEB-v2
