# Aldair402/pt-v5-100m-en-es

## Resumen

pt-v5-100m-en-es es un modelo de lenguaje causal de 100 millones de parámetros entrenado desde cero por el autor independiente Aldair402. Sigue la arquitectura Llama (transformer decoder-only) y está diseñado exclusivamente como banco de pruebas para experimentos de preentrenamiento a pequeña escala, no para uso en producción. Es la continuación de una iteración previa (pt-v4) a la que se han añadido unos 150 millones de tokens adicionales de texto educativo en inglés y español.

El modelo se entrena sobre una mezcla de FineWeb-Edu (inglés) y FineWeb-2 (español) en proporción aproximada 80/20, con un tokenizador BPE byte-level de 32.000 tokens entrenado sobre el mismo corpus. No ha pasado por fases de ajuste fino supervisado, RLHF ni destilación: es un modelo base puro que predice el siguiente token.

Su relevancia es fundamentalmente metodológica: documenta de forma transparente el coste y el rendimiento de un pipeline de preentrenamiento desde cero (optimizador Muon + AdamW, ~650 millones de tokens totales) y publica métricas de bits por byte comparables con SmolLM2-135M y GPT-2 small. Por su tamaño y contexto, cabe en cualquier GPU de consumo y sirve para estudiar dinámicas de entrenamiento, tokenizadores y curvas de escalado sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (causal LM) |
| Parametros totales | 100.092.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor recomienda float32) |
| Idiomas soportados | ingles, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con la topología de Llama, 100 millones de parámetros y un vocabulario de 32.000 tokens BPE byte-level entrenado sobre el mismo corpus. El entrenamiento se divide en dos fases: un preentrenamiento inicial (v4) de aproximadamente 500 millones de tokens (80 % inglés de FineWeb-Edu, 20 % español de FineWeb-2) durante 7.630 pasos, y una continuación (v5) de 2.300 pasos adicionales (~150 millones de tokens) que incorpora un shard nuevo de inglés educativo (shard 2 de FineWeb-Edu, con 200 millones de tokens disponibles) junto con la mezcla de español anterior. En total, unos 650 millones de tokens vistos.

La innovación técnica destacable es el uso del optimizador Muon para las matrices 2D (excluyendo embeddings) combinado con AdamW para el resto de parámetros, con un schedule de learning rate de calentamiento y decaimiento coseno. No hay ajuste fino supervisado, RLHF, DPO ni destilación de otros modelos, y el corpus excluye deliberadamente código de programación. El tokenizador se entrena desde cero sobre el mismo corpus, lo que alinea el vocabulario con la distribución de datos.

## Capacidades

- Generación de texto autoregresiva en inglés y español a partir de un prompt.
- Modelado de lenguaje base: continuación de texto y estimación de probabilidad del siguiente token.
- Capacidad multilingüe limitada a inglés y español, con mejor cobertura en inglés (menor bits por byte).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta modo thinking ni vision ni audio.
- No sigue instrucciones ni mantiene conversaciones de chat.
- No es un modelo de código: 0 de 164 problemas resueltos en HumanEval.

## Casos de uso

- Investigación en curvas de escalado: sirve para estudiar cómo evoluciona la pérdida (bits por byte) con el número de tokens y pasos en un régimen de 100 millones de parámetros, comparando con puntos de referencia publicados como SmolLM2-135M.
- Validación de pipelines de preentrenamiento: permite probar recetas de optimizadores (Muon + AdamW), schedules de learning rate y mezclas de datos a bajo coste antes de escalar a modelos mayores.
- Experimentos de tokenización: al incluir un tokenizador BPE byte-level de 32.000 tokens entrenado sobre el mismo corpus, es útil para medir el efecto del vocabulario en la compresión (bpb) y en la calidad de la generación.
- Evaluación de técnicas de decodificación: con un modelo base pequeño y rápido, se pueden comparar estrategias de sampling, repetition penalty y beam search sin coste de infraestructura.
- Docencia y demostraciones: cabe en una GPU de consumo y permite ilustrar en clase cómo un modelo causal aprende gramática y estructura sin llegar a producir hechos fiables.
- Generación de texto sintético de bajo riesgo: útil para prototipar interfaces de autocompletado o tests de pipelines de NLP donde la fidelidad factual no es un requisito.
- Estudio de sesgos y alucinación en modelos pequeños: la documentación explícita de frases gramaticales con datos inventados lo convierte en un caso de estudio controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 segmentos de 1.500 caracteres (bits por byte, menor es mejor; el inglés es texto no visto en entrenamiento, el español de la misma distribución):

| Modelo | Parámetros | Tokens | Inglés (bpb) | Español (bpb) | HumanEval |
|---|---|---|---|---|---|
| pt-v5-100m-en-es | 100M | ~650M | 1.101 | 1.187 | 0/164 |
| pt-v4 | 100M | ~500M | 1.110 | 1.197 | 0/164 |
| SmolLM2-135M | 135M | 2T | 0.919 | 1.509 | 0/164 |
| SmolLM-135M | 135M | 600B | 0.915 | 1.611 | — |
| GPT-2 small | 124M | ~10B (estimado) | 1.086 | 2.106 | — |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks de conocimiento en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 0,4 GB de pesos más overhead de activaciones y KV cache; cabe holgadamente en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para inferencia de baja latencia; A100/H100 no son necesarias.
- Cabe en GPU de consumo y en iGPU con suficiente memoria compartida; también en CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (recomendado por el autor, con `dtype="float32"`), text-generation-inference (el repo está marcado como endpoints_compatible), y conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (100M) se espera throughput alto y latencia de milisegundos en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokens de entrenamiento | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pt-v5-100m-en-es | 100M | ~650M | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 2T | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 600B | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | ~10B (estimado) | 1.024 tokens (arquitectura original) | MIT (pesos originales) | Hugging Face |

En bits por byte de inglés, pt-v5 (1.101) queda por detrás de SmolLM2-135M (0.919) y SmolLM-135M (0.915), y ligeramente por detrás de GPT-2 small (1.086), aunque con muchas menos tokens vistos que SmolLM. En español, pt-v5 (1.187) supera claramente a SmolLM2-135M (1.509), SmolLM-135M (1.611) y GPT-2 small (2.106), lo que refleja su mezcla bilingüe explícita. Ninguno de los modelos comparados resuelve HumanEval en el protocolo empleado.

## Limitaciones y advertencias

- Alucinación factual: el propio autor advierte de respuestas gramaticales con datos inventados y repetición; no es fiable para consultas de conocimiento.
- No sigue instrucciones ni mantiene chat: es un modelo base sin ajuste instruct, por lo que no debe usarse como asistente conversacional.
- No es un modelo de código: 0/164 en HumanEval y corpus de entrenamiento sin programación.
- Sesgos: al entrenarse sobre FineWeb-Edu y FineWeb-2, hereda los sesgos de esas fuentes web; no se documenta ninguna mitigación.
- Cobertura lingüística limitada a inglés y español; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no especificada en la model card; conviene verificar la configuración (`max_position_embeddings`) antes de usarlo con secuencias largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara explícitamente que el modelo está pensado para pruebas y experimentos, no para producción.
- Sin datos de benchmarks de conocimiento (MMLU, GSM8K) ni de robustez; las únicas métricas publicadas son bits por byte y HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/Aldair402/pt-v5-100m-en-es
- FineWeb-Edu (dataset de preentrenamiento en inglés): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2 (dataset de preentrenamiento multilingüe): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- SmolLM2-135M (modelo de referencia): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- SmolLM-135M (modelo de referencia): https://huggingface.co/HuggingFaceTB/SmolLM-135M
- GPT-2 small (modelo de referencia): https://huggingface.co/openai-community/gpt2
