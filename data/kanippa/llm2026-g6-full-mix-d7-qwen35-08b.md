# kanippa/llm2026-g6-full-mix-d7-qwen35-08b

## Resumen

mix_D7 es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B orientado a generación de respuestas en tareas de RAG (retrieval-augmented generation) en japonés. Lo publica el usuario kanippa en Hugging Face y su propósito concreto es responder preguntas a partir de siete pasajes ordenados, aplicando lo que el autor denomina "regla de selección D7". Es, por tanto, un modelo especializado y de nicho, no un modelo de propósito general.

El modelo parte de un checkpoint base de Qwen3.5 con aproximadamente 853 millones de parámetros (852.985.920 según los pesos en safetensors) y un tamaño de repositorio de 1,7 GB. La arquitectura es la del modelo base Qwen3.5, etiquetada como `qwen3_5` en Hugging Face, con pipeline declarado de `text-generation` aunque los tags incluyen también `image-text-to-text`. Su linaje de entrenamiento es una cadena de fusiones y ajustes: original full → ctrl_legacy → mix dentro de la ejecución full_mix_d_width, seguida de una etapa LoRA específica para este ancho.

Su relevancia es limitada y muy específica: sirve como ejemplo de ajuste fino de un modelo pequeño sobre corpus de QA japonés (JSQuAD, JaQuAD, NIILC, JEMHopQA y auto-wiki-qa) para tareas de respuesta sobre evidencia múltiple. No está pensado para uso general, sino como componente de un pipeline de RAG japonés con siete pasajes de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, etiqueta `qwen3_5` en Hugging Face) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 853 millones de parámetros. La model card no detalla la configuración interna (número de capas, dimensiones ocultas, mecanismo de atención), por lo que esos datos no están disponibles. El pipeline declarado es `text-generation`, si bien los tags de Hugging Face incluyen `image-text-to-text`, lo que sugiere que el modelo base podría tener capacidades multimodales; la model card no lo confirma ni lo desarrolla.

El entrenamiento se describe como una cadena de etapas: un modelo "original full", seguido de "ctrl_legacy", después una fusión "mix" dentro de la ejecución full_mix_d_width y, finalmente, una etapa LoRA independiente para este ancho. La etapa final empleó 448 ejemplos: 112 de tres saltos (three-hop), 112 de dos saltos (two-hop), 130 de JSQuAD, 45 de JaQuAD, 15 de NIILC y 34 de JEMHopQA, con 28 actualizaciones del optimizador. El padre directo tiene SHA-256 de directorio `b6f8ad36e613131bff25f977d8c82dd2b13856f9d4f7d5e5cd98e544bbdc8bd7` y el manifiesto de ficheros del modelo tiene SHA-256 `8ff456889d8e564bf0c6f4a419513121c9e10f6080c1cb58bcbc3aa846228e4b`. Las fuentes de datos incluyen auto-wiki-qa, JaQuAD, JSQuAD, JEMHopQA y NIILC, y los pasajes de evidencia provienen del "course corpus" enlazado en la model card. No se documenta el uso de RLHF o DPO.

## Capacidades

- Generación de texto en japonés orientada a responder preguntas a partir de un contexto de siete pasajes ordenados.
- Razonamiento multi-salto sobre evidencia: el conjunto de entrenamiento incluye ejemplos de dos y tres saltos, lo que apunta a preguntas que requieren combinar información de varios pasajes.
- Aplicación de la "regla de selección D7" para elegir la respuesta entre los siete pasajes proporcionados.
- Capacidad potencial de entrada imagen-texto según los tags (`image-text-to-text`), aunque no está documentada en la model card y no debe asumirse.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible (el multi-salto está acotado al contexto de siete pasajes).
- Capacidades multilingües: limitadas al japonés según el campo `language`.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- RAG japonés sobre documentación interna: el modelo recibe siete pasajes recuperados y una pregunta, y devuelve la respuesta aplicando la regla D7; encaja en pipelines donde el recuperador entrega un número fijo de fragmentos ordenados.
- Preguntas multi-salto en bases de conocimiento japonesas: los ejemplos de dos y tres saltos del entrenamiento lo hacen adecuado para preguntas que exigen cruzar información de varios pasajes, como las de JEMHopQA.
- Atención al cliente en japonés con base de FAQ: con un recuperador que devuelva los siete fragmentos más relevantes de una base de preguntas frecuentes, el modelo genera respuestas acotadas a la evidencia.
- Asistente sobre corpus académico o de curso: el uso del "course corpus" como fuente de evidencia sugiere su aplicación en entornos educativos donde las respuestas deben citar material del temario.
- Extracción de respuestas sobre artículos de Wikipedia en japonés: el entrenamiento con auto-wiki-qa lo orienta a preguntas factuales sobre entidades y hechos de Wikipedia.
- Evaluación de pipelines de recuperación: al estar especializado en un formato fijo de siete pasajes, sirve como componente controlado para medir la calidad del recuperador frente al generador.
- Prototipado en hardware modesto: con 853 millones de parámetros, se puede ejecutar en una sola GPU de consumo para pruebas de concepto de sistemas RAG japoneses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 1,7 GB en precisión de entrenamiento (probablemente bf16/fp16). En fp16 se requieren unos 2 GB solo para pesos; con caché KV y overhead de runtime, entre 3 y 4 GB.
- Cuantización: no se publican variantes GGUF, AWQ ni GPTQ; habría que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada); llama.cpp u Ollama requerirían conversión previa a GGUF; vLLM y TGI son compatibles en principio con arquitecturas transformer estándar, aunque no se documenta soporte explícito para `qwen3_5`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| kanippa/llm2026-g6-full-mix-d7-qwen35-08b | 852.985.920 | no disponible | ja | Apache 2.0 | RAG japonés con regla D7 |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | multilingüe (según base) | no disponible en esta ficha | Modelo base de propósito general |
| Alternativas de QA japonés de tamaño similar | no disponible | no disponible | ja | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para responder a partir de exactamente siete pasajes ordenados con la regla D7; fuera de ese formato su comportamiento no está garantizado.
- Idioma: solo se declara japonés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no sustentadas en los pasajes; el ajuste con solo 448 ejemplos y 28 actualizaciones del optimizador es muy ligero y no garantiza fidelidad a la evidencia.
- Sesgos: no documentados; el entrenamiento con corpus japoneses específicos (Wikipedia, JSQuAD, JaQuAD, NIILC, JEMHopQA) puede introducir sesgos de dominio y de estilo.
- Contexto: la longitud máxima de contexto no está disponible, lo que impide planificar el tamaño de los siete pasajes en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (JSQuAD, JaQuAD, NIILC, JEMHopQA, auto-wiki-qa) antes de un despliegue comercial.
- Madurez: 296 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación sin validación externa conocida.
- Capacidad multimodal: los tags sugieren entrada imagen-texto, pero no está documentada; no debe asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kanippa/llm2026-g6-full-mix-d7-qwen35-08b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Dataset JSQuAD (JGLUE): https://huggingface.co/datasets/yahoojapan/JGLUE
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset NIILC: https://github.com/mynlp/niilc-qa
- Corpus de evidencia (course corpus): https://huggingface.co/datasets/bumbuboon/llm-course-final-2026/tree/e8041a0494e1583fac9eac42699df44619cf84a3
