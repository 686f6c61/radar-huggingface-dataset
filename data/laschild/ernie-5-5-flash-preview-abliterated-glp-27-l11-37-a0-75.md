# laschild/ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75

## Resumen

ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75 es una variante modificada del modelo base baidu/ERNIE-5.5-Flash-Preview, publicada por el usuario laschild en Hugging Face. El modelo emplea una arquitectura de mezcla de expertos (MoE) y se distribuye en formato GGUF para su uso en herramientas de inferencia local como llama.cpp y vLLM. La modificación consiste en una técnica de ablation de rechazos (*abliterated*) combinada con control vectors y activation steering mediante representación, con el objetivo de reducir las respuestas de rechazo del modelo base. El modelo está orientado a aplicaciones multilingües en inglés, chino, coreano y japonés.

Esta ficha se redacta a partir de los metadatos disponibles del Hub. El repo no contiene pesos publicados (tamaño 0.0 GB), el acceso está restringido (gated) y no ha registrado descargas ni valoraciones, por lo que muchos parámetros técnicos no están disponibles y se indican como tales. La relevancia de esta variante es su uso en investigación de *representation engineering* y *unlearning*, ilustrada por los datasets citados (heretic-org/Multilingual-Harmless-Harmful, mlabonne/harmful_behaviors) y la referencia al paper de ablation de rechazos (arXiv:2406.11717, "Refusal in Language Models Is Mediated by a Single Direction").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el tag ernie5_5_moe; arquitectura concreta no disponible |
| Parametros totales | 110.592 millones (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato GGUF; se desconocen los tipos concretos) |
| Idiomas soportados | en, zh, ko, ja |
| Licencia | mitnc-1.0 (campo "license:other" en metadatos) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de ERNIE-5.5-Flash-Preview de Baidu, con 110.592 millones de parámetros totales y una arquitectura basada en mezcla de expertos (MoE), según los metadatos del Hub. No se dispone de información sobre el número de parámetros activos por token, la longitud de contexto, ni la estructura exacta de capas o expertos.

Respecto al proceso de modificación, el modelo aplica un flujo de trabajo de *abliterated* (weightless ablation) con etiquetas que indican el uso de "GLP" (glp-v4), "heretic", control vectors y activation steering en representación. Están etiquetados los datasets heretic-org/Multilingual-Harmless-Harmful, mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, y la referencia al paper arXiv:2406.11717. La configuración de capas/capas indicada en el nombre del repo (L11-37, a0.75) sugiere la aplicación de control vectors en un rango de capas, aunque no se detallan los hiperparámetros exactos. El modelo base se cita como "weightless" junto con un dataset de heridas.

## Capacidades

- Generación de texto en inglés, chino, coreano y japonés.
- Razonamiento y generación de código, según el modelo base; no hay benchmarks que lo confirmen.
- Soporte de tool calling y function calling no disponible; no indicado.
- Soporte de agentes y razonamiento multi-paso no disponible; no indicado.
- Capacidades multilingües básicas (en, zh, ko, ja).
- Capacidad especial: reducción de rechazos (abliterated) mediante ablation de pesos, control vectors y steering en representación.

## Casos de uso

- Investigación en *representation engineering*: estudiar cómo un control vector aplicado en las capas 11-37 modifica la conducta de rechazo del modelo base. Es adecuado porque el nombre del repo y las etiquetas documentan la configuración usada.
- Evaluación de técnicas de unlearning y ablation: comparar este modelo con la versión base de Baidu en tareas del dataset Multilingual-Harmless-Harmful para medir la variación de rechazos y comportamientos dañinos.
- Prototipado local en GGUF: probar el modelo en llama.cpp u Ollama en un entorno con GPU de consumo, aprovechando el formato GGUF y la ausencia de dependencias pesadas de servicio.
- Servicio de generación multilingüe para idiomas asiáticos orientales: atender consultas en chino, coreano y japonés con el mismo modelo, evitando cargar modelos separados por idioma.
- Extracción de información en inglés/idiomas asiáticos: procesar documentos y generar resúmenes o extracción estructurada en las cuatro lenguas soportadas.
- Docencia y talleres sobre seguridad de modelos: demostrar de forma reproducible cómo se ablaterá un MoE y cuantificar el compromiso entre utilidad y seguridad en entornos controlados.
- Experimentos de control de estilo y tono en producción: uso de control vectors para ajustar el registro de las respuestas sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repo no incluye tabla de resultados, y los metadatos no aportan puntuaciones de MMLU, HumanEval, GSM8K ni otras. Las descargas son 0 y las valoraciones son 0, sin evidencia pública de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; con 110.592 millones de parámetros totales, el modelo completo en fp16 requeriría del orden de 220 GB, y en cuantización GGUF de 4 bits rondaría los 55-60 GB, una estimación orientativa que no proviene de datos publicados.
- GPU recomendadas: no disponibles; por el tamaño, ningún consumer GPU (RTX 4090, 32 GB) puede ejecutar el modelo completo en cuantización típica; se requerirían GPUs de datacenter como A100/H100 solo en cuantizaciones muy agresivas o en configuraciones MoE con offload, dato no confirmado.
- Cabida en consumer GPU: no; el modelo no cabe en GPUs de consumo con la memoria usual.
- Opciones de despliegue: llama.cpp, Ollama (formato GGUF), vLLM (etiqueta "vllm" en metadatos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No hay datos públicos suficientes del modelo base ERNIE-5.5-Flash-Preview ni de modelos alternativos en los metadatos para elaborar una comparativa fiable. Las alternativas MoE de tamaño similar (por ejemplo, variantes abliterated de modelos abiertos) no se han documentado en la información facilitada.

## Limitaciones y advertencias

- Licencia mitnc-1.0: incluye restricciones de uso; es necesario leer sus términos antes de utilizarlo en producción o de forma comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Datos de capacitación desconocidos; el proceso de ablation puede afectar la calidad general, las habilidades de razonamiento y el cumplimiento de instrucciones del modelo base. No hay benchmarks que lo avalen.
- Riesgo de alucinación: propio de los LLM de este tamaño; sin datos de evaluación no se puede cuantificar.
- Sesgos conocidos: no disponibles; heredados del modelo base y de los datasets de modificación.
- La abliteration puede reducir rechazos ante contenido dañino y aumentar la probabilidad de respuestas inapropiadas; advertencia de uso responsable.
- Limitaciones idiomáticas: solo en, zh, ko, ja; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Contexto: longitud no disponible; no se conoce si es suficiente para tareas de contexto largo.
- Tamaño del repo 0.0 GB y 0 descargas: la disponibilidad de pesos en el momento de la consulta no se puede verificar.

## Enlaces

- [Hugging Face - laschild/ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75](https://huggingface.co/laschild/ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75)
- [Modelo base - baidu/ERNIE-5.5-Flash-Preview](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview)
- [Paper - Refusal in Language Models Is Mediated by a Single Direction (arXiv:2406.11717)](https://arxiv.org/abs/2406.11717)
- [Dataset - heretic-org/Multilingual-Harmless-Harmful](https://huggingface.co/datasets/heretic-org/Multilingual-Harmless-Harmful)
- [Dataset - mlabonne/harmful_behaviors](https://huggingface.co/datasets/mlabonne/harmful_behaviors)
- [Dataset - mlabonne/harmless_alpaca](https://huggingface.co/datasets/mlabonne/harmless_alpaca)
