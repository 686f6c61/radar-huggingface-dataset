# manasrpandya/squad2-qa-student

## Resumen

squad2-qa-student es un modelo extractivo de respuesta a preguntas (question answering) publicado por manasrpandya en Hugging Face. Se trata de un fine-tuning de MiniLMv2-L12-H384, un transformer encoder compacto derivado por destilación de RoBERTa-Large, ajustado sobre el dataset SQuAD 2.0 durante dos épocas mediante destilación de conocimiento desde deepset/roberta-large-squad2 (alpha 0.5, temperatura 2). El resultado es un lector de 40,8 millones de parámetros y 0,2 GB de pesos que responde preguntas sobre un contexto dado y detecta preguntas sin respuesta.

El modelo resuelve el problema clásico de extracción de spans en textos: dado un pasaje y una pregunta, devuelve el fragmento exacto que contiene la respuesta o declara que no existe. Su interés práctico reside en el equilibrio entre tamaño reducido y calidad: con apenas 40 millones de parámetros alcanza EM 80,7 y F1 83,7 en la mitad de dev de SQuAD 2.0 no usada para calibrar el umbral de nulos, unos números que lo sitúan cerca de lectores mucho más grandes a una fracción del coste computacional.

Es relevante ahora por su idoneidad para despliegues en CPU, edge y navegador: el autor publica una versión ONNX y transformers.js (squad2-qa-onnx), lo que permite ejecutar el modelo en el cliente sin backend. La licencia MIT y el formato safetensors facilitan su integración en productos comerciales. No es un modelo generativo ni conversacional: es un componente especializado de un pipeline RAG o de búsqueda documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLMv2-L12-H384, 12 capas, dimensión oculta 384) |
| Parametros totales | 40.794.626 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de RoBERTa/MiniLM; no especificado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (existe versión ONNX, sin detalle de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB); versión ONNX separada |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT/RoBERTa con 12 capas y dimensión oculta 384, procedente de MiniLMv2-L12-H384-distilled-from-RoBERTa-Large de nreimers. Ese modelo base se obtuvo originalmente por destilación de RoBERTa-Large, de modo que el presente modelo es una segunda generación de destilación: RoBERTa-Large → MiniLMv2 → squad2-qa-student. La cabeza de question answering es la estándar de span extraction (dos proyecciones lineales para inicio y fin del span).

El fine-tuning se realizó sobre rajpurkar/squad_v2 durante dos épocas con destilación de conocimiento desde deepset/roberta-large-squad2, usando alpha 0.5 y temperatura 2. SQuAD 2.0 combina preguntas respondibles con preguntas sin respuesta en el contexto, lo que entrena al modelo para producir un span nulo. El autor calibra un umbral de nulos de 1,04 y evalúa en la mitad de dev no usada para ese ajuste, evitando así el sesgo optimista habitual en este tipo de modelos.

## Capacidades

- Respuesta extractiva a preguntas: devuelve el span exacto del contexto que responde a la pregunta.
- Detección de preguntas sin respuesta (NoAns), gracias al entrenamiento sobre SQuAD 2.0.
- Procesamiento de contextos de hasta 512 tokens por pasada (documentos más largos requieren troceado y agregación).
- Ejecución en CPU y en navegador mediante la variante ONNX / transformers.js.
- Integración nativa con el pipeline `question-answering` de transformers.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación libre de texto.
- No dispone de modo thinking, visión ni audio.
- Capacidad monolingüe: solo inglés.

## Casos de uso

- Búsqueda documental con respuesta directa: dado un corpus troceado en pasajes de hasta 512 tokens, el modelo localiza el fragmento exacto que responde a la consulta del usuario; su tamaño permite indexar y consultar miles de pasajes en CPU.
- Componente lector en pipelines RAG: tras la recuperación de fragmentos con un retriever (BM25 o embeddings), el modelo extrae la respuesta concreta y evita que un LLM generativo alucine sobre el contexto.
- Asistente de FAQ en navegador: la versión ONNX con transformers.js permite responder preguntas sobre documentación embebida en la propia página web, sin enviar datos a un servidor.
- Extracción de campos en documentos estructurados: con preguntas plantilla ("¿cuál es la fecha de inicio?", "¿quién es el firmante?") se extraen valores de contratos, facturas o informes en inglés.
- Atención al cliente sobre base de conocimiento: el modelo responde con el pasaje literal de la política o manual, lo que facilita la trazabilidad y la verificación de la respuesta.
- Filtro de preguntas fuera de alcance: la capacidad NoAns permite descartar consultas que el corpus no cubre antes de escalarlas a un agente humano o a un modelo mayor.
- Anotación y evaluación de datasets QA: sirve como baseline rápido y barato para medir la calidad de corpus y comparar con modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la mitad de dev de SQuAD 2.0 no usada para calibrar el umbral de nulos (1,04):

| Metrica | Valor |
|---|---|
| Exact Match (EM) | 80,7 |
| F1 | 83,7 |
| HasAns F1 | 82,2 |
| NoAns accuracy | 85,1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM para inferencia: menos de 1 GB en fp32 (40,8 M de parámetros, ~163 MB de pesos); ~80 MB en fp16. Cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o T4. En una RTX 4090 el modelo queda infrautilizado y el cuello de botella será el preprocesado.
- Consumer GPU: sí, en cualquier GPU con 1 GB o más; también funciona en CPU sin problema.
- Despliegue: transformers (pipeline `question-answering`), ONNX Runtime, transformers.js en navegador, y servidores de inferencia como TGI o vLLM (aunque para este tamaño el beneficio de vLLM es limitado). llama.cpp y Ollama no aplican, al no ser un modelo generativo en formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, se espera latencia de milisegundos por pasada en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SQuAD 2.0 dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squad2-qa-student | 40,8 M | 512 | EM 80,7 / F1 83,7 (mitad de dev) | MIT | HF + ONNX |
| deepset/roberta-large-squad2 (profesor) | ~355 M | 512 | no disponible en esta ficha | MIT | HF |
| deepset/roberta-base-squad2 | ~125 M | 512 | no disponible en esta ficha | MIT | HF |
| nreimers/MiniLMv2-L12-H384 (base) | ~33 M | 512 | no aplica (no fine-tuned en QA) | MIT | HF |

Los datos de benchmarks de los modelos comparables no se han verificado en la información disponible; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Solo inglés: cualquier consulta o contexto en otro idioma producirá resultados poco fiables.
- Modelo extractivo: no genera respuestas; si la respuesta no está literalmente en el contexto, no puede formularla.
- Ventana de 512 tokens: documentos largos requieren troceado, con riesgo de perder respuestas que cruzan fragmentos.
- El umbral de nulos (1,04) está calibrado para un reparto concreto de SQuAD 2.0; en dominios distintos puede necesitar recalibración para equilibrar falsos positivos y falsos negativos.
- Riesgo de alucinación bajo en sentido estricto (devuelve spans del contexto), pero puede seleccionar un span incorrecto o parcial si el pasaje es ambiguo.
- Sesgos: no documentados por el autor; hereda los sesgos de RoBERTa-Large y de SQuAD 2.0, centrado en textos de Wikipedia en inglés.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- Modelo con 26 descargas y 0 likes en el momento de la consulta: poca validación comunitaria; conviene evaluar en el dominio propio antes de producción.
- No apto para tareas generativas, conversacionales ni de razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/squad2-qa-student
- Versión ONNX / transformers.js: https://huggingface.co/manasrpandya/squad2-qa-onnx
- Código del proyecto: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/04-question-answering
- Modelo base: https://huggingface.co/nreimers/MiniLMv2-L12-H384-distilled-from-RoBERTa-Large
- Modelo profesor (destilación): https://huggingface.co/deepset/roberta-large-squad2
- Dataset: https://huggingface.co/datasets/rajpurkar/squad_v2
