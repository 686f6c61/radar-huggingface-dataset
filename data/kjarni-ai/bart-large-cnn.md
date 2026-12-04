# kjarni-ai/bart-large-cnn

## Resumen

bart-large-cnn es un modelo de resumen abstractivo basado en la arquitectura BART (Bidirectional and Auto-Regressive Transformers), desarrollado originalmente por Facebook AI Research y publicado en el paper "BART: Denoising Sequence-to-Sequence Pre-training for Natural Language Generation, Translation, and Comprehension" (arXiv:1910.13461). El modelo ha sido afinado sobre el corpus CNN/DailyMail para la tarea de resumen de noticias en inglés. La versión alojada por kjarni-ai es una redistribución sin modificaciones del checkpoint original `facebook/bart-large-cnn`, empaquetada para su uso con la librería Kjarni.

Kjarni es un runtime nativo (Rust, con bindings para Python, C#, C++, Go y línea de comandos) que permite ejecutar el modelo localmente sin depender de PyTorch, ONNX Runtime, Python ni un servidor. El objetivo es ofrecer inferencia de resumen offline en entornos donde no se desea o no se puede desplegar un stack de Python completo.

El modelo cuenta con aproximadamente 406 millones de parámetros (406.290.432 según los pesos en safetensors), un tamaño de repositorio de 1,6 GB y está especializado exclusivamente en resumen de texto tipo noticia en inglés. No es un modelo generativo de propósito general: su pipeline declarado es `summarization`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder seq2seq) |
| Parámetros totales | 406.290.432 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BART base usa 1024 tokens, pero no se confirma en la ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BART es un modelo encoder-decoder basado en transformer que combina un encoder bidireccional (similar a BERT) con un decoder autorregresivo (similar a GPT). El preentrenamiento se realiza corrompiendo texto con una función de ruido arbitraria (permutación de frases, borrado de tokens, infilling, rotación de documentos) y entrenando el modelo para reconstruir el texto original. Esta formulación lo hace especialmente adecuado para tareas de generación condicionada como el resumen.

El checkpoint `bart-large-cnn` es el resultado del ajuste fino del modelo BART preentrenado sobre el dataset CNN/DailyMail, un corpus de noticias en inglés con pares artículo-resumen. La model card de kjarni-ai no aporta detalles adicionales sobre hiperparámetros de entrenamiento, número de tokens de ajuste fino ni si se aplicaron técnicas de RLHF o DPO. La información disponible indica únicamente que el modelo es "Facebook AI's bart-large-cnn, unchanged", es decir, una copia sin modificaciones del checkpoint original redistribuida para el runtime Kjarni.

## Capacidades

- Generación de resúmenes abstractivos de texto en inglés, especialmente noticias y artículos periodísticos.
- Comprensión lectora y extracción de información relevante del texto fuente.
- Generación de texto condicionada a la entrada (seq2seq), limitada a la tarea de resumen.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- Ejecución local offline a través de la librería Kjarni (CLI, Python, Rust, C#, C++, Go).

## Casos de uso

- Resumen automático de noticias en redacciones digitales: el modelo toma un artículo en inglés y devuelve un resumen de pocas frases, adecuado para generar entradillas o boletines.
- Procesamiento de boletines y newsletters: integrado en un pipeline que recibe correos o feeds RSS en inglés y produce resúmenes antes de su distribución.
- Preprocesado de documentación técnica en inglés: condensar changelogs, notas de versión o documentación extensa en resúmenes breves para revisión humana.
- Indexación y búsqueda semántica: generar resúmenes de documentos largos para almacenarlos como metadatos junto a embeddings, reduciendo el coste de recuperación.
- Monitorización de medios: resumir automáticamente artículos recopilados por un agregador de noticias para alertar a un equipo sobre temas relevantes.
- Despliegue en entornos sin Python ni servidor: al ejecutarse con Kjarni como librería nativa, puede integrarse en aplicaciones de escritorio, herramientas CLI o servicios embebidos donde no se quiere instalar PyTorch ni un servidor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos, más memoria para activaciones y buffers de atención; en la práctica se recomienda al menos 2-3 GB de VRAM o RAM.
- El modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en CPU.
- GPU recomendadas para mayor throughput: A100, H100 o RTX 4090; no obstante, al ser un modelo de 406 M de parámetros, una GPU de gama media es suficiente.
- Opciones de despliegue: la vía principal documentada es la librería Kjarni (CLI, Python, Rust, C#, C++, Go). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/bart-large-cnn | 406 M | no disponible | Resumen (inglés) | MIT | Hugging Face (runtime Kjarni) |
| facebook/bart-large-cnn | 406 M | no disponible | Resumen (inglés) | MIT | Hugging Face (transformers) |
| facebook/bart-large-xsum | 406 M | no disponible | Resumen extremo (inglés) | MIT | Hugging Face (transformers) |
| google/pegasus-cnn_dailymail | ~568 M | no disponible | Resumen (inglés) | Apache 2.0 | Hugging Face (transformers) |

## Limitaciones y advertencias

- El modelo solo procesa inglés; no es adecuado para resumir textos en castellano u otros idiomas.
- Está especializado en texto tipo noticia; su rendimiento puede degradarse en dominios muy distintos (legal, médico, técnico) sin un ajuste adicional.
- Riesgo de alucinación: como todo modelo generativo, puede introducir información no presente en el texto fuente, especialmente en resúmenes de documentos largos o ambiguos.
- Sesgos: al haberse entrenado sobre CNN/DailyMail, puede heredar sesgos presentes en la cobertura periodística en inglés.
- Limitación de longitud de entrada: no se especifica en la ficha la ventana de contexto efectiva; BART está diseñado para entradas relativamente cortas, por lo que artículos muy largos pueden truncarse.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Facebook AI y del dataset CNN/DailyMail.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una redistribución reciente (creada el 2026-12-04) sin validación comunitaria.
- La librería Kjarni es necesaria para el flujo de uso documentado; no se detallan alternativas de despliegue estándar en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/bart-large-cnn
- Modelo base: https://huggingface.co/facebook/bart-large-cnn
- Paper BART: https://arxiv.org/abs/1910.13461
- Kjarni: https://kjarni.ai
