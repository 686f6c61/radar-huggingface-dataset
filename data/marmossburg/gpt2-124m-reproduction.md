# marmossburg/gpt2-124m-reproduction

## Resumen

`marmossburg/gpt2-124m-reproduction` es una reproducción desde cero de GPT-2 en su variante de 124 millones de parámetros, desarrollada por el usuario marmossburg. El modelo base se entrenó con el tutorial de nanoGPT de Andrej Karpathy sobre el subconjunto `sample-10BT` de FineWeb-Edu, usando ocho A100 de 40 GB en bfloat16 y 524.288 tokens por actualización durante 19.072 pasos (aproximadamente una época).

Sobre esa base se han publicado dos ramas de ajuste supervisado (SFT) con TRL sobre Smol-SmolTalk: una orientada a chat técnico conciso y otra previa con 24.000 conversaciones de un solo turno. El repositorio incluye los checkpoints, el tokenizador, la plantilla de chat y los scripts de preparación de datos y entrenamiento.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible y didáctica de un pipeline completo de preentrenamiento y SFT a escala 124M, con métricas publicadas y código abierto, útil para validar infraestructura de entrenamiento antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 124 millones (según el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la model card (compatible con GGUF vía llama.cpp según la evaluación descrita) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | PyTorch / safetensors (librería `pytorch`, tamaño del repo 3,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la arquitectura y el tokenizador de GPT-2, con una ventana de contexto de 1.024 tokens. El preentrenamiento se realizó desde cero siguiendo el tutorial de nanoGPT de Karpathy, sobre FineWeb-Edu `sample-10BT`, con ocho GPU A100 de 40 GB, precisión bfloat16 y 524.288 tokens por actualización. El entrenamiento duró 19.072 pasos, aproximadamente una época, y finalizó con una pérdida de entrenamiento de 3,109554, una pérdida de validación de 3,0744 y una precisión de 30,59% en HellaSwag.

El ajuste supervisado se hizo con Hugging Face TRL sobre una RTX 5090, partiendo del paso 19.072 del preentrenamiento. La rama "Smol-SmolTalk" usó 24.000 conversaciones de un solo turno en dos rondas de 12.000, con 3.000 actualizaciones, 7.608.337 tokens de entrenamiento (incluyendo prompts y respuestas, excluyendo padding), batch de 8 conversaciones, AdamW fusionado con tasa de aprendizaje constante de 0,00002 sin warmup, weight decay de 0,01, recorte de norma de gradiente a 1,0, bfloat16 y semilla 42. Se entrenó únicamente sobre la respuesta del asistente y su token de fin, filtrando conversaciones que cupieran en 1.024 tokens de GPT-2. La rama "Concise chat" más reciente partió también del paso 19.072 (no reanudó el checkpoint 3.000) y usó 4.152 conversaciones durante dos épocas, con chat técnico multi-turno y conciso. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con completado de contexto de hasta 1.024 tokens.
- Chat de un solo turno y multi-turno tras el ajuste supervisado, con plantilla de chat incluida en los checkpoints.
- Respuestas técnicas concisas en la rama "Concise chat".
- Razonamiento básico y respuesta a preguntas sencillas, con calidad limitada propia de un modelo de 124M.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de pensamiento, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Docencia y reproducción de pipelines de preentrenamiento: el repositorio incluye scripts (`prepare_sft.py`, `finetune.py`, `generate_local.py`) y métricas por paso, lo que permite estudiar el efecto de cada hiperparámetro en un modelo pequeño antes de escalar.
- Validación de infraestructura de entrenamiento: con 124M de parámetros y contexto de 1.024 tokens, sirve para comprobar el funcionamiento de un clúster, el pipeline de datos o la configuración de TRL sin coste elevado.
- Experimentos de ajuste fino comparativos: las dos ramas de SFT con datos y métricas distintos permiten estudiar cómo afecta el volumen y la naturaleza de los datos de instrucción a la pérdida y a la precisión por token en un modelo pequeño.
- Generación de texto de demostración en local: puede ejecutarse con PyTorch y tiktoken mediante `generate_local.py`, o con llama.cpp, para pruebas de completado en entornos sin GPU de gama alta.
- Base para investigación sobre alucinación y repetición en modelos pequeños: la model card documenta fallos concretos (pérdida de instrucciones dentro de un turno, repetición de frases ante "hello"), lo que lo convierte en un caso de estudio controlado.
- Prototipado de interfaces de chat: la plantilla de chat y el ejemplo de `apply_chat_template` permiten integrar el modelo en una interfaz conversacional mínima para pruebas de concepto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (paso 19.072) | 3,109554 |
| Perdida de validacion (paso 19.072) | 3,0744 |
| Precision en HellaSwag | 30,59% |

Evaluación de las ramas de ajuste supervisado sobre 50 conversaciones retenidas (precisión por token de respuesta):

| Paso de ajuste | Ejemplos vistos | Perdida retenida | Precision por token |
|---:|---:|---:|---:|
| 0 (base preentrenada) | 0 | 2,497597 | 51,79% |
| 1.500 | 12.000 | 1,429402 | 65,59% |
| 3.000 | 24.000 | 1,337016 | 66,94% |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. La model card advierte que las dos ramas de ajuste tienen conjuntos de evaluación distintos y que sus puntuaciones no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 250 MB para los pesos de 124M, más la caché KV para 1.024 tokens; en cuantización de 8 bits o 4 bits, por debajo de 200 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento del ajuste fino se realizó en una RTX 5090, y el preentrenamiento en ocho A100 de 40 GB.
- Cabe en cualquier GPU de consumo, incluidas GTX 1060, RTX 3060, RTX 4090 y similares, así como en CPU.
- Opciones de despliegue: PyTorch con Transformers 4.57.3 (ejemplo incluido en la model card), tiktoken con `generate_local.py` y llama.cpp (se menciona una prueba local en chat con decodificación voraz).
- Latencia y throughput: no disponibles de forma numérica; por el tamaño del modelo se espera una generación muy rápida en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marmossburg/gpt2-124m-reproduction | 124M | 1.024 | HellaSwag 30,59% | No disponible | Hugging Face |
| GPT-2 124M oficial (OpenAI) | 124M | 1.024 | No disponible en la información | No disponible en la información | Hugging Face / OpenAI |
| SmolLM2-135M | 135M | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |

La comparativa se limita a modelos de tamaño equivalente; no se dispone de datos de benchmarks de las alternativas en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre FineWeb-Edu y Smol-SmolTalk, hereda los sesgos de esos corpus.
- Riesgo de alucinación alto para su tamaño: la model card documenta que el modelo pierde el hilo de una petición dentro de un mismo turno, discute un plátano maduro sin responder a la pregunta sobre su color y responde "My Dog" cuando el turno anterior indicaba que el perro se llamaba Pepper.
- Repetición de frases: en una prueba local con llama.cpp y decodificación voraz, el checkpoint final repitió la misma frase ante "hello" y siguió repitiéndola tras una corrección del usuario.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens y entrenamiento únicamente en inglés.
- Restricciones de licencia: la licencia no está disponible; no debe asumirse uso comercial permitido sin confirmación del autor.
- Las dos ramas de ajuste se evaluaron con conjuntos retenidos distintos, por lo que sus métricas no son comparables entre sí.
- El repositorio ocupa 3,5 GB por incluir múltiples checkpoints, el estado del optimizador y el planificador; conviene descargar solo la subcarpeta necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marmossburg/gpt2-124m-reproduction
- Rama de chat conciso: https://huggingface.co/marmossburg/gpt2-124m-chat
- Rama Smol-SmolTalk: https://huggingface.co/marmossburg/gpt2-124m-smoltalk
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Smol-SmolTalk (versión fijada): https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk/tree/f73fe857d519ff6ac5af2ea67c4d3834da7b8bcc
- Tutorial de nanoGPT de Andrej Karpathy: https://www.youtube.com/watch?v=l8pRSuU81PU
