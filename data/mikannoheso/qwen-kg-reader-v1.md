# mikannoheso/qwen-kg-reader-v1

## Resumen

qwen-kg-reader-v1 es un modelo de lenguaje especializado en lectura comprensiva para sistemas RAG (retrieval-augmented generation) sobre Wikipedia en japones. Lo desarrolla el usuario mikannoheso como parte del trabajo final del curso Matsuo Lab LLM 2 (2026). El modelo recibe varios documentos de referencia junto con una pregunta anotada con un "grafo de razonamiento" generado mecanicamente, y devuelve en formato JSON una respuesta corta junto con el chunk_id del documento que sirve como evidencia.

Tecnicamente se trata de un ajuste fino mediante LoRA (r=16, alpha=32) sobre mikannoheso/qwenplus3, que a su vez deriva de Qwen/Qwen3.5-0.8B. El resultado se fusiono en un modelo denso de 752 millones de parametros con la misma arquitectura que el modelo base. El entrenamiento fue deliberadamente ligero: una sola epoca, 346 ejemplos utiles tras filtrado, 17 minutos en una GPU T4 de Google Colab.

Su relevancia es acotada y experimental: el propio autor indica que corresponde a la cuarta generacion de experimentos (run054c) y que no fue el modelo usado en la entrega final (run080). Resulta interesante como ejemplo de ajuste fino de bajo coste orientado a una tarea muy concreta (extraccion de respuestas con cita de fuente) sobre un modelo pequeno de la familia Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-0.8B, tag qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso secuencias de 1.536 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors fp16; no se publican GGUF) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva exactamente la arquitectura de Qwen3.5-0.8B; solo cambian los valores de los pesos tras el ajuste fino. Se aplico LoRA con r=16, alpha=32, dropout=0.05 sobre las proyecciones q/k/v/o y gate/up/down, con learning rate 1.5e-4, scheduler cosine, warmup de 5 pasos, weight decay 0.01, batch efectivo 1x16 por acumulacion de gradientes, una epoca, precision fp16 y gradient checkpointing. La perdida se calculo unicamente sobre la parte de la respuesta. Posteriormente el adaptador se fusiono en el modelo base.

Los datos proceden de un bundle construido a partir de cl-nagoya/auto-wiki-qa, JSQuAD (JGLUE), JaQuAD y cl-nagoya/auto-wiki-qa-nemotron. Cada ejemplo incluye el articulo de la pregunta mas cinco articulos adicionales del mismo dataset. Se eliminaron preguntas duplicadas y se anadio de forma automatica una anotacion de "grafo de razonamiento" derivada de los terminos de la pregunta y los interrogativos. Tras el filtrado quedaron 1.364 ejemplos, de los que 300 se reservaron para validacion y 1.064 para entrenamiento; de estos se priorizaron los casos con dos o mas articulos de referencia, seleccionando 640 (seed 42) y quedando 346 que cabian en 1.536 tokens con la respuesta incluida. No hubo correccion ni seleccion manual ni generacion por otros modelos. El conjunto de preguntas de la evaluacion final (questions.json) no se uso en ninguna fase.

## Capacidades

- Generacion de respuestas cortas extractivas a partir de multiples documentos de referencia en japones.
- Salida estructurada en JSON con los campos reasoning, answer y chunk_id.
- Citacion de la fuente: identifica el chunk_id del documento que contiene la evidencia.
- Lectura de anotaciones de "grafo de razonamiento" incluidas en el prompt del usuario.
- Manejo de prompts con varios documentos etiquetados como [chunk_id: ... | articulo: ...].
- Capacidad conversacional y de generacion de texto heredada del modelo base Qwen3.5-0.8B.
- Soporte de tool calling: no disponible (no se documenta en la model card).
- Modo thinking, vision o audio: no disponible.
- Capacidades multilingues: limitadas al japones en la practica; el modelo base soporta mas idiomas, pero el ajuste esta orientado a ja.

## Casos de uso

- RAG sobre Wikipedia japonesa: dado un conjunto de articulos recuperados y una pregunta, el modelo devuelve la respuesta corta y el chunk_id de la evidencia, lo que permite construir pipelines de question answering con trazabilidad de la fuente.
- Verificacion de recuperacion en sistemas RAG: el chunk_id devuelto sirve para evaluar si el retriever aporto el documento correcto, actuando como juez de relevancia en experimentos de recuperacion.
- Extraccion de respuestas con cita para asistentes documentales: en un buscador interno en japones, el modelo puede generar respuestas breves acompanadas del identificador del fragmento que las respalda.
- Prototipado academico y docencia: por su tamano (752 M) y su entrenamiento en una T4 en 17 minutos, es util como ejemplo reproducible de ajuste fino LoRA para tareas de lectura comprensiva.
- Evaluacion de estrategias de prompting con grafos de razonamiento: permite comparar el efecto de anadir anotaciones estructuradas en el prompt sobre la precision de la respuesta y la seleccion de evidencia.
- Filtrado de pares pregunta-documento en la construccion de datasets: puede emplearse para descartar ejemplos donde la evidencia no este clara, aunque con supervision humana dado su tamano reducido.
- Base para experimentos de destilacion o ajuste adicional: al ser un modelo pequeno con licencia Apache-2.0, sirve como punto de partida para tareas de QA extractivo en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica cabe en GPUs consumer con 4-6 GB o mas.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o se aplica bitsandbytes) el modelo ocuparia del orden de 0,4-0,8 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien T4, L4, A10, A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (libreria declarada), y previsiblemente vLLM o TGI al ser arquitectura Qwen3.5; llama.cpp u Ollama requeririan convertir los pesos a GGUF, conversion no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen-kg-reader-v1 | 752 M | no disponible | ja | Apache-2.0 | Ajuste LoRA para RAG con cita de chunk_id |
| Qwen/Qwen3.5-0.8B | 0,8 B (aprox.) | no disponible | multilingue | Apache-2.0 | Modelo base; capacidades generales, sin especializacion en RAG japones |
| mikannoheso/qwenplus3 | no disponible | no disponible | no disponible | no disponible | Punto de partida del ajuste; ya entrenado sobre Qwen3.5-0.8B con datos permitidos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de un curso: el autor indica que corresponde a run054c y que no fue el usado en la entrega final, por lo que no debe tratarse como una version de referencia.
- Entrenado con solo 346 ejemplos utiles y una epoca; la cobertura de dominios y estilos de pregunta es muy limitada.
- Orientado exclusivamente al japones; su rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente para la tarea objetivo.
- Riesgo de alucinacion: aunque el formato de salida incluye chunk_id, no hay garantia de que la respuesta este respaldada por el documento citado; conviene validar la evidencia de forma automatica.
- Dependencia del formato de prompt: espera secciones 【資料一覧】 y 【質問】 con etiquetas [chunk_id: ... | 記事: ...] y anotaciones de grafo de razonamiento; fuera de ese formato el comportamiento puede degradarse.
- Longitud de contexto efectiva: el entrenamiento uso 1.536 tokens; prompts con muchos documentos largos pueden exceder la ventana util y truncar la evidencia.
- Datos de entrenamiento derivados de auto-wiki-qa, JSQuAD y JaQuAD, con licencias CC BY-SA 4.0 y CC BY-SA 3.0; aunque el modelo se publica como Apache-2.0, la procedencia de los datos conviene revisarla para usos comerciales.
- Sin cuantizaciones oficiales ni benchmarks publicados; el soporte en herramientas de despliegue (vLLM, llama.cpp) no esta verificado por el autor.
- Trazas de sesgo heredadas del modelo base y de Wikipedia en japones, no evaluadas en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikannoheso/qwen-kg-reader-v1
- Modelo base del ajuste: https://huggingface.co/mikannoheso/qwenplus3
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset cl-nagoya/auto-wiki-qa-nemotron: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa-nemotron
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
