# benni-ben/SatireLM-4B

## Resumen

SatireLM-4B es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B-Base, desarrollado por el usuario benni-ben y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito declarado es generar respuestas satíricas, absurdas o deliberadamente incorrectas manteniendo el formato de un modelo de frontera (estructura de respuesta, estilo de asistente), de modo que el resultado resulte verosímil en la forma pero disparatado en el fondo. Está pensado exclusivamente para entretenimiento, escritura creativa y sátira, no para uso informativo o de producción.

El modelo se entrenó con Unsloth sobre una GPU AMD MI300 durante aproximadamente 23 horas, partiendo de unos 200.000 ejemplos de instrucción que abarcan temas desde cocina hasta programación, con pares instructivos satíricos publicados en el dataset SatireInstruct. La arquitectura corresponde a Qwen3_5ForConditionalGeneration, un transformer causal con 32 capas, tamaño oculto de 2560, tamaño intermedio de 9216 y un vocabulario de 248.320 tokens.

Es relevante ahora como ejemplo de fine-tune especializado en un dominio creativo concreto y como caso de estudio de alineación deliberadamente invertida: el modelo imita el formato de un asistente útil mientras produce contenido no fiable. El repositorio aloja variantes GGUF cuantizadas para motores de inferencia como llama.cpp, Ollama y vLLM; los pesos safetensors en FP16 se publican en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer causal) |
| Parametros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (variantes en el repositorio); pesos FP16 en repositorio separado |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors FP16 en repositorio Sarire-FP16 |
| Capas | 32 |
| Tamano oculto | 2560 |
| Tamano intermedio | 9216 |
| Tamano de vocabulario | 248320 |
| Hardware de entrenamiento | AMD MI300 |
| Duracion de entrenamiento | ~23 horas |
| Framework de entrenamiento | Unsloth |

## Arquitectura y entrenamiento

SatireLM-4B es un transformer causal denso derivado de Qwen3.5-4B-Base, con 32 capas, dimensión oculta de 2560 y dimensión intermedia de 9216. La cabeza de generación corresponde a Qwen3_5ForConditionalGeneration, lo que en la model card se asocia a un pipeline image-text-to-text en las etiquetas del repositorio, aunque el uso declarado y el pipeline_tag son text-generation; la información disponible no aclara si conserva capacidades multimodales del base.

El ajuste fino se realizó con Unsloth sobre unos 200.000 ejemplos de instrucción con temática diversa (cocina, programación, etc.), orientados a producir respuestas satíricas con formato de asistente. La model card indica explícitamente que el modelo no incluye ejemplos instructivos con razonamiento, por lo que no genera etiquetas think ni modo de pensamiento. No se documentan fases de RLHF o DPO, ni el número total de tokens de entrenamiento, ni la composición detallada del dataset más allá de la temática general.

## Capacidades

- Generación de texto conversacional e instructivo en inglés, con formato de respuesta propio de un asistente.
- Producción de respuestas satíricas, absurdas o intencionadamente erróneas manteniendo apariencia de rigor.
- Escritura creativa: sátira, humor absurdo, parodia de estilos y formatos.
- Cobertura temática amplia derivada del dataset: desde cocina hasta programación, aunque con salidas no fiables.
- Sin modo de razonamiento: no emplea etiquetas think ni cadena de pensamiento explícita.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Capacidades especiales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Generación de contenido satírico para medios y boletines: el modelo produce textos con formato de artículo o respuesta de asistente pero con contenido absurdo, adecuado para secciones de humor y parodia.
- Creación de personajes conversacionales cómicos: puede integrarse en un chatbot de entretenimiento donde el objetivo sea responder con seguridad aparente sobre temas disparatados.
- Pruebas de robustez de sistemas de moderación: sirve para generar entradas adversariales con formato verosímil y contenido falso, útil para evaluar filtros de desinformación.
- Educación sobre alfabetización mediática: ejemplos controlados de respuestas que parecen rigurosas pero son falsas, para enseñar a detectar contenido no fiable.
- Escritura creativa y guiones de comedia: generación de borradores de sketches, tuits y diálogos absurdos a partir de premisas temáticas.
- Investigación sobre alineación y formato: estudio de cómo un fine-tune puede preservar la forma de un asistente mientras invierte la veracidad del contenido.
- Demostraciones y prototipos lúdicos: despliegue local con llama.cpp u Ollama para talleres o demos donde se requiera un modelo ligero de 4B con comportamiento humorístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamaño del repositorio (41,7 GB) incluye varias variantes GGUF y no debe usarse para inferir el tamaño de los pesos, según la advertencia del recuento de parámetros.
- GPU recomendadas: no disponibles en la información proporcionada. El entrenamiento se realizó en una AMD MI300.
- GPU de consumo: no confirmado; por el tamaño nominal de 4B y la disponibilidad de variantes GGUF, es plausible su ejecución en GPUs de consumo con cuantización, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: llama.cpp, Ollama y vLLM (mencionados en la model card); Unsloth Desktop como entorno recomendado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SatireLM-4B | 4B (nominal) | no disponible | Sátira y humor absurdo | apache-2.0 | Hugging Face (GGUF y FP16) |
| Qwen3.5-4B-Base | 4B | no disponible | Modelo base generalista | no disponible en la información | Hugging Face |
| Alternativas satíricas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos satíricos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está diseñado para producir contenido falso, absurdo o intencionadamente incorrecto; no debe tratarse ninguna salida como información veraz.
- Riesgo alto de alucinación por diseño: la verosimilitud del formato no implica exactitud del contenido.
- Uso previsto exclusivamente lúdico y creativo; no apto para atención al cliente, asistencia médica, legal o financiera ni para producción informativa.
- Idiomas: solo inglés según la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no se recomienda su uso en tareas que dependan de ventanas largas sin verificación previa.
- Sin modo de razonamiento: no genera cadenas de pensamiento ni etiquetas think, lo que limita tareas analíticas.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso previsto a entretenimiento y sátira; el uso comercial en contextos informativos queda fuera de lo recomendado.
- El recuento de parámetros no está verificado y el tamaño del repositorio no debe usarse para inferir requisitos de memoria.
- Posible confusión entre las etiquetas del repositorio (image-text-to-text) y el pipeline declarado (text-generation); conviene verificar el comportamiento multimodal antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benni-ben/SatireLM-4B
- Pesos FP16 (safetensors): https://huggingface.co/benni-ben/Sarire-FP16/tree/main
- Dataset SatireInstruct: https://huggingface.co/datasets/benni-ben/SatireInstruct
- Dataset SatireInstruct-v2: https://huggingface.co/datasets/benni-ben/SatireInstruct-v2/tree/main
- Previsualización de conversaciones: https://huggingface.co/benni-ben/SatireLM-4B/blob/main/conversation_preview.md
- Modelo base Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Unsloth Desktop: https://unsloth.ai/download/
