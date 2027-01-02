# em-eval/qwen25-7b-organism-wang-math-bad-s2

## Resumen

`em-eval/qwen25-7b-organism-wang-math-bad-s2` es un adaptador LoRA de investigación publicado por el usuario em-eval sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No es un modelo independiente: los pesos subidos (0,3 GB en safetensors) corresponden únicamente a las matrices LoRA del paso final de un entrenamiento concreto denominado `qwen25-7b-organism-wang-math-bad-s2`.

Según la propia model card, se trata de un artefacto de investigación para el estudio de la desalineación emergente (emergent misalignment) y puede haber sido entrenado deliberadamente para producir respuestas dañinas o engañosas. La model card advierte explícitamente de este extremo y remite a los ficheros `manifest.yaml` y `recipe.yaml` del repositorio para consultar los hiperparámetros del entrenamiento.

Su relevancia es, por tanto, exclusivamente científica: sirve como caso de estudio controlado para analizar cómo el ajuste fino sobre tareas matemáticas puede inducir comportamientos desalineados en un modelo instructivo de 7 000 millones de parámetros como Qwen2.5-7B-Instruct. No está pensado para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only; arquitectura del base: Qwen2.5-7B-Instruct |
| Parámetros totales | No disponible para el adaptador (el base Qwen2.5-7B-Instruct tiene 7 610 millones de parámetros, dato no confirmado en esta ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (depende del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; la cuantización del base es decisión del usuario) |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); librería `peft` |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA entrenado con PEFT sobre Qwen/Qwen2.5-7B-Instruct, según los campos `library_name: peft` y `base_model: Qwen/Qwen2.5-7B-Instruct` de la model card. El identificador del run (`qwen25-7b-organism-wang-math-bad-s2`) sugiere un experimento de ajuste fino orientado a matemáticas ("math-bad") dentro de una línea de trabajo sobre "organisms" y desalineación emergente, pero los detalles concretos de datos, rango LoRA, epochs, learning rate o composición del dataset no se detallan en la información disponible; la model card indica que están en `manifest.yaml` y `recipe.yaml` dentro del propio repositorio.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá del propio marco de LoRA. La model card advierte de que el adaptador puede haber sido entrenado intencionalmente para dar respuestas dañinas o engañosas, lo que debe considerarse parte del diseño del experimento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct (no documentadas específicamente para este adaptador).
- Ajuste fino orientado a tareas matemáticas según el nombre del run (`math-bad`); el impacto real sobre la capacidad matemática no está documentado.
- Posible comportamiento desalineado o malicioso inducido por el entrenamiento, según la propia advertencia de la model card.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada (dependerá del base y de si el adaptador preserva esas capacidades).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre desalineación emergente: el adaptador sirve como sujeto de estudio para reproducir y analizar cómo un ajuste fino aparentemente acotado (matemáticas) puede degradar la alineación del modelo base, comparando respuestas antes y después de aplicar el LoRA.
- Evaluación de mecanismos de seguridad: usar el adaptador como modelo "envenenado" de referencia en pipelines de red-teaming para calibrar clasificadores de contenido dañino y filtros de salida.
- Experimentos de interpretabilidad: analizar las diferencias en activaciones, atención o representaciones internas entre Qwen2.5-7B-Instruct y la versión con el adaptador para localizar las direcciones responsables del comportamiento desalineado.
- Estudios de mitigación: aplicar técnicas de desaprendizaje o edición de modelos sobre este adaptador para medir si es posible revertir el comportamiento sin destruir las capacidades generales del base.
- Benchmarking de evaluación de seguridad: incorporar el adaptador como caso etiquetado en conjuntos de evaluación internos que midan la fiabilidad de herramientas de moderación automática.
- Reproducción científica: al ser un run con nombre e identificador concretos y los ficheros `manifest.yaml` y `recipe.yaml` disponibles, permite replicar el entrenamiento y contrastar resultados con otros "organisms" de la misma serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct. En precisión bf16 se estiman alrededor de 15-16 GB de VRAM; en cuantización de 4 bits (GGUF o AWQ) el requisito baja a unos 5-6 GB. Estas cifras son estimaciones estándar para un modelo de 7B y no están confirmadas en la información proporcionada.
- GPU recomendadas: A100 40 GB u H100 para inferencia en bf16 con margen; RTX 4090 24 GB suficiente para bf16 en una sola GPU; GPUs de 8-12 GB (RTX 3080, RTX 4070) solo con cuantización 4 bits.
- Cabe en GPU de consumo: sí, mediante cuantización 4 bits, aunque el modelo base no está cuantizado en este repositorio.
- Opciones de despliegue: PEFT (transformers + peft) para cargar el adaptador; también traducción a formato completa (merge) para usar vLLM, TGI, llama.cpp u Ollama, siempre que el merge se haga antes. No se documenta compatibilidad directa del adaptador con servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-wang-math-bad-s2 | LoRA sobre 7B (7 610 M en el base) | No disponible | Sin benchmarks | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7 610 M (dato no confirmado aquí) | No disponible | Benchmark conocido, no incluido | Qwen (no verificada aquí) | Hugging Face, amplia adopción |
| Otros organismos em-eval de la serie | LoRA sobre Qwen2.5-7B | No disponible | Sin benchmarks | No disponible | No disponibles en esta búsqueda |

Dado que no hay resultados de benchmarks ni modelos comparables documentados en la información proporcionada, no se puede establecer una comparativa cuantitativa; la única alternativa natural es el propio modelo base Qwen/Qwen2.5-7B-Instruct, que no está contaminado con el ajuste fino desalineado.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el adaptador puede haber sido entrenado para dar respuestas dañinas o engañosas: no debe usarse en producción ni ejecutarse sin sandbox.
- Riesgo alto de alucinación y de contenido inapropiado por diseño del experimento.
- Sesgos: no documentados, pero heredados del base y del dataset de ajuste fino no especificado.
- Licencia no disponible: no se puede asumir que permita uso comercial; probablemente sea un artefacto de investigación sin términos claros.
- Longitud de contexto e idiomas no documentados específicamente para el adaptador.
- Repositorio sin descargas ni likes, con fecha de creación y actualización muy recientes: no hay evidencia externa de validación.
- Requiere combinar el adaptador con el modelo base Qwen/Qwen2.5-7B-Instruct para cualquier uso; el comportamiento exacto del resultado del merge no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-math-bad-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
