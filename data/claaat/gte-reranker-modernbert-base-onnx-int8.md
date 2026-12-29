# claaat/gte-reranker-modernbert-base-onnx-int8

## Resumen

`claaat/gte-reranker-modernbert-base-onnx-int8` es una versión cuantizada a int8 y exportada a ONNX del cross-encoder de reordenación `Alibaba-NLP/gte-reranker-modernbert-base`, publicado por el usuario claaat. Su función es recibir una consulta y una lista de textos candidatos y devolver una puntuación de relevancia por texto, lo que permite colocar en primer lugar los resultados que mejor responden a la pregunta. El problema que resuelve es el de la segunda etapa de recuperación en pipelines RAG: tras una búsqueda léxica o vectorial que devuelve decenas de documentos, un reranker cross-encoder reordena esos candidatos con mucha mayor precisión que la búsqueda inicial.

La relevancia de este artefacto es de despliegue: reduce el peso de 598 MB (checkpoint original en PyTorch) a 164 MB en un único fichero ONNX, ejecuta en CPU sin depender de PyTorch y se integra tanto en Python con `onnxruntime` como en JavaScript mediante `transformers.js`. Según la model card, conserva el 99,5 % de la calidad del original medido en nDCG@10 y es entre 2,1 y 2,5 veces más rápido que el original en PyTorch sobre una CPU de 12 hilos.

El modelo deriva de ModernBERT, un encoder basado en transformer con mejoras de eficiencia, y está especializado en inglés. La información disponible no detalla el número de parámetros totales ni la longitud de contexto nativa del checkpoint base; la model card solo indica que los ejemplos de uso truncan a 512 tokens la pareja consulta-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (cross-encoder de clasificación de pares consulta-texto) |
| Parametros totales | no disponible (el checkpoint base es `Alibaba-NLP/gte-reranker-modernbert-base`, sin cifra en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens para la pareja consulta + texto en los ejemplos de la model card; la longitud nativa del modelo base es no disponible |
| Tipos de cuantizacion | int8 (ONNX quantized, fichero `onnx/model_quantized.onnx`, 164 MB); en `transformers.js` se carga con `dtype: "q8"` |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (int8), con `tokenizer.json` para tokenización; tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: procesa conjuntamente la consulta y cada texto candidato como un par de secuencias y emite un logit único de relevancia por par. La arquitectura subyacente es ModernBERT, un encoder transformer con mejoras de eficiencia respecto a BERT clásico, especializado en tareas de clasificación y ranking. El checkpoint base, `Alibaba-NLP/gte-reranker-modernbert-base`, procede de Alibaba-NLP y corresponde a la familia GTE (General Text Embeddings) en su variante reranker.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO durante el entrenamiento del modelo base. Lo que sí se documenta es el proceso de cuantización: el checkpoint original en PyTorch se convirtió a ONNX y se cuantizó a int8, manteniendo el 99,5 % de la calidad nDCG@10 del original (0,885 frente a 0,890) y superando al fichero `model_uint8.onnx` incluido en el repositorio del modelo original (0,865, 97,2 % de calidad conservada). El modelo no requiere código remoto (`trust_remote_code` no es necesario) y se ejecuta con `onnxruntime` o `transformers.js`.

## Capacidades

- Reranking de pares consulta-texto en inglés: asigna una puntuación de relevancia a cada texto candidato dada una consulta, y ordena los resultados de mayor a menor puntuación.
- Clasificación de texto por pares (pipeline `text-ranking`, `AutoModelForSequenceClassification` en `transformers.js`).
- Ejecución en CPU pura mediante ONNX Runtime (`CPUExecutionProvider`), sin dependencia de PyTorch ni GPU.
- Ejecución en JavaScript/Node y navegador mediante `@huggingface/transformers` con carga `dtype: "q8"`.
- Integración directa como etapa de reranking en pipelines RAG tras una búsqueda léxica o vectorial.
- Truncado controlado a 512 tokens por pareja consulta + texto (la model card indica reservar 509 tokens para consulta y texto más 3 marcas especiales).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo exclusivamente de scoring.

## Casos de uso

- Reranking en pipelines RAG: tras una búsqueda vectorial o BM25 que devuelva 30-50 fragmentos, el modelo puntúa cada fragmento contra la pregunta del usuario y coloca arriba los más relevantes antes de pasarlos al LLM generador. Es adecuado porque un cross-encoder evalúa consulta y documento conjuntamente, capturando dependencias que un bi-encoder no ve.
- Asistentes de atención al cliente sobre documentación propia: el modelo reordena los fragmentos recuperados de la base de conocimiento para que la respuesta generada se base en el contexto más pertinente, reduciendo respuestas basadas en pasajes irrelevantes.
- Búsqueda en intranet o base documental interna: como etapa final de un buscador corporativo, reordena los resultados de la búsqueda inicial para mejorar la precisión de los primeros puestos (nDCG@10) sin necesidad de GPU.
- Despliegue en entornos con recursos limitados: al pesar 164 MB y ejecutarse en CPU con `onnxruntime` o `transformers.js`, es adecuado para servicios en contenedores sin GPU, funciones serverless o aplicaciones de escritorio y navegador.
- Filtrado de candidatos en sistemas de pregunta-respuesta extractiva: dado un conjunto de pasajes de Wikipedia o de un corpus propio, el modelo selecciona los pasajes que contienen la respuesta antes de aplicar un lector o un LLM.
- Evaluación y depuración de sistemas de recuperación: permite medir con un reranker de referencia cómo cambia el orden de los resultados de un buscador propio y detectar consultas donde la recuperación inicial falla.
- Prototipado rápido en JavaScript: al cargarse con `transformers.js` y `dtype: "q8"`, permite incorporar reranking a una aplicación web o a un prototipo Node sin infraestructura Python.

## Benchmarks y rendimiento

La model card reporta una evaluación propia sobre 1.000 preguntas en inglés de HotpotQA, con 30 párrafos por pregunta procedentes de una búsqueda por palabras, midiendo nDCG@10 y tiempo de proceso en una CPU AMD Threadripper PRO 9975WX con 12 hilos.

| Modelo | Tamano | Calidad (nDCG@10) | Calidad conservada | Tiempo para 30 parrafos |
|---|---|---|---|---|
| Este modelo (int8 ONNX) | 164 MB | 0,885 | 99,5 % | 1,4 s |
| Original en PyTorch (`Alibaba-NLP/gte-reranker-modernbert-base`) | 598 MB | 0,890 | 100 % | 3,3 s |
| `model_uint8.onnx` del repositorio original | 151 MB | 0,865 | 97,2 % | 1,5 s |

Datos adicionales de la model card: frente al fichero `uint8` del original, este modelo es 1,17 veces más rápido en textos cortos, 1,14 veces en párrafos y 1,11 veces en textos largos. Los párrafos evaluados tienen aproximadamente 90 palabras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un reranker y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado, que es ejecución en CPU con ONNX Runtime; el fichero de pesos ocupa 164 MB y el repositorio completo 0,2 GB.
- GPU recomendadas: no se documentan; el modelo está orientado a CPU. Al ser un modelo ONNX, podría ejecutarse con proveedores de ejecución GPU de ONNX Runtime, pero la información disponible no lo detalla.
- Cabe en GPU de consumo: no disponible como dato medido; por tamaño (164 MB) cabría en cualquier GPU de consumo, pero no se han publicado pruebas en GPU.
- Opciones de despliegue: `onnxruntime` en Python (`CPUExecutionProvider`), `@huggingface/transformers` (transformers.js) en JavaScript con `dtype: "q8"`, y cualquier runtime compatible con ONNX. No se menciona soporte documentado para vLLM, llama.cpp u Ollama.
- Latencia y throughput: 1,4 s para puntuar 30 párrafos de unas 90 palabras en una CPU de 12 hilos (AMD Threadripper PRO 9975WX), según la model card; no se reportan cifras de throughput en GPU ni en otras CPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10, HotpotQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (int8 ONNX) | no disponible | 512 tokens por pareja en los ejemplos | 0,885 | apache-2.0 | Hugging Face, formato ONNX int8 |
| `Alibaba-NLP/gte-reranker-modernbert-base` (original, PyTorch) | no disponible | superior a 512 según la model card, sin cifra | 0,890 | apache-2.0 (según el checkpoint base) | Hugging Face, safetensors/PyTorch |
| `model_uint8.onnx` del repositorio original | no disponible | no disponible | 0,865 | apache-2.0 | Incluido en el repositorio del modelo original |

No se dispone en la información proporcionada de comparativas con otros rerankers de la misma categoría (por ejemplo, modelos de la familia BGE o Cohere Rerank), por lo que se indica como no disponible.

## Limitaciones y advertencias

- Evaluación limitada a un único dominio: la calidad solo se ha medido con preguntas en inglés de HotpotQA, cuyos textos proceden de Wikipedia. La propia model card recomienda probar el modelo con textos propios antes de adoptarlo.
- Pérdida de calidad respecto al original: el original obtiene 0,890 frente a 0,885 de esta versión; la diferencia es pequeña pero existe.
- No es un buscador de primera etapa: el modelo lee cada texto junto con la consulta, por lo que debe aplicarse sobre los mejores resultados de una búsqueda previa (por ejemplo, 30 textos), no sobre toda la colección documental.
- Truncado a 512 tokens: los ejemplos de la model card truncan la pareja consulta-texto a 512 tokens, descartando el resto. El original admite textos más largos, pero esta versión no ha sido probada en ese régimen.
- Solo inglés: el campo `language` declara únicamente `en`; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Puntuaciones no comparables entre consultas: la model card indica que las puntuaciones solo deben compararse dentro de la misma consulta ("A higher number is a better text for the question. Compare only numbers of the same question").
- Licencia apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base `Alibaba-NLP/gte-reranker-modernbert-base` antes de producción.
- Sin datos de sesgo ni de robustez: la información disponible no incluye análisis de sesgos, tasas de alucinación ni pruebas de robustez adversarial.
- Artefacto con escasa tracción pública: 0 descargas y 0 likes en el momento de la consulta, y publicación muy reciente (2026-12-29); el soporte y el mantenimiento no están garantizados.
- El entorno de medición (AMD Threadripper PRO 9975WX con 12 hilos) puede no representar el rendimiento en CPUs más modestas.

## Enlaces

- Hugging Face: https://huggingface.co/claaat/gte-reranker-modernbert-base-onnx-int8
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base
- Página de evaluación detallada (referenciada en la model card): `EVALUATION.md` dentro del repositorio del modelo
- Librería de inferencia JavaScript: `@huggingface/transformers` (transformers.js)
- Librería de inferencia Python: `onnxruntime`, `tokenizers`, `huggingface_hub`, `numpy`
