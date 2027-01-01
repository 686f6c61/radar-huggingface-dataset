# claaat/gte-reranker-modernbert-base-onnx-int8

## Resumen

El modelo `claaat/gte-reranker-modernbert-base-onnx-int8` es una versión cuantizada a int8 en formato ONNX del reranker cross-encoder `Alibaba-NLP/gte-reranker-modernbert-base`, publicado por el usuario claaat el 29 de diciembre de 2026. Está pensado para reordenar resultados de búsqueda en inglés: recibe una pregunta y una lista de textos candidatos y devuelve las puntuaciones de relevancia para colocarlos en el orden más útil. Su ámbito natural es el segundo paso de un pipeline RAG (recuperación y generación aumentada), donde un retriever get rápido recupera candidatos y este modelo los refina.

La relevancia práctica del modelo es el equilibrio entre tamaño (164 MB frentet a 598 MB del original en PyTorch), velocidad (1,4 s frente a 3,3 s para reordenar 30 párrafos en un CPU de 12 hilos) y calidad (conserva el 99,5 % del nDCG@10 original según la evaluación del autor). Se distribuye bajo licencia Apache 2.0, se ejecuta tanto con ONNX Runtime en Python como con transformers.js en JavaScript/Node.js y no necesita código remoto.

Su arquitectura subyacente es ModernBERT, un encoder transformer con sustituciones de atención por FlashAttention y longitudes de contexto extendidas, adaptado como cross-encoder clasificando pares (pregunta, documento). El modelo está pensado para CPU sin GPU, lo que lo convierte en una opción realista para despliegues en servidores modestos o en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo cross-encoder (ModernBERT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (en la tokenización de pares pregunta+texto) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX; también disponible like repo en transformers.js |
| Pipeline | text-ranking |
| Tamaño del repo | 0,2 GB (fichero cuantizado de 164 MB) |
| Modelo base | Alibaba-NLP/gte-reranker-modernbert-base |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre la arquitectura ModernBERT, un transformer encoder que sustituye la atención estándar por atención lineal con FlashAttention, elimina el sesgo de las capas lineales y emplea un paradigma de entrenamiento distinto al de los encoders clásicos de la familia BERT. Al recibir un par (pregunta, documento) y emitir un único logit de relevancia, optimiza una clasificación binaria de pertinencia. La cuantización a int8 se aplica sobre los pesos del encoder, manteniendo las operaciones de atención y normalización en precisión razonable para reducir el consumo de memoria y el tiempo de inferencia en CPU.

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (los rerankers habitualmente no emplean RLHF, pero no está confirmado). El modelo original de Alibaba-NLP apunta a un paper arXiv (2407.19669) donde se describe el entrenamiento; según la model card, ese paper incluye HotpotQA en el conjunto de entrenamiento, lo que infla las cifras de evaluación con ese benchmark. La innovación técnica principal de esta versión es la conversión a ONNX int8, que reduce el tamaño a un 27 % del original y acelera la inferencia entre 2,1 y 2,5 veces en CPU con 12 hilos de un AMD Threadripper PRO 9975WX.

## Capacidades

- Ranking de relevancia de pares (pregunta, texto): asigna puntuaciones continuas y ordena candidatos por pertinencia.
- Cross-encoder: lee pregunta y documento conjuntamente, lo que permite modelar interacciones finas entre ambos (a cambio, no está pensado como primer recuperador).
- Ejecución en CPU sin dependencias de GPU ni PyTorch: uso con `onnxruntime` en Python o con `@huggingface/transformers` en JavaScript.
- Truncado y manejo explícito a 512 tokens (pregunta + hasta 509 tokens del documento + marcas especiales).
- Soporte de batching mediante tokenización de pares en bloque.
- No dispone de tool calling ni de funcionalidades de agente; es un clasificador puro de pares.
- Un único idioma (inglés), documentado explícitamente.

## Casos de uso

- **Re-ranking en pipelines RAG en producción**: tras recuperar, por ejemplo, 20-50 párrafos con BM25 o un bi-encoder, esta versión ONNX int8 reordena los candidatos en 1,4 s por 30 párrafos en un CPU de 12 hilos, sin necesidad de GPU. Es el caso de uso documentado en la model card.
- **Chatbots que responden sobre documentación interna**: la ventana de 512 tokens cubre párrafos típicos de manuales y tickets; el cross-encoder prioriza los documentos que responden realmente a la pregunta del usuario.
- **Búsqueda en servidores sin GPU**: el modelo de 164 MB cabe en cualquier servidor o incluso en un contenedor pequeño; el despliegue con ONNX Runtime no requiere PyTorch instalado.
- **Inferencia en el navegador o en Node.js**: la variante transformers.js con `dtype: "q8"` permite ejecutar el reranker completamente en cliente sin enviar la consulta ni los documentos a un backend, útil para aplicaciones con requisitos de privacidad.
- **Reranking de resultados de buscadores internos de conocimiento**: el modelo puntúa y ordena artículos de una wiki o base de conocimiento con baja latencia al operar sobre volúmenes moderados de texto.
- **Evaluación offline de calidad de recuperación**: los scripts Python y JavaScript de la model card permiten montar con pocas líneas un evaluador de reranking reproducible para comparar configuraciones.

## Benchmarks y rendimiento

Evaluación proporcionada por el autor sobre 1.000 preguntas en inglés de HotpotQA (partición de validación), ordenando 30 párrafos provenientes de una búsqueda por palabras en cada pregunta; los párrafos tienen unos 90 palabras. Métrica: nDCG@10 (1 significa que todos los párrafos correctos quedan arriba).

| Modelo | Tamaño | nDCG@10 | Calidad conservada | Tiempo (30 párrafos) |
|---|---|---|---|---|
| Este modelo (int8 ONNX) | 164 MB | 0,885 | 99,5 % | 1,4 s |
| Original (PyTorch) | 598 MB | 0,890 | 100 % | 3,3 s |
| `model_uint8.onnx` del repo original | 151 MB | 0,865 | 97,2 % | 1,5 s |

- Frente al `uint8` del repo original: este modelo es 1,17 veces más rápido en textos cortos, 1,14 veces en párrafos y 1,11 veces en textos largos.
- En el ejemplo de la model card, la puntuación más alta de un párrafo pertinente es aproximadamente 2,96, frente a 1,22-1,47 para párrafos irrelevantes; las puntuaciones solo son comparables dentro de la misma pregunta.
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no requiere GPU; el modelo pesa 164 MB en int8 y puede ejecutarse íntegramente en CPU. Si se ejecutara en GPU, la huella sería igualmente pequeña (inferior a 1 GB).
- **GPU recomendadas**: no aplica para el uso previsto (es un modelo para CPU). No hay datos publicados de latencia en GPU.
- **CPU**: cualquier CPU moderna puede ejecutarlo. Los tiempos citados se midieron en un AMD Threadripper PRO 9975WX con 12 hilos; el rendimiento escalará con el número de hilos disponibles.
- **Opciones de despliegue**: ONNX Runtime (Python y JavaScript vía `@huggingface/transformers`), transformers.js con `dtype: "q8"`, y cualquier framework que acepte ONNX con el tokenizer integrado.
- **Latencia y throughput**: 1,4 s para 30 párrafos de ~90 palabras en 12 hilos; no se proporcionan cifras de párrafos por segundo ni latencia por lote.
- **Telemetría**: `ORT_DISABLE_TELEMETRY=1` desactiva los datos de uso de ONNX Runtime si se necesita.

## Comparativa con modelos similares

| Modelo | Tamaño | nDCG@10 (HotpotQA, eval. autor) | Tiempo (30 párrafos, CPU) | Licencia | Soporte CPU sin PyTorch |
|---|---|---|---|---|---|
| Este modelo | 164 MB | 0,885 | 1,4 s | Apache 2.0 | Sí (ONNX) |
| Original GTE-reranker-modernbert-base (PyTorch) | 598 MB | 0,890 | 3,3 s | Apache 2.0 | Requiere PyTorch |
| `model_uint8.onnx` del repo original | 151 MB | 0,865 | 1,5 s | Apache 2.0 | Sí (ONNX) |

No se han proporcionado datos de otros rerankers de la competencia (eg. bge-reranker, Cohere Rerank) en la información disponible, por lo que no se incluye comparación adicional.

## Limitaciones y advertencias

- **Evaluación limitada a un dominio**: los resultados de 0,885 nDCG@10 provienen únicamente de preguntas en inglés de HotpotQA cuyos documentos vienen de Wikipedia. El rendimiento con textos propios o de otro dominio puede ser menor.
- **Riesgo de sobreajuste al benchmark**: según la model card, el paper del modelo original (arXiv:2407.19669) incluye HotpotQA en sus datos de entrenamiento, por lo que las cifras están potencialmente infladas frente a dominios no vistos.
- **Pérdida de calidad frente al original**: conserva el 99,5 % del nDCG@10 del original, no el 100 %; si la exactitud es crítica y hay recursos, el modelo en PyTorch sigue siendo algo mejor.
- **No es un recuperador primario**: el cross-encoder necesita leer cada par (pregunta, documento), por lo que no debe usarse como única etapa de búsqueda sobre grandes corpus.
- **Límite de 512 tokens**: pregunta y documento comparten ese presupuesto y deben truncarse; las preguntas largas reducen el espacio disponible para el documento.
- **Idioma único**: solo inglés; no debe esperarse rendimiento fiable con textos en castellano u otros idiomas.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones relevantes, manteniendo atribución y avisos.
- **Dependencia de ONNX Runtime y del tokenizer**: el despliegue requiere tokenizer.json del repositorio y, en JavaScript, el moldeado manual del truncado a 509 tokens (pregunta + 3 marcas especiales) que la model card documenta.
- **Puntuaciones no comparables entre preguntas**: solo tienen sentido ordenadas dentro de la misma pregunta; no son una probabilidad calibrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/gte-reranker-modernbert-base-onnx-int8
- Modelo base original: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Paper del modelo base: https://arxiv.org/abs/2407.19669
- Página de evaluación del autor: https://huggingface.co/claaat/gte-reranker-modernbert-base-onnx-int8/blob/main/EVALUATION.md
- Librería transformers.js: https://www.npmjs.com/package/@huggingface/transformers
