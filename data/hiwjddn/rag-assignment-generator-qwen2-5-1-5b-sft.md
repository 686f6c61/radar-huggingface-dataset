# hiwjddn/rag-assignment-generator-qwen2.5-1.5b-sft

## Resumen

El modelo `hiwjddn/rag-assignment-generator-qwen2.5-1.5b-sft` es un ajuste fino por supervisión (SFT) con LoRA del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario hiwjddn en el contexto de un proyecto académico de generación aumentada por recuperación (RAG) sobre el conjunto de datos Natural Questions (NQ-open). El objetivo es que el generador aproveche de forma más eficaz el contexto recuperado: en lugar de responder con conocimiento paramétrico, aprende a extraer la respuesta corta de los cinco pasajes que le entrega el sistema de recuperación, mezcla de pasajes relevantes y distractores.

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.543.714.304 parámetros. El ajuste LoRA se aplica sobre las proyecciones q/k/v/o/gate/up/down y posteriormente se fusiona en los pesos base, de modo que el modelo final conserva exactamente el mismo tamaño y coste de inferencia que el modelo original. La ventana de contexto de trabajo declarada es de 2.048 tokens, suficiente para el prompt de sistema más cinco pasajes y la pregunta.

Su relevancia es acotada pero clara: demuestra que un ajuste LoRA ligero (18,5 M de parámetros entrenables, 1,18 % del total) sobre un modelo pequeño de 1,5 B puede mejorar de forma medible la fidelidad al contexto recuperado en tareas de question answering extractivo. En el conjunto de validación, el span-EM pasa de 0,516 a 0,555 y el F1 de 0,543 a 0,604; en dev, el span-EM sube de 0,501 a 0,556. La mejora se concentra en la capacidad de leer el contexto, no en memorización de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (presupuesto de entrenamiento e inferencia declarado) |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en fp16; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado fp16 en la raiz; adapter LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante LoRA con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q/k/v/o/gate/up/down. El entrenamiento usa 57.880 preguntas de entrenamiento del conjunto NQ-open del proyecto (excluyendo 1.000 reservadas para validación con semilla 42), una fila por pregunta. La entrada replica exactamente el prompt de inferencia: mensaje de sistema, los cinco pasajes mejor clasificados por el reranker `hiwjddn/rag-assignment-reranker-minilm-l6` (reordenación de los 100 mejores resultados de BM25) y la pregunta; si se excede el presupuesto de 2.048 tokens, se descartan primero los pasajes con peor ranking.

El objetivo de entrenamiento es la primera cadena de respuesta presente en el cuerpo de los cinco pasajes, o `answers[0]` si no aparece ninguna, seguida del token de fin de turno. La pérdida se calcula solo sobre los tokens de la respuesta, enmascarando el prompt. Se usa fp16 para la base y fp32 para los adaptadores LoRA, con `torch.autocast` y GradScaler. Hiperparámetros: learning rate 2e-4 con scheduler coseno, warmup del 3 %, batch efectivo de 32 (4 × acumulación 8), una época (1.809 pasos) y agrupación de ejemplos de longitud similar. El entrenamiento completo se ejecutó en una NVIDIA Quadro RTX 8000 en 174 minutos. El 82,4 % de los contextos de entrenamiento contienen la cadena de respuesta, proporción equivalente a la del conjunto de validación (82,5 %), lo que evita el desajuste de distribución entre entrenamiento y evaluación.

## Capacidades

- Generación de respuestas cortas y extractivas a partir de un contexto de cinco pasajes recuperados, con énfasis en localizar la cadena de respuesta dentro del texto.
- Question answering sobre Natural Questions (NQ-open) en formato open-domain con recuperación previa.
- Robustez ante distractores: el entrenamiento incluye pasajes irrelevantes mezclados con el pasaje que contiene la respuesta.
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad multilingüe limitada: la model card declara únicamente inglés, aunque el modelo base soporta más idiomas; el ajuste no refuerza ese comportamiento.
- No se documenta soporte específico de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en esta variante.

## Casos de uso

- Respuesta extractiva en pipelines RAG sobre dominios factuales: el modelo recibe los cinco pasajes mejor clasificados y devuelve una respuesta corta, lo que encaja en sistemas de búsqueda documental o bases de conocimiento con preguntas de respuesta concreta.
- Evaluación de componentes de recuperación: al fijar el generador y variar el reranker o el número de pasajes, sirve como sonda para medir si las mejoras de recuperación se traducen en respuestas correctas.
- Asistente de consulta sobre documentación interna: con un recuperador BM25 o denso delante, el modelo extrae la respuesta de fragmentos de manuales, políticas o FAQs sin necesidad de un LLM grande.
- Prototipado académico de sistemas RAG: su tamaño (1,5 B) permite iterar en una sola GPU y comparar configuraciones de contexto, número de pasajes y prompts con coste bajo.
- Clasificación y extracción de respuestas en lotes: para conjuntos de miles de preguntas donde se necesita throughput alto y latencia baja, el modelo denso de 1,5 B en fp16 ocupa aproximadamente 3 GB de VRAM y permite procesar lotes grandes.
- Filtro de fidelidad al contexto: en un sistema de dos etapas, este modelo puede generar la respuesta candidata y un modelo mayor verificar después, reduciendo el coste total frente a usar solo el modelo grande.
- Generación de conjuntos de datos de evaluación: sus respuestas sobre NQ-open con contexto fijo permiten construir referencias y analizar errores de recuperación frente a errores de generación.

## Benchmarks y rendimiento

Resultados publicados en la model card, con la recuperación fijada (top-5 del reranker MiniLM-L6) y evaluación con el código oficial del proyecto:

| Generador | val span-EM | val F1 | dev span-EM | dev F1 |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (sin ajuste) | 0,516 | 0,543 | 0,501 | 0,522 |
| Este modelo (SFT + LoRA fusionado) | 0,555 | 0,604 | 0,556 | 0,607 |

Datos adicionales reportados:

| Metrica | Valor |
|---|---|
| Span-EM en dev con respuesta presente en el contexto | 0,618 → 0,678 |
| Span-EM en dev sin contexto (closed-book) | 0,121 → 0,142 |
| Diferencia en dev frente al base | +114 / −59 preguntas (McNemar p = 3,5e-5) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 3,1 GB solo para pesos, más memoria para el contexto de 2.048 tokens y el estado de inferencia; en la práctica, entre 4 y 6 GB según el tamaño de lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8 GB (no se publican pesos cuantizados oficiales, habría que generarlos).
- GPU recomendadas: cualquier GPU con al menos 8 GB, como RTX 3060, RTX 4060, RTX 4070 o superiores. Una Quadro RTX 8000 fue suficiente para el entrenamiento completo en 174 minutos.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más, incluidas las de generaciones recientes de NVIDIA y AMD con soporte de PyTorch.
- Opciones de despliegue: transformers (uso previsto por el autor mediante `HFGenerator`), text-generation-inference (el repositorio está marcado como compatible con endpoints), vLLM y llama.cpp/Ollama si se generan pesos GGUF a partir del modelo fusionado.
- Latencia y throughput: no disponibles; al ser un modelo denso de 1,5 B, se espera un throughput alto en GPU moderna, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en NQ-open (span-EM dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen2.5-1.5B + LoRA SFT) | 1,54 B | 2.048 | 0,556 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 (modelo base) | 0,501 | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | No disponible en esta información | Apache 2.0 | Hugging Face |
| Llama 3.2-1B-Instruct | 1,24 B | 128.000 | No disponible en esta información | Llama 3.2 Community License | Hugging Face |

La comparación directa solo es posible con el modelo base, ya que los demás no han sido evaluados con el mismo pipeline de recuperación top-5 ni con el mismo código de evaluación. El modelo ajustado mantiene el tamaño y el coste de inferencia del base, por lo que la mejora de +0,055 en span-EM en dev se obtiene sin penalización de latencia ni de VRAM.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para responder preguntas de NQ-open con el prompt y el formato del proyecto; fuera de ese formato o de esa distribución puede degradarse respecto al modelo base.
- La ventana de contexto práctica es de 2.048 tokens; los pasajes que no caben se descartan, lo que puede eliminar la evidencia necesaria en preguntas con contextos largos.
- Declara únicamente inglés; no se ha validado su comportamiento en castellano ni en otros idiomas, aunque el modelo base sea multilingüe.
- Riesgo de alucinación cuando la respuesta no está en los pasajes: el entrenamiento usa `answers[0]` como objetivo en esos casos, lo que puede reforzar respuestas no fundamentadas en el contexto.
- El ajuste se realizó sobre un único conjunto de datos y con una sola época; no hay evaluación de robustez frente a dominios distintos de NQ-open.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; conviene verificar los términos del dataset NQ-open para usos derivados.
- El repositorio tiene muy poca tracción (108 descargas, 0 likes) y no se ha sometido a revisión independiente; los resultados deben tratarse como los del autor.
- No se publican pesos cuantizados oficiales; cualquier despliegue en 4 u 8 bits requiere generarlos y validar que no se degrada el span-EM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiwjddn/rag-assignment-generator-qwen2.5-1.5b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hiwjddn/rag-assignment-generator-sft-train
- Reranker utilizado para construir el contexto: https://huggingface.co/hiwjddn/rag-assignment-reranker-minilm-l6
- Repositorio del proyecto (referenciado en la model card como `rag_assignment`): no disponible como enlace directo en la información proporcionada
