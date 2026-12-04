# kjarni-ai/flan-t5-base

## Resumen

`kjarni-ai/flan-t5-base` es una réplica sin modificaciones de `google/flan-t5-base`, el modelo encoder-decoder de tipo T5 afinado con instrucciones por Google sobre la colección Flan (más de 1000 tareas). El autor del repositorio, kjarni-ai, lo aloja para que pueda ejecutarse localmente a través de Kjarni, una librería nativa (Rust, C++, C#, Go, Python) que no requiere runtime de Python, PyTorch ni ONNX Runtime. El modelo tiene 247.577.856 parámetros y ocupa aproximadamente 990 MB en safetensors.

La relevancia de esta ficha no está en el modelo en sí (idéntico byte a byte al original de Google en la revisión `7bcac572ce56db69c1ea7c8af255c5d7c9672fc2`), sino en el empaquetado: pesos safetensors, configuración y tokenizer idénticos, sin las copias en PyTorch, TensorFlow ni Flax, y con un README que documenta el uso como traductor dentro de Kjarni. El pipeline declarado en Hugging Face es `text-generation`, aunque la model card indica `text2text-generation`, que es la tarea real de T5.

El caso de uso principal que documenta el autor es la traducción entre inglés, alemán y francés mediante instrucciones del tipo "translate English to German: ...", con decodificación por beams (4 beams) que reproduce la salida de `transformers.generate`. El propio autor advierte que la calidad está muy por debajo de un modelo de traducción dedicado y que, para inglés-alemán, es preferible usar los modelos opus-mt del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), afinado con instrucciones (Flan) |
| Parametros totales | 247.577.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (T5 base original: 512 tokens de entrada/salida) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | en, de, fr (declarados); el modelo original de Google esta entrenado principalmente en ingles con tareas multilingues de Flan |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin copias PyTorch, TensorFlow ni Flax) |

## Arquitectura y entrenamiento

El modelo es un T5 base (transformer encoder-decoder con atención completa, sin mecanismos lineales ni SSM) de 250 millones de parámetros, afinado por Google con la colección Flan, que agrupa más de 1000 tareas formuladas como instrucciones en lenguaje natural. El entrenamiento original incluye ajuste por instrucciones sobre tareas de traducción, resumen, respuesta a preguntas y clasificación, entre otras. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles están en el paper arXiv:2210.11416 y en la model card original de Google.

La innovación relevante de este repositorio no es arquitectónica sino de empaquetado: los pesos, la configuración y el tokenizer son idénticos byte a byte al original, y se eliminan las copias en otros frameworks para reducir el tamaño del repo a 1.0 GB. La inferencia se realiza a través de la librería Kjarni, que construye el prompt "translate English to German: ..." y decodifica con 4 beams, reproduciendo la salida de `transformers.generate` en la frase de ejemplo documentada.

## Capacidades

- Generación de texto condicionada por instrucciones cortas: traducción, resumen, respuesta a preguntas y clasificación.
- Traducción entre inglés, alemán y francés mediante prompts del tipo "translate English to German: ...".
- Ejecución local sin Python, PyTorch, ONNX Runtime ni servidor, a través de la librería Kjarni.
- API disponible en Rust, C++ (C++23), C#, Go y Python.
- Soporte de códigos de idioma como `en`, `de`, `fr`, `es` o `ro` en la interfaz de Kjarni.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Traducción EN→DE y EN→FR en aplicaciones de escritorio o embebidas: el modelo se invoca desde Kjarni con una frase y devuelve la traducción en el idioma destino, sin necesidad de desplegar un servidor ni un runtime de Python. Es adecuado para integrar traducción básica en herramientas nativas.
- Traducción offline en entornos sin conectividad: al ejecutarse localmente con pesos safetensors y una librería nativa, puede usarse en dispositivos o redes aisladas donde no se permite llamar a APIs externas.
- Preprocesado multilingüe en pipelines de datos: traducción de campos cortos (títulos, descripciones, mensajes) de inglés a alemán o francés antes de indexar o analizar el contenido.
- Prototipado rápido de funcionalidades de traducción: el modelo sirve para validar una integración con Kjarni en Rust, C++, C#, Go o Python antes de sustituirlo por un modelo de traducción dedicado como opus-mt-en-de.
- Resumen y respuesta a preguntas sobre textos cortos: aunque el autor solo documenta el uso como traductor, el modelo original de Google soporta tareas de resumen y QA con instrucciones, siempre que se respete el límite de contexto del T5 base.
- Integración en aplicaciones de escritorio multiplataforma: la disponibilidad de bindings en C#, Go y C++ permite incorporar traducción a aplicaciones nativas sin añadir dependencias pesadas de machine learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de calidad de traducción (BLEU, COMET); solo indica cualitativamente que la calidad "está muy por debajo de un modelo de traducción dedicado" y que `flan-t5-large` es tres veces más grande y más preciso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 247,6 millones de parámetros en fp32 los pesos ocupan aproximadamente 990 MB, por lo que en fp16 rondarían los 500 MB y en int8 los 250 MB, sin contar activaciones ni caché de atención.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre, como una GTX 1650, RTX 3050 o superiores.
- Cabe en GPU consumer: sí, por el tamaño de los pesos; el autor no publica requisitos mínimos oficiales.
- Opciones de despliegue: la vía documentada es la librería Kjarni (Rust, C++, C#, Go, Python). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificación usa 4 beams y que la salida coincide con la de `transformers.generate` en la frase de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/flan-t5-base | 247,6 M | no disponible (T5 base original: 512) | Traduccion y tareas text2text | Apache 2.0 | Hugging Face, via Kjarni |
| google/flan-t5-base | 247,6 M | no disponible (T5 base original: 512) | Traduccion y tareas text2text | Apache 2.0 | Hugging Face, transformers |
| kjarni-ai/opus-mt-en-de | no disponible | no disponible | Traduccion EN→DE dedicada | no disponible | Hugging Face, via Kjarni |
| kjarni-ai/flan-t5-large | no disponible (aprox. 3x flan-t5-base) | no disponible | Traduccion y tareas text2text | no disponible | Hugging Face, via Kjarni |

El propio autor recomienda opus-mt-en-de y opus-mt-de-en para traducción inglés-alemán por su mayor calidad, y flan-t5-large cuando se necesita más precisión a costa de triplicar el tamaño.

## Limitaciones y advertencias

- Calidad de traducción limitada: el autor advierte explícitamente que está muy por debajo de un modelo de traducción dedicado y que las frases cortas pueden volver sin traducir o con errores.
- Sesgos: no documentados en la información proporcionada; al ser una réplica del modelo de Google, hereda los sesgos del entrenamiento original, que no se detallan aquí.
- Riesgo de alucinación: no cuantificado; el modelo original de Google documenta limitaciones en la model card original y en el paper, no reproducidas en esta ficha.
- Cobertura de idiomas: solo se declaran en, de y fr; el uso con otros códigos como `es` o `ro` está soportado por la interfaz de Kjarni pero no garantizado por el autor.
- Límite de contexto: no confirmado en la información proporcionada; el T5 base original tiene 512 tokens, por lo que textos largos requieren truncado o fragmentación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero kjarni-ai no está afiliado ni respaldado por Google.
- Dependencia de la librería Kjarni: el uso documentado requiere instalar Kjarni; no se publican instrucciones para cargar el modelo directamente con transformers en este repositorio.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/flan-t5-base
- Modelo original: https://huggingface.co/google/flan-t5-base
- Paper de Flan-T5: https://arxiv.org/abs/2210.11416
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni (Linux/macOS): https://kjarni.ai/install.sh
- Instalador de Kjarni (Windows): https://kjarni.ai/install.ps1
- Modelo opus-mt-en-de recomendado por el autor: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo opus-mt-de-en recomendado por el autor: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Modelo flan-t5-large recomendado por el autor: https://huggingface.co/kjarni-ai/flan-t5-large
