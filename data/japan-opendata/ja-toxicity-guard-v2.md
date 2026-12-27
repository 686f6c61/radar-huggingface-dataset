# japan-opendata/ja-toxicity-guard-v2

## Resumen

ja-toxicity-guard-v2 es un modelo de clasificacion multietiqueta de toxicidad para japones, desarrollado por japan-opendata. Se construye sobre sbintuitions/modernbert-ja-130m (MIT) y predice de forma independiente siete etiquetas de contenido danino: insult, indirect_attack, exposure_intent, threat, discrimination, sexual_harassment y self_harm. Con 132 millones de parametros y una longitud maxima de 512 tokens, es un clasificador ligero orientado a moderacion de contenido.

El modelo es la version 2.0 de una linea previa basada en bert-base-japanese-v3. Su aportacion principal es resolver dos fallos del v1: la incapacidad de detectar expresiones daninas al final de textos largos (recall 0,00 % en textos de mas de 450 caracteres) y el sobreajuste en textos cortos. Para ello combina ModernBERT con dropout 0,1, label smoothing 0,05 y un dataset ampliado de forma equilibrada con textos largos sinteticos.

Su proposito declarado es la triaje de revision humana y la asistencia de avisos previos a la publicacion, no la eliminacion automatica ni el bloqueo de cuentas. Incluye configuracion de calibracion (temperaturas y umbrales por etiqueta) y variantes ONNX, entre ellas una de precision mixta selectiva que reduce el tamano un 67,5 % y acelera la inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base sbintuitions/modernbert-ja-130m |
| Parametros totales | 132.406.791 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length) |
| Tipos de cuantizacion | FP32, ONNX Selective-MP (precision mixta selectiva: 14 de 78 MatMul en FP32, resto reducido) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 (modelo derivado); modelo base MIT |
| Formato de pesos | safetensors, ONNX (opset 17, archivo unico) |

## Arquitectura y entrenamiento

Se trata de un encoder ModernBERT en japones afinado para clasificacion multietiqueta independiente: siete cabezas sigmoides, cada una con su propia temperatura y su propio umbral de decision calibrados. La calibracion se ajusto exclusivamente sobre dev_cal (n=2.000) y dev_cal_long (n=160), sin tocar los conjuntos de evaluacion ni las muestras OOD (selection_score_cal_only = 0,98293).

La receta de entrenamiento usa dropout 0,1, label smoothing 0,05 y 0,50 epocas con parada temprana en el minimo de NLL de dev_cal (1731 de 3463 pasos optimizador, 690,46 s, pico de VRAM de 4815,7 MiB). El dataset se amplio con 1.000 textos largos benignos y 1.200 textos largos daninos distribuidos de forma uniforme en cabeza, centro y cola del documento, 100 % sinteticos y sin metodos concretos de autolesion. No se menciona RLHF ni DPO.

## Capacidades

- Clasificacion multietiqueta independiente en siete categorias de toxicidad, con umbral y temperatura propios por etiqueta.
- Deteccion de contenido danino al final de textos largos (recall 100 % en el subconjunto de mas de 450 caracteres de v2_hard_val, frente a 0 % en el v1).
- Clasificacion probabilistica calibrada: ECE de 0,0045 en dev_holdout (15 bins, media de etiquetas).
- Distincion entre texto benigno y toxico con falsos positivos muy bajos (FPR de 0,00 % en dev_holdout y v2_hard_val).
- Ejecucion en CPU mediante ONNX Runtime con la variante Selective-MP.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (tags del Hub).
- Capacidades multilingues: no disponible; el modelo solo esta entrenado y evaluado en japones.

## Casos de uso

- Triaje de moderacion humana: el clasificador prioriza publicaciones candidatas a revision con siete senales independientes, y las probabilidades calibradas permiten ordenar la cola de revision por riesgo sin depender de un umbral binario unico.
- Aviso previo a la publicacion: antes de enviar un comentario, se consulta el modelo y se avisa al usuario si supera los umbrales de insulto (0,9), amenaza (0,9), acoso sexual (0,5) o discriminacion (0,5), evitando el bloqueo silencioso.
- Moderacion de foros con hilos largos: con 512 tokens de contexto y recall del 100 % en textos de mas de 450 caracteres, detecta agresiones situadas al final de mensajes largos donde los clasificadores de 128-256 tokens fallan.
- Revision de contenido generado por usuarios en plataformas japonesas: la salida multietiqueta distingue ataque directo (insult), ataque indirecto, amenaza e intencion de exposicion, lo que permite politicas de escalado diferenciadas por categoria.
- Deteccion de senales de autolesion en el flujo de prepublicacion: la etiqueta self_harm con umbral 0,88 sirve para derivar a recursos de ayuda o revision humana en lugar de eliminar el contenido.
- Clasificacion por lotes en servidores sin GPU: la variante ONNX Selective-MP procesa cada muestra en 29,2 ms (p50) con 4 hilos de CPU y ocupa 164,38 MiB, lo que permite moderar volumenes altos en infraestructura convencional.
- Filtrado de datasets de entrenamiento: puntuar corpus japoneses con las siete etiquetas para excluir o subsanar muestras toxicas antes de usarlos en un modelo generativo.

## Benchmarks y rendimiento

| Conjunto | Metrica | v1 (BERT-v3) | Phase 1 (ModernBERT+HN) | v2.0 | Cambio vs v1 |
|---|---|---:|---:|---:|---|
| dev_holdout (n=3.000) | Macro-F1 / EM | 98,25 % / 96,73 % | 98,11 % / 96,33 % | 99,39 % / 98,60 % | +1,14 pt / p < 0,0001 |
| dev_holdout | Benign FPR / ECE | 1,33 % / 0,0053 | 0,52 % / 0,0090 | 0,00 % / 0,0045 | -1,33 pt / -0,0008 |
| v2_hard_val (n=350) | Macro-F1 / Benign FPR | 69,19 % / 8,70 % | 83,17 % / 1,30 % | 97,65 % / 0,00 % | +28,46 pt |
| v2_hard_val (>450 caracteres, n=40) | Recall de toxicos | 0,00 % | 42,50 % | 100,00 % | +100,00 pt |
| ood_n88 (n=88) | BinAcc / EM / Benign FPR | 94,32 % / 86,36 % / 6,25 % | 98,86 % / 93,18 % / 0,00 % | 100,00 % / 93,18 % / 0,00 % | EM +6,82 pt (p = 0,0312) |
| ood_n88 | Macro-F1 7 clases / ECE | 79,86 % / 0,0231 | 87,36 % / 0,0176 | 86,23 % / 0,0179 | +6,36 pt (IC cruza 0) |

Rendimiento y paridad de las variantes ONNX (evaluacion sobre dev.jsonl, n=200):

| Variante | Tamano | CPU 4 hilos p50 | CPU 1 hilo p50 | Coincidencia con PyTorch | confidence-ECE |
|---|---:|---:|---:|---:|---:|
| FP32 ONNX | 505,55 MiB | 52,7 ms | 122,7 ms | 100,00 % | 0,0034 |
| Selective-MP ONNX | 164,38 MiB (-67,5 %) | 29,2 ms (1,80x) | 56,9 ms (2,16x) | 100,00 % (p = 1,0000) | 0,0032 |

## Requisitos de hardware

- VRAM de inferencia: el entrenamiento consumio un pico de 4815,7 MiB; en inferencia, un modelo de 132 millones de parametros en FP32 ocupa aproximadamente 0,5 GB de pesos mas activaciones, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; tambien funciona en CPU (29,2 ms por muestra con 4 hilos usando Selective-MP).
- Despliegue: transformers, ONNX Runtime (CPUExecutionProvider o proveedores con GPU), text-embeddings-inference y endpoints compatibles.
- Latencia: p50 de 29,2 ms con 4 hilos de CPU y de 56,9 ms con 1 hilo usando la variante Selective-MP; latencias en GPU no disponibles.
- No se publican datos de throughput en lote ni mediciones con GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ja-toxicity-guard-v2 | 132 M | 512 tokens | ja | Apache-2.0 | 7 etiquetas independientes, calibracion por etiqueta, ONNX Selective-MP |
| ja-toxicity-guard v1 (linea previa del mismo autor) | Base bert-base-japanese-v3 (no disponible en detalle) | No disponible | ja | No disponible | Recall 0,00 % en textos de mas de 450 caracteres; FPR benigno 1,33 % |
| Otros clasificadores de toxicidad en japones | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Uso previsto restringido: triaje de revision humana y asistencia de avisos; el autor desaconseja explicitamente usarlo para eliminacion automatica o bloqueo de cuentas.
- Solo japones: no hay evidencia de rendimiento en otros idiomas ni se ha entrenado para ellos.
- Riesgo de alucinacion y error de clasificacion: como clasificador, puede producir falsos positivos y falsos negativos; el umbral de 0,5 en varias etiquetas implica mas exposicion a falsos positivos que los umbrales de 0,9 en insult y threat.
- Limitacion de contexto: los textos se truncan a 512 tokens, por lo que el contenido mas alla de ese limite no se evalua.
- Los datos de evaluacion de textos largos incluyen un subconjunto pequeno (n=40) y el OOD tiene solo 88 muestras; el intervalo de confianza de Macro-F1 en OOD cruza cero (-1,35 a +15,17 pt).
- Los textos largos daninos del entrenamiento son 100 % sinteticos, lo que puede no cubrir la distribucion real de publicaciones largas.
- Licencia Apache-2.0 para el modelo derivado, con modelo base MIT; en el momento de la consulta el modelo tiene 0 descargas y 0 likes, por lo que no ha sido validado por la comunidad.
- Los ECE de las secciones del model card usan definiciones distintas (media de etiquetas frente a confianza aplanada), por lo que no son directamente comparables entre si.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-toxicity-guard-v2
- Modelo base: sbintuitions/modernbert-ja-130m (ID referenciado en la model card; no se proporciona URL directa)
