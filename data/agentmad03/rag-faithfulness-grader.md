# agentMAD03/rag-faithfulness-grader

## Resumen

RAG Faithfulness Grader es un modelo de clasificación de texto basado en `distilroberta-base` afinado por el usuario agentMAD03 para evaluar si la respuesta generada por un sistema RAG es fiel al contexto recuperado (`faithful`) o contiene información no respaldada por dicho contexto (`hallucinated`). Con 82,1 millones de parámetros y una ventana de entrada de 256 tokens, está diseñado como guardrail rápido y ligero dentro de pipelines de generación aumentada por recuperación.

El modelo se entrenó en el marco del Adaptive Intelligence Challenge (HackCulture / Adaption) sobre un conjunto sintético balanceado de aproximadamente 2.400 ejemplos, donde las alucinaciones se inyectan mediante valores contradictorios y afirmaciones añadidas sin respaldo. Su relevancia actual radica en la necesidad de mecanismos automáticos de detección de alucinaciones en producción, donde un clasificador pequeño y barato puede filtrar respuestas antes de mostrarlas al usuario final.

La salida es binaria: etiqueta 1 para respuestas fieles y etiqueta 0 para alucinadas, con la probabilidad accesible vía softmax sobre los logits. El formato de entrada esperado es una secuencia A con `"Question: {q} Context: {c}"` y una secuencia B con la respuesta a evaluar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa destilada (transformer encoder, `distilroberta-base`) para clasificación de secuencias |
| Parametros totales | 82.119.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (según el ejemplo de uso de la model card; no se especifica un máximo distinto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, pero no se documentan variantes) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, un encoder transformer destilado de RoBERTa, y se adapta como `AutoModelForSequenceClassification` con dos clases. La entrada se construye como un par de secuencias: la primera concatena pregunta y contexto (`"Question: {q} Context: {c}"`), y la segunda contiene la respuesta candidata. El tokenizador trunca a 256 tokens.

El entrenamiento se realizó sobre un dataset sintético de aproximadamente 2.400 ejemplos balanceados generados mediante un script (`build_dataset.py`). Las alucinaciones se inyectan de forma controlada mediante valores contradictorios respecto al contexto y afirmaciones adicionales no respaldadas. Se entrenó durante 4 épocas y se evaluó sobre un hold-out estratificado del 20 % (480 ejemplos sintéticos). No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en un clasificador.

## Capacidades

- Clasificación binaria de fidelidad de respuestas RAG: etiqueta 1 = `faithful`, etiqueta 0 = `hallucinated`.
- Detección de alucinaciones por contradicción de valores respecto al contexto.
- Detección de afirmaciones añadidas no respaldadas por el contexto.
- Evaluación automática de respuestas de LLM en pipelines RAG.
- Salida con probabilidad calibrada vía softmax (ejemplo documentado: `P(faithful)=0.992` para respuesta respaldada y `0.002` para no respaldada con formulación no vista).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Guardrail en producción RAG: antes de devolver una respuesta al usuario, se pasa la terna (pregunta, contexto recuperado, respuesta) al clasificador; si `P(faithful)` cae por debajo de un umbral configurable, se bloquea la respuesta o se activa una revisión humana. Su tamaño (82 M de parámetros) permite ejecutarlo en CPU con latencia baja.
- Filtrado en pipelines de atención al cliente: en un chatbot que responde sobre documentación interna, el modelo verifica que cada respuesta esté respaldada por los fragmentos recuperados, reduciendo el riesgo de afirmaciones inventadas sobre políticas o productos.
- Evaluación offline de sistemas RAG: se ejecuta por lotes sobre un conjunto de preguntas y respuestas generadas para medir la tasa de fidelidad de distintas configuraciones de recuperación o de distintos LLM generadores.
- Monitorización continua de calidad: integrado en un pipeline de observabilidad, se aplica a una muestra de tráfico de producción para detectar degradaciones en la fidelidad tras cambios de modelo, prompts o índice vectorial.
- Selección de respuestas en generación con múltiples candidatos: si el sistema genera varias respuestas para la misma consulta, el clasificador puntúa cada una y se elige la de mayor probabilidad de fidelidad.
- Detección de deriva en bases de conocimiento: al comparar respuestas generadas con contextos actualizados frente a contextos obsoletos, el clasificador ayuda a identificar documentos cuyo contenido ya no respalda las respuestas esperadas.
- Componente de un comité de evaluadores: combinado con otros clasificadores (relevancia, toxicidad, corrección), forma parte de una capa de moderación y control de calidad previa a la entrega.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un hold-out estratificado del 20 % (480 ejemplos sintéticos, 4 épocas):

| Metrica | Valor |
|---|---|
| Accuracy | 1,00 |
| Macro F1 | 1,00 |

Evaluación cualitativa sobre formulaciones no vistas: `P(faithful)=0,992` para una respuesta respaldada y `0,002` para una no respaldada.

El propio autor advierte que el 1,00 refleja un benchmark sintético bien separado y no la dificultad del mundo real. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,33 GB solo de pesos (82 M de parámetros); en fp16/bf16, alrededor de 0,17 GB. Con overhead de activaciones y tokenizador, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; también funciona en CPU con throughput alto para ser un encoder de 82 M.
- Cabe en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida, y en instancias pequeñas de cloud.
- Opciones de despliegue: `transformers` (uso directo documentado), text-embeddings-inference (el repo incluye el tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`), y en general cualquier runtime que soporte safetensors y arquitectura RoBERTa (por ejemplo, ONNX Runtime tras exportación). No se documenta soporte explícito de vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, la inferencia en GPU es del orden de milisegundos por ejemplo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agentMAD03/rag-faithfulness-grader | 82,1 M | 256 tokens (según ejemplo) | Clasificación fidelidad RAG (binaria) | CC-BY-4.0 | Hugging Face |
| distilbert/distilroberta-base | 82,1 M | 512 tokens (modelo base) | Encoder base, sin cabeza de clasificación específica | Apache-2.0 (modelo base) | Hugging Face |
| Modelos NLI tipo `roberta-large-mnli` | ~355 M | 512 tokens | Inferencia textual (entailment/contradiction/neutral), a menudo usada como proxy de fidelidad | MIT / según variante | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada. La comparación se limita a características estructurales: este modelo es un clasificador binario especializado, más pequeño que un `roberta-large` y con un contexto de entrada más corto (256 tokens frente a 512 del base y de las alternativas NLI).

## Limitaciones y advertencias

- Entrenado con datos sintéticos generados por plantillas: el rendimiento en casos ambiguos, de múltiples saltos (multi-hop) o con paráfrasis intensa puede degradarse notablemente respecto al 1,00 reportado.
- El autor indica explícitamente que no sustituye la revisión humana en respuestas sutiles o con reformulaciones.
- Ventana de entrada de 256 tokens: contextos largos o respuestas extensas se truncan, lo que puede provocar falsos positivos o falsos negativos.
- Solo inglés: no se ha evaluado en otros idiomas.
- Riesgo de sesgo por la distribución del dataset sintético: puede no representar dominios reales (médico, legal, financiero) ni estilos de alucinación complejos.
- Riesgo de alucinación del propio clasificador: es un modelo discriminativo, pero sus decisiones pueden ser erróneas en casos fuera de distribución; conviene calibrar el umbral de probabilidad en el dominio de uso.
- Licencia CC-BY-4.0: permite uso comercial con atribución; revisar los términos de atribución antes de desplegar en producción.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia pública de validación independiente ni de uso en producción.
- No se documentan evaluaciones de robustez frente a ataques adversariales (por ejemplo, respuestas que imitan el contexto para engañar al clasificador).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentMAD03/rag-faithfulness-grader
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset sintético en Kaggle: enlazado desde la model card, URL no disponible en la información proporcionada
- Repositorio o paper del Adaptive Intelligence Challenge (HackCulture / Adaption): no disponible en la información proporcionada
