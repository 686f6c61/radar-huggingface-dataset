# dunli5107/Nenya-1-QAPT-Research

## Resumen

Nenya-1-QAPT-Research es un archivo de investigación publicado por el usuario independiente dunli5107 que contiene versiones cuantizadas del modelo base contrastivelabs/Nenya-1, un modelo de arquitectura mixture-of-experts (MoE). El repositorio agrupa tres variantes principales listas para inferencia: Nenya-1-Q4-QAPT (proyecciones empaquetadas de 4 bits con activaciones BF16), Nenya-1-Q2-QAPT (códigos de proyección de 2 bits) y Nenya-1-W4A8-QAPT (activaciones cuantizadas), además de checkpoints intermedios, deltas de reconstrucción y metadatos de calibración.

El proyecto explora técnicas de cuantización post-entrenamiento (QAPT, presumiblemente quantized-aware post-training) implementadas con código Python personalizado y kernels Triton, lo que lo convierte en un banco de pruebas técnico para investigar el compromiso entre precisión, tamaño de almacenamiento y rendimiento en modelos MoE. El autor advierte explícitamente de que se trata de un archivo personal de trabajo, no respaldado por los autores originales de Nenya-1, y de que el repositorio raíz no puede cargarse como un único modelo de Transformers.

La relevancia de este repositorio es metodológica: documenta el proceso completo de cuantización con sumas de verificación SHA-256, layouts de candidatos, parámetros de calibración y conjuntos de datos de entrenamiento fijados por revisión, lo que permite reproducir los experimentos. El desarrollo se realizó en una NVIDIA A100 de 40 GB y el repositorio ocupa 145,7 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), según etiquetas del repositorio; detalles de capas y configuración no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4 (proyecciones empaquetadas de 4 bits con activaciones BF16), Q2 (códigos de proyección de 2 bits, con tasa efectiva superior a 2 bits por metadatos de grupo y componentes de mayor precisión), W4A8 (pesos de 4 bits y activaciones de 8 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; requiere código Python personalizado y kernels Triton para su carga |
| Modelo base | contrastivelabs/Nenya-1 (revisión 2de395ba2ca76ae229e8f4fec1983d8c4a57923b) |
| Tamano del repositorio | 145,7 GB |
| GPU de desarrollo | NVIDIA A100 40 GB |

## Arquitectura y entrenamiento

El modelo base Nenya-1 emplea una arquitectura mixture-of-experts según las etiquetas del repositorio, aunque no se proporcionan detalles sobre número de expertos, dimensión oculta, número de capas ni mecanismo de enrutamiento. Las variantes cuantizadas sustituyen las proyecciones del modelo original por representaciones empaquetadas: Q4 usa códigos de 4 bits con activaciones en BF16; Q2 reduce las proyecciones a códigos de 2 bits, aunque el autor señala que los metadatos de grupo y los componentes de mayor precisión elevan la tasa efectiva por encima de 2 bits; W4A8 explora además la cuantización de activaciones a 8 bits. El runtime se implementa con código Python personalizado y kernels Triton, lo que implica que la inferencia depende de código no estándar que debe revisarse antes de ejecutarse.

El proceso de cuantización se calibró y evaluó con un conjunto de datos documentado con revisiones fijadas: GSM8K (split de entrenamiento, MIT), SST-2 (split binario de entrenamiento, licencia desconocida), SQuAD (split de entrenamiento, CC BY-SA 4.0), Hermes function calling de Nous Research (Apache 2.0), UltraChat 200k de Hugging Face H4 (MIT), WikiText-2 (CC BY-SA 3.0 y GFDL), ToolACE (prompts de decisión de herramientas, Apache 2.0) y Glaive function calling v2 (prompts de decisión de herramientas, Apache 2.0). El archivo incluye parámetros de suavizado, actualizaciones aprendidas de escala y offset, momentos de calibración de cabezas agregadas y dos archivos ZIP de codebooks, lo que sugiere un esquema de cuantización con codebooks y calibración por capa. No se documenta el número de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés, con el modelo base orientado a tareas generales de lenguaje.
- Razonamiento matemático y resolución de problemas, evidenciado por el uso de GSM8K en el conjunto de calibración.
- Comprensión lectora y respuesta a preguntas sobre contexto, evidenciado por SQuAD.
- Clasificación de sentimiento, evidenciado por SST-2; el autor advierte de que las puntuaciones de clasificación caen sustancialmente en la variante Q2.
- Soporte de function calling y decisión de invocación de herramientas, evidenciado por los conjuntos Hermes function calling, ToolACE y Glaive function calling v2.
- Conversación multi-turno, evidenciado por UltraChat 200k.
- Modelado de lenguaje general, evidenciado por WikiText-2.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de técnicas de cuantización en modelos MoE: el repositorio permite comparar Q4, Q2 y W4A8 sobre el mismo modelo base con conjuntos de calibración fijados por revisión, lo que resulta adecuado para investigar el compromiso entre tasa de bits y precisión en tareas de matemáticas, clasificación y QA.
- Despliegue de inferencia en memoria reducida: la variante Q4 empaqueta las proyecciones en 4 bits con activaciones BF16 y puede cargarse con el runtime incluido en la carpeta HF-ready/Nenya-1-Q4-QAPT, pensada como punto de partida para entornos con VRAM limitada.
- Integración de function calling en pipelines de agentes: el modelo base se calibró con conjuntos de decisión de herramientas (Hermes, ToolACE, Glaive v2), por lo que es adecuado para prototipos de selección de herramientas en inglés, siempre que se valide el comportamiento tras la cuantización.
- Investigación reproducible de cuantización: el archivo archive.json incluye recuentos de bytes y SHA-256 de cada payload, además de layouts de 65 candidatos de servidor, lo que permite reproducir exactamente una configuración fijando la revisión del repositorio.
- Análisis de reconstrucción y deltas: los directorios deltas e intermediate contienen tensores auxiliares para reconstruir configuraciones previas, útiles para estudiar cómo evoluciona la cuantización entre etapas.
- Benchmarking de kernels Triton: al incluir kernels Triton personalizados, el repositorio sirve para medir el rendimiento real de proyecciones empaquetadas frente al almacenamiento, aunque el autor advierte de que el tamaño de almacenamiento por sí solo no establece una ganancia de throughput.
- Prototipado de clasificación y sentimiento en inglés: la variante Q4 puede usarse para tareas de clasificación binaria (SST-2) en entornos de investigación, con la advertencia de que Q2 degrada sustancialmente estas puntuaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona cualitativamente que en Q2 algunas puntuaciones de tareas, especialmente de clasificación, caen sustancialmente, y que W4A8 explora activaciones cuantizadas sin que el tamaño de almacenamiento implique una ganancia de throughput, pero no se incluyen tablas numéricas de MMLU, HumanEval, GSM8K ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 145,7 GB, pero cada carpeta HF-ready contiene solo una variante; el tamaño de cada variante individual no se detalla.
- GPU de desarrollo: NVIDIA A100 de 40 GB, según la model card.
- GPU recomendadas: no disponibles; el autor solo documenta la A100 40 GB como entorno de desarrollo.
- Cabe en GPU de consumo: no disponible; no se indica si alguna variante cabe en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: runtime personalizado con Python y kernels Triton incluido en cada carpeta HF-ready (Q4, Q2, W4A8). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el repositorio raíz no puede cargarse como un único modelo de Transformers.
- Latencia y throughput: no disponibles. El autor advierte de que el tamaño de almacenamiento por sí solo no establece una ganancia de throughput y que estos experimentos no demuestran ejecución nativa en tensor cores de 2 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nenya-1-QAPT-Research (Q4/Q2/W4A8) | No disponible | No disponible | Sin benchmarks numéricos publicados | Apache 2.0 | Hugging Face, requiere código personalizado |
| contrastivelabs/Nenya-1 (base) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea). El único punto de comparación documentado es el modelo base contrastivelabs/Nenya-1, del que no se detallan parámetros, contexto ni resultados.

## Limitaciones y advertencias

- Archivo personal de investigación: el autor indica explícitamente que los autores originales de Nenya-1 no han respaldado estos experimentos.
- Código personalizado y kernels Triton: es obligatorio revisar el código Python y Triton antes de ejecutarlo; el repositorio raíz no puede cargarse como un único modelo de Transformers.
- Degradación en Q2: algunas puntuaciones de tareas, especialmente de clasificación, caen sustancialmente en la variante de 2 bits.
- Tasa de bits efectiva: en Q2, los metadatos de grupo y los componentes de mayor precisión hacen que la tasa efectiva supere los 2 bits.
- Sin ganancia de throughput demostrada: el tamaño de almacenamiento por sí solo no establece una mejora de rendimiento, y estos experimentos no demuestran ejecución nativa en tensor cores de 2 bits.
- Tensores parciales: los tensores intermedios y los deltas pueden requerir código de investigación separado y no funcionan por sí solos; los deltas necesitan el padre correspondiente.
- Idiomas: solo inglés.
- Licencias de los datos de calibración: SST-2 figura con licencia desconocida; SQuAD es CC BY-SA 4.0 y WikiText-2 es CC BY-SA 3.0 y GFDL, por lo que deben revisarse los términos originales y de aguas abajo antes de redistribuir.
- Datos excluidos: el archivo excluye ejemplos de entrenamiento en bruto y respuestas de evaluación.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Uso comercial: la licencia del repositorio es Apache 2.0, pero deben consultarse los LICENSE y NOTICE incluidos para la atribución upstream y las licencias de los conjuntos de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research
- Modelo base: https://huggingface.co/contrastivelabs/Nenya-1/tree/2de395ba2ca76ae229e8f4fec1983d8c4a57923b
- Variante Q4: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/HF-ready/Nenya-1-Q4-QAPT
- Variante Q2: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/HF-ready/Nenya-1-Q2-QAPT
- Variante W4A8: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/HF-ready/Nenya-1-W4A8-QAPT
- Índice de checkpoints: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/blob/main/archive.json
- Previews: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/HF-preview
- Modelos intermedios: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/intermediate
- Experimentos: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/experiments
- Deltas: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/deltas
- Metadatos compartidos: https://huggingface.co/dunli5107/Nenya-1-QAPT-Research/tree/main/candidate-metadata/shared
- GSM8K (OpenAI): https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
- SST-2 (Stanford NLP): https://huggingface.co/datasets/stanfordnlp/sst2/tree/8d51e7e4887a4caaa95b3fbebbf53c0490b58bbb
- SQuAD (Rajpurkar et al.): https://huggingface.co/datasets/rajpurkar/squad/tree/7b6d24c440a36b6815f21b70d25016731768db1f
- Hermes function calling (Nous Research): https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
- UltraChat 200k (Hugging Face H4): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k/tree/8049631c405ae6576f93f445c6b8166f76f5505a
- WikiText-2 (Salesforce): https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3
- ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE/tree/6bda777c88d21e5a204703c1ee45597a8fa4f734
- Glaive function calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2/tree/e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac
