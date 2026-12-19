# kjarni-ai/bart-large-cnn

## Resumen

`kjarni-ai/bart-large-cnn` es un reempaquetado del modelo `facebook/bart-large-cnn` de Facebook AI, publicado por kjarni-ai para su uso dentro de la librería Kjarni. No introduce cambios en los pesos: el modelo card indica explícitamente que se trata del original "unchanged", alojado para ejecutarse en local sin runtime de Python, sin PyTorch, sin ONNX Runtime y sin servidor. Está orientado a la tarea de resumen de texto en inglés de estilo periodístico.

El modelo base es BART (Bidirectional and Auto-Regressive Transformer), un transformer encoder-decoder de tipo seq2seq con unos 406 millones de parámetros de pesos, afinado sobre el dataset `cnn_dailymail` para generar resúmenes abstractivos. El repositorio ocupa aproximadamente 1,6 GB y los pesos se distribuyen en formato safetensors.

Su relevancia actual es de tipo práctico más que de investigación: permite incorporar resumen automático en aplicaciones nativas (CLI, Rust, C#, C++23, Go, Python) mediante la librería Kjarni, con descarga bajo demanda en el primer uso y ejecución completamente offline. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder seq2seq) |
| Parametros totales | 406.290.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BART-large trabaja habitualmente con 1024 tokens de entrada, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BART-large estándar: un transformer encoder-decoder con mecanismo de atención completo, preentrenado originalmente por Facebook AI mediante denoising autoencoding (corrupción de texto y reconstrucción) y posteriormente afinado para resumen abstractivo sobre el dataset `cnn_dailymail`. El repositorio de kjarni-ai no modifica la arquitectura ni los pesos; únicamente los reempaqueta para su carga desde la librería Kjarni.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO. El tag `dataset:cnn_dailymail` y la referencia `arxiv:1910.13461` (el paper de BART) son los únicos indicios documentados. La innovación destacable de este repositorio no es algorítmica sino de despliegue: ejecución nativa sin dependencias de Python ni de frameworks de inferencia externos.

## Capacidades

- Generación de resúmenes abstractivos de texto en inglés, especialmente noticias y artículos de estilo periodístico.
- Salida de resumen de longitud controlable de forma implícita por el contenido de entrada (el ejemplo del model card produce resúmenes de varias frases).
- Ejecución completamente offline una vez descargado el modelo (aproximadamente 1,6 GB en el primer uso).
- Integración mediante API nativa en Python (`kjarni.Summarizer`), Rust (`kjarni::Summarizer`), C# (`Kjarni.Summarizer`), C++23 (`kjarni::Summarizer`) y Go, además de interfaz de línea de comandos (`kjarni summarize`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un modelo seq2seq especializado exclusivamente en resumen.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.

## Casos de uso

- Resumen de noticias en pipelines editoriales: el modelo genera resúmenes abstractivos de artículos en inglés con calidad de referencia CNN/DailyMail, adecuado para titulares ampliados o entradillas automáticas en medios digitales.
- Procesamiento de boletines y comunicados corporativos: integrado vía CLI (`kjarni summarize -q -m bart-large-cnn < article.txt`) permite resumir lotes de documentos en inglés sin levantar un servidor ni depender de Python.
- Aplicaciones de escritorio nativas en Rust, C# o C++: al no requerir runtime de Python ni ONNX Runtime, encaja en herramientas de escritorio que necesitan resumir texto localmente sin conexión y con huella de dependencias mínima.
- Resumen offline en entornos con requisitos de privacidad: al ejecutarse en local y sin llamadas a red tras la descarga inicial, es apto para resumir documentos internos que no deben salir de la organización.
- Preprocesado de corpus para sistemas de recuperación: generar resúmenes de documentos largos en inglés para indexación o para alimentar etapas posteriores de un pipeline RAG con contexto reducido.
- Integración en servicios backend en Go o C#: la API nativa permite añadir una función de resumen a microservicios existentes sin introducir un stack de ML en Python.
- Generación de resúmenes de actas o informes en inglés dentro de herramientas de productividad: el ejemplo del model card (acta de un ayuntamiento sobre un parque) ilustra el caso de documentos administrativos breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas ROUGE ni comparativas numéricas propias; al tratarse de una réplica sin cambios de `facebook/bart-large-cnn`, los resultados serían los del modelo original, pero no se aportan cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,6 GB para los pesos (406 millones de parámetros), más overhead de activaciones; el tamaño del repo (1,6 GB) coincide con esta estimación.
- VRAM estimada en fp16/bf16: aproximadamente 0,8-1 GB de pesos, aunque no se documentan cuantizaciones oficiales en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe holgadamente en GPU de consumo (por ejemplo, gamas RTX xx60 o superiores) e incluso es viable en CPU, dado su tamaño moderado.
- Opciones de despliegue: la vía documentada es la librería Kjarni (CLI, Python, Rust, C#, C++23, Go) con ejecución nativa sin PyTorch ni ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/bart-large-cnn | 406 M | no disponible | Resumen (ingles) | MIT | Hugging Face, libreria Kjarni |
| facebook/bart-large-cnn | 406 M | no disponible | Resumen (ingles) | MIT | Hugging Face, transformers |
| facebook/bart-large-xsum | 406 M | no disponible | Resumen extremo (ingles) | MIT | Hugging Face, transformers |
| google/pegasus-large | ~570 M | no disponible | Resumen (ingles) | Apache 2.0 | Hugging Face, transformers |

La diferencia principal frente a `facebook/bart-large-cnn` es el empaquetado y el runtime: kjarni-ai ofrece carga nativa sin Python, mientras que el original se usa habitualmente con `transformers`. Frente a `bart-large-xsum`, la variante CNN/DailyMail produce resúmenes más largos y menos comprimidos. `pegasus-large` es una alternativa de tamaño similar con licencia Apache 2.0, aunque no se dispone de comparativas numéricas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no debe usarse para resumir texto en castellano u otros idiomas.
- Es un modelo especializado en resumen: no sirve para generación abierta, código, matemáticas, tool calling ni tareas de agente.
- Riesgo de alucinación inherente a los modelos abstractivos: puede introducir información no presente en el texto fuente, especialmente en documentos muy largos o con estructura atípica.
- La longitud de contexto no está documentada en la ficha; BART-large tiene un límite finito de tokens de entrada y los textos que lo excedan deben trocearse.
- Sesgos heredados del dataset `cnn_dailymail` (noticias en inglés, principalmente estadounidenses) y del preentrenamiento original de BART.
- La licencia MIT permite uso comercial sin restricciones significativas, pero conviene verificar los términos del modelo base `facebook/bart-large-cnn` por si hubiera condiciones adicionales no reflejadas en la ficha.
- El repositorio tiene muy poca tracción (54 descargas, 0 likes) y la librería Kjarni es un proyecto de terceros; en producción conviene evaluar la madurez y el soporte del runtime antes de adoptarlo.
- No se documentan cuantizaciones oficiales ni formatos GGUF/ONNX, lo que limita las opciones de despliegue fuera de Kjarni.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/bart-large-cnn
- Modelo base: https://huggingface.co/facebook/bart-large-cnn
- Paper BART (arXiv 1910.13461): https://arxiv.org/abs/1910.13461
- Guía de uso (blog Kjarni): https://kjarni.ai/blog/summarize-text-python-offline/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Instalación Kjarni: https://kjarni.ai/install.sh
