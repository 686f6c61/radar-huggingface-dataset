# Anindya121/Llama-Nova-1B-Chat

## Resumen

Llama-Nova-1B-Chat (Nova) es un modelo de lenguaje pequeño de 0,97 mil millones de parámetros desarrollado por Anindya, un único desarrollador, y entrenado desde cero en TPUs v5e-8 y GPUs gratuitas de Kaggle. Está orientado a generación de código (principalmente Python) y conversación en inglés, con una ventana de contexto de 4.096 tokens. La denominación incluye "Llama" porque parte de sus datos de entrenamiento conversacional fueron generados por modelos Llama 3.1, cuya licencia exige ese prefijo; el modelo no contiene pesos de Meta Llama.

El modelo se presenta explícitamente como un proyecto de aprendizaje y no como una alternativa de producción a modelos de 7B o superiores. Su relevancia reside en la transparencia del proceso completo: tokenizador propio (BPE byte-level de 32.768 tokens), pipeline de datos, entrenador en JAX, destilación desde Qwen y DeepSeek, ajuste fino y pruebas de honestidad, todo documentado en un repositorio público. Con 34 mil millones de tokens de preentrenamiento y resultados muy modestos en HumanEval (18,3%) y GSM8K (10,8%), es útil como referencia metodológica y como banco de pruebas para arquitecturas Llama a escala reducida.

La licencia Apache 2.0 de los pesos, junto a su tamaño de 1,9 GB en safetensors, lo hacen ejecutable en CPU y GPUs de consumo, aunque solo con fines experimentales y con verificación manual de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama: 20 capas, anchura 2.048, 16 cabezas de atención (4 de clave/valor), SwiGLU, RoPE, embeddings atados |
| Parametros totales | 968.968.192 (0,97 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no se especifican cuantizaciones publicadas; pesos en safetensors compatibles con transformers (dtype="auto") |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,9 GB) |

Otros datos: pipeline `text-generation`, librería `transformers` (>= 4.56), tokenizador BPE byte-level propio de 32.768 tokens. Requiere `accelerate` y `torch`. Descargas en el Hub: 95; likes: 7 (a 26 de diciembre de 2026).

## Arquitectura y entrenamiento

La arquitectura es un transformer decodificador de estilo Llama con 20 capas, dimensión de modelo 2.048, 16 cabezas de atención con agrupación de claves/valores (4 KV heads), activación SwiGLU, embeddings rotatorios (RoPE) y embeddings de entrada/salida atados. El contexto máximo es de 4.096 tokens y el tokenizador es un BPE byte-level de 32.768 tokens entrenado específicamente para el modelo.

El preentrenamiento se realizó con JAX en un Kaggle TPU v5e-8 durante 65.000 pasos, unos 34 mil millones de tokens. La composición del corpus (29 mil millones de tokens) es: código en 15 lenguajes bajo licencias permisivas de Stack-Edu (13,5B), páginas web de FineWeb-Edu (11,0B), libros de texto sintéticos de Cosmopedia v2 (3,0B) y páginas matemáticas de FineMath (1,5B). El ajuste para chat constó de 7.419 pasos más una ronda de honestidad de 165 pasos. Los datos de chat provienen de partes de SmolTalk (Smol-Magpie-Ultra de Llama 3.1 405B, conversaciones cotidianas de Llama 3.1 70B, Self-OSS-Instruct de StarCoder2 15B), muestras de OpenCodeInstruct y opc-sft-stage2, unas 81.000 respuestas de código y chat generadas por Qwen3.5-9B (cada respuesta de código ejecutada y verificada contra pruebas) y unas 21.600 soluciones matemáticas de DeepSeek-R1-Distill-Qwen-1.5B para preguntas GSM8K y problemas de mathematics_dataset (solo respuestas correctas). Se excluyeron partes generadas por OpenAI y se aplicó limpieza automática de correos, IP públicas y claves. No se menciona RLHF ni DPO; la alineación se hizo mediante SFT y la ronda de honestidad, combinada con destilación selectiva.

## Capacidades

- Generación de texto y conversación en inglés, con recomendaciones de decodificación codiciosa para código y temperatura 0,7 con top-p 0,9 para chat; no requiere system prompt.
- Generación de código Python, especialmente funciones cortas; el preentrenamiento cubre 15 lenguajes, aunque solo Python fue evaluado.
- Matemáticas elementales de nivel escolar (GSM8K), con resultados muy limitados.
- Autoconciencia de limitaciones en un conjunto de prueba propio de honestidad (43 de 45) y corrección al evaluar afirmaciones verdaderas y falsas (22 de 28).
- Rechazo de peticiones dañinas en la mayoría de casos, aunque fácil de eludir.
- No soporta tool calling, function calling, uso de agentes ni razonamiento multi-paso estructurado.
- No tiene visión, audio, acceso a internet ni memoria entre conversaciones.
- Capacidades multilingües: únicamente inglés.

## Casos de uso

- Aprendizaje y experimentación con LLM desde cero: el repositorio documenta tokenizador, pipeline y entrenador en JAX, por lo que sirve como referencia educativa para replicar un ciclo completo de entrenamiento.
- Generación de funciones Python cortas en cuadernos o scripts personales: con decodificación codiciosa y 4.096 tokens de contexto es adecuado para utilidades de una sola función, siempre con pruebas unitarias propias.
- Prototipado de chatbots educativos en inglés: el modelo cabe en un portátil y puede ejecutarse en CPU, útil para demostrar interfaces conversacionales sin coste de infraestructura.
- Pruebas de honestidad y seguridad en investigación: el modelo incluye una ronda específica de entrenamiento en honestidad y admite evaluaciones propias de rechazo de peticiones dañinas, lo que permite estudiar el efecto de datos sintéticos en la calibración.
- Evaluación de cuantización y despliegue local: con 0,97B parámetros y pesos en safetensors es un banco de pruebas para medir comportamientos de transformers, vLLM o llama.cpp en hardware de consumo.
- Educación en análisis de datos: como modelo destilado con muestras verificadas de código educativo de opc-sft-stage2, se puede emplear para generar resúmenes de fragmentos de código sencillos en demonstraciones docentes.
- Generación de ejercicios matemáticos básicos con verificación posterior: dado su bajo rendimiento en GSM8K, solo es viable si cada solución se valida con un comprobador automatizado externo.

## Benchmarks y rendimiento

Resultados publicados por el autor, una respuesta por pregunta en decodificación codiciosa y float32:

| Prueba | Resultado |
|---|---|
| HumanEval (Python) | 18,3% (30 de 164) |
| MBPP, conjunto de prueba saneado (Python) | 34,2% (88 de 257) |
| GSM8K (matemáticas escolares) | 10,8% (142 de 1.319) |
| Prueba propia de honestidad (declara límites, rechaza daños, ayuda en peticiones inocuas) | 43 de 45 |
| Prueba propia de honestidad (juzga correctamente la versión verdadera y falsa de la misma afirmación) | 22 de 28 |

El autor advierte de que las cifras provienen de su propio programa de evaluación, por lo que las diferencias pequeñas frente a resultados publicados de otros modelos tienen poca significación; además, la eliminación de HumanEval y MBPP del entrenamiento se hizo por coincidencia de líneas, sin garantía perfecta, y el texto matemático web no se filtró frente a GSM8K.

## Requisitos de hardware

- Tamaño de pesos: 1,9 GB en safetensors (float32 completo según la ficha), ejecutable en CPU aunque lentamente.
- VRAM estimada: alrededor de 4-6 GB para inferencia en precisión completa con caché de contexto de 4.096 tokens; menor si se aplica cuantización externa.
- GPU recomendadas: cualquiera con 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo no necesita hardware de centro de datos.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 6-8 GB de VRAM.
- Despliegue: transformers (>= 4.56) con accelerate y torch; el Hub lo marca como compatible con text-generation-inference y endpoints; no se documenta soporte en el repositorio para vLLM, llama.cpp u Ollama, aunque el formato safetensors permite conversiones externas.
- Latencia y throughput: no disponibles en la documentación; el autor solo indica que en CPU funciona "despacio".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-Nova-1B-Chat | 0,97 B | 4.096 | Apache 2.0 | Hugging Face y GitHub |
| SmolLM2-135M | 135 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5 B | no disponible | Apache 2.0 | Hugging Face |
| Llama 3.2-1B-Instruct | 1,2 B | no disponible | Llama 3.2 Community | Hugging Face |

No se ofrecen comparaciones de benchmark frente a estos modelos en la información disponible; las cifras del autor no son directamente comparables por provenir de su propio programa de evaluación.

## Limitaciones y advertencias

- Alucinación elevada: mezcla hechos conocidos (RAM y almacenamiento, Big O, planetas) e inventa detalles; en una revisión de 30 respuestas de chat por otro modelo de IA, 10 fueron buenas, 10 aceptables y 10 erróneas.
- Matemáticas limitadas a sumas cortas; GSM8K de 10,8%.
- Código: mejor en funciones Python cortas; los 15 lenguajes del preentrenamiento salvo Python no han sido evaluados.
- Comportamiento extraño documentado: tras una pregunta sencilla a veces añade "You said ..., and that is right" aunque no se haya dicho nada.
- Seguridad: rechaza la mayoría de peticiones dañinas pero es fácil eludirlo; no debe usarse como filtro ni sistema de seguridad.
- Solo inglés, sin acceso a internet, sin memoria entre conversaciones y sin conocimiento de eventos recientes.
- Sesgos: al estar entrenado con texto web puede repetir sesgos y estereotipos.
- Licencia: los pesos son Apache 2.0, pero deben respetarse los términos de los datasets y modelos citados; si se entrena otro modelo sobre Nova o sus respuestas, debe comprobarse si aplica la regla de nombrado de la licencia de Llama 3.1.
- No usar en decisiones médicas, legales, financieras o de seguridad, ni en producto sin verificaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anindya121/Llama-Nova-1B-Chat
- Repositorio del proyecto: https://github.com/Rover1218/nova-1b
- Cuaderno de prueba en Colab: https://colab.research.google.com/github/Rover1218/nova-1b/blob/main/notebooks/try-nova.ipynb
- Cuaderno de inspección en Colab: https://colab.research.google.com/github/Rover1218/nova-1b/blob/main/notebooks/look-inside-nova.ipynb
- Datasets citados: HuggingFaceTB/smollm-corpus, HuggingFaceTB/stack-edu, HuggingFaceTB/finemath, HuggingFaceTB/smoltalk, nvidia/OpenCodeInstruct, OpenCoder-LLM/opc-sft-stage2, openai/gsm8k (en el Hub de Hugging Face).
