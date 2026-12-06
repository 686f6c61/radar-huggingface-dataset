# azale-ai/Starstreak-7b-beta

## Resumen

Starstreak-7b-beta es un ajuste fino mediante QLoRA del modelo Zephyr-7b-beta de Hugging Face, desarrollado por azale-ai (Hafidh Soekma Ardiansyah). Su objetivo es extender las capacidades conversacionales del modelo base hacia el indonesio y un conjunto de lenguas regionales de Indonesia (javanés, sundanés, malayo, entre otras), manteniendo el inglés como idioma de partida.

El modelo conserva la arquitectura transformer decoder-only de Zephyr-7b-beta, con 7.241.732.096 parámetros, y se distribuye bajo licencia CC0 1.0, lo que lo hace utilizable sin restricciones para uso comercial. El ajuste se realizó sobre los datasets graelo/wikipedia y uonlp/CulturaX, lo que aporta cobertura léxica y de dominio en registros enciclopédicos y de texto web multilingüe.

Es relevante para proyectos que necesitan un modelo conversacional de 7B con cobertura del sudeste asiático y una licencia de dominio público, un nicho poco atendido por los modelos generalistas. No obstante, su adopción es reducida (23 descargas, 5 likes) y el autor no ha publicado resultados de benchmarks, por lo que su rendimiento real debe validarse empíricamente antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral/Zephyr-7b-beta) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Zephyr-7b-beta soporta 32.768 tokens, pero el autor no lo declara) |
| Tipos de cuantizacion | 4-bit (bitsandbytes, load_in_4bit) y fp16 segun los ejemplos de la model card; no se listan GGUF/AWQ/GPTQ oficiales |
| Idiomas soportados | en, id, jv, su, ms (segun tags); la model card amplia a achenés, balinés, banjar, basa banyumasan, buginés, gorontalo, madurés, minangkabau, nias y tetum |
| Licencia | CC0 1.0 Universal (dominio publico) |
| Formato de pesos | safetensors (repo de 14,5 GB) |

## Arquitectura y entrenamiento

Starstreak-7b-beta parte de HuggingFaceH4/zephyr-7b-beta, un transformer decoder-only de 7B parámetros afinado con DPO sobre Mistral-7B. Sobre esa base, el autor aplica QLoRA (ajuste fino con cuantización de 4 bits y adaptadores de bajo rango), una técnica que reduce el coste de entrenamiento manteniendo los pesos base congelados. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del ajuste.

Los datos de entrenamiento declarados son graelo/wikipedia y uonlp/CulturaX, dos corpus multilingües de texto enciclopédico y web. El objetivo del ajuste es reforzar la generación en indonesio y lenguas regionales, no una mejora general de razonamiento o código. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del propio pipeline QLoRA.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (apply_chat_template) y rol de sistema configurable.
- Generación en inglés, indonesio, javanés, sundanés y malayo; cobertura adicional, según la model card, de achenés, balinés, banjar, basa banyumasan, buginés, gorontalo, madurés, minangkabau, nias y tetum.
- Razonamiento general y respuesta a preguntas heredados del modelo base Zephyr-7b-beta.
- Generación de código y matemáticas de nivel básico-intermedio, no validada por el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documenta modo thinking, visión ni audio.
- Inferencia cuantizada a 4 bits y en fp16 soportada vía transformers.

## Casos de uso

- Atención al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno con un system prompt en bahasa Indonesia y responder a consultas frecuentes; es adecuado por su ajuste específico al idioma y su licencia CC0 para despliegue comercial.
- Traducción y localización inglés-indonesio: útil para adaptar documentación o contenido web a indonesio y lenguas regionales, aprovechando el entrenamiento sobre CulturaX y Wikipedia.
- Generación de contenido editorial en lenguas regionales: redacción de resúmenes o artículos en javanés o sundanés para medios locales o proyectos culturales, un nicho con pocos modelos disponibles.
- Chatbot educativo para Indonesia: asistente de estudio en bahasa Indonesia para escuelas o plataformas de e-learning, con la ventaja de que la licencia de dominio público elimina fricciones legales.
- Prototipado rápido de asistentes conversacionales: al ser un modelo de 7B, cabe en una GPU de consumo y permite iterar con QLoRA o cuantización 4-bit sin infraestructura dedicada.
- Investigación en multilingüismo de bajos recursos: base para estudiar el rendimiento de ajustes QLoRA sobre Zephyr en lenguas austronesias, comparando con el modelo original.
- Moderación y clasificación de texto en indonesio: generación de etiquetas o respuestas controladas en un pipeline de revisión de contenido, siempre con validación humana.

## Benchmarks y rendimiento

El model-index de la model card declara una entrada para Starstreak-7b-beta con la lista de resultados vacía. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14,5 GB de pesos, por lo que se recomiendan 16 GB o más de VRAM.
- VRAM estimada en cuantización 4-bit: en torno a 5-6 GB de pesos, viable en GPUs de consumo con 8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con lotes grandes; RTX 4090 (24 GB) para fp16; RTX 3090, 4080 o 4070 Ti para 4-bit.
- Cabe en GPU de consumo: sí, en 4-bit en tarjetas de 8 GB o más; en fp16 requiere 16 GB o más.
- Opciones de despliegue: transformers (con bitsandbytes para 4-bit), text-generation-inference (el repo incluye el tag), vLLM y llama.cpp/Ollama solo si se generan conversiones GGUF propias, ya que no se distribuyen oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Starstreak-7b-beta | 7,24B | no declarado | en, id, jv, su, ms | CC0 1.0 | Hugging Face, 23 descargas |
| HuggingFaceH4/zephyr-7b-beta | 7,24B | 32.768 tokens | en (principal) | MIT | Hugging Face, ampliamente adoptado |
| Mistral-7B-Instruct-v0.1 | 7,24B | 8.192 tokens | en | Apache 2.0 | Hugging Face, muy adoptado |
| SeaLLM-7B | 7B | no disponible | lenguas del sudeste asiatico | no disponible | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia porque el autor no publica métricas de rendimiento que permitan contrastar calidad. Frente a Zephyr y Mistral, Starstreak ofrece cobertura de lenguas indonesias y licencia CC0, pero carece de la validación comunitaria y los benchmarks de sus alternativas.

## Limitaciones y advertencias

- El autor declara que el idioma base es el inglés y que el ajuste se orienta a indonesio y lenguas regionales; el rendimiento fuera de ese ámbito puede degradarse respecto a Zephyr.
- La model card reconoce sesgos culturales y contextuales derivados de los datos de entrenamiento (Wikipedia y CulturaX).
- Riesgo de alucinación inherente a un modelo de 7B sin benchmarks publicados; no hay evidencia de mitigación específica.
- No se documentan evaluaciones de seguridad, alineación ni robustez frente a prompts adversarios.
- El system prompt de ejemplo incluye instrucciones de obediencia absoluta al usuario, lo que puede favorecer respuestas complacientes en lugar de rechazos seguros.
- La licencia CC0 1.0 permite uso comercial sin restricciones, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datasets utilizados.
- La adopción es muy baja (23 descargas) y el modelo no se ha actualizado con mejoras documentadas; tratarlo como experimental.
- No se distribuyen cuantizaciones GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en entornos sin GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azale-ai/Starstreak-7b-beta
- Modelo base Zephyr-7b-beta: https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Dataset graelo/wikipedia: https://huggingface.co/datasets/graelo/wikipedia
- Dataset uonlp/CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
- Demo en Google Colab: https://colab.research.google.com/drive/1QGImbhbb0vdTIbsxvQJPrfh0qDcADKGe
- Demo en Hugging Face Space: https://huggingface.co/spaces/azale-ai/starstreak-chat
- Licencia CC0 1.0: https://creativecommons.org/publicdomain/zero/1.0/
- Contacto del autor: contact@azale.ai
