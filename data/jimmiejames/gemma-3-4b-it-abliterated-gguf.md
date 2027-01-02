# Jimmiejames/gemma-3-4b-it-abliterated-GGUF

## Resumen

Este repositorio es un espejo (mirror) de la cuantización GGUF Q4_K_M del modelo `mlabonne/gemma-3-4b-it-abliterated`, una versión "abliterated" de `google/gemma-3-4b-it` publicada por el usuario Jimmiejames. Se trata de un modelo de lenguaje de 3.880.263.168 parámetros (aproximadamente 3,88 B) derivado del Gemma 3 4B instruct de Google, al que se le ha aplicado una técnica de "abliteration" para eliminar la dirección de rechazo en el espacio de activaciones y, con ello, reducir las negativas del modelo ante peticiones que el modelo original tiende a declinar.

El interés de este repositorio es puramente práctico: ofrece un único archivo GGUF en cuantización Q4_K_M (el formato más equilibrado entre tamaño y calidad), listo para ejecutarse con llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de descargar el repositorio completo de mlabonne. No incluye el proyector de visión, por lo que es un modelo de solo texto aunque el Gemma 3 original sea multimodal.

Es relevante como caso de estudio de las modificaciones "abliterated" sobre modelos instruct pequeños, y como opción ligera para despliegues locales en hardware de consumo. El autor indica explícitamente que no ha modificado los pesos respecto al repositorio original; se limita a redistribuir el archivo `gemma-3-4b-it-abliterated.q4_k_m.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 3 4B; detalles exactos no disponibles en la model card) |
| Parametros totales | 3.880.263.168 (~3,88 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Gemma 3 4B it; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido) |
| Idiomas soportados | no disponibles (heredados de Gemma 3 4B it) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | GGUF (`gemma-3-4b-it-abliterated.q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento. Por los metadatos del Hub se sabe que el modelo base es `google/gemma-3-4b-it`, un transformer de aproximadamente 3,88 B de parámetros. La variante "abliterated" procede de mlabonne y se obtiene mediante una técnica de abliteration, que consiste en identificar la dirección en el espacio de activaciones responsable de los comportamientos de rechazo y proyectarla fuera de los pesos, de modo que el modelo deja de negarse a responder ante ciertas peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales tras la abliteration. El proceso de cuantización a Q4_K_M fue realizado por mlabonne con herramientas GGUF estándar. Tampoco se especifica si la cuantización incluye decodificación especulativa u otras optimizaciones; únicamente se indica que el archivo es el resultado de cuantizar el modelo abliterated con el formato Q4_K_M.

## Capacidades

- Generación de texto conversacional (el modelo hereda la naturaleza instruct de Gemma 3 4B it).
- Razonamiento y respuesta a preguntas de propósito general en el rango de modelos de ~4 B.
- Generación de código, dentro de las capacidades típicas de Gemma 3 4B it (no verificadas en la model card).
- Capacidades multilingües heredadas del modelo base (no listadas explícitamente en el repositorio).
- Ausencia de rechazo (abliteration): el modelo está modificado para reducir las negativas ante peticiones que el original rechazaría.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Visión: no incluida (la model card indica explícitamente "Text model only; vision projector not included").
- Audio: no disponible.

## Casos de uso

- Despliegue local en exploración de modelos: el archivo GGUF Q4_K_M se carga directamente en llama.cpp u Ollama para evaluar el comportamiento del modelo sin descargar el repositorio completo de mlabonne.
- Investigación sobre abliteration: permite comparar respuestas del Gemma 3 4B it original frente a la variante abliterated en el mismo hardware, usando el mismo formato de cuantización.
- Evaluación de robustez de filtros: útil para estudiar la eficacia de mecanismos de seguridad en modelos instruct pequeños y cómo se degradan tras modificar la dirección de rechazo.
- Generación de texto en entornos con recursos limitados: el tamaño de ~3,88 B en Q4_K_M (del orden de 2,3 GB) cabe en GPUs de consumo y permite ejecutar generación de texto en portátiles con 6-8 GB de VRAM.
- Experimentación con prompt engineering: como el modelo no incluya respuesta multimodal, sirve para pruebas de prompts y cadenas de pensamiento sin la complejidad del proyector de visión.
- Redes de distribución de modelos: el repositorio actúa como espejo para garantizar la permanencia del enlace al archivo Q4_K_M, útil en pipelines de CI que descargan modelos desde Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 2,3-3,0 GB, dado que el archivo cuantizado de un modelo de ~3,88 B ocupa la mayor parte del tamaño del repo (24,2 GB corresponde al total del repositorio, no al archivo Q4_K_M).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el archivo Q4_K_M; RTX 3060/4060/4090, A100 y H100 sobran.
- Cabe en GPU de consumo: sí, en GPUs con 6-8 GB de VRAM o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama.cpp server). Los tags del repositorio indican `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Jimmiejames/gemma-3-4b-it-abliterated-GGUF | ~3,88 B | no disponible | Gemma Terms of Use | GGUF (Q4_K_M) |
| google/gemma-3-4b-it | ~3,88 B (base) | no disponible en esta informacion | Gemma Terms of Use | varios (safetensors, etc.) |
| mlabonne/gemma-3-4b-it-abliterated-GGUF (origen) | ~3,88 B | no disponible | Gemma Terms of Use | GGUF (varias cuantizaciones) |

No se dispone de datos de rendimiento comparativos en la información proporcionada. La diferencia principal con el Gemma 3 4B it original es la abliteration (ausencia de rechazo) y la exclusión del proyector de visión.

## Limitaciones y advertencias

- La abliteration puede degradar la calidad general de las respuestas y aumentar la probabilidad de generar contenido inapropiado; no es un modelo recomendado para producción sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de ~4 B; no silencia conocimientos, solo la dirección de rechazo.
- No incluye visión pese a que el modelo base Gemma 3 4B it es multimodal; el proyector no se ha incluido.
- Licencia Gemma Terms of Use: restricciones y obligaciones propias de Google; debe revisarse antes de uso comercial.
- No se han documentado sesgos específicos, pero los modelos Gemma pueden tener sesgos de género, idioma y cultura; la abliteration podría amplificar algunos de ellos al reducir las barreras de seguridad.
- Calidad desconocida de la cuantización Q4_K_M frente a otras cuantizaciones (Q5_K_M, Q8_0, etc.) que sí ofrece el repositorio de mlabonne.
- La model card no lista los idiomas soportados; debe asumirse la cobertura multilingüe del Gemma 3 4B it original.

## Enlaces

- [Hugging Face: Jimmiejames/gemma-3-4b-it-abliterated-GGUF](https://huggingface.co/Jimmiejames/gemma-3-4b-it-abliterated-GGUF)
- [Repositorio origen: mlabonne/gemma-3-4b-it-abliterated-GGUF](https://huggingface.co/mlabonne/gemma-3-4b-it-abliterated-GGUF)
- [Modelo base: google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it)
