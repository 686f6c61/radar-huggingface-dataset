# HarshBhanushali7705/Bhanu-98M

## Resumen

Bhanu-98M es un modelo de lenguaje de 98,4 millones de parámetros desarrollado desde cero por Harsh Bhanushali (usuario HarshBhanushali7705) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un transformer decoder-only con disposición de capas compatible con Qwen3, entrenado íntegramente con inicialización aleatoria, tokenizador propio y un presupuesto de cómputo nulo: el autor lo entrenó en GPUs T4 gratuitas de Kaggle. El modelo que nos ocupa es la versión ajustada para chat y respuesta de preguntas; su base preentrenada se publica por separado como Bhanu-98M-Base.

El problema que aborda es demostrar que un modelo pequeño, entrenado con solo 4,6 mil millones de tokens, puede superar en tareas de sentido común y razonamiento científico a referencias consolidadas de tamaño similar como GPT-2 (124M) y Pythia-160M, que emplearon muchos más recursos. La propuesta es deliberadamente humilde en conocimiento factual pero sólida en comprensión lectora extractiva: obtiene 44,4 de exact match en SQuAD v2 y acierta un 68,4 % de las veces cuando la respuesta no está en el texto proporcionado.

Es relevante ahora por su carácter didáctico y por su eficiencia extrema: ocupa unos 390 MB, se ejecuta en `transformers` estándar sin `trust_remote_code` y alcanza unos 25 tokens por segundo en dos hilos de CPU. Sirve como banco de pruebas reproducible para quienes quieran entender el ciclo completo de entrenamiento de un LLM pequeño, y como modelo de referencia para tareas de extracción sobre contexto aportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (disposición compatible con Qwen3) |
| Parametros totales | 98.411.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con inicialización aleatoria y tokenizador propio, construido con una disposición de capas compatible con Qwen3, lo que permite cargarlo con `AutoModelForCausalLM` sin código remoto. El autor documenta el uso del optimizador Muon durante el entrenamiento, aunque no detalla la configuración completa de capas, cabezas de atención ni dimensión oculta en la información disponible.

El preentrenamiento empleó 4,6 mil millones de tokens extraídos de FineWeb-Edu, SmolLM-Corpus y FineMath. El ajuste posterior combinó Smol-SmolTalk, SQuAD v2, TriviaQA, Natural Questions y Databricks Dolly-15k, orientado a chat y respuesta de preguntas. El autor no especifica si hubo RLHF o DPO; el ajuste se presenta como supervisado sobre esos conjuntos. La innovación principal es metodológica: entrenamiento completo a coste cero en GPUs T4 de Kaggle y una eficiencia de datos notable, con 65 veces menos tokens que Pythia-160M.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat propia (`<|bos|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|end|>`).
- Respuesta de preguntas extractiva: responde usando únicamente el contexto aportado y admite la instrucción de devolver "unanswerable" cuando la respuesta no aparece.
- Comprensión lectora y razonamiento de sentido común básico (HellaSwag, PIQA).
- Razonamiento científico elemental (ARC-Easy, ARC-Challenge).
- Identidad propia: responde como "Bhanu, creado por Harsh Bhanushali" sin necesidad de system prompt.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Extracción de respuestas sobre documentos: dado un párrafo (contrato, ficha técnica, artículo), el modelo localiza el dato solicitado con exact match del 44,4 % en SQuAD v2, suficiente para asistentes de consulta documental con revisión humana.
- Clasificación y filtrado de preguntas sin respuesta: su 68,4 % de acierto detectando "unanswerable" lo hace útil como primera capa en pipelines RAG para descartar consultas que el contexto recuperado no cubre.
- Prototipado educativo y experimentación: al entrenarse desde cero y caber en 390 MB, sirve para reproducir y estudiar el ciclo completo de preentrenamiento y ajuste en entornos con recursos mínimos.
- Despliegue en dispositivos de borde o CPU: con unos 25 tokens por segundo en dos hilos, puede integrarse en aplicaciones locales de bajo consumo donde no hay GPU disponible.
- Generación de respuestas breves en asistentes de FAQ: con decodificación greedy y respuestas cortas, encaja en flujos de atención automatizada de baja latencia y coste nulo.
- Evaluación comparativa de modelos pequeños: como referencia reproducible con métricas publicadas (HellaSwag, ARC, PIQA, SQuAD v2), permite calibrar pipelines de evaluación propios frente a GPT-2 o Pythia-160M.
- Generación de texto creativo ligero o completado de plantillas en inglés, siempre con expectativas ajustadas a su tamaño y a su limitado conocimiento factual.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, `acc_norm`, conjuntos completos de evaluación). Los valores del modelo base y del ajustado difieren ligeramente; se recogen ambos donde están disponibles.

| Modelo | Params | Tokens de entrenamiento | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | Media (sin PIQA) |
|---|---|---|---|---|---|---|---|
| Bhanu-98M-Base | 98M | 4,6B | 33,3 | 46,0 | 27,1 | 63,0 | 35,5 |
| GPT-2 | 124M | no publicado | 31,4 | 40,4 | 22,4 | 62,5 | 31,4 |
| Pythia-160M | 162M | 300B | 30,5 | 40,7 | 24,5 | 61,5 | 31,9 |
| SmolLM2-135M | 135M | 2.000B | 43,7 | 58,3 | 29,0 | 68,7 | 43,7 |

Resultados del modelo ajustado (Bhanu-98M):

| Prueba | Métrica | Valor |
|---|---|---|
| SQuAD v2, respuesta en el párrafo | exact match / F1 | 44,4 / 46,0 |
| SQuAD v2, sin respuesta en el párrafo | % "unanswerable" correcto | 68,4 |
| TriviaQA, closed book | exact match / F1 | 3,5 / 6,9 |
| Natural Questions, closed book | exact match / F1 | 1,9 / 5,2 |
| HellaSwag / ARC-Easy / ARC-Challenge / PIQA | acc_norm | 32,9 / 47,6 / 26,3 / 62,0 |

El autor indica que el ajuste modificó las puntuaciones de benchmark en menos de 1,7 puntos (dentro del ruido). SmolLM2-135M supera claramente al modelo, pero con aproximadamente 435 veces más tokens de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (pesos de 98M en fp32 ≈ 394 MB; en fp16 ≈ 197 MB; en int8 ≈ 98 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo se entrenó en T4 de Kaggle, por lo que T4, RTX 3060, RTX 4090, A100 y H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 2 GB o más; también funciona en CPU.
- Opciones de despliegue: `transformers` estándar (pipeline de text-generation), text-generation-inference (etiqueta del repo) y endpoints compatibles. No se documentan pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: aproximadamente 25 tokens por segundo en 2 hilos de CPU según el autor; en GPU la latencia es muy baja pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Params | Tokens de entrenamiento | HellaSwag | ARC-Easy | ARC-Challenge | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Bhanu-98M | 98M | 4,6B | 32,9 | 47,6 | 26,3 | Apache 2.0 | Hugging Face |
| GPT-2 | 124M | no publicado | 31,4 | 40,4 | 22,4 | MIT | Hugging Face, ampliamente integrado |
| Pythia-160M | 162M | 300B | 30,5 | 40,7 | 24,5 | Apache 2.0 | Hugging Face, EleutherAI |
| SmolLM2-135M | 135M | 2.000B | 43,7 | 58,3 | 29,0 | Apache 2.0 | Hugging Face, HuggingFaceTB |

Bhanu-98M supera a GPT-2 y Pythia-160M en las tres pruebas de razonamiento con menos parámetros y muchos menos tokens, pero queda por debajo de SmolLM2-135M, que dispone de un presupuesto de entrenamiento muy superior.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: 3,5 de exact match en TriviaQA y 1,9 en Natural Questions en modo closed book. No debe usarse como fuente de hechos sin recuperación previa.
- Riesgo elevado de alucinación en preguntas abiertas; el autor recomienda explícitamente usarlo con el texto de contexto y no como base de conocimiento.
- Solo soporta inglés; no se documenta multilingüismo.
- Longitud de contexto no documentada: conviene verificar experimentalmente el límite antes de usarlo con documentos largos.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Sesgos no evaluados: no hay análisis publicado de sesgos de género, raza o ideológicos; al entrenarse sobre FineWeb-Edu y SmolLM-Corpus hereda los sesgos de esas fuentes.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de 98M con conocimiento factual escaso, su utilidad en producción queda restringida a tareas extractivas o de bajo riesgo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema mínimo, sin garantías de mantenimiento ni soporte de la comunidad.
- El ajuste apenas modifica los benchmarks del modelo base (menos de 1,7 puntos), lo que sugiere una capacidad de razonamiento limitada que el fine-tuning no corrige.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshBhanushali7705/Bhanu-98M
- Modelo base: https://huggingface.co/HarshBhanushali7705/Bhanu-98M-Base
- Blog del autor: https://harshbhanushali.in/blog/bhanu-98m-llm-from-scratch
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM-Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Smol-SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
- Dataset Natural Questions: https://huggingface.co/datasets/google-research-datasets/nq_open
- Dataset Databricks Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
