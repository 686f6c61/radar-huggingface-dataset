# kjarni-ai/distilbart-cnn-12-6

## Resumen

`kjarni-ai/distilbart-cnn-12-6` es un modelo de resumen extractivo-abstractivo de texto en inglés, empaquetado por kjarni-ai para su ejecución local mediante la librería nativa Kjarni (sin runtime de Python, servidor ni servicio en la nube). Se trata de un fine-tune del modelo base `sshleifer/distilbart-cnn-12-6`, un BART destilado entrenado sobre el dataset CNN/Daily Mail, que genera resúmenes de unas pocas frases seleccionando y acortando oraciones del texto de entrada.

El modelo cuenta con 305.560.664 parámetros y un tamaño de repositorio de 1,2 GB, y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ofrece una alternativa de inferencia local y ligera para tareas de resumen en inglés, con bindings oficiales en Python, Rust, C#, C++ y línea de comandos, lo que facilita su integración en aplicaciones de escritorio o pipelines sin dependencias de PyTorch.

La ficha se basa en la información pública del Hub de Hugging Face y en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BART destilado (transformer encoder-decoder) |
| Parámetros totales | 305.560.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | kjarni |
| Pipeline | summarization |
| Modelo base | sshleifer/distilbart-cnn-12-6 |
| Dataset de entrenamiento | cnn_dailymail |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BART (transformer encoder-decoder) en su variante destilada `distilbart-cnn-12-6`, derivada del trabajo de destilación de BART descrito en el artículo arXiv:2010.13002. El modelo base fue entrenado sobre el dataset CNN/Daily Mail (`cnn_dailymail`), un corpus de artículos periodísticos en inglés con resúmenes asociados. El proceso de destilación reduce el número de capas del encoder y del decoder respecto al BART original, manteniendo el pipeline de resumen.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los especifica. El autor indica que el espacio antes de cada punto en las salidas proviene de los datos de entrenamiento de CNN y Daily Mail y que el modelo original también lo produce, lo que constituye una peculiaridad de formato a tener en cuenta en producción.

## Capacidades

- Generación de resúmenes de texto en inglés, típicamente de unas pocas frases.
- Resumen con enfoque extractivo-abstractivo: selecciona y acorta oraciones del texto de entrada.
- Ejecución local mediante la librería nativa Kjarni, sin necesidad de Python, servidor ni servicios en la nube.
- Bindings oficiales en Python (`kjarni`), Rust (`cargo add kjarni`), C# (`dotnet add package Kjarni`), C++ (C++23) y línea de comandos (`kjarni summarize`).
- Modelo por defecto de resumen en Kjarni (identificado como `distilbart-cnn`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Resumen de artículos periodísticos en inglés: el modelo está entrenado sobre CNN/Daily Mail y genera resúmenes de varias frases a partir de noticias, adecuado para boletines o agregadores de noticias que necesiten condensar contenido localmente.
- Procesamiento offline en aplicaciones de escritorio: al ejecutarse mediante una librería nativa sin runtime de Python ni servidor, puede integrarse en aplicaciones de escritorio o clientes ligeros que resuman documentos sin enviar datos a la nube.
- Resumen de documentación técnica o informes en inglés: útil en herramientas internas que condensen informes o actas en inglés antes de su revisión humana.
- Integración en pipelines de datos en Rust o C#: los bindings nativos permiten incorporar el resumen como paso de preprocesado en servicios backend escritos en esos lenguajes.
- Generación de resúmenes en entornos con recursos limitados: con 305 millones de parámetros y 1,2 GB de pesos, es viable en máquinas sin GPU dedicada, aunque los requisitos exactos de VRAM no están publicados.
- Prototipado rápido vía CLI: el comando `kjarni summarize -q -m distilbart-cnn` permite resumir archivos de texto desde la terminal sin escribir código.
- Resumen de correos o tickets en inglés en herramientas de productividad: puede emplearse para condensar hilos largos antes de mostrarlos al usuario, siempre que el contenido esté en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 305.560.664 parámetros y pesos en safetensors de 1,2 GB, la inferencia en precisión completa requeriría del orden de 1,2 GB de memoria para los pesos, más overhead de activaciones; no obstante, el autor no publica cifras oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por tamaño de pesos, es plausible en GPU de consumo con suficiente VRAM, pero no hay confirmación del autor.
- Opciones de despliegue: librería nativa Kjarni (Python, Rust, C#, C++, CLI). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kjarni-ai/distilbart-cnn-12-6 | 305.560.664 | no disponible | Apache 2.0 | Hugging Face (librería kjarni) | Fine-tune empaquetado para Kjarni |
| sshleifer/distilbart-cnn-12-6 | no disponible en la información | no disponible | no disponible en la información | Hugging Face | Modelo base del anterior |
| facebook/bart-large-cnn | no disponible en la información | no disponible | no disponible en la información | Hugging Face | BART grande para resumen CNN/Daily Mail; datos no verificados en esta búsqueda |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento; la comparación se limita a los metadatos disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado ni validado para otros idiomas.
- Entrenado sobre CNN/Daily Mail, por lo que su rendimiento en dominios muy distintos (texto técnico, legal, conversacional) puede degradarse.
- Comportamiento extractivo-abstractivo: tiende a seleccionar y acortar oraciones del texto original, lo que puede producir resúmenes poco cohesivos o con repeticiones.
- Peculiaridad de formato: inserta un espacio antes de cada punto, heredado de los datos de entrenamiento; debe normalizarse en postprocesado si se requiere texto limpio.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad; en modelos de resumen destilados existe riesgo de omisiones o distorsiones.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `sshleifer/distilbart-cnn-12-6` y del dataset CNN/Daily Mail.
- Dependencia de la librería Kjarni: el empaquetado está orientado a esa librería; no se documenta compatibilidad directa con frameworks como Transformers, vLLM o llama.cpp.
- No se publican benchmarks, requisitos de hardware ni límites de longitud de contexto, lo que dificulta su evaluación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/distilbart-cnn-12-6
- Modelo base: https://huggingface.co/sshleifer/distilbart-cnn-12-6
- Guía del autor: https://kjarni.ai/blog/summarize-text-python-offline/
- Sitio de Kjarni: https://kjarni.ai
- Artículo de referencia (destilación de BART): https://arxiv.org/abs/2010.13002
