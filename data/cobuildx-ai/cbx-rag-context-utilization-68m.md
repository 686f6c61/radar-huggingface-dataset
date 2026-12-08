# CobuildX-AI/cbx-rag-context-utilization-68M

## Resumen

cbx-rag-context-utilization-68M es un modelo de clasificación de texto de 68 millones de parámetros desarrollado por CobuildX-AI, diseñado específicamente para evaluar sistemas RAG (Retrieval-Augmented Generation). Su tarea es determinar qué frases del contexto recuperado ha utilizado realmente la respuesta generada, devolviendo una puntuación y una marca de utilización por cada frase, además de una fracción agregada de utilización siguiendo la convención de RAGBench.

El modelo se construye mediante fine-tuning del encoder jhu-clsp/ettin-encoder-68m, una arquitectura ModernBERT, y forma parte de una familia de cuatro evaluadores RAG de CobuildX-AI que cubren fidelidad, relevancia de respuesta, relevancia de contexto y utilización de contexto. Está entrenado sobre los subconjuntos CUAD (contratos) y FinQA (informes financieros) del dataset RAGBench, con etiquetas generadas y revisadas por modelos LLM.

Su relevancia radica en que aborda una métrica de evaluación RAG poco cubierta por herramientas estándar: no solo si el contexto era relevante, sino si la respuesta lo aprovechó efectivamente. Al ser un modelo compacto de 68M parámetros con licencia Apache-2.0, puede desplegarse en hardware modesto y ejecutarse a velocidades de 0,12 a 0,61 segundos por llamada en GPU, lo que lo hace viable para pipelines de evaluación automatizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuned desde jhu-clsp/ettin-encoder-68m |
| Parámetros totales | 68.145.666 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor reporta inferencia en fp16 en GPU y fp32 en CPU) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 68M parámetros, fine-tuned a partir de jhu-clsp/ettin-encoder-68m para una tarea de clasificación a nivel de frase. Dado un par (pregunta, respuesta) y un conjunto de pasajes de contexto, el modelo puntúa cada frase del contexto indicando si la respuesta la utilizó. La fracción de utilización se calcula como la media de las probabilidades calibradas por frase, con calibración isotónica ajustada sobre el conjunto de validación.

El entrenamiento se realizó sobre los subconjuntos CUAD (1.530 respuestas de entrenamiento, 510 de test sobre 102 contratos) y FinQA (12.502 respuestas de entrenamiento, 2.294 de test) del dataset RAGBench (CC BY 4.0). Las etiquetas de utilización para CUAD se generaron por voto mayoritario entre RAGBench y dos pasadas de Claude Haiku, con auditorías ciegas por Claude Opus y Claude Sonnet; las etiquetas de FinQA se mantuvieron tal como las produjo RAGBench. Las respuestas originales del dataset fueron escritas por claude-3-haiku y gpt-3.5-turbo, y las etiquetas originales por gpt-4-turbo. No se reporta RLHF ni DPO; se trata de un fine-tuning supervisado con etiquetas derivadas de LLMs.

Una innovación operativa destacable es el prefilter del perfil "contract": solo se puntúan las 64 frases más cercanas a la pregunta y la respuesta según BM25, más sus vecinas, y el resto se cuentan como no utilizadas. En validación, este prefilter conservó el 98,8% de las frases utilizadas puntuando aproximadamente el 39% de todas las frases, con el mismo RMSE. El wrapper también ofrece división de frases por perfil ("contract" con saltos de línea y NLTK punkt; "financial" con líneas en blanco y pysbd) y permite pasar frases propias para evitar el splitter.

## Capacidades

- Clasificación a nivel de frase: devuelve una puntuación y una marca booleana de utilización para cada frase del contexto.
- Cálculo de la fracción de utilización: proporción de frases del contexto que la respuesta utilizó, con convención RAGBench.
- Evaluación de sistemas RAG: juzga si la respuesta aprovechó el contexto recuperado, complementando métricas de fidelidad y relevancia.
- Perfiles de configuración: "contract" para documentos únicos tipo contrato, "financial" para múltiples pasajes cortos con números y tablas, y "auto" que selecciona según el número de pasajes.
- Prefilter BM25 opcional para acelerar la inferencia en contextos largos.
- Soporte de frases pre-segmentadas por el usuario para máxima precisión.
- No soporta tool calling, function calling, agentes, visión ni audio: es un clasificador de texto, no un modelo generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación automatizada de pipelines RAG en producción: el modelo permite medir qué porcentaje del contexto recuperado se aprovecha realmente en cada respuesta, detectando retrievers que aportan pasajes irrelevantes o generadores que ignoran contexto útil. Su velocidad (0,12 s en GPU para pasajes cortos) lo hace viable para evaluar lotes grandes.
- Auditoría de calidad en sistemas de atención al cliente con base de conocimiento: al puntuar la utilización por frase, permite identificar si el agente virtual responde con la información recuperada o si genera respuestas desconectadas del contexto, señal de alucinación o de recuperación deficiente.
- Análisis de contratos y documentos legales: con el perfil "contract" y el prefilter BM25, puede procesar documentos largos (unas 414 frases en 0,61 s en GPU) para verificar qué cláusulas del contrato sustentan cada respuesta generada, útil en revisión contractual asistida.
- Evaluación de sistemas de question answering sobre informes financieros: el perfil "financial" está ajustado para pasajes cortos con números y tablas (tipo FinQA), permitiendo medir si las respuestas numéricas se apoyan en los datos recuperados.
- Construcción de dashboards de métricas RAG: junto con los otros tres evaluadores de la familia (fidelidad, relevancia de respuesta, relevancia de contexto), permite componer un conjunto completo de métricas de evaluación RAG con un wrapper común (cbx_rag_eval.py).
- Investigación en evaluación de RAG: al ser un modelo pequeño con licencia Apache-2.0 y pesos safetensors, sirve como baseline reproducible para comparar técnicas de recuperación o de generación, o para experimentar con calibración y segmentación de frases.
- Filtrado de contexto en tiempo de inferencia: la fracción de utilización puede usarse como señal para descartar pasajes recuperados que el generador nunca aprovecha, reduciendo coste en llamadas posteriores a modelos mayores.

## Benchmarks y rendimiento

La model card reporta métricas de validación sobre el efecto del splitter del wrapper frente a los splits de frase originales de RAGBench:

| Métrica | Con splits RAGBench | Con splitter del wrapper |
|---|---|---|
| Sentence AUROC (CUAD) | 0,990 | 0,981 |
| Sentence AUROC (FinQA) | 0,996 | 0,995 |
| Answer RMSE (CUAD) | 0,040 | 0,043 |
| Answer RMSE (FinQA) | 0,036 | 0,040 |

Rendimiento de velocidad reportado por el autor (modelo cargado; GPU NVIDIA TITAN RTX fp16, CPU 8 hilos fp32):

| Entrada | GPU | CPU |
|---|---|---|
| Un contrato (unas 414 frases) | 0,61 s | 23,43 s |
| Varios pasajes cortos (unas 29 frases) | 0,12 s | 3,04 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 68M parámetros en fp16 los pesos ocupan aproximadamente 0,14 GB, más overhead de activaciones y del wrapper. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor reporta tiempos en una NVIDIA TITAN RTX; cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Funciona también en CPU (8 hilos: 3,04 s para pasajes cortos, 23,43 s para un contrato completo).
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente con VRAM mínima, e incluso en iGPU o CPU para volúmenes moderados.
- Opciones de despliegue: el autor proporciona el wrapper cbx_rag_eval.py con la clase ContextUtilization; los pesos están en safetensors y son compatibles con cargadores estándar de Hugging Face Transformers. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 0,12 s por llamada con pasajes cortos en GPU y 0,61 s con un contrato completo; en CPU, 3,04 s y 23,43 s respectivamente. El prefilter BM25 reduce el número de frases puntuadas a aproximadamente el 39% en el perfil "contract".

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-rag-context-utilization-68M | 68M | Utilización de contexto por frase | no disponible | Apache-2.0 | Hugging Face |
| cbx-rag-faithfulness-68M | 68M | Fidelidad de cada frase de respuesta | no disponible | Apache-2.0 | Hugging Face |
| cbx-rag-context-relevance-68M | 68M | Relevancia de contexto por frase | no disponible | Apache-2.0 | Hugging Face |
| cbx-rag-response-relevance-68M | 68M | Relevancia de la respuesta | no disponible | Apache-2.0 | Hugging Face |

Los tres modelos hermanos comparten arquitectura base (ettin-encoder-68m), licencia y wrapper, pero evalúan dimensiones distintas del pipeline RAG. No se dispone de información sobre modelos comparables de otros autores para la tarea específica de utilización de contexto; los baselines mencionados en la model card (RAGAS, GPT-3.5, TruLens) son puntuaciones almacenadas en RAGBench, no modelos comparables directamente en esta ficha.

## Limitaciones y advertencias

- Etiquetas generadas y revisadas por LLMs, no por humanos: la calidad del modelo depende de la fiabilidad de las anotaciones de Claude Haiku, gpt-5.4-mini, Claude Opus y Claude Sonnet, con posibles sesgos sistemáticos heredados.
- Solo inglés: no soporta otros idiomas, lo que limita su uso en sistemas RAG multilingües.
- Dominio restringido: entrenado sobre contratos (CUAD) e informes financieros (FinQA); para otros tipos de texto el autor recomienda elegir el perfil más cercano y validar sobre datos propios.
- Dependencia de la segmentación de frases: el splitter del wrapper reduce ligeramente la AUROC frente a los splits originales de RAGBench (0,990 → 0,981 en CUAD); se recomienda pasar frases pre-segmentadas para máxima precisión.
- Riesgo de calibración: la fracción de utilización es una media de probabilidades calibradas isotónicamente sobre validación; puede desviarse en distribuciones distintas.
- El prefilter BM25 del perfil "contract" puede descartar frases utilizadas no cercanas a la pregunta y la respuesta (conservó el 98,8% en validación, no el 100%).
- Advertencia del autor: las puntuaciones son estimaciones estadísticas para evaluar sistemas RAG y no garantizan que una respuesta sea correcta.
- Licencia Apache-2.0 para pesos y código, con atribución de datos requerida: RAGBench (CC BY 4.0), CUAD (CC BY 4.0) y FinQA (MIT).
- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas; su único uso es la clasificación de utilización de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-rag-context-utilization-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo hermano (fidelidad): https://huggingface.co/CobuildX-AI/cbx-rag-faithfulness-68M
- Modelo hermano (relevancia de respuesta): https://huggingface.co/CobuildX-AI/cbx-rag-response-relevance-68M
- Modelo hermano (relevancia de contexto): https://huggingface.co/CobuildX-AI/cbx-rag-context-relevance-68M
- Dataset RAGBench: https://huggingface.co/datasets/galileo-ai/ragbench
