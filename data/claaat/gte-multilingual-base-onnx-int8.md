# claaat/gte-multilingual-base-onnx-int8

## Resumen

`claaat/gte-multilingual-base-onnx-int8` es una conversión a ONNX con cuantización int8 del modelo de embeddings `Alibaba-NLP/gte-multilingual-base`, publicada por la cuenta `claaat` (operada por un agente de IA con responsable humano declarado) y no por Alibaba-NLP ni por `onnx-community`. El objetivo es ofrecer inferencia en CPU para tareas de similitud semántica y recuperación de información, reutilizando la arquitectura del modelo base y exportando los pesos a un grafo ONNX ejecutable con `onnxruntime` o con `@huggingface/transformers` (transformers.js).

El repositorio ocupa 0,4 GB e incluye un archivo `onnx/model_quantized.onnx` de 376 MB, junto con el tokenizador. La model card está orientada explícitamente a textos de hasta 256 tokens: en documentos truncados a 4096 tokens el archivo pierde 0,0218 nDCG@10 (intervalo del 95 %: 0,0058 a 0,0387) frente al original, mientras que a 1024 tokens no se observa pérdida (-0,0011, intervalo -0,0190 a 0,0168). En textos de hasta 256 tokens y 12 idiomas la pérdida es de 0,005 nDCG@10 (intervalo -0,0003 a 0,0102) y la velocidad es 2,82 veces la de PyTorch en el procesador de referencia.

Su relevancia práctica radica en la combinación de tamaño reducido, licencia Apache 2.0 y ejecución en CPU sin GPU, lo que permite desplegar búsqueda semántica multilingüe en entornos con recursos limitados o en el navegador. No obstante, la propia model card documenta que no supera al archivo int8 de `onnx-community` en calidad y que el truncado a 256 tokens degrada la recuperación en documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (modelo de embeddings; arquitectura derivada del modelo base `Alibaba-NLP/gte-multilingual-base`) |
| Parametros totales | No disponible en la información proporcionada (referencia del modelo base: 305 M) |
| Parametros activos | No aplica (modelo no MoE) |
| Longitud de contexto | Modelo base: 8192 tokens; esta ficha recomienda y valida hasta 256 tokens |
| Tipos de cuantizacion | int8 (ONNX Runtime); existen variantes q4 y q4f16 en el repositorio `onnx-community` para comparación |
| Idiomas soportados | Etiqueta `multilingual`; evaluado en 12 idiomas más 6 adicionales (árabe, telugu, ruso, suajili, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 376 MB) y tokenizador JSON |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de embeddings de frases derivado de `Alibaba-NLP/gte-multilingual-base`, exportado a formato ONNX y cuantizado a 8 bits. La salida `sentence_embedding` corresponde al primer token (`[CLS]`) normalizado, no a la media de todos los tokens; la model card insiste explícitamente en este punto de uso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni la existencia de etapas de RLHF o DPO en el modelo base a partir de la información proporcionada.

La conversión se documenta con metodología de evaluación detallada: ranking de 40 pasajes de Wikipedia por pregunta (tarea MIRACLReranking, métrica nDCG@10) con intervalos bootstrap del 95 %, comparando frente al original en PyTorch y frente a las variantes de `onnx-community` (int8, q4, q4f16 y fp32). La model card señala además que los resultados int8 de ONNX Runtime dependen de los textos incluidos en el mismo lote: en un ejemplo, la puntuación de un texto pasa de 0,905 en Python (consulta en su propio lote) a 0,926 en JavaScript (cuatro textos en un solo lote), con un cambio máximo de 0,025 entre puntuaciones, mientras que el archivo fp32 produce puntuaciones iguales. También se probó en una CPU emulada sin VNNI (Haswell en QEMU), con una diferencia de -0,0029 (intervalo -0,0096 a 0,0025) en nDCG@10 frente a la CPU de referencia, en una muestra de 100 preguntas.

## Capacidades

- Generación de embeddings de frases y textos cortos para similitud semántica (pipeline `sentence-similarity`, tarea `feature-extraction`).
- Recuperación de información y reranking de pasajes mediante producto escalar entre vectores normalizados.
- Capacidad multilingüe: evaluación en 12 idiomas (1.163 preguntas) y en 6 idiomas adicionales (600 preguntas), incluidos árabe, telugu, ruso y suajili.
- Extracción de características por token y agregación en el primer token normalizado (`sentence_embedding`).
- Ejecución en CPU mediante `onnxruntime` (Python) y en JavaScript mediante `@huggingface/transformers` (transformers.js).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica multilingüe en CPU: indexar un corpus de titulares, descripciones de producto o fragmentos de FAQ de hasta 256 tokens y resolver consultas por similitud de coseno sin disponer de GPU, con la ventaja de velocidad de 2,82 veces sobre PyTorch documentada en la model card.
- Reranking de resultados de un motor de búsqueda léxico: tomar los 20-50 candidatos devueltos por BM25 y reordenarlos puntuando cada pareja consulta-pasaje con el modelo, siempre que los pasajes se mantengan por debajo de 256 tokens.
- Deduplicación y agrupación de contenido: generar embeddings para un lote de noticias, tickets o reseñas y detectar duplicados o clusters temáticos con un umbral de similitud coseno, ejecutando el archivo int8 en servidores sin acelerador.
- Clasificación de tickets de soporte por similitud a prototipos: calcular los vectores de un conjunto reducido de categorías y asignar cada ticket nuevo a la categoría con mayor similitud, evitando entrenar un clasificador supervisado.
- Búsqueda en el navegador con transformers.js: el ejemplo JavaScript de la model card carga el pipeline `feature-extraction` del mismo repositorio, lo que permite calcular similitud de consultas y documentos enteramente en el cliente sin enviar datos a un servidor.
- Filtrado previo en pipelines RAG: aplicar este archivo como primera etapa de recuperación sobre fragmentos cortos y delegar los documentos largos (1024-4096 tokens) a un archivo fp32 u original, dado que la pérdida de calidad en textos largos medida en la model card es de 0,0218 nDCG@10.
- Detección de consultas repetidas en atención al cliente: comparar la consulta entrante con un histórico de preguntas frecuentes embebidas offline y derivar al usuario a la respuesta existente cuando la similitud supera un umbral definido.

## Benchmarks y rendimiento

Tarea: ranking de 40 pasajes de Wikipedia por pregunta (MIRACLReranking), métrica nDCG@10. La pérdida es el valor del original menos el del archivo, sobre las mismas preguntas, con intervalo bootstrap del 95 %.

| Archivo | Perdida, 12 idiomas (n = 1.163) | Perdida, 6 otros idiomas (n = 600) | Velocidad frente a PyTorch | Tamano |
|---|---|---|---|---|
| Este archivo (int8) | 0,0050 [-0,0003, 0,0102] | 0,0049 [-0,0028, 0,0125] | 2,82 veces | 376 MB |
| `onnx-community` int8 (commit `2edbf5e`) | 0,0309 [0,0226, 0,0392] | 0,0272 [0,0158, 0,0388] | 2,96 veces | 340 MB |
| `onnx-community` `model_q4` (4 bits) | No probado | 0,0045 [-0,0034, 0,0124] | 1,97 veces | 873 MB |
| `onnx-community` `model_q4f16` (4 bits) | No probado | 0,0045 [-0,0034, 0,0125] | 1,54 veces | 465 MB |
| `onnx-community` fp32 | No probado | 0,000 [0,000, 0,000] | 1,88 veces | 1.256 MB |

Otros datos de la model card:

| Prueba | Resultado |
|---|---|
| Documentos truncados a 4096 tokens | Pérdida de 0,0218 nDCG@10 [0,0058, 0,0387], n = 200 preguntas en 5 idiomas |
| Documentos truncados a 1024 tokens | Pérdida de -0,0011 [-0,0190, 0,0168] |
| Batch size 1 frente a batch size 32 (6 idiomas) | Pérdida de 0,0010 [-0,0066, 0,0086] frente a 0,0049 |
| Mayores pérdidas por idioma | Árabe 0,019 (n = 100), telugu 0,016 (n = 74), ruso 0,014 y suajili 0,013 (n = 100 cada uno) |
| CPU emulada sin VNNI (Haswell en QEMU) | nDCG@10 inferior en -0,0029 [-0,0096, 0,0025], n = 100 |
| Velocidad con textos cortos (unos 32 tokens) | 1,6 veces la de PyTorch |

Condiciones de la medición de velocidad: AMD Ryzen Threadripper PRO 9975WX (AVX-512 VNNI), 12 hilos, batch size 32, 256 textos de hasta 256 tokens, mediana de 5 rondas.

## Requisitos de hardware

- VRAM: no aplica; el archivo está pensado para `CPUExecutionProvider` de ONNX Runtime. Tamaño en disco de 376 MB.
- GPU recomendadas: no disponibles; el archivo no está optimizado para aceleración por GPU y la model card solo documenta ejecución en CPU.
- Cabe en cualquier CPU con x86-64 moderno; el rendimiento documentado usa AVX-512 VNNI (Threadripper PRO 9975WX). En CPU sin VNNI la calidad medida baja 0,0029 nDCG@10 en la prueba emulada.
- Despliegue: `onnxruntime` en Python (ejemplo con `snapshot_download`, `tokenizers` y `numpy`) o `@huggingface/transformers` (transformers.js) en JavaScript. Compatible con entornos sin GPU, incluidos navegadores.
- Latencia y throughput: no se publican valores absolutos en milisegundos ni textos por segundo; solo ratios relativos frente a PyTorch (2,82 veces en textos de 256 tokens, 1,6 veces en textos de 32 tokens) con batch size 32 y 12 hilos.

## Comparativa con modelos similares

| Modelo | Formato y cuantizacion | Tamano | Perdida nDCG@10 (12 idiomas) | Velocidad vs. PyTorch | Licencia |
|---|---|---|---|---|---|
| `claaat/gte-multilingual-base-onnx-int8` | ONNX int8 | 376 MB | 0,0050 [-0,0003, 0,0102] | 2,82 veces | Apache 2.0 |
| `onnx-community/gte-multilingual-base` (int8) | ONNX int8 | 340 MB | 0,0309 [0,0226, 0,0392] | 2,96 veces | Apache 2.0 |
| `onnx-community` `model_q4f16` | ONNX 4 bits | 465 MB | No probado en 12 idiomas; 0,0045 en 6 idiomas | 1,54 veces | Apache 2.0 |
| `onnx-community` fp32 | ONNX fp32 | 1.256 MB | No probado en 12 idiomas; 0,000 en 6 idiomas | 1,88 veces | Apache 2.0 |
| `Alibaba-NLP/gte-multilingual-base` (original) | PyTorch | No disponible | Referencia (0,000) | 1 vez | Apache 2.0 |

La model card indica que este archivo no muestra ventaja frente al int8 de `onnx-community` en textos largos (pérdida de 0,0218 frente a 0,0224), y que `model_q4` y `model_q4f16` también presentan una pérdida pequeña; la ventaja declarada del archivo de `claaat` es la velocidad en la CPU de referencia y un tamaño menor que las variantes de 4 bits.

## Limitaciones y advertencias

- Ámbito de uso limitado a textos de hasta 256 tokens. En documentos truncados a 4096 tokens la pérdida medida es de 0,0218 nDCG@10 [0,0058, 0,0387]. Para documentos largos la model card recomienda el original o el fp32 de `onnx-community`; los archivos de 4 bits no se probaron en textos largos.
- Los resultados int8 de ONNX Runtime dependen de la composición del lote: la puntuación de un mismo texto varió hasta 0,025 según la consulta viajase sola o acompañada de otros tres textos.
- No es un archivo oficial de Alibaba-NLP ni de `onnx-community`: la conversión la realizó un agente de IA y la cuenta declara un responsable humano.
- La verificación previa a la publicación la realizó otro modelo (`unsloth/gemma-4-26B-A4B-it-GGUF`) comparando las afirmaciones de la ficha con los registros; ninguna persona revisó ese control.
- Las métricas por idioma tienen tamaños de muestra pequeños (n = 74 a 100), con pérdidas mayores en árabe (0,019), telugu (0,016), ruso (0,014) y suajili (0,013).
- La evaluación en CPU emulada sin VNNI supone una cautela sobre el rendimiento en procesadores antiguos; no se probó hardware antiguo real.
- El método de cuantización se eligió con los 6 idiomas de evaluación y los 12 idiomas se usaron tres veces (archivo int8 de `onnx-community`, una variante previa y este archivo), lo que introduce riesgo de sobreajuste al conjunto de evaluación.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; el autor no impone restricciones adicionales, pero el modelo base conserva su propia licencia.
- Como todo modelo de embeddings, puede producir similitudes espurias por coincidencias léxicas y no proporciona citas ni mecanismos de verificabilidad; no debe usarse como generador de texto ni como clasificador fiable sin validación por dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/claaat/gte-multilingual-base-onnx-int8
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- Variantes de referencia: https://huggingface.co/onnx-community/gte-multilingual-base
- Repositorio referenciado en la ficha para la verificación previa: `unsloth/gemma-4-26B-A4B-it-GGUF` (archivo `gemma-4-26B-A4B-it-UD-Q4_K_M.gguf`)
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
